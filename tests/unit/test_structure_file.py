from pathlib import Path

import pytest

from opi.core import Calculator
from opi.input.structures import GzmtFile, MolFile, PdbFile, SdfFile, XyzFile

"""
Unit tests for the structure files that are passed on to ORCA, e.g. `XyzFile`.
"""


def _write_file(directory: Path, name: str) -> Path:
    directory.mkdir(exist_ok=True)
    path = directory / name
    path.write_text("structure")
    return path


def _coords_line(calc: Calculator) -> str:
    return next(line for line in calc.inpfile.read_text().splitlines() if line.startswith("*"))


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "file_type, suffix, prefix",
    [
        (XyzFile, "xyz", "*xyzfile"),
        (PdbFile, "pdb", "*pdbfile"),
        (GzmtFile, "gzmt", "*gzmtfile"),
        (MolFile, "mol", "*molfile"),
        (SdfFile, "sdf", "*sdffile"),
    ],
)
def test_format_orca_prefix(tmp_path: Path, file_type, suffix: str, prefix: str):
    """Test that each structure file is written with its ORCA coordinate type."""
    path = _write_file(tmp_path, f"struc.{suffix}")
    structure = file_type(path, charge=-1, multiplicity=2)
    assert structure.format_orca(tmp_path) == f"{prefix} -1 2 struc.{suffix}"


@pytest.mark.unit
@pytest.mark.input
def test_format_orca_paths(tmp_path: Path):
    """Test how the path of the file is written, depending on its location and on copying."""
    working_dir = tmp_path / "run"
    working_dir.mkdir()
    inside = _write_file(working_dir / "sub", "inside.xyz")
    outside = _write_file(tmp_path / "files", "outside.xyz")

    assert XyzFile(inside).format_orca(working_dir).endswith(" sub/inside.xyz")
    assert XyzFile(inside).format_orca(None).endswith(" inside.xyz")
    assert XyzFile(outside).format_orca(working_dir).endswith(" outside.xyz")
    assert (
        XyzFile(outside, copy_to_working_dir=False).format_orca(working_dir).endswith(f" {outside}")
    )
    assert XyzFile(inside).format_orca(working_dir, original_path=True).endswith(f" {inside}")


@pytest.mark.unit
@pytest.mark.input
def test_write_input_copies_file(tmp_path: Path):
    """Test that `Calculator.write_input()` copies a file from outside into the working directory."""
    working_dir = tmp_path / "run"
    working_dir.mkdir()
    outside = _write_file(tmp_path / "files", "struc.mol")

    calc = Calculator("job", working_dir=working_dir, version_check=False)
    calc.structure = MolFile(outside)
    calc.write_input()

    assert (working_dir / "struc.mol").read_text() == "structure"
    assert _coords_line(calc) == "*molfile 0 1 struc.mol"


@pytest.mark.unit
@pytest.mark.input
def test_write_input_does_not_overwrite_different_file(tmp_path: Path):
    """Test that copying never replaces a different file of the same name in the working dir."""
    working_dir = tmp_path / "run"
    _write_file(working_dir, "struc.xyz").write_text("optimized")
    outside = _write_file(tmp_path / "files", "struc.xyz")

    calc = Calculator("job", working_dir=working_dir, version_check=False)
    calc.structure = XyzFile(outside)
    with pytest.raises(FileExistsError, match="different file"):
        calc.write_input()

    assert (working_dir / "struc.xyz").read_text() == "optimized"
    assert not calc.inpfile.exists()


@pytest.mark.unit
@pytest.mark.input
def test_write_input_rerun_with_identical_copy(tmp_path: Path):
    """Test that writing the input again accepts the identical copy of an earlier call."""
    working_dir = tmp_path / "run"
    working_dir.mkdir()
    outside = _write_file(tmp_path / "files", "struc.xyz")

    calc = Calculator("job", working_dir=working_dir, version_check=False)
    calc.structure = XyzFile(outside)
    calc.write_input()
    calc.write_input()

    assert (working_dir / "struc.xyz").read_text() == "structure"
    assert _coords_line(calc) == "*xyzfile 0 1 struc.xyz"


@pytest.mark.unit
@pytest.mark.input
def test_write_input_without_copying(tmp_path: Path):
    """Test that a file is referred to by its absolute path if copying is disabled."""
    working_dir = tmp_path / "run"
    working_dir.mkdir()
    outside = _write_file(tmp_path / "files", "struc.xyz")

    calc = Calculator("job", working_dir=working_dir, version_check=False)
    calc.structure = XyzFile(outside, copy_to_working_dir=False)
    calc.write_input()

    assert not (working_dir / "struc.xyz").exists()
    assert _coords_line(calc) == f"*xyzfile 0 1 {outside}"


