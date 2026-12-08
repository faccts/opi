from typing import Literal

from pydantic import AfterValidator, Field, FiniteFloat, NonNegativeInt, PositiveInt, Strict
from typing_extensions import Annotated

StrictPositiveInt = Annotated[PositiveInt, Strict()]

StrictNonNegativeInt = Annotated[NonNegativeInt, Strict()]

StrictFiniteFloat = Annotated[FiniteFloat, Strict()]

StrictPositiveFloat = Annotated[FiniteFloat, Strict(), Field(gt=0)]

StrictNonNegativeFloat = Annotated[FiniteFloat, Strict(), Field(ge=0)]

StrictNegativeFloat = Annotated[FiniteFloat, Strict(), Field(lt=0)]

StrictPositiveFloatOrMinusOne = Annotated[
    Annotated[FiniteFloat, Strict(), Field(gt=0)]  # Positive float
    | Literal[-1],
    Field(description="Positive float or -1"),
]


def _check_multiplicity(value: int) -> int:
    """Reject 0, the only integer >= -1 that is neither a positive multiplicity nor -1."""
    if value == 0:
        raise ValueError("Multiplicity must be positive or -1")
    return value


StrictMultiplicity = Annotated[
    int,
    Strict(),
    Field(ge=-1, description="Multiplicity, or -1 if ORCA did not assign one"),
    AfterValidator(_check_multiplicity),
]
"""
Multiplicity of the density a property was calculated from: a positive integer, or -1 if ORCA
did not assign a multiplicity, e.g., for the state-averaged density of SA-CASSCF.
"""
