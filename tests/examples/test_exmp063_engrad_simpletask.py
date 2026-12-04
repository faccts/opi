import pytest

from examples.exmp063_engrad_simpletask.job import run_exmp063
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp063_engrad_simpletask(example_input_file, tmp_path) -> None:
    """Ensure the energy and gradient task returns the energy and one gradient row per atom."""
    structure = Structure.from_xyz(example_input_file(run_exmp063))

    results = run_exmp063(structure=structure, working_dir=tmp_path)

    assert results.status
    energy, gradient = results.primary_property
    assert energy == results.final_energy < 0
    assert len(gradient) == 3 * len(structure)
