from pathlib import Path

import pytest

from opi.core import Calculator
from opi.input.structures import Structure, XyzFile
from opi.simple_tasks.method_settings import SqmSettings
from opi.simple_tasks.tasks.neb_task import NebResults

"""
Unit tests for the NEB task results, which are read from the "<basename>_MEP_trj.xyz" file.
The path is an excerpt of a real ORCA NEB run (ethane, first two images).
"""

MEP_TRJ = """\
8
Coordinates from ORCA-job job_MEP E  -7.336370651022
  C      -0.760629     -0.000001      0.000004
  C       0.760629      0.000001     -0.000004
  H      -1.143478      0.820497     -0.602830
  H      -1.143477     -0.932323     -0.409146
  H      -1.143466      0.111822      1.011998
  H       1.143466     -0.111824     -1.011998
  H       1.143477      0.932324      0.409145
  H       1.143478     -0.820496      0.602831
8
Coordinates from ORCA-job job_MEP E  -7.334880224742
  C      -0.761966     -0.000001      0.000005
  C       0.761966      0.000001     -0.000005
  H      -1.148621      0.923495     -0.423332
  H      -1.148621     -0.828372     -0.588093
  H      -1.148610     -0.095125      1.011448
  H       1.148611     -0.313659     -0.966278
  H       1.148618      0.993646      0.211490
  H       1.148623     -0.679984      0.754765
"""
# > First image of the path, i.e. the reactant
REACTANT = "\n".join(MEP_TRJ.splitlines()[:10]) + "\n"


def _results(working_dir: Path, reactant: Structure | XyzFile) -> NebResults:
    (working_dir / "job_MEP_trj.xyz").write_text(MEP_TRJ)
    calc = Calculator("job", working_dir=working_dir, version_check=False)
    calc.structure = reactant
    return NebResults(calc, SqmSettings)


@pytest.mark.unit
@pytest.mark.output
def test_neb_structures_charge_from_structure_file(tmp_path: Path):
    """Test that the images get the charge and multiplicity of a structure file reactant."""
    reactant = tmp_path / "reactant.xyz"
    reactant.write_text(REACTANT)
    results = _results(tmp_path, XyzFile(reactant, charge=-1, multiplicity=2))

    structures = results.structures

    assert len(structures) == 2
    assert all(s.charge == -1 and s.multiplicity == 2 for s in structures)
    assert results.energies == [-7.336370651022, -7.334880224742]


@pytest.mark.unit
@pytest.mark.output
def test_neb_structures_charge_from_structure(tmp_path: Path):
    """Test that the images get the charge and multiplicity of a `Structure` reactant."""
    reactant = Structure.from_xyz_block(REACTANT)
    reactant.charge = 1
    reactant.multiplicity = 2

    structures = _results(tmp_path, reactant).structures

    assert all(s.charge == 1 and s.multiplicity == 2 for s in structures)
