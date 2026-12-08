import pytest

from examples.exmp085_ip_eom.job import run_exmp085
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp085_ip_eom(example_input_file, tmp_path) -> None:
    """IP-EOM-DLPNO-CCSD yields an ionized state above the ground state for both spins."""
    input_file = example_input_file(run_exmp085)
    structure = Structure.from_xyz(input_file, charge=0, multiplicity=2)

    outputs = run_exmp085(structure=structure, working_dir=tmp_path)

    assert set(outputs) == {"alpha", "beta"}
    for output in outputs.values():
        energies = output.get_energies()
        e_ccsd = next(e for e in energies.values() if e.method.startswith("MDCI")).energy
        assert output.get_final_energy() > e_ccsd