@pytest.mark.unit
@pytest.mark.input
def test_write_input_file_in_working_dir(tmp_path: Path):
    """Test that a file that is already in the working directory is used in place."""
    inside = _write_file(tmp_path, "struc.xyz")

    calc = Calculator("job", working_dir=tmp_path, version_check=False)
    calc.structure = XyzFile(inside)
    calc.write_input()

    assert _coords_line(calc) == "*xyzfile 0 1 struc.xyz"


@pytest.mark.unit
@pytest.mark.input
def test_write_input_file_in_working_dir_subfolder_not_copied(tmp_path: Path):
    """Test that a file in a subfolder of the working directory is neither copied nor overwrites."""
    _write_file(tmp_path, "struc.xyz").write_text("other")
    inside = _write_file(tmp_path / "sub", "struc.xyz")

    calc = Calculator("job", working_dir=tmp_path, version_check=False)
    calc.structure = XyzFile(inside)
    calc.write_input()

    assert (tmp_path / "struc.xyz").read_text() == "other"
    assert _coords_line(calc) == "*xyzfile 0 1 sub/struc.xyz"


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "folder, name, copy",
    [
        ("dir with space", "struc.xyz", False),
        ("files", "struc file.xyz", True),
        ("run/sub dir", "struc.xyz", True),
        ("files", "struc#1.xyz", True),
        ("dir#1", "struc.xyz", False),
    ],
)
def test_write_input_rejects_path_with_whitespace(
    tmp_path: Path, folder: str, name: str, copy: bool
):
    """Test that a structure file path with whitespace or "#", which ORCA cannot read, is rejected."""
    working_dir = tmp_path / "run"
    working_dir.mkdir()
    path = _write_file(tmp_path / folder, name)

    calc = Calculator("job", working_dir=working_dir, version_check=False)
    calc.structure = XyzFile(path, copy_to_working_dir=copy)
    with pytest.raises(ValueError, match="whitespace"):
        calc.write_input()
    # > No partial input file is left behind
    assert not calc.inpfile.exists()
    if " " in name or "#" in name:
        # > The rejected file is not copied into the working directory
        assert not (working_dir / name).exists()


@pytest.mark.unit
@pytest.mark.input
def test_write_input_copies_file_from_folder_with_whitespace(tmp_path: Path):
    """Test that a copied file is referred to by its name, so its folder may contain whitespace."""
    working_dir = tmp_path / "run"
    working_dir.mkdir()
    outside = _write_file(tmp_path / "dir with space", "struc.xyz")

    calc = Calculator("job", working_dir=working_dir, version_check=False)
    calc.structure = XyzFile(outside)
    calc.write_input()

    assert (working_dir / "struc.xyz").exists()
    assert _coords_line(calc) == "*xyzfile 0 1 struc.xyz"


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize("inside", [True, False])
def test_write_input_rejects_basename_structure_file(tmp_path: Path, inside: bool):
    """Test that a structure file used as `<basename>.<type>`, which ORCA overwrites, is rejected."""
    working_dir = tmp_path / "run"
    working_dir.mkdir()
    path = _write_file(working_dir if inside else tmp_path / "files", "job.mol")

    calc = Calculator("job", working_dir=working_dir, version_check=False)
    calc.structure = MolFile(path)
    with pytest.raises(ValueError, match="overwritten by the output of ORCA"):
        calc.write_input()
    assert not calc.inpfile.exists()


@pytest.mark.unit
@pytest.mark.input
def test_write_input_accepts_basename_structure_file_outside_without_copying(tmp_path: Path):
    """Test that a file named like the job may be used in place outside the working directory."""
    working_dir = tmp_path / "run"
    working_dir.mkdir()
    outside = _write_file(tmp_path / "files", "job.xyz")

    calc = Calculator("job", working_dir=working_dir, version_check=False)
    calc.structure = XyzFile(outside, copy_to_working_dir=False)
    calc.write_input()

    assert _coords_line(calc) == f"*xyzfile 0 1 {outside}"


@pytest.mark.unit
@pytest.mark.input
def test_write_input_rejects_missing_structure_file(tmp_path: Path):
    """Test that a structure file deleted after its construction is reported before ORCA runs."""
    path = _write_file(tmp_path, "struc.xyz")
    structure = XyzFile(path)
    path.unlink()

    calc = Calculator("job", working_dir=tmp_path, version_check=False)
    calc.structure = structure
    with pytest.raises(FileNotFoundError, match="does not exist"):
        calc.write_input()
