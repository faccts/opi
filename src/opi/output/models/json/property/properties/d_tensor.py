from pydantic import StrictInt, StrictStr

from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import (
    StrictFiniteFloat,
    StrictMultiplicity,
)


class DTensor(GetItem):
    """
    This class contains the zero-field splitting (D) tensor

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
    d_raw: list[list[StrictFiniteFloat]] | None, default = None
        Raw 3x3 D tensor
    d_eigenvalues: list[list[StrictFiniteFloat]] | None, default = None
        Eigenvalues of the D tensor
    d_eigenvectors: list[list[StrictFiniteFloat]] | None, default = None
        Eigenvectors of the D tensor
    d: StrictFiniteFloat | None, default = None
        Axial zero-field splitting parameter D
    e: StrictFiniteFloat | None, default = None
        Rhombic zero-field splitting parameter E
    """

    method: StrictStr | None = None
    level: StrictStr | None = None
    mult: StrictMultiplicity | None = None
    state: StrictInt | None = None
    irrep: StrictInt | None = None
    d_raw: list[list[StrictFiniteFloat]] | None = None
    d_eigenvalues: list[list[StrictFiniteFloat]] | None = None
    d_eigenvectors: list[list[StrictFiniteFloat]] | None = None
    d: StrictFiniteFloat | None = None
    e: StrictFiniteFloat | None = None
