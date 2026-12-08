import pytest

from examples.exmp081_dlpno_ccsdt_cpcm.job import run_exmp081
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp081_dlpno_ccsdt_cpcm(example_input_file, tmp_path) -> None:
    """C-PCM(water) stabilizes water at the DLPNO-CCSD(T) level."""
    structure = Structure.from_xyz(example_input_file(run_exmp081))

    output_gas, output_solv = run_exmp081(structure=structure, working_dir=tmp_path)

    assert output_solv.get_final_energy() < output_gas.get_final_energy()
