import pytest

from opi.output.models.json.property.properties.scf_timings import ScfTimings
from opi.utils.misc import dict_to_lower


@pytest.mark.unit
@pytest.mark.output
def test_scf_timings_clamp_negative():
    """Negative SCF timings (from timer noise) are clamped to zero."""
    timings = ScfTimings.model_validate(dict_to_lower({"TOTAL": 0.138, "J": -1.0e-06}))

    assert timings.total == pytest.approx(0.138)
    assert timings.j == 0.0
