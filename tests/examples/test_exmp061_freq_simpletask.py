import pytest

from examples.exmp061_freq_simpletask.job import run_exmp061
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp061_freq_simpletask(example_input_file, tmp_path) -> None:
    """Ensure the frequency task returns the IR modes and the thermochemistry of water."""
    structure = Structure.from_xyz(example_input_file(run_exmp061))

    results = run_exmp061(structure=structure, working_dir=tmp_path)

    assert results.status
    output = results.output
    # > Water has three vibrational modes
    assert len(output.get_ir()) == 3
    assert output.get_zpe() > 0
    assert results.primary_property == results.free_energy_delta
    assert output.get_free_energy() == pytest.approx(
        output.get_final_energy() + results.free_energy_delta
    )
