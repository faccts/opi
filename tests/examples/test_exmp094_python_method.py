import pytest

from examples.exmp094_python_method.job import D, W, run_exmp094
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp094_python_method(example_input_file, tmp_path) -> None:
    """OPTTS with a Python function as external method finds the barrier of the double well."""
    input_file = example_input_file(run_exmp094)
    structure = Structure.from_xyz(input_file)

    output = run_exmp094(structure=structure, working_dir=tmp_path)

    # > The barrier lies D W^4 above the minima, which have zero energy
    assert output.get_final_energy() == pytest.approx(D * W**4, rel=1e-3)
    assert len(output.get_imaginary_frequencies()) == 1
    assert output.is_pes_transition_state() is True
