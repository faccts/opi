from pydantic import BaseModel, field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.block_mrci import QdptRel
from opi.input.blocks.util import NumList, format_sub_block

__all__ = ("BlockLft", "LftFunctions", "LftParameters")


class LftParameters(BaseModel):
    """
    Sub-block ``PARAMETERS ... end`` of the `%lft` block: Slater-Condon parameters, SOC constants and
    user-defined parameters, all values in eV. Written as ``name = value`` lines.
    """

    f0pp: float | None = None
    """Slater-Condon parameter F0(pp)."""
    f2pp: float | None = None
    """Slater-Condon parameter F2(pp)."""
    f0dd: float | None = None
    """Slater-Condon parameter F0(dd)."""
    f2dd: float | None = None
    """Slater-Condon parameter F2(dd)."""
    f4dd: float | None = None
    """Slater-Condon parameter F4(dd)."""
    f0pd: float | None = None
    """Slater-Condon parameter F0(pd)."""
    f2pd: float | None = None
    """Slater-Condon parameter F2(pd)."""
    g1pd: float | None = None
    """Slater-Condon parameter G1(pd)."""
    g3pd: float | None = None
    """Slater-Condon parameter G3(pd)."""
    zeta_p: float | None = None
    """SOC constant ζ of the p shell (setting SOC constants turns on ``DoSOC`` automatically)."""
    zeta_d: float | None = None
    """SOC constant ζ of the d shell (setting SOC constants turns on ``DoSOC`` automatically)."""
    custom: dict[str, float | str] | None = None
    """
    Further parameters by name, e.g. user-defined ligand field parameters. Values may be numbers
    or expressions in curly braces that refer to other parameters (e.g. ``"{-0.4*DOh}"``); the
    parameters can be used in the ``FUNCTIONS`` sub-block.
    """

    def __str__(self) -> str:
        entries: dict[str, float | str] = {
            key: value
            for key, value in self.__dict__.items()
            if key != "custom" and value is not None
        }
        if self.custom is not None:
            entries.update(self.custom)
        return format_sub_block(f"{key} = {value}" for key, value in entries.items())


class LftFunctions(BaseModel):
    """
    Sub-block ``FUNCTIONS ... end`` of the `%lft` block: elements of the one-electron LFT matrix
    (in eV), written as ``i j "value"`` lines.
    """

    elements: list[tuple[int, int, float | str]]
    """
    LFT matrix elements as ``(i, j, value)``. The value may be a number or an expression that refers
    to parameters of the ``PARAMETERS`` sub-block, e.g. ``"1138.35 + D2"``.
    """

    def __str__(self) -> str:
        return format_sub_block(f'{i} {j} "{value}"' for i, j, value in self.elements)


