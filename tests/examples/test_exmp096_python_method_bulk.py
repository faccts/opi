import pytest

from examples.exmp096_python_method_bulk.job import EPSILON, run_exmp096
from opi.input.structures import Structure
from opi.utils.units import AU_TO_EV


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.ase
def test_exmp096_python_method_bulk(example_input_file, tmp_path) -> None:
    """Every job runs in the worker process and finds the minimum of its argon cluster."""
    pytest.importorskip("ase")
    input_file = example_input_file(run_exmp096)
    structures = Structure.from_trj_xyz(input_file)

    outputs = run_exmp096(structures=structures, working_dir=tmp_path)

    # > Energies of the Lennard-Jones minima of Ar3, Ar4 and Ar5 in units of the well depth
    assert len(outputs) == 3
    for output, minimum in zip(outputs, (-3.0, -6.0, -9.103852), strict=True):
        assert output.get_final_energy() == pytest.approx(minimum * EPSILON / AU_TO_EV, rel=1e-4)
