from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import StrictFiniteFloat


class MdciEomEnergy(GetItem):
    """
    This class contains the ground state energies of an MDCI equation-of-motion (EOM) calculation.

    Attributes
    ----------
    groundrefenergy: StrictFiniteFloat | None, default = None
        Ground state reference energy in Eh
    groundcorrenergy: StrictFiniteFloat | None, default = None
        Ground state correlation energy in Eh
    groundtotalenergy: StrictFiniteFloat | None, default = None
        Ground state total MDCI energy in Eh
    """

    groundrefenergy: StrictFiniteFloat | None = None
    groundcorrenergy: StrictFiniteFloat | None = None
    groundtotalenergy: StrictFiniteFloat | None = None
