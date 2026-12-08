import shutil
from pathlib import Path

import pytest

from opi.output.core import Output

"""
Unit tests for `Output.get_polar_surface_area()`, which greps the (non-)polar surface area from the
ORCA output file. The fixture is an excerpt of a real ORCA output (RHF/def2-SVP on methanol with
`%method psa DoPSA true PrintNonPSA true end end`).
"""

_PSA_OUT = Path(__file__).parents[1] / "fixtures" / "job_psa.out"


@pytest.fixture
def output_psa(tmp_path: Path) -> Output:
    """Output object whose .out file contains the polar and non-polar surface area."""
    shutil.copy(_PSA_OUT, tmp_path / "job.out")
    output = Output("job", version_check=False)
    output.working_dir = tmp_path
    return output


@pytest.mark.unit
@pytest.mark.output
def test_get_polar_surface_area(output_psa: Output) -> None:
    """The PSA of the hydroxyl group is returned per atom index."""
    psa = output_psa.get_polar_surface_area()

    assert sorted(psa) == [1, 2]
    assert all(isinstance(area, float) and area > 0 for area in psa.values())


@pytest.mark.unit
@pytest.mark.output
def test_get_non_polar_surface_area(output_psa: Output) -> None:
    """The non-polar surface area covers the remaining atoms."""
    non_psa = output_psa.get_polar_surface_area(nonpolar=True)

    assert non_psa is not None
    assert sorted(non_psa) == [0, 3, 4, 5]
    assert all(isinstance(area, float) and area > 0 for area in non_psa.values())


@pytest.mark.unit
@pytest.mark.output
def test_get_polar_surface_area_missing(output_no_json: Output) -> None:
    """Without a PSA calculation in the output, None is returned."""
    assert output_no_json.get_polar_surface_area() is None
