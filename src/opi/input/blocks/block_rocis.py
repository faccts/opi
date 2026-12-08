from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import NumList, SubBlock

__all__ = ("BlockRocis", "RocisRel")


class RocisRel(SubBlock):
    """Sub-block ``rel ... end`` of the `%rocis` block (spin-orbit coupling, MCD, RIXS)."""

    dosoc: bool | None = None
    """Requests the inclusion of spin-orbit coupling."""
    domcd: bool | None = None
    """Requests the calculation of MCD spectra."""
    b: float | None = None
    """Sets the external magnetic field (in Gauss) for MCD spectra."""
    temperature: float | None = None
    """Sets the temperature (in Kelvin) for the SOC corrected spectra."""
    dorixs: bool | None = None
    """Requests a RIXS calculation."""
    dorixssoc: bool | None = None
    """Perform a RIXS calculation on the basis of SOC corrected states."""
    doelastic: bool | None = None
    """Include the elastic line in the generation of the RIXS or RIXSSOC spectra."""


class BlockRocis(BlockABC):
    """
    Class to model %rocis block in ORCA.

    Controls ROCIS and ROCIS/DFT calculations, i.e. CIS based on a restricted open-shell
    reference, for excitation energies and absorption and CD intensities.
    """

    _name: str = "rocis"

    # > General Keywords
    dogenrocis: bool | None = None
    """Requests the GS-ROCIS method (default ``false``)."""
    referencemult: int | None = None
    """Sets the multiplicity for the reference CSF for the GS-ROCIS method."""
    nroots: int | None = None
    """The number of desired roots."""
    maxdim: int | None = None
    """Davidson expansion space = MaxDim * NRoots."""
    maxiter: int | None = None
    """Maximum CI Iterations."""
    etol: float | None = None
    """Energy convergence tolerance."""
    rtol: float | None = None
    """Residual Convergence tolerance."""
    nguessmat: int | None = None
    """The dimension of the guess CI matrix."""
    maxcore: int | None = None
    """Maximum memory used by the ROCIS module during the calculation in MB."""
    dori: bool | None = None
    """Invokes the RI approximation."""
    dodftcis: bool | None = None
    """Switches on the ROCIS/DFT method."""
    dftcis_c: NumList | None = None
    """The three parameters of the ROCIS/DFT method."""
    # > Excitation space
    ewin: NumList | None = None
    """Energy Window that defines orbital excitation space (donor and acceptor)."""
    orbwin: NumList | None = None
    """Orbital Window that defines orbital excitation space (overrides EWin)."""
    doloc: bool | None = None
    """Switch for localization of Donor orbital space (default ``false``)."""
    locorbwin: NumList | None = None
    """Orbital window for the localization scheme."""
    locmet: Literal["pipekmezey", "pm", "fosterboys", "fb"] | None = None
    """
    Localization method. Options are ``PipekMezey``/``PM`` – Pipek Mezey; ``FosterBoys``/``FB`` –
    Foster Boys.
    """
    dopno: bool | None = None
    """Performs the calculation in the PNO-ROCIS framework (default ``false``)."""
    tcutpno: float | None = None
    """Threshold for PNO selection."""
    xaselems: NumList | None = None
    """Selects from which atoms are the core MOs going to be used in the PNO procedure."""
    do_is: bool | None = None
    """Include DOMO->SOMO excitations."""
    do_sa: bool | None = None
    """Include SOMO->Virtual excitation."""
    do_ia: bool | None = None
    """Include DOMO->Virtual excitations."""
    do_ista: bool | None = None
    """Include DOMO->SOMO excitations coupled to SOMO->Virtual excitations with s≠t."""
    do_isa: bool | None = None
    """
    Include DOMO->SOMO excitations coupled to SOMO->Virtual excitations with s=t (only used in the
    original ROCIS implementation).
    """
    dolowermult: bool | None = None
    """Switch for excitation with S'=S-1."""
    do_lm_is: bool | None = None
    """Include DOMO->SOMO excitations with S'=S-1."""
    do_lm_sa: bool | None = None
    """Include SOMO->Virtual excitations with S'=S-1."""
    do_lm_ia: bool | None = None
    """Include DOMO->Virtual excitations with S'=S-1."""
    do_lm_ss: bool | None = None
    """Include SOMO->SOMO excitations with S'=S-1."""
    dohighermult: bool | None = None
    """Switch for excitations with S'=S+1."""
    do_hm_is: bool | None = None
    """Include DOMO->SOMO excitations with S'=S+1."""
    do_hm_sa: bool | None = None
    """Include SOMO->Virtual excitations with S'=S+1."""
    do_hm_ia: bool | None = None
    """Include DOMO->Virtual excitations with S'=S+1."""
    # > Analysis
    donto: bool | None = None
    """Request Natural Transition Orbital Analysis (default ``false``)."""
    ntothresh: float | None = None
    """Threshold for printing NTO occupation numbers."""
    ntostates: NumList | None = None
    """States to be taken into account in the NTO analysis."""
    dondo: bool | None = None
    """
    Request Natural Difference Orbital Analysis (default ``false``); switches off the NTO analysis.
    """
    ndothresh: float | None = None
    """Threshold for printing NDO occupation numbers."""
    ndostates: NumList | None = None
    """States to be taken into account in the NDO analysis."""
    plotdiffdens: NumList | None = None
    """CI roots for which difference densities to the ground state are plotted."""
    plotsocdiffdens: NumList | None = None
    """SOC states for which difference densities to the ground state are plotted."""
    # > Output Keywords
    printlevel: int | None = None
    """Controls the amount of output produced during the calculation."""
    tprint: float | None = None
    """Threshold for contributions to CI and SOC states to be printed."""
    docd: bool | None = None
    """Request circular dichroism calculation."""
    dodipolelength: bool | None = None
    """Request the use of electric moments in a length formulation (default ``false``)."""
    dodipolevelocity: bool | None = None
    """Request the use of electric moments in a velocity formulation (default ``false``)."""
    dofullsemiclassical: bool | None = None
    """Request the calculation of complete semiclassical multipolar moments (default ``false``)."""
    decomposefosc: bool | None = None
    """
    Request the decomposition of the oscillator strengths in a multipolar expansion (default
    ``false``).
    """
    # > Relativistic sub-block
    rel: RocisRel | None = None
    """Sub-block ``rel ... end`` for spin-orbit coupling, MCD and RIXS spectra."""

    @field_validator(
        "dftcis_c",
        "ewin",
        "orbwin",
        "locorbwin",
        "xaselems",
        "ntostates",
        "ndostates",
        "plotdiffdens",
        "plotsocdiffdens",
        mode="before",
    )
    @classmethod
    def numlist_from_list(cls, inp: NumList | list[int] | list[float]) -> NumList:
        """
        Parameters
        ----------
        inp : NumList | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp
