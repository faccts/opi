import pytest

from examples.exmp095_ase_method.job import EPSILON, run_exmp095
from opi.input.structures import Structure
from opi.utils.units import AU_TO_EV


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.ase
def test_exmp095_ase_method(example_input_file, tmp_path) -> None:
    """The optimization finds the Ar13 icosahedron, the global minimum of the LJ13 cluster."""
    pytest.importorskip("ase")
    input_file = example_input_file(run_exmp095)
    structure = Structure.from_xyz(input_file)

    output = run_exmp095(structure=structure, working_dir=tmp_path)

    # > Energy of the LJ13 icosahedron in units of the well depth. The argon cluster is so weakly
    # > bound that even VeryTightOpt stops about 1e-5 above it; the next minimum is 6% higher.
    assert output.get_final_energy() == pytest.approx(-44.326801 * EPSILON / AU_TO_EV, rel=1e-4)
    assert len(output.get_imaginary_frequencies()) == 0
