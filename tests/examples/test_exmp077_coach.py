import pytest

from examples.exmp077_coach.job import APPROXIMATIONS, run_exmp077
from opi.input.structures import Structure
from opi.utils.units import AU_TO_EV


@pytest.mark.examples
@pytest.mark.orca
def test_exmp077_coach(example_input_file, tmp_path) -> None:
    """RIJCOSX and RIJK give practically the same COACH ionization potential of benzene."""
    structure = Structure.from_xyz(example_input_file(run_exmp077))

    outputs = run_exmp077(structure=structure, working_dir=tmp_path)

    assert set(outputs) == set(APPROXIMATIONS)
    ips = {
        name: (cation.get_final_energy() - neutral.get_final_energy()) * AU_TO_EV
        for name, (neutral, cation) in outputs.items()
    }
    # > Reasonable ionization potentials, and both approximations agree closely
    assert all(5 < ip < 15 for ip in ips.values())
    assert ips["RIJK"] == pytest.approx(ips["RIJCOSX"], abs=0.1)
