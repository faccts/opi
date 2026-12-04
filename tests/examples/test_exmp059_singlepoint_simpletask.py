import pytest

from examples.exmp059_singlepoint_simpletask.job import run_exmp059
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp059_singlepoint_simpletask(example_input_file, tmp_path) -> None:
    """Ensure the single point task returns the energy with the extra Hirshfeld analysis."""
    structure = Structure.from_xyz(example_input_file(run_exmp059))

    results = run_exmp059(structure=structure, working_dir=tmp_path)

    assert results.status
    assert results.primary_property == results.final_energy < 0
    # > The keyword added to the task input reaches ORCA
    assert results.output.get_hirshfeld()
