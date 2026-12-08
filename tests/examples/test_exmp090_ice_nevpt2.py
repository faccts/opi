import pytest

from examples.exmp090_ice_nevpt2.job import run_exmp090
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp090_ice_nevpt2(example_input_file, tmp_path) -> None:
    """FIC-NEVPT2 on top of the ICE-CASSCF reference lowers the energy."""
    structure = Structure.from_xyz(example_input_file(run_exmp090))

    output = run_exmp090(structure=structure, working_dir=tmp_path)

    casscf = next(e for e in output.get_energies().values() if e.method == "CASSCF")
    assert output.get_final_energy() < casscf.energy
