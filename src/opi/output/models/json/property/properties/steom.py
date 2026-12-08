from opi.output.models.base.strict_types import StrictFiniteFloat
from opi.output.models.json.property.properties.energy import Energy


class Steom(Energy):
    """
    This class contains the excitation energies of an STEOM-CCSD calculation.

    The method and the state information (multiplicities, roots, <S**2>, ...) are inherited
    from `Energy`.

    Attributes
    ----------
    percentageactivecharacter: list[list[StrictFiniteFloat]] | None, default = None
        Percentage of active character of each state
    excitationenergies: list[list[StrictFiniteFloat]] | None, default = None
        Excitation energy of each state in Eh
    """

    percentageactivecharacter: list[list[StrictFiniteFloat]] | None = None
    excitationenergies: list[list[StrictFiniteFloat]] | None = None
