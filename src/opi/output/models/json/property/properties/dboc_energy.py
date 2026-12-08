from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import StrictFiniteFloat


class DbocEnergy(GetItem):
    """
    This class contains the diagonal Born-Oppenheimer correction (DBOC).

    Attributes
    ----------
    dboc_energy: StrictFiniteFloat | None, default = None
        Diagonal Born-Oppenheimer correction in Eh
    """

    dboc_energy: StrictFiniteFloat | None = None
