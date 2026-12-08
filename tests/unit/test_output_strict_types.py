import pytest
from pydantic import TypeAdapter, ValidationError

from opi.output.models.base.strict_types import StrictMultiplicity

_MULTIPLICITY = TypeAdapter(StrictMultiplicity)


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("value", [1, 2, 5, -1])
def test_multiplicity_accepts_positive_and_minus_one(value: int) -> None:
    """Positive multiplicities and -1 (not assigned by ORCA) are accepted."""
    assert _MULTIPLICITY.validate_python(value) == value


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("value", [0, -2, 1.0, -1.0, "1", True])
def test_multiplicity_rejects_other_values(value: object) -> None:
    """Zero, other negative numbers and non-integers are rejected."""
    with pytest.raises(ValidationError):
        _MULTIPLICITY.validate_python(value)
