import numpy as np
import pytest

from examples.exmp075_irc_sn2.job import run_exmp075
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp075_irc_sn2(example_input_file, tmp_path) -> None:
    """The IRC from the SN2 transition state ends in the reactant and in the product complex."""
    structure = Structure.from_xyz(example_input_file(run_exmp075), charge=-1, multiplicity=1)

    output = run_exmp075(structure=structure, working_dir=tmp_path)

    assert output.terminated_normally()
    path = Structure.from_trj_xyz(tmp_path / "job_IRC_Full_trj.xyz")
    assert len(path) > 2
    # > Atom order: C, H, H, H, Cl, Br. One end has the C-Br bond (Cl- loosely bound), the other
    # > end the C-Cl bond (Br- loosely bound).
    longer_c_cl = []
    for point in (path[0], path[-1]):
        coordinates = point.get_coordinates()
        d_c_cl = np.linalg.norm(coordinates[4] - coordinates[0])
        d_c_br = np.linalg.norm(coordinates[5] - coordinates[0])
        longer_c_cl.append(bool(d_c_cl > d_c_br))
    assert sorted(longer_c_cl) == [False, True]
