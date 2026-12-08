import pytest

from examples.exmp082_autoci_gradient.job import run_exmp082
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp082_autoci_gradient(example_input_file, tmp_path) -> None:
    """AUTOCI-CCSD(T) yields an analytic gradient along the bond of the diatomic."""
    structure = Structure.from_xyz(example_input_file(run_exmp082))

    output = run_exmp082(structure=structure, working_dir=tmp_path)

    assert output.get_final_energy() < 0
    gradient = output.get_gradient()
    assert len(gradient) == 6
    # > Molecule along z: no x/y components, opposite forces on both atoms
    assert gradient[0] == pytest.approx(0, abs=1e-6)
    assert gradient[1] == pytest.approx(0, abs=1e-6)
    assert gradient[2] != pytest.approx(0, abs=1e-6)
    assert gradient[2] == pytest.approx(-gradient[5], abs=1e-6)
