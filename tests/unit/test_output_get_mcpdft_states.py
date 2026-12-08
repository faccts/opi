import shutil
from pathlib import Path

import pytest

from opi.output.cas_state import CasState
from opi.output.core import Output

"""
Unit tests for `Output.get_mcpdft_states()`, which greps the MC-PDFT energies from the ORCA output
file. The fixture is an excerpt of a real ORCA output (state-averaged CAS(6,6)/cc-pVDZ of N2 with
the ctPBE on-top functional, one triplet and two singlet roots).
"""

_MCPDFT_OUT = Path(__file__).parents[1] / "fixtures" / "job_mcpdft.out"


@pytest.mark.unit
@pytest.mark.output
def test_get_mcpdft_states(tmp_path: Path) -> None:
    """Every state is returned with its block, multiplicity, root and energy."""
    shutil.copy(_MCPDFT_OUT, tmp_path / "job.out")
    output = Output("job", version_check=False)
    output.working_dir = tmp_path

    states = output.get_mcpdft_states()

    assert all(isinstance(state, CasState) for state in states)
    assert [(state.block, state.mult, state.root) for state in states] == [
        (0, 3, 0),
        (1, 1, 0),
        (1, 1, 1),
    ]
    assert all(isinstance(state.energy, float) and state.energy < 0 for state in states)


@pytest.mark.unit
@pytest.mark.output
def test_get_mcpdft_states_missing(output_no_json: Output) -> None:
    """Without a CAS-DFT calculation in the output, None is returned."""
    assert output_no_json.get_mcpdft_states() is None
