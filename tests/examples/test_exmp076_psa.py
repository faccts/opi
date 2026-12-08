import pytest

from examples.exmp076_psa.job import run_exmp076
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp076_psa(example_input_file, tmp_path) -> None:
    """The PSA of methanol comes from its hydroxyl group, the rest is non-polar."""
    structure = Structure.from_xyz(example_input_file(run_exmp076))

    output = run_exmp076(structure=structure, working_dir=tmp_path)

    # > Atom order: C, O, H(O), H, H, H
    assert sorted(output.get_polar_surface_area()) == [1, 2]
    assert sorted(output.get_polar_surface_area(nonpolar=True)) == [0, 3, 4, 5]
