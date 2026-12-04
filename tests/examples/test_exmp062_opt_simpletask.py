import pytest

from examples.exmp062_opt_simpletask.job import run_exmp062
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp062_opt_simpletask(example_input_file, tmp_path) -> None:
    """Ensure the optimization task returns the converged structure and its energy."""
    structure = Structure.from_xyz(example_input_file(run_exmp062))

    results = run_exmp062(structure=structure, working_dir=tmp_path)

    assert results.status
    energy, optimized = results.primary_property
    assert energy == results.final_energy < 0
    assert [atom.element for atom in optimized.atoms] == [atom.element for atom in structure.atoms]
