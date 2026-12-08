from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import StrictFiniteFloat


class Vpt2(GetItem):
    """
    This class contains results of the second-order vibrational perturbation theory (VPT2).

    Attributes
    ----------
    zpeanharmoniccorr: StrictFiniteFloat | None, default = None
        Anharmonic correction to the zero-point energy in 1/cm
    """

    zpeanharmoniccorr: StrictFiniteFloat | None = None
