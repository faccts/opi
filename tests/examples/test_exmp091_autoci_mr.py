import pytest

from examples.exmp091_autoci_mr.job import METHODS, run_exmp091
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp091_autoci_mr(example_input_file, tmp_path) -> None:
    """All AUTOCI multireference methods add dynamic correlation to their CASSCF reference."""
    structure = Structure.from_xyz(example_input_file(run_exmp091))

    outputs = run_exmp091(structure=structure, working_dir=tmp_path)

    assert set(outputs) == set(METHODS)
    for output in outputs.values():
        casscf = next(e for e in output.get_energies().values() if e.method == "CASSCF")
        assert output.get_final_energy() < casscf.finalenergy
