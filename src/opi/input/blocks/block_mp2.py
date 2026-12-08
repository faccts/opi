from typing import Any, Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.block_mdci import FragPairs
from opi.input.blocks.util import InputString, NumList, SubBlock

__all__ = ("BlockMp2", "Mp2CustomFragInter")


class Mp2CustomFragInter(SubBlock):
    """
    Sub-block ``CustomFragInter ... end`` of the `%mp2` block: custom thresholds for selected
    fragment pairs in multi-level DLPNO-MP2 calculations.
    """

    fragpairs: FragPairs | None = None
    """Fragment pairs, e.g. ``{4 4} {3 4}``; the pair definition is required."""
    hfonly: bool | None = None
    """Skip MP2 for these pairs (same as ``HFFragInter``)."""
    frozencore: bool | None = None
    """Skip core correlation for these pairs (requires ``!NoFrozenCore``)."""
    tcutpno: float | None = None
    """Custom TCutPNO value for these pairs."""
    tcutdo: float | None = None
    """Custom TCutDO value for these pairs."""
    tcutdoij: float | None = None
    """Custom TCutDOij value for these pairs."""
    tcutpre: float | None = None
    """Custom TCutPre value for these pairs."""

    @field_validator("fragpairs", mode="before")
    @classmethod
    def fragpairs_fromlist(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, list):
            return FragPairs(pairs=inp)
        else:
            return inp


