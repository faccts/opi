import warnings
from pathlib import Path

import pytest

from opi.output.core import Output
from opi.utils.misc import check_minimal_version
from opi.utils.orca_version import OrcaVersion


@pytest.mark.unit
@pytest.mark.parametrize(
    "version_str, prerelease",
    [
        ("6.1.1", ()),
        ("6.1.1-f.0", ("f", "0")),
        ("7.0.0-f.beta.4", ("f", "beta", "4")),
        ("7.0.1-f.1.extra.1", ("f", "1", "extra", "1")),
        ("7.0.0+f", ()),
    ],
)
def test_version_from_str(version_str: str, prerelease: tuple[str, ...]):
    version = OrcaVersion.from_str(version_str)
    assert version.prerelease == prerelease


@pytest.mark.unit
@pytest.mark.parametrize(
    "version_str, supported",
    [
        ("6.1.1", False),
        ("7.0.0-f.beta.4", False),
        ("7.0.0-f.0", False),
        ("7.0.0", True),
        ("7.0.0+f", True),
        ("7.0.1-f.0", True),
        ("7.0.1-f.1.extra.1", True),
        ("7.1.0-f.beta.1", True),
    ],
)
def test_check_minimal_version(version_str: str, supported: bool):
    assert check_minimal_version(OrcaVersion.from_str(version_str)) is supported


@pytest.mark.unit
def test_version_from_output():
    output = "                         Program Version 7.0.0-f.beta.4  -  CURRENT   -\n"
    assert OrcaVersion.from_output(output) == OrcaVersion.from_str("7.0.0-f.beta.4")


@pytest.mark.unit
def test_version_from_output_with_backport():
    output = "                         Program Version 7.0.1-f.1.extra.1  -  RELEASE  -\n"
    assert OrcaVersion.from_output(output).prerelease == ("f", "1", "extra", "1")


@pytest.mark.unit
@pytest.mark.parametrize(
    "version_str", ["7.1.0-f.beta1", "7.0.1-f.1.extra", "7.0.1-f.beta.1.extra.1"]
)
def test_version_from_str_rejects_invalid(version_str: str):
    with pytest.raises(ValueError, match="Invalid ORCA version string"):
        OrcaVersion.from_str(version_str)


@pytest.mark.unit
def test_version_from_output_with_build():
    output = "                         Program Version 7.0.0+f  -  RELEASE  -\n"
    version = OrcaVersion.from_output(output)
    assert version.build == ("f",)
    assert version == OrcaVersion.from_str("7.0.0")


@pytest.mark.unit
def test_version_build_ignored_in_comparison():
    with_build = OrcaVersion.from_str("7.0.0+f")
    without_build = OrcaVersion.from_str("7.0.0")
    assert with_build == without_build
    assert hash(with_build) == hash(without_build)
    assert with_build <= without_build <= with_build
    assert OrcaVersion.from_str("7.0.0-f.0") < with_build


@pytest.mark.unit
def test_version_ordering():
    ordered = [
        "6.1.1-f.0",
        "6.1.1-f.1",
        "6.1.1",
        "7.0.0-f.alpha.1",
        "7.0.0-f.beta.3",
        "7.0.0-f.beta.4",
        "7.0.0-f.rc.1",
        "7.0.0-f.0",
        "7.0.0",
        "7.0.1-f.0",
        "7.0.1-f.1",
        "7.0.1-f.1.extra.1",
        "7.0.1-f.1.extra.2",
        "7.0.1-f.2",
        "7.0.1",
        "7.1.0-f.beta.1",
        "7.1.0",
    ]
    versions = [OrcaVersion.from_str(v) for v in ordered]
    assert sorted(reversed(versions)) == versions
    assert all(a < b for a, b in zip(versions, versions[1:]))
    assert OrcaVersion.from_str("7.0.0-f.beta.4") <= OrcaVersion.from_str("7.0.0-f.beta.4")
    assert not OrcaVersion.from_str("7.0.0-f.beta.4") >= OrcaVersion.from_str("7.0.0-f.0")


def _write_out_header(path: Path, version: str) -> None:
    path.write_text(f"\n                         Program Version {version}  -   RELEASE   -\n\n")


@pytest.mark.unit
@pytest.mark.output
def test_output_version_from_out_file_without_json_version(tmp_path: Path):
    _write_out_header(tmp_path / "job.out", "7.0.0+f")
    output = Output("job", working_dir=tmp_path)
    output.property_json_data = {"Geometries": []}
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        output.check_version()
    assert output._get_version() == OrcaVersion.from_str("7.0.0")


@pytest.mark.unit
@pytest.mark.output
def test_output_version_from_out_file_rejects_old_version(tmp_path: Path):
    _write_out_header(tmp_path / "job.out", "6.1.1")
    output = Output("job", working_dir=tmp_path)
    with pytest.raises(RuntimeError, match="unsupported ORCA version"):
        output.check_version()


@pytest.mark.unit
@pytest.mark.output
def test_output_version_warns_without_any_source(tmp_path: Path):
    output = Output("job", working_dir=tmp_path)
    with pytest.warns(UserWarning, match="Could not determine ORCA version"):
        output.check_version()


@pytest.mark.unit
def test_version_from_output_development_build():
    """A development build prints "x" as patch level and its git hash on the next line."""
    output = (
        "                         Program Version 7.0.x  -  CURRENT   -\n"
        "                                (GIT: $0000000000$)\n"
    )
    version = OrcaVersion.from_output(output)
    assert version == OrcaVersion.from_str("7.0.x")
    assert check_minimal_version(version)


@pytest.mark.unit
@pytest.mark.parametrize("version_str", ["7.1.0-f.rc1", "7.0.1-f.1.extra", "7.0.0-F.1"])
def test_version_from_output_rejects_invalid(version_str: str):
    """An unknown version form in the output is rejected, not cut to a valid prefix."""
    output = f"                         Program Version {version_str}  -  RELEASE  -\n"
    with pytest.raises(ValueError):
        OrcaVersion.from_output(output)


@pytest.mark.unit
@pytest.mark.parametrize("version_str", ["7.0.0-F.1", "7.0.1-f.1.EXTRA.1", "7.0.X"])
def test_version_from_str_rejects_uppercase(version_str: str):
    with pytest.raises(ValueError, match="Invalid ORCA version string"):
        OrcaVersion.from_str(version_str)


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("version", [None, 7, "7.1.0-f.rc1"])
def test_output_version_json_entry_is_authoritative(tmp_path: Path, version):
    """A null or invalid version in the property JSON cannot be checked and is not replaced by
    the version of the `.out` file."""
    _write_out_header(tmp_path / "job.out", "7.0.0+f")
    output = Output("job", working_dir=tmp_path)
    output.property_json_data = {"calculation_status": {"version": version}}
    with pytest.raises(ValueError):
        output._get_version()
    with pytest.warns(UserWarning, match="Could not determine ORCA version"):
        output.check_version()
