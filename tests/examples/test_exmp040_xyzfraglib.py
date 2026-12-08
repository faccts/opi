import pytest

from examples.exmp040_xyzfraglib.job import run_exmp040


@pytest.mark.examples
@pytest.mark.orca
def test_exmp040_xyzfraglib(tmp_path) -> None:
    """ORCA assigns the atoms to the two fragments of the fragment library."""
    output = run_exmp040(working_dir=tmp_path)

    assert output.get_final_energy() < 0
    fragments = {atom.fragment_id for atom in output.get_structure().atoms}
    assert fragments == {1, 2}
