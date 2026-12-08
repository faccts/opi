from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import StrictNonNegativeFloat


class ExcitedStatesDynamics(GetItem):
    """
    This class contains results of the excited state dynamics (ESD) module.

    Attributes
    ----------
    fluorrateconstant: StrictNonNegativeFloat | None, default = None
        Fluorescence rate constant in 1/s
    """

    fluorrateconstant: StrictNonNegativeFloat | None = None
