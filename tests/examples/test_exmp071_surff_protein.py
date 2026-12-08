import pytest

from examples.exmp071_surff_protein.job import run_exmp071
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp071_surff_protein(example_input_file, tmp_path) -> None:
    """SURFF optimizes the hydrogens of a protein with more than 1000 atoms to convergence."""
    structure = Structure.from_xyz(example_input_file(run_exmp071))

    result = run_exmp071(structure=structure, working_dir=tmp_path)

    assert result.status
    assert result.final_energy < 0
    assert len(result.structure.atoms) == len(structure.atoms) > 1000
