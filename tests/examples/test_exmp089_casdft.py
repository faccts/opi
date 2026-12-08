import pytest

from examples.exmp089_casdft.job import run_exmp089
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp089_casdft(example_input_file, tmp_path) -> None:
    """The MC-PDFT energies of all requested singlet and triplet states are returned."""
    structure = Structure.from_xyz(example_input_file(run_exmp089))

    output = run_exmp089(structure=structure, working_dir=tmp_path)

    states = output.get_mcpdft_states()
    assert sorted((state.mult, state.root) for state in states) == [
        (1, 0),
        (1, 1),
        (1, 2),
        (3, 0),
        (3, 1),
    ]
    assert all(state.energy < 0 for state in states)
