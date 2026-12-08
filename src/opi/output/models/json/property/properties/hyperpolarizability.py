from pydantic import StrictInt, StrictStr

from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import (
    StrictFiniteFloat,
    StrictMultiplicity,
)


class Hyperpolarizability(GetItem):
    """
    This class contains the static first hyperpolarizability.

    Attributes
    ----------
    method: StrictStr | None, default = None
        Underlying electronic structure method
    level: StrictStr | None, default = None
        Source of the density, e.g. linearized, unrelaxed, relaxed
    mult: StrictMultiplicity | None, default = None
        Multiplicity of the density, -1 if ORCA did not assign one (e.g. state-averaged densities)
    state: StrictInt | None, default = None
        Electronic state
    irrep: StrictInt | None, default = None
        Irreducible representation of the electronic state
    rawcartesian: list[list[StrictFiniteFloat]] | None, default = None
        Cartesian hyperpolarizability tensor (3 x 3 x 3 components, flattened) in a.u.
    """

    method: StrictStr | None = None
    level: StrictStr | None = None
    mult: StrictMultiplicity | None = None
    state: StrictInt | None = None
    irrep: StrictInt | None = None
    rawcartesian: list[list[StrictFiniteFloat]] | None = None
