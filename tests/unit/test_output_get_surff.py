import shutil
from pathlib import Path

import pytest

from opi.input.structures import MolFile
from opi.output.core import Output

"""
Unit tests for the SURFF getters `Output.get_surff_charges()`, `Output.get_surff_topology_file()`
and `Output.get_surff_bonds()`. The fixtures are an excerpt of the output and the topology file of
a real ORCA SURFF single point on caffeine with `%surff printlevel high end`.
"""

_FIXTURES = Path(__file__).parents[1] / "fixtures"


@pytest.fixture
def output_surff(tmp_path: Path) -> Output:
    """Output object with the .out and the topology file of a SURFF single point."""
    shutil.copy(_FIXTURES / "job_surff.out", tmp_path / "job.out")
    shutil.copy(_FIXTURES / "job_surff.topo.mol", tmp_path / "job.topo.mol")
    output = Output("job", version_check=False)
    output.working_dir = tmp_path
    return output


@pytest.mark.unit
@pytest.mark.output
def test_get_surff_charges(output_surff: Output) -> None:
    """One charge per atom of the neutral molecule, in the order of the atoms."""
    charges = output_surff.get_surff_charges()

    assert charges is not None
    assert len(charges) == 24
    assert all(isinstance(charge, float) for charge in charges)
    # > The charges are printed with three decimals
    assert sum(charges) == pytest.approx(0.0, abs=24 * 5e-4)


@pytest.mark.unit
@pytest.mark.output
def test_get_surff_charges_missing(output_no_json: Output) -> None:
    """Without the SURFF atom table in the output, None is returned."""
    assert output_no_json.get_surff_charges() is None


@pytest.mark.unit
@pytest.mark.output
def test_get_surff_topology_file(output_surff: Output, tmp_path: Path) -> None:
    """The path to the topology file of the job is returned."""
    assert output_surff.get_surff_topology_file() == tmp_path / "job.topo.mol"


@pytest.mark.unit
@pytest.mark.output
def test_get_surff_bonds(output_surff: Output) -> None:
    """The bonds are those of the topology file (its parsing is tested in `test_mol_file.py`)."""
    bonds = output_surff.get_surff_bonds()

    assert bonds == MolFile(output_surff.get_surff_topology_file()).read_bonds()


@pytest.mark.unit
@pytest.mark.output
def test_get_surff_topology_missing(output_no_json: Output) -> None:
    """Without a topology file, None is returned for the file and the bonds."""
    assert output_no_json.get_surff_topology_file() is None
    assert output_no_json.get_surff_bonds() is None