class BlockMp2(BlockABC):
    """
    Class to model %mp2 block in ORCA.

    Controls MP2 calculations of the orca_mp2 module, e.g. the RI and DLPNO treatment and the
    MP2 density.
    """

    _name: str = "mp2"
    maxcore: int | None = None
    """Maximum amount of memory (in MB) to be used for integral buffering."""
    emin: float | None = None
    """Orbital energy cutoff that defines the frozen core in Eh."""
    emax: float | None = None
    """Orbital energy cutoff that defines the neglected virtual orbitals in Eh."""
    ri: bool | None = None
    """Activates RI-MP2."""
    cisddens: bool | None = None
    """
    Use the CISD density in the perturbation theory of CSF-ROPT2, which gives CSF-ROPT2[CISD]
    (default ``false``).
    """
    cisdthresh: float | None = None
    """
    Threshold for the selection of the CISD vector in the internal correlation step of CSF-ROPT2
    (default ``0.90``).
    """
    docepa: bool | None = None
    """
    Use CEPA(0) in the internal correlation step of CSF-ROPT2 (default ``false``). Cannot be
    combined with ``cisddens``.
    """
    f12: bool | None = None
    """Apply F12 correction."""
    forcedirect: bool | None = None
    """Force the calculation to be integral direct."""
    q1opt: int | None = None
    """
    For non-RI calculations, how to perform the first quarter transformation. Options are ``1`` –
    use double precision buffers (default for gradient runs); ``2`` – use single precision buffers
    (halves the memory usage in the bottleneck step); ``-1`` – use a disk based algorithm that
    respects the flags UCFLOAT, CFLOAT, UCDOUBLE and CDOUBLE (default for energy runs).
    """
    printlevel: int | None = None
    """
    How much output to produce. PrintLevel 3 produces also pair correlation energies and other info.
    """
    natorbs: bool | None = None
    """Calculate natural orbitals."""
    natorb: bool | None = None
    donatorbs: bool | None = None
    donatorb: bool | None = None
    tnat: float | None = None
    """
    Generate guess natural orbitals for CASSCF from the unrelaxed density, omitting amplitudes <
    TNat (default: no truncation). Good results are obtained with ``1e-6``.
    """
    doscs: bool | None = None
    """Activates spin-component-scaling of MP2 part."""
    pt: float | None = None
    """Controls the same-spin-scaling parameter."""
    ps: float | None = None
    """Controls the opposite-spin-scaling parameter."""
    doregmp2: bool | None = None
    """Activates regularized MP2."""
    regmp2type: int | None = None
    """
    Type of regularization. Options are ``0`` – kappa regularizer; ``1`` – sigma regularizer;
    ``2`` – sigma^2 regularizer.
    """
    regmp2kappa: float | None = None
    """Value of the κ regularizer."""
    regmp2sigma: float | None = None
    """Value of the sigma regularizer."""
    density: Literal["relaxed", "unrelaxed", "none"] | None = None
    """
    No density construction. Options are ``unrelaxed`` – Only "unrelaxed densities"; ``relaxed`` –
    Full relaxed densities.
    """
    usepertcanorbs: bool | None = None
    pertcan_ethresh: float | None = None
    pertcan_uthresh: float | None = None
    storetnmr: bool | None = None
    dijconvnmr: bool | None = None
    nmrstoret: bool | None = None
    nmrdijconv: bool | None = None
    eprstoret: bool | None = None
    eprdijconv: bool | None = None
    respstoret: bool | None = None
    respdijconv: bool | None = None
    kcopt: Literal["_aoblas", "_cosx"] | None = None
    """
    Evaluation of the four-external contribution in second derivative calculations. Options are
    ``_AOBLAS`` – AO direct with BLAS routines (default); ``_COSX`` – semi-numerical evaluation
    using the COSX method.
    """
    orbopt: bool | None = None
    """Turns on the orbital optimization."""
    moopt: bool | None = None
    calcs2: bool | None = None
    """Calculate the S2 expectation value in spin-unrestricted calculations."""
    maxorbiter: int | None = None
    """Max. number of iterations."""
    mp2shift: float | None = None
    """Level shift for the procedure."""
    mp2solver: Literal["effectivefock", "cpscf"] | None = None
    gridx: int | None = None
    usexgrid: bool | None = None
    xcorrection: int | None = None
    intaccx: float | None = None
    kc_gridx: int | None = None
    """Angular grid for ``KCOpt _COSX`` (default ``2``, Lebedev grid 110)."""
    kc_usexgrid: bool | None = None
    kc_xcorrection: int | None = None
    kc_intaccx: float | None = None
    """Radial grid for ``KCOpt _COSX``."""
    dlpno: bool | None = None
    """Activates DLPNO-MP2."""
    maxlociter: int | None = None
    """Maximum number of iterations for orbital localization."""
    maxpnoiter: int | None = None
    """Maximum number of residual iterations."""
    tole: float | None = None
    """Energy convergence threshold (default TolE of the SCF)."""
    tolr: float | None = None
    """Residual convergence threshold (default 5 * TolE)."""
    loctol: float | None = None
    """Localization convergence tolerance (default 0.1 * TolG of the SCF)."""
    locdvdroots: int | None = None
    locdvdrootsfinal: int | None = None
    tcutpno: float | None = None
    """PNO occupation number cutoff (default ``1e-8`` for RHF, ``1e-9`` for UHF)."""
    tscalepno_core: float | None = None
    """Core PNO scaling factor."""
    tscalepno_lshift: float | None = None
    """
    Level shift for PNO constraint equations – TScalePNO_LShift * TCutPNO (default ``0`` for
    energy/gradient calculations).
    """
    tcutpno_range: float | None = None
    tcutdo: float | None = None
    """Differential overlap cutoff for domain selection."""
    tcutmkn: float | None = None
    """Mulliken population cutoff for fitting domain selection."""
    fcut: float | None = None
    """Occupied Fock matrix element cutoff."""
    paooverlapthresh: float | None = None
    """Threshold for constructing non-redundant PAOs."""
    paosthresh_scale: float | None = None
    paosthresh_high: float | None = None
    tcutpre: float | None = None
    """Energy threshold for dipole prescreening."""
    tcutdoij: float | None = None
    """Maximum differential overlap between screened MOs."""
    tcutdopre: float | None = None
    """Cutoff to select PAOs for domains in prescreening."""
    scaletcutc_mo: float | None = None
    """Cutoff for MO truncation – TCutC * ScaleTCutC_MO."""
    tcutc: float | None = None
    """Cutoff for PAO coefficient truncation."""
    maxdiis_pno: int | None = None
    """Length of DIIS vector."""
    diisstart_pno: int | None = None
    """First iteration to invoke DIIS extrapolation."""
    damp1_pno: float | None = None
    """Damping before DIIS is started."""
    damp2_pno: float | None = None
    """Damping with DIIS."""
    mp2shift_pno: float | None = None
    """Level shift in amplitude update (Eh)."""
    lagrconds: int | None = None
    zloc_tol: float | None = None
    """
    Residual convergence tolerance for the localization Z-solver (default the value of Z_Tol for
    CPSCF).
    """
    zloc_maxiter: int | None = None
    """Maximum localization Z-solver iterations."""
    zloc_maxdiis: int | None = None
    """Number of DIIS vectors for the Jacobi solver."""
    zloc_shift: float | None = None
    """Shift for the Jacobi solver."""
    zloc_ethresh: float | None = None
    """Eigenvectors with an eigenvalue below this threshold are eliminated."""
    zloc_ethresh_core: float | None = None
    """
    Same as ``ZLoc_EThresh``, but for the core orbitals (default the value of ``ZLoc_EThresh``).
    """
    zloc_usedavidson: bool | None = None
    """Use Davidson diagonalization. If false, use direct diagonalization."""
    zloc_dvdroots: int | None = None
    """Number of Davidson roots to be determined."""
    zloc_dvdtole: float | None = None
    """Eigenvalue tolerance for the Davidson solver (default 1e-6 * ZLoc_EThresh)."""
    zloc_dvdtolr: float | None = None
    """Residual tolerance for the Davidson solver (default 0.1 * (ZLoc_Tol)^2)."""
    zloc_dvdniter: int | None = None
    """Number of Davidson iterations."""
    zloc_dvdmaxdim: int | None = None
    """
    During Davidson diagonalization, the space of trial vectors is expanded up to MaxDim *
    DVDRoots.
    """
    storedlpnodata: bool | None = None
    """
    Store DLPNO data (pair lists, domains, number of PNOs) of the reference calculation to keep
    numerical derivatives consistent (e.g. for ``NumFreq``).
    """
    locpopmethod: Literal["mulliken", "loewdin"] | None = None
    locmet: (
        Literal[
            "pipekmezey",
            "pm",
            "fosterboys",
            "fb",
            "iaoibo",
            "iaoboys",
            "newboys",
            "ahfb",
        ]
        | None
    ) = None
    """
    Localization method. Options are ``FB``, ``PM``, ``IAOIBO``, ``IAOBOYS``, ``NEWBOYS``, ``AHFB``.
    """
    locvirtopt: Literal["pao", "lmo"] | None = None
    dlpnograd_opt: Literal["auto", "ram", "disk", "buffered"] | None = None
    """
    PNO processing algorithm. Options are ``AUTO`` – chooses automatically between RAM and DISK
    (default and recommended); ``RAM`` – enforce memory-based one-pass algorithm; ``DISK`` – enforce
    disk-based two-pass algorithm; ``BUFFERED`` – buffered algorithm (usage is discouraged).
    """
    zloc_solver: Literal["dir", "jac", "cg"] | None = None
    """
    Localization Z-solver. Options are ``CG`` – conjugate gradient solver (default); ``DIR`` –
    direct solver; ``JAC`` – DIIS-accelerated Jacobi solver.
    """
    ewin: NumList | None = None
    """
    Orbital energy window ``EMin,EMax`` in Eh (respects the settings in the ``%method`` block).
    """
    # > Multi-level DLPNO-MP2
    loosepnofraginter: FragPairs | None = None
    """Fragment pairs treated with LoosePNO thresholds, e.g. ``{1 *}`` (``*`` is a wildcard)."""
    normalpnofraginter: FragPairs | None = None
    """Fragment pairs treated with NormalPNO thresholds, e.g. ``{1 1} {1 2}``."""
    tightpnofraginter: FragPairs | None = None
    """Fragment pairs treated with TightPNO thresholds."""
    hffraginter: FragPairs | None = None
    """Fragment pairs left at the HF level."""
    customfraginter: Mp2CustomFragInter | None = None
    """Fragment pairs with custom thresholds (sub-block ``CustomFragInter ... end``)."""
    refbasename: InputString | None = None
    locguess: InputString | None = None

    @field_validator("refbasename", "locguess", mode="before")
    @classmethod
    def init_inputstring(cls, string: str | InputString) -> InputString:
        """
        Parameters
        ----------
        string : str | InputString
        """
        if isinstance(string, str):
            return InputString(string=string.strip())
        else:
            return string

    @field_validator(
        "loosepnofraginter",
        "normalpnofraginter",
        "tightpnofraginter",
        "hffraginter",
        mode="before",
    )
    @classmethod
    def fragpairs_fromlist(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, list):
            return FragPairs(pairs=inp)
        else:
            return inp

    @field_validator("ewin", mode="before")
    @classmethod
    def numlist_fromlist(cls, inp: NumList | list[int | float]) -> NumList:
        """
        Parameters
        ----------
        inp : NumList | list[int | float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        else:
            return inp