class BlockLft(BlockABC):
    """
    Class to model %lft block in ORCA.

    Holds the input of the orca_lft multiplet program, which simulates spectra, in particular
    X-ray spectra, of a ligand field theory (LFT) center from parameters such as LFT orbital
    energies and Slater-Condon parameters.
    """

    _name: str = "lft"

    # > General input parameters
    nel: int | None = None
    """Sets the number of electrons."""
    shell_pqn: NumList | None = None
    """
    Sets the principal quantum number per type of shells (s, p, d, f), e.g. ``0,2,3,0`` for a 2p3d
    calculation. Replaced by ``LFTCase`` if given.
    """
    lftcase: str | None = None
    """
    Sets the given LFT problem (``2p3d``, ``1s3p3d``, ...); alternative to ``Shell_PQN``, which it
    replaces.
    """
    mult: NumList | None = None
    """Sets the multiplicity/multiplicities."""
    nroots: NumList | None = None
    """Sets the number of roots per multiplicity."""
    tmultiplets: float | None = None
    """Threshold for the multiplets grouping in eV (default ``0.01``)."""
    doev: bool | None = None
    """All values in eV (default). If set to ``false``, the cm⁻¹ unit is used throughout."""
    doras: bool | None = None
    """Requests a RASCI calculation."""
    doelastic: bool | None = None
    """Computes in addition the elastic scattering terms in RIXS/RIXSSOC calculations."""
    # > Parameters and LFT matrix
    parameters: LftParameters | None = None
    """Slater-Condon parameters, SOC constants and user-defined parameters (in eV)."""
    functions: LftFunctions | None = None
    """Elements of the one-electron LFT matrix (in eV)."""
    # > Spectroscopic properties (SOC corrected if SOC is switched on)
    doabs: bool | None = None
    """Computes the absorption like spectra (SOC corrected if SOC is switched on)."""
    doxas: bool | None = None
    """Computes the absorption like (XAS) spectra (SOC corrected if SOC is switched on)."""
    docd: bool | None = None
    """Computes the CD spectra (SOC corrected if SOC is switched on)."""
    doxes: bool | None = None
    """Computes the X-ray emission spectra."""
    dorixs: bool | None = None
    """Computes the RIXS spectra."""
    doquadrupole: bool | None = None
    """Computes the ABS, XAS, XES and RIXS spectra beyond the dipole approximation."""
    dosoc: bool | None = None
    """
    Requests the spin-orbit coupling calculations. This is turned on automatically if ζ SOC
    constants are provided.
    """
    domcd: bool | None = None
    """Computes the SOC corrected MCD spectra."""
    doxmcd: bool | None = None
    """Computes the SOC corrected XMCD spectra."""
    doxessoc: bool | None = None
    """Computes the SOC corrected XES spectra."""
    dorixssoc: bool | None = None
    """Computes the SOC corrected RIXS spectra."""
    # > Magnetic properties
    domagnetization: bool | None = None
    """Computes the magnetization."""
    dosusceptibility: bool | None = None
    """Computes the susceptibilities."""
    dogtensor: bool | None = None
    """Computes the g-tensors/matrices."""
    dodtensor: bool | None = None
    """Computes the zero-field splittings."""
    doatensor: bool | None = None
    """Computes the hyperfine tensors."""
    doefgtensor: bool | None = None
    """
    Computes the electric field gradient tensors (also Mössbauer parameters in the presence of Fe
    centers).
    """
    # > Variable parameters
    temperature: float | None = None
    """Temperature to be used in the SOC calculations (default ``300``)."""
    magneticfield: float | None = None
    """Magnetic field in Gauss (default ``0``)."""
    npointspsi: int | None = None
    """Solid angle integration points ψ for MCD and XMCD (default ``10``)."""
    npointsphi: int | None = None
    """Solid angle integration points φ for MCD and XMCD (default ``10``)."""
    npointstheta: int | None = None
    """Solid angle integration points θ for MCD and XMCD (default ``10``)."""
    # > Magnetization and susceptibility parameters
    lebedevintegrationpoints: int | None = None
    """Number of integration points for Lebedev (default ``26``)."""
    lebedevprec: int | None = None
    """
    Precision of the grid for different field directions (meaningful values range from 1
    (smallest) to 10 (largest)); default: ``5``.
    """
    npointsfstep: int | None = None
    """
    Number of steps for numerical differentiation (default ``5``, meaningful values are 3, 5, 7 and
    9).
    """
    magtemperaturemin: float | None = None
    """Minimum temperature (K) for magnetization (default ``4.0``)."""
    magtemperaturemax: float | None = None
    """Maximum temperature (K) for magnetization (default ``4.0``)."""
    magtemperaturenpoints: int | None = None
    """Number of temperature points for magnetization (default ``1``)."""
    magfieldstep: float | None = None
    """Size of field step for numerical differentiation (default 100 Gauss)."""
    magfieldmin: float | None = None
    """Minimum field (Gauss) for magnetization (default ``0.0``)."""
    magfieldmax: float | None = None
    """Maximum field (Gauss) for magnetization (default ``70000.0``)."""
    magnpoints: int | None = None
    """Number of field points for magnetization (default ``15``)."""
    sustempmin: float | None = None
    """Minimum temperature (K) for susceptibility (default ``1``)."""
    sustempmax: float | None = None
    """Maximum temperature (K) for susceptibility (default ``300.0``)."""
    susnpoints: int | None = None
    """Number of temperature points for susceptibility (default ``300``)."""
    susstatfieldmin: float | None = None
    """Minimum static field (Gauss) for susceptibility (default ``0.0``)."""
    susstatfieldmax: float | None = None
    """Maximum static field (Gauss) for susceptibility (default ``1``)."""
    susstatfieldnpoints: int | None = None
    """Number of static fields for susceptibility (default ``1``)."""
    # > Relativistic sub-block
    rel: QdptRel | None = None
    """Relativistic sub-block ``rel ... end`` – all QDPT properties can be requested here."""

    @field_validator("shell_pqn", "mult", "nroots", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: int | NumList | list[int] | list[float]) -> NumList | int:
        """
        Parameters
        ----------
        inp : int | NumList | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        if isinstance(inp, int) and not isinstance(inp, bool):
            return NumList([inp])
        return inp
