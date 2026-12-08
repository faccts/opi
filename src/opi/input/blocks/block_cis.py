from typing import Any, Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import IndexedNumList, InputFilePath, NumList

__all__ = ("BlockCis",)


class BlockCis(BlockABC):
    """
    Class to model %cis block in ORCA.

    Controls excited state calculations with CIS and TD-DFT.
    """

    _name: str = "cis"
    nroots: int | None = None
    """The number of desired roots."""
    iroot: int | None = None
    """The root to be optimized."""
    irootmult: Literal["singlet", "triplet"] | None = None
    """Multiplicity of the root to be optimized."""
    maxdim: int | None = None
    """Davidson expansion space = MaxDim * NRoots."""
    maxiter: int | None = None
    """Maximum CI Iterations."""
    nguessmat: int | None = None
    """The dimension of the guess matrix."""
    maxcore: int | None = None
    """The maximum memory to be used on this calculation."""
    etol: float | None = None
    """Energy convergence tolerance."""
    rtol: float | None = None
    """Residual Convergence tolerance."""
    otol: float | None = None
    """
    Orthogonality threshold for the Gram-Schmidt orthogonalization (default ``1e-14``, only for the
    ``FN01`` solver).
    """
    normtype: Literal["maximum", "euclidean", "taxicab"] | None = None
    """Type of the residual norm that is compared with ``RTol`` (default ``Maximum``)."""
    solver: Literal["fn01", "bhp22"] | None = None
    """
    Davidson implementation (default ``FN01``). ``MaxDim`` is the expansion space per root for
    ``FN01`` and the total expansion space for ``BHP22``.
    """
    printlevel: int | None = None
    """Print level controlling the output (default ``2``)."""
    orbwin: IndexedNumList | None = None
    """
    Orbital window per spin channel ``OrbWin[0]`` (spin-up) and ``OrbWin[1]`` (spin-down), each as
    first occupied, last occupied, first virtual and last virtual orbital, e.g. ``{0: [2, -1, -1,
    14]}``. ``-1`` lets ORCA determine the HOMO/LUMO or last orbital. ``OrbWin[1]`` is ignored for a
    restricted reference.
    """
    xasloc: IndexedNumList | None = None
    """
    Automatic localization of the orbitals for XAS per spin channel ``XASLoc[0]`` (spin-up) and
    ``XASLoc[1]`` (spin-down), each as range of first and last orbital, e.g. ``{0: [1, 4]}``.
    """
    tprint: float | None = None
    """Cut-off for the wave function printing (default ``0.01``)."""
    restart: InputFilePath | None = None
    """GBW file of a previous CIS/TD-DFT calculation from which the amplitudes are restarted."""
    tda: bool | None = None
    """Switch off for full TDDFT."""
    lrcpcm: bool | None = None
    """Use LRCPCM."""
    cpcmeq: bool | None = None
    """Which epsilon is used to compute the charges."""
    cpcmaftersoc: bool | None = None
    """Print the CPCM contribution to the SOC matrix elements (default ``false``)."""
    cptddft_tol: float | None = None
    """Convergence threshold for the CP-TDDFT equations (default ``1e-6``)."""
    cptddft_maxred: int | None = None
    """Maximum number of reduced space vectors for the CP-TDDFT equations (default ``400``)."""
    donto: bool | None = None
    """
    Generate Natural Transition Orbitals. (For double hybrids, the NTOs do not contain PT2
    contributions).
    """
    ntothresh: float | None = None
    """Threshold for printing occupation numbers."""
    unrelaxednatorb: bool | None = None
    """
    Save natural orbitals (not NTO) from unrelaxed densities for the IROOT chosen (including
    IROOTLISTs, default ``true``).
    """
    upop: bool | None = None
    """Population analysis of the excited states based on the unrelaxed densities."""
    irootlist: NumList | None = None
    """List of singlet (or spin-flip) roots, e.g. for the excited state population analysis."""
    trootlist: NumList | None = None
    """List of triplet roots, e.g. for the excited state population analysis."""
    spinflip: bool | None = None
    sf: bool | None = None
    """Collinear spin-flip CIS/TDA (requires an open-shell reference)."""
    soc: bool | None = None
    dosoc: bool | None = None
    """
    Include spin-orbit coupling between the excited singlets and spin-adapted triplets (default
    ``false``).
    """
    forceecp: bool | None = None
    """Allow ECPs in SOC calculations (SOC integrals for ECPs are ignored)."""
    socgrad: bool | None = None
    """Set true to compute the SOC gradient for a given IROOT."""
    sroot: int | None = None
    """Singlet state for which the SOCMEs are computed (ESD ISC rates)."""
    troot: int | None = None
    """Triplet state for which the SOCMEs are computed (ESD ISC rates)."""
    trootssl: int | None = None
    """Triplet spin-sublevel for the SOCMEs – ``1``, ``0`` or ``-1`` (ESD ISC rates)."""
    triplets: bool | None = None
    """
    Calculate the spin-adapted triplet excited states in addition to the singlets (closed-shell
    references).
    """
    dotrans: bool | Literal["all"] | None = None
    """
    Transient spectra – transition dipoles starting from IROOT (``true``) or between all states
    (``ALL``).
    """
    # > Root following
    jroot: int | None = None
    """Second root for conical intersection optimizations between two excited states."""
    followiroot: bool | None = None
    """
    Analyze the excited state wavefunctions and automatically adjust IROOT to keep following the
    target state during geometry optimizations.
    """
    firkeepfirstref: bool | None = None
    """Keep the very first computed excited state as the reference for ``FollowIRoot``."""
    firenthresh: float | None = None
    """``FollowIRoot`` – energy window (in eV) around the reference state (default ``1.0``)."""
    firs2thresh: float | None = None
    """``FollowIRoot`` – maximum difference of <S²> to the reference state (default ``0.5``)."""
    firsthresh: float | None = None
    """
    ``FollowIRoot`` – overlap difference below which the transition dipole angle decides (default
    ``0.05``).
    """
    firminoverlap: float | None = None
    """``FollowIRoot`` – minimum overlap to update the reference state (default ``0.5``)."""
    firdynoverlap: bool | None = None
    """
    ``FollowIRoot`` – additionally check the ratio between the best and second best overlaps before
    updating the reference (default ``true``).
    """
    firdynoverratio: NumList | None = None
    """
    ``FollowIRoot`` – range of the overlap ratio in which the reference is updated (default
    ``0.3,0.6``).
    """
    # > Non-adiabatic couplings
    nacme: bool | None = None
    """Compute the non-adiabatic coupling matrix elements between the ground state and IROOT."""
    etf: bool | None = None
    """Include electron-translation factors in the NACMEs (recommended)."""
    # > sTDA / sTD-DFT
    mode: Literal["stda", "stddft"] | None = None
    """
    Simplified methods. Options are ``sTDA`` – sTDA calculation; ``sTDDFT`` – sTD-DFT calculation.
    """
    ethresh: float | None = None
    """Energy threshold up to which CSFs are included (in eV)."""
    ptlimit: float | None = None
    """Energy threshold up to which CSFs beyond EThresh may be selected (in eV)."""
    pthresh: float | None = None
    """Selection criterion to include CSF beyond EThresh (in Eh)."""
    axstda: float | None = None
    """Fock exchange parameter used in sTDA/sTD-DFT calculation (for range-separated hybrids)."""
    beta1: float | None = None
    """Constant part of J integral parameter β."""
    beta2: float | None = None
    """a_X scaled part of J integral parameter β."""
    alpha1: float | None = None
    """Constant part of K integral parameter α."""
    alpha2: float | None = None
    """a_X scaled part of K integral parameter α."""
    # > Double hybrids / CIS(D)
    dcorr: int | None = None
    """
    Algorithm for the (D) correction (``1``-``4``). ``1`` – perhaps the best for small systems, may
    use a lot of disk space; ``2`` – stores less integrals; ``3`` – good for large systems with only
    a few states; ``4`` – uses only transformed RI integrals.
    """
    doscs: bool | None = None
    """Spin-component scaled CIS(D) / double hybrids (default ``false``)."""
    intaccx: float | None = None
    """COSX IntAcc for ``%tddft`` or ``%cis``."""
    intaccxc: float | None = None
    """XC IntAcc for ``%tddft`` or ``%cis``."""
    gridxc: int | None = None
    """XC angular grid for ``%tddft`` or ``%cis``."""
    gridx: int | None = None
    """COSX angular grid for ``%tddft`` or ``%cis``."""
    ntostates: NumList | None = None
    """States to consider for NTO analysis. If empty, all will be done."""
    scspar: NumList | None = None
    """SCS-CIS(D) scaling parameters in the order CTss, CTos, CUss, CUos."""
    ewin: NumList | None = None
    """Orbital energy window in Eh within which all single excitations are considered."""
    sgradlist: NumList | None = None
    """Singlet roots whose gradients are printed sequentially (``0`` adds the ground state)."""
    tgradlist: NumList | None = None
    """Triplet roots whose gradients are printed sequentially."""
    # > One photon spectroscopy (OPS)
    docd: bool | None = None
    """Request circular dichroism calculation."""
    dodipolelength: bool | None = None
    """Request the use of electric moments in a length formulation."""
    dodipolevelocity: bool | None = None
    """Request the use of electric moments in a velocity formulation."""
    dofullsemiclassical: bool | None = None
    """Request the calculation of complete semiclassical multipolar moments."""
    decomposefosc: bool | None = None
    """Request the decomposition of the oscillator strengths in a multipolar expansion."""
    ori: NumList | None = None
    """Origin of the electric dipole (default ``0.0, 0.0, 0.0``)."""
    # > MCD
    domcd: bool | None = None
    """Enables the calculation of MCD spectra (requires ``DoSOC``)."""
    b: NumList | None = None
    """Magnetic field(s) in Gauss for the MCD spectra."""
    temperature: NumList | None = None
    """Temperature(s) in Kelvin for the MCD spectra; one temperature for each ``B`` value."""
    mcdgridtype: int | None = None
    """
    Grid for the molecular orientational average. Options are ``1`` – Lebedev grid (default); ``2``
    – regular grid.
    """
    mcdlebedev: int | None = None
    """
    Number of points if the Lebedev grid is selected – 6, 12, 14 (default), 26, 50, 110, 194, 302,
    434, 590 or 770.
    """
    npointsphi: int | None = None
    """Number of points for the phi angle if the regular grid is selected."""
    npointstheta: int | None = None
    """Number of points for the theta angle if the regular grid is selected."""

    @field_validator(
        "ntostates",
        "ewin",
        "scspar",
        "irootlist",
        "trootlist",
        "firdynoverratio",
        "sgradlist",
        "tgradlist",
        "b",
        "temperature",
        "ori",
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
        else:
            return inp

    @field_validator("restart", mode="before")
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

    @field_validator("orbwin", "xasloc", mode="before")
    @classmethod
    def indexed_numlist_from_mapping(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
            Mapping of the spin channel (0 or 1) to the list of values.
        """
        if isinstance(inp, dict):
            return IndexedNumList.from_mapping(inp)
        return inp
