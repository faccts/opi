from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import StrictFiniteFloat


class SocEnergyCorrection(GetItem):
    """
    This class contains the spin-orbit coupling (SOC) correction to the energy.

    Attributes
    ----------
    total_soc_energy: StrictFiniteFloat | None, default = None
        Total energy including spin-orbit coupling in Eh
    total_non_soc_energy: StrictFiniteFloat | None, default = None
        Total energy without spin-orbit coupling in Eh
    nuclear_energy: StrictFiniteFloat | None, default = None
        Nuclear repulsion energy in Eh
    soc_correction: StrictFiniteFloat | None, default = None
        Spin-orbit coupling correction to the energy in Eh
    """

    total_soc_energy: StrictFiniteFloat | None = None
    total_non_soc_energy: StrictFiniteFloat | None = None
    nuclear_energy: StrictFiniteFloat | None = None
    soc_correction: StrictFiniteFloat | None = None
