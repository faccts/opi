import pytest

from examples.exmp093_mcrpa.job import run_exmp093
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp093_mcrpa(example_input_file, tmp_path) -> None:
    """MC-RPA finds the second X 2Pi component near 0 eV and the A 2Sigma+ state of OH a few eV above."""
    input_file = example_input_file(run_exmp093)
    structure = Structure.from_xyz(input_file, charge=0, multiplicity=2)

    output = run_exmp093(structure=structure, working_dir=tmp_path)

    spectrum = output.get_absorption_spectrum()[0]
    energies = spectrum.energies_ev
    assert energies[0] == pytest.approx(0, abs=0.1)
    assert 3 < energies[1] < 6
