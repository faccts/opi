from pydantic import StrictInt, StrictStr

from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import (
    StrictFiniteFloat,
    StrictNonNegativeInt,
    StrictPositiveInt,
)


def first_energy(
    values: list[list[StrictFiniteFloat]] | None,
) -> StrictFiniteFloat | None:
    """
    Unpack an energy that ORCA stores as a nested list holding a single element.

    Parameters
    ----------
    values : list[list[StrictFiniteFloat]] | None
        Energy as it is stored in the JSON output.

    Returns
    -------
    StrictFiniteFloat | None
        The energy as a plain float or None if `values` holds no energy.
    """
    if not values or not values[0]:
        return None
    return values[0][0]


class Energy(GetItem):
    """
    Base class for energies that were calculated in the ORCA job

    Attributes
    ----------
    method: StrictStr | None, default = None
        String that identifies the method that was used for the energy calculation.
        Is used for discriminating different energy types
    mult: list[list[StrictPositiveInt]] | None, default = None
        List of electronic multiplicities
    totalenergy: list[list[StrictFiniteFloat]] | None, default = None
        The total calculated Energy
    irrep: list[list[StrictInt]] | None, default = None
        Irreducible representation of each state
    s2: list[list[StrictFiniteFloat]] | None, default = None
        <S**2> expectation value of each state. Values of closed-shell states can carry numerical
        noise around zero, including tiny negative values.
    avgmult: list[list[StrictFiniteFloat]] | None, default = None
        Average multiplicity of each spin-orbit/spin-spin coupled state
    relcorr: StrictStr | None, default = None
        Relativistic correction (SOC and/or SSC)
    nblocks: StrictNonNegativeInt | None, default = None
        Number of multiplicity blocks
    nroots: list[list[StrictNonNegativeInt]] | None, default = None
        Number of roots in each block
    ntotalroots: StrictNonNegativeInt | None, default = None
        Total number of roots
    block: list[list[StrictNonNegativeInt]] | None, default = None
        Block index of each state
    root: list[list[StrictNonNegativeInt]] | None, default = None
        Root index of each state within its block
    followiroot: StrictInt | None, default = None
        Index of the followed root
    """

    method: StrictStr | None = None
    mult: list[list[StrictPositiveInt]] | None = None
    totalenergy: list[list[StrictFiniteFloat]] | None = None
    irrep: list[list[StrictInt]] | None = None
    s2: list[list[StrictFiniteFloat]] | None = None
    avgmult: list[list[StrictFiniteFloat]] | None = None
    relcorr: StrictStr | None = None
    nblocks: StrictNonNegativeInt | None = None
    nroots: list[list[StrictNonNegativeInt]] | None = None
    ntotalroots: StrictNonNegativeInt | None = None
    block: list[list[StrictNonNegativeInt]] | None = None
    root: list[list[StrictNonNegativeInt]] | None = None
    followiroot: StrictInt | None = None

    @property
    def energy(self) -> StrictFiniteFloat | None:
        """
        The total energy in Eh as a plain float.

        Shortcut for `totalenergy[0][0]`, as ORCA stores single energies as a nested list holding a
        single element. None if the output contains no total energy.
        """
        return first_energy(self.totalenergy)
