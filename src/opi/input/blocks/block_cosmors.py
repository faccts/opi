from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath
from opi.input.simple_keywords import ORCAKeyword, Solvent

__all__ = ("BlockCosmors",)


class BlockCosmors(BlockABC):
    """
    Class to model %cosmors block in ORCA.

    Controls ORCA/COSMO-RS calculations, which compute the free energy of solvation of a solute
    in a solvent with openCOSMO-RS.
    """

    _name: str = "cosmors"
    orbs_vac: bool | None = None
    """
    Reuse the gas-phase orbitals for the calculation involving the solute in a conductor (default
    ``false``).
    """
    aeff: float | None = None
    """Effective contact area between surface segments (Å^2) (default ``5.925``)."""
    lnalpha: float | None = None
    """Logarithm of the misfit prefactor (default ``0.202``)."""
    lnchb: float | None = None
    """Hydrogen bond (HB) strength parameter (default ``0.166``)."""
    chbt: float | None = None
    """Parameter for the temperature dependence of the HB (default ``1.50``)."""
    sigmahb: float | None = None
    """HB threshold parameter (e/Å^2) (default ``9.61e-3``)."""
    rav: float | None = None
    """Radius to average ideal screening charges in Å (default ``0.50``)."""
    fcorr: float | None = None
    """Parameter adjusted from dielectric screening energies (default ``2.40``)."""
    ravcorr: float | None = None
    """Additional radius to calculate the misfit energy in Å (default ``1.00``)."""
    astd: float | None = None
    """Standard surface area (normalization factor) in Å^2 (default ``41.624``)."""
    zcoord: float | None = None
    """Coordination number (default ``10.0``)."""
    dgsolv_eta: float | None = None
    """Offset for the solv. energy calculation (default ``-4.4480``)."""
    dgsolv_omegaring: float | None = None
    """Correction for solv. energy of molecules with rings (default ``0.2630``)."""
    temp: float | None = None
    """Reference temperature in Kelvin (default ``298.15``)."""
    dftfunc: ORCAKeyword | None = None
    """
    String for the DFT functional (default ``BP86``). Can be extended with an optimization tag, e.g.
    ``"BP86 tightopt"``, to optimize the structures.
    """
    dftbas: ORCAKeyword | None = None
    """String for the basis set (default ``def2-TZVPD``)."""
    solvent: Solvent | None = None
    """Solvent from the internal database."""
    solventfilename: InputFilePath | None = None
    """Name of the .cosmorsxyz solvent file (without extension)."""
    # > Sigma profiles
    sigmaprofile: bool | None = None
    """
    Print the sigma profile (default ``false``); written to the file with extension ``.sigmap``.
    """
    sigmapbin: float | None = None
    """Bin size for the sigma profile in e/Å^2 (default ``0.001``)."""
    sigmapmin: float | None = None
    """Minimum sigma for the sigma profile in e/Å^2 (default ``-0.03``)."""
    sigmapmax: float | None = None
    """Maximum sigma for the sigma profile in e/Å^2 (default ``0.03``)."""
    sigmahbthresh: float | None = None
    """Threshold for sigmaHB 1st moment in e/Å^2 (default ``0.0085``)."""
    maxnatomsring: int | None = None
    """Maximum number of atoms per ring (default ``24``)."""

    @field_validator("solventfilename", mode="before")
    @classmethod
    def path_from_string(cls, path: str | InputFilePath) -> InputFilePath:
        """
        Parameters
        ----------
        path : str | InputFilePath
        """
        if isinstance(path, str):
            return InputFilePath.from_string(path)
        else:
            return path
