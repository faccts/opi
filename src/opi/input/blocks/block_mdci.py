from typing import Any, Literal

from pydantic import BaseModel, field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import IndexedNumList, InputFilePath, NumList

__all__ = ("BlockMdci", "FragPairs")


class FragPairs(BaseModel):
    """
    List of fragment pairs for the multi-level DLPNO inputs, e.g. ``{1 1} {1 2}``.

    Attributes
    ----------
    pairs: list[tuple[int | Literal["*"], int | Literal["*"]]]
        Fragment pairs; ``*`` can be used as a wildcard for either or both indices.
    """

    pairs: list[tuple[int | Literal["*"], int | Literal["*"]]]

    def __str__(self) -> str:
        return " ".join(f"{{{a} {b}}}" for a, b in self.pairs)


class BlockMdci(BlockABC):
    """
    Class to model %mdci block in ORCA.

    Controls the single-reference coupled cluster and CI methods of the MDCI module.
    """

    _name: str = "mdci"
    citype: (
        Literal[
            "cisd",
            "qcisd",
            "ccsd",
            "cepa_1",
            "cepa_2",
            "cepa_3",
            "ncepa_1",
            "ncepa_2",
            "ncepa_3",
            "ncpf_1",
            "ncpf_2",
            "ncpf_3",
            "acpf",
            "acpf_2",
            "nacpf",
            "aqcc",
            "seoi",
        ]
        | None
    ) = None
    """
    Correlation method. Options are ``CISD`` – CI singles+doubles; ``QCISD`` – quadratic CI
    (singles+doubles); ``CCSD`` – coupled-cluster singles+doubles; ``CEPA_1``/``CEPA_2``/``CEPA_3``
    – coupled-electron pair approximations; ``NCEPA_1``/``NCEPA_2``/``NCEPA_3``/``NCPF_1``/... –
    modified versions of CEPA and CPF; ``ACPF`` – averaged coupled-pair functional; ``ACPF_2`` –
    Gdanitz modification of it; ``NACPF`` – modification of it; ``AQCC`` – Szalay + Bartlett;
    ``SEOI`` – a strictly size extensive energy functional maintaining unitary invariance (not yet
    available for UHF).
    """
    singles: bool | None = None
    """Include single excitations in the treatment (default ``true``)."""
    triples: int | None = None
    """
    (T) correction in CCSD(T)/QCISD(T). Options are ``0`` – no triples (default); ``1`` – algorithm
    1 (lots of memory, fast); ``2`` – algorithm 2 (less memory, about 2x slower, not yet available
    for UHF).
    """
    include_4thorder_dt_in_triples: bool | None = None
    """
    Include the 4th-order doubles-triples correction in open-shell CCSD(T). Set to ``false`` to
    leave it out.
    """
    dosingles: bool | None = None
    dotriples: int | None = None
    usedavcis: bool | None = None
    doeom: bool | None = None
    """Perform EOM?"""
    doip: bool | None = None
    doea: bool | None = None
    doalpha: bool | None = None
    """Removal/attachment of an alpha electron (IP/EA calculations)?"""
    dobeta: bool | None = None
    """Removal/attachment of a beta electron (IP/EA calculations)?"""
    dress3es: bool | None = None
    """Construct the external dressing to singles or calculate on the fly?"""
    dress3ed: bool | None = None
    """Construct the external dressing to doubles or calculate on the fly?"""
    doaox3e: bool | None = None
    """Use COSX approximation for 4 external terms contribution to 3-external intermediate?"""
    docosxeom: bool | None = None
    """Use COSX approximation for external exchange term in EOM?"""
    dosteom: bool | None = None
    dodbfilter: bool | None = None
    """Filters out states with doubles excitation character (STEOM-CCSD)."""
    donewactsch: bool | None = None
    """New active space selection scheme for STEOM-CCSD (default ``true``)."""
    dosimpledens: bool | None = None
    addl2term: bool | None = None
    updatel1: bool | None = None
    addddterm: bool | None = None
    dotransient: bool | None = None
    # > MR-EOM-CC
    dosingularpt: bool | None = None
    """Activate the singular PT/projection procedure (default ``false``)."""
    singularptthresh: float | None = None
    """Threshold for the singular PT/projection procedure (default ``0.01``)."""
    printorbselect: bool | None = None
    """
    Print the eigenvalues of the orbital selection densities (and R_core and R_virt values) and
    terminate the calculation.
    """
    corethresh: float | None = None
    """Core orbital selection threshold (default ``0.0``)."""
    virtualthresh: float | None = None
    """Virtual orbital selection threshold (default ``1.0``)."""
    dotriplet: bool | None = None
    """Target state of triplet multiplicity."""
    dotdm: bool | None = None
    """Option for calculation of default transition moment?"""
    doleft: bool | None = None
    """Calculation of exact left vector?"""
    dorootwise: bool | None = None
    """Solve for each root separately? More stable for large number of roots."""
    nrootsperbatch: int | None = None
    """Number of roots calculated together."""
    dosolv: bool | None = None
    """Enable the perturbative solvation correction."""
    cvsep: bool | None = None
    """Separate core orbitals from valence?"""
    docvs: bool | None = None
    xesfwhm: float | None = None
    xesnpoints: int | None = None
    xesnormalize: bool | None = None
    multicoreorb: bool | None = None
    rijcosxcis: bool | None = None
    docisnatpt: bool | None = None
    ccsd2: bool | None = None
    """Use the lower scaling CCSD(2) approximation?"""
    steomact: bool | None = None
    coretrans: bool | None = None
    acthresh: float | None = None
    steomsoc: bool | None = None
    donto: bool | None = None
    dorijcosx: bool | None = None
    recon2ed: bool | None = None
    dlpnosteom: bool | None = None
    cc2: bool | None = None
    dodyson: bool | None = None
    dlpnoeom: bool | None = None
    adc2: bool | None = None
    docd: bool | None = None
    """Request circular dichroism calculation."""
    dtol: float | None = None
    """Default for EOM residual threshold."""
    oorb: int | None = None
    vorb: int | None = None
    dorecan: bool | None = None
    invtol: float | None = None
    ipsthrs: float | None = None
    """The percentage singles threshold for the IP calculation."""
    easthrs: float | None = None
    """The percentage singles threshold for the EA calculation."""
    othresh: float | None = None
    """Cut off occupation of CIS natural orbitals in IP calculation."""
    vthresh: float | None = None
    """Cut off occupation of CIS natural orbitals in EA calculation."""
    docisnat: bool | None = None
    """Automatic selection of active space."""
    dostoresteom: bool | None = None
    dlpnoactspace: bool | None = None
    directdresssteom: bool | None = None
    dosteomnattransorb: bool | None = None
    doeommp2: bool | None = None
    dolpnoeom: bool | None = None
    dolpnosteom: bool | None = None
    docore: bool | None = None
    """Initiates ionization or excitation from core orbital?"""
    ndav: int | None = None
    """Max. size of reduced space (i.e. 20×``NRoots``)."""
    nactip: int | None = None
    """Number of states defined as active in the IP calculation."""
    nactea: int | None = None
    """Number of states defined as active in the EA calculation."""
    nactip_a: int | None = None
    """Number of states defined as active in the IP calculation for the removal of an α electron."""
    nactea_a: int | None = None
    """
    Number of states defined as active in the EA calculation for the attachment of an α electron.
    """
    nactip_b: int | None = None
    """Number of states defined as active in the IP calculation for the removal of a β electron."""
    nactea_b: int | None = None
    """
    Number of states defined as active in the EA calculation for the attachment of a β electron.
    """
    corehole: int | None = None
    """Core orbital from which ionization or excitation is needed."""
    coreorb: IndexedNumList | None = None
    """
    Core orbitals for core ionization/excitation (with ``DoCore`` and ``DoCVS``), per spin channel:
    ``CoreOrb[0]`` (spin up, the only one for RHF) and ``CoreOrb[1]`` (spin down), each either the
    MO to start counting from or a range ``initial,final``, e.g. ``{0: [0, 3]}`` gives
    ``CoreOrb[0]=0,3``.
    """
    checkeachroot: bool | None = None
    """Check convergence for each root separately?"""
    roothoming: bool | None = None
    """Apply root homing?"""
    followcis: bool | None = None
    """Follows the initial singles guess?"""
    dolanczos: bool | None = None
    """Use the Lanczos procedure rather than Davidson?"""
    doolsen: bool | None = None
    """Use the Olsen procedure rather than Davidson?"""
    usecisupdate: bool | None = None
    """Use diagonal CIS for updating?"""
    steomguess: bool | None = None
    useeomopts: bool | None = None
    """Use optimized sigma routines for singles?"""
    useeomoptd: bool | None = None
    """Use optimized sigma routines for doubles?"""
    ninits: int | None = None
    """Number of roots in the initial guess; if 0, use preset value."""
    localize: bool | Literal["pm", "fb"] | None = None
    """
    Use localized MOs. Options are ``true``/``false``; ``PM`` – use Pipek-Mezey localized MOs;
    ``FB`` – use Foster-Boys localized MOs.
    """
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
    Localization method. Options are ``PM``, ``FB``, ``IAOIBO``, ``IAOBOYS``, ``NEWBOYS``, ``AHFB``.
    """
    locrandom: bool | None = None
    """
    ``1``/``true`` – take random seed for any localization (default); for internal orbitals choose
    the best of 32 localizations. Switched off for AHFB. ``0``/``false`` – take constant seed for
    any localization (for testing).
    """
    locnattempts: int | None = None
    """Number of localization attempts (default number of processes, minimum 8)."""
    loctol: float | None = None
    """Absolute threshold for the localization procedure. Automatically adjusted by default."""
    loctolled: float | None = None
    """Absolute threshold for the localization procedure for PNOs (default ``1e-6``)."""
    loctolrel: float | None = None
    """Relative threshold for the localization procedure."""
    locmaxiter: int | None = None
    """Maximum number of localization iterations for occupied orbitals (set to 128 by default)."""
    locmaxiterled: int | None = None
    """Maximum number of localization iterations for PNOs (set to 600 by default)."""
    dodidplot: bool | None = None
    """Generate the data needed for the dispersion interaction density (DID) plot."""
    covalpol: bool | None = None
    adld: bool | None = None
    ad_mulliken: bool | None = None
    """Activate Mulliken-based decomposition."""
    ad_loewdin: bool | None = None
    """Activate Löwdin-based decomposition (default)."""
    ad_hirshfeld: bool | None = None
    ad_printspin: bool | None = None
    ad_spinresolved: bool | None = None
    """
    Activate spin-resolved atomic decomposition (for open-shell) – contributions are computed
    separately for alpha-alpha, beta-beta and alpha-beta interactions.
    """
    lmoread: bool | None = None
    lmorefprint: bool | None = None
    domdoi: bool | None = None
    domdoi_cc: bool | None = None
    led: int | None = None
    """
    Localization method for the PNOs in the LED. Options are ``1`` – Pipek-Mezey; ``2`` –
    Foster-Boys (default).
    """
    pnoextrapolation: int | None = None
    doledhf: bool | None = None
    """
    Decomposes the reference energy in the LED part (default ``true``; ``false`` in HFLD for
    efficiency reasons).
    """
    dosdiagnostic: bool | None = None
    """Compute the coupled-cluster S-diagnostic (canonical RHF and UHF CCSD)."""
    brueckner: bool | None = None
    """Use Brueckner orbitals (default false)."""
    dof12: bool | None = None
    dof12ri: bool | None = None
    f12: bool | None = None
    dof12vt: bool | None = None
    coreopt: bool | None = None
    zsimple: bool | None = None
    """
    Simplified evaluation of the Z vector in case of orbital optimized CCD (``CIType`` CCSD or
    QCISD and ``Denmat orbopt``) by using an analytical formula; ``false``: explicit solution of the
    Z vector equations (default).
    """
    useqros: bool | None = None
    """Use quasi-restricted orbitals (default ``false``)."""
    userhfints: bool | None = None
    useseparatealphabeta: bool | None = None
    natorbiters: int | None = None
    """Perform natural orbital iterations (default none). Not possible for CCSD and QCISD."""
    donatorbs: bool | None = None
    pno: Literal["none", "diagonal", "diag", "full", "f12", "peo", "f12peo"] | None = None
    pnonorm: Literal["iepanorm", "mp2norm"] | None = None
    """PNO normalization – ``MP2Norm`` (default); the old ``IEPANorm`` can also be used."""
    nrmp2pairs_trip: int | None = None
    """Number of MP2 pairs to be included in the triples calculation."""
    paooverlapthresh: float | None = None
    """Generation of non-redundant PAOs from redundant ones."""
    usefulllmp2guess: int | None = None
    """Use iterative full LMP2 (for DLPNO)."""
    lmp2maxiter: int | None = None
    """Max no of iterations in the MP2 equations."""
    lmp2tole: float | None = None
    """LMP2 energy convergence tolerance."""
    lmp2tolr: float | None = None
    """LMP2 residual convergence tolerance."""
    lmp2fcut: float | None = None
    """LMP2 neglect cut-off for off-diagonal Fock matrix elements."""
    lmp2scaletcutpno: float | None = None
    """
    PNO cutoff for LMP2 is TCutPNO*LMP2ScaleTCutPNO (default TCutPNO(DLPNO-MP2)/TCutPNO(DLPNO-CCSD)
    with the respective TCutPNOs specific to Loose/Normal/TightPNO).
    """
    singlesfockusepnos: bool | None = None
    """
    Compute the singles Fock matrix (SFM) in PNOs. For DLPNO2013 the default is ``false``; then
    RIJCOSX is used for the SFM, except when RIJK is given, in which case the RIJK-SFM is used.
    """
    singles_multilevel_mode: int | None = None
    maxdeloc: float | None = None
    overlapt: float | None = None
    pnoselection: int | Literal["occnum", "energy", "occnum_en", "all"] | None = None
    """
    PNO selection criterion. Options are ``OccNum`` (default), ``Energy``, ``OccNum_En``, ``All``.
    """
    pnosel: (
        Literal["occupationnumber", "occnum", "occnum_en_enorder", "energy", "occnum_en"] | None
    ) = None
    pnooper: Literal["default", "fock", "psfock"] | None = None
    pnof12corr: bool | None = None
    pnof12coupling: bool | None = None
    pnodens: Literal["spinfree", "alphabeta"] | None = None
    pnosigmaopt: int | None = None
    pnosigma: int | None = None
    density: Literal["none", "linearized", "unrelaxed", "orbopt"] | None = None
    """
    Coupled-cluster density. Options are ``none``, ``linearized``, ``unrelaxed``, ``orbopt`` (see
    ``Denmat``).
    """
    denmat: Literal["none", "linearized", "unrelaxed", "orbopt"] | None = None
    """
    Evaluation of density matrices. Options are ``none`` – no evaluation of density matrices;
    ``linearized`` – density matrix obtained by retaining only CEPA_0-like terms, i.e., those linear
    in the excitation amplitudes (default); ``unrelaxed`` – density matrices without orbital
    relaxation; ``orbopt`` – perform orbital optimization yielding fully relaxed density matrices
    (for CCSD or QCISD this implies evaluation of the Z vector).
    """
    enforce_ccsd_density: bool | None = None
    triples_lin_dens: bool | None = None
    kcopt: (
        Literal[
            "kc_ao",
            "kc_mo",
            "kc_mo_ip",
            "kc_mo_ap",
            "kc_ri",
            "kc_ri2",
            "kc_aox",
            "kc_aox_gen",
            "kc_locaox",
            "kc_aoblas",
            "kc_cosx",
            "kc_ripno",
        ]
        | None
    ) = None
    """
    Method for external exchange formation. Options are ``kc_aoblas`` – AO direct with BLAS
    (preferred) (not yet available for UHF, switch to KC_AOX); ``kc_ao`` – AO direct handling of 3,4
    externals (not yet available for UHF, switch to KC_AOX); ``kc_ri`` – RI approximation of 3,4
    externals (not yet available for UHF); ``kc_ri2`` – Alternative RI (not recommended) (not yet
    available for UHF); ``kc_aox`` – Do it from stored AO exchange integrals.
    """
    gridx: int | None = None
    usexgrid: bool | None = None
    xcorrection: int | None = None
    intaccx: float | None = None
    tcutint: float | None = None
    tcutpairs: float | None = None
    """
    Cutoff for estimated pair correlation energies to be included in the CC treatment (set to 1e-5
    by default).
    """
    tcutpno: float | None = None
    """Cutoff for PNO occupation numbers (set to 3.33e-7 by default)."""
    tcuten: float | None = None
    """Cut-off for energy-criterion selection."""
    tcutpnotrace: float | None = None
    """Cut-off for trace-criterion PNO selection."""
    tcutmkn: float | None = None
    """Cut-off for the local fit (for DLPNO2013 also for the domain construction)."""
    tcuttno: float | None = None
    """Cut-off for triples natural orbitals (0=automatic)."""
    ntcuttno: int | None = None
    tcuttnostep: float | None = None
    tcutpairsinter: float | None = None
    tcutpnointer: float | None = None
    tcutmkninter: float | None = None
    notriplesfragments: int | NumList | None = None
    """If all MOs of a triple are located on the listed fragments, the triple is neglected."""
    fragtscaletcutpno_ss: float | None = None
    fragtscaletcutpno_sd: float | None = None
    fragtscaletcutpno_core: float | None = None
    fragtscaletcutpairs_somo: float | None = None
    fragtscaletcutpairs_core: float | None = None
    tscalepno_core: float | None = None
    """
    Scaling factor for TCutPNO for electron pairs and singles involving chemical core electrons
    (used with ``NoFrozenCore``).
    """
    tcutdoaux: float | None = None
    tcutdo: float | None = None
    """Cut-off for the DLPNO domain construction."""
    tcutpnosingles: float | None = None
    """PNO cut-off for the singles; ``-1`` – use 0.03*TCutPNO."""
    tcutdeloc: float | None = None
    """
    Delocalization threshold for the specification of extended domains (needed because PAOs are not
    strictly localized).
    """
    tcutdelocinter: float | None = None
    tcutprescr: float | None = None
    """Cut-off for the multipole estimate based screening; ``-1`` – use 0.01*TCutPairs."""
    tcutosv: float | None = None
    """Cut-off for the orbital specific virtuals used for pre-screening."""
    tcutdoij: float | None = None
    tcutc: float | None = None
    tcutcmo: float | None = None
    tcutcpao: float | None = None
    tcutdopre: float | None = None
    tscalemp2pairs: float | None = None
    tcutpno_scale: float | None = None
    tscalemknstrong: float | None = None
    tscaledostrong: float | None = None
    tscalemknweak: float | None = None
    tscaledoweak: float | None = None
    pairpairtermstype: int | None = None
    tscaletcutpairs_somo: float | None = None
    tscaletcutpairs_core: float | None = None
    tscaletcutpnosingles: float | None = None
    tcompletenesspnoocc: float | None = None
    tcompletenesspnooccsingles: float | None = None
    doumpinnevpno: bool | None = None
    tcutgso: float | None = None
    tnat: float | None = None
    tfrac: float | None = None
    usescs: bool | None = None
    pt: float | None = None
    ps: float | None = None
    dopertnatorbs: int | None = None
    nroots: int | None = None
    """Number of roots."""
    nrootscisnat: int | None = None
    excitations: (
        Literal[
            "it",
            "ia",
            "ta",
            "ijtu",
            "ijta",
            "ijab",
            "ituv",
            "itua",
            "itau",
            "itab",
            "tuvw",
            "tuva",
            "tuab",
        ]
        | None
    ) = None
    trafotype: (
        Literal["trafo_ri", "trafo_jk", "trafo_jandk", "trafo_full", "trafo_ricosx"] | None
    ) = None
    """
    Partial trafo to J+K operators. Options are ``trafo_ri`` – RI transformation of all integrals up
    to 2-externals (3-ext for (T))and rest on the fly; ``trafo_full`` – Full four index
    transformation. Automatically chosen for KCOpt=KC_MO.
    """
    printlevel: int | None = None
    """The amount of information to be printed."""
    tprint: float | None = None
    maxiter: int | None = None
    """
    Max. number of iterations. ``MaxIter 0`` skips the CCSD iterations and the decomposition of the
    correlation energy in the LED.
    """
    maxcore: int | None = None
    """
    Memory in MB used for integral transformations, batching and storage of integrals and
    amplitudes.
    """
    stol: float | None = None
    """Max. element of the residual vector for convergence check."""
    otol: float | None = None
    """Orthogonalization threshold."""
    precondopt: int | None = None
    maxdiis: int | None = None
    """Max number of DIIS vectors to be stored."""
    diisstartiter: int | None = None
    levelshift: float | None = None
    lshift: float | None = None
    """Level shift to be used in update of coefficients."""
    pccsdab: float | None = None
    """Parameter of parametrized coupled-cluster (default ``1.0``, normal CCSD)."""
    pccsdcd: float | None = None
    """Parameter of parametrized coupled-cluster (default ``1.0``, normal CCSD)."""
    pccsdef: float | None = None
    """Parameter of parametrized coupled-cluster (default ``1.0``, normal CCSD)."""
    tnoscales: float | None = None
    tnoscalew: float | None = None
    tcutweak: float | None = None
    tcutweakguess: float | None = None
    tcutiter: float | None = None
    tritole: float | None = None
    datatype: Literal["double", "float"] | None = None
    storagetype: Literal["shared"] | None = None
    compression: Literal["uncompressed", "compressed"] | None = None
    incore: Literal["nothing", "all", "auto"] | int | None = None
    """
    Controls what resides in central memory (MaxCore is not respected here). Options are ``0`` –
    nothing in core; ``1`` – + sigma-vector and amplitudes; ``2`` – + Jij(a,b) Kij(a,b) operators;
    ``3`` – + DIIS vectors; ``4`` – + 3-external integrals Kia(b,c); ``5``/``ALL`` – + 4-external
    integrals Kab(c,d); ``AUTO`` (default) – chosen based on MaxCore.
    """
    iroot: int | None = None
    tddftguess: bool | None = None
    # > One photon spectroscopy (OPS)
    dodipolelength: bool | None = None
    """Request the use of electric moments in a length formulation."""
    dodipolevelocity: bool | None = None
    """Request the use of electric moments in a velocity formulation."""
    dofullsemiclassical: bool | None = None
    """Request the calculation of complete semiclassical multipolar moments."""
    decomposefosc: bool | None = None
    """Request the decomposition of the oscillator strengths in a multipolar expansion."""
    dohighermoments: bool | None = None
    """Replaced by ``DecomposeFosc``."""
    decomposefosclength: bool | None = None
    """Replaced by ``DecomposeFosc``."""
    decomposefoscvelocity: bool | None = None
    """Replaced by ``DecomposeFosc``."""
    # > MCD
    domcd: bool | None = None
    """Enables the calculation of MCD spectra."""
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
    lebedevintegrationpoints: int | None = None
    npointspsi: int | None = None
    npointsphi: int | None = None
    """Number of points for the phi angle if the regular grid is selected."""
    npointstheta: int | None = None
    """Number of points for the theta angle if the regular grid is selected."""
    ewin: NumList | None = None
    """
    Orbital energy window to determine which MOs are included in the treatment (respects settings in
    %method block).
    """
    ipeashift: NumList | None = None
    cvsorb: NumList | None = None
    skiporb: NumList | None = None
    xeserange: NumList | None = None
    lmoinp: InputFilePath | None = None
    normalpnofraginter: FragPairs | None = None
    """Fragment pairs treated with NormalPNO settings, e.g. ``{1 2}``."""
    tightpnofraginter: FragPairs | None = None
    """Fragment pairs treated with TightPNO settings, e.g. ``{1 3}``."""
    loosepnofraginter: FragPairs | None = None
    """Fragment pairs treated with LoosePNO settings, e.g. ``{1 1} {2 2}``."""
    hffragmentinteraction: FragPairs | None = None
    """Fragment pairs whose interaction energies are computed at the HF level, e.g. ``{2 2}``."""
    hffraginter: FragPairs | None = None
    """
    Fragment pairs whose interaction energies are computed at the HF level, e.g. ``{1 1} {2 2}``.
    """
    normalpnotightpairfraginter: FragPairs | None = None
    """
    Fragment pairs treated with NormalPNO settings but with TCutPairs 1e-5 for the interfragment
    pair energies.
    """
    loosepnotightpairfraginter: FragPairs | None = None
    """
    Fragment pairs treated with LoosePNO settings but with TCutPairs 1e-5 for the interfragment
    pair energies.
    """
    mp2fraginter: FragPairs | None = None
    """Fragment pairs whose pair energies are computed at the MP2 level, e.g. ``{1 1} {2 2}``."""
    covalent: FragPairs | None = None
    """
    Pairs of atom indexes connected through a covalent bond, e.g. ``{0 4} {8 12}``. Is defined
    automatically if ``%frag DoInterFragBonds true end`` when using Automatic Fragmentation.
    """

    @field_validator(
        "ewin",
        "ipeashift",
        "cvsorb",
        "skiporb",
        "xeserange",
        "notriplesfragments",
        "b",
        "temperature",
        mode="before",
    )
    @classmethod
    def numlist_fromlist(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, list):
            return NumList(inp)
        else:
            return inp

    @field_validator(
        "normalpnofraginter",
        "tightpnofraginter",
        "loosepnofraginter",
        "hffragmentinteraction",
        "hffraginter",
        "normalpnotightpairfraginter",
        "loosepnotightpairfraginter",
        "mp2fraginter",
        "covalent",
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

    @field_validator("lmoinp", mode="before")
    @classmethod
    def filepath_init(cls, path: str | InputFilePath) -> InputFilePath:
        """
        Parameters
        ----------
        path : str | InputFilePath
        """
        if isinstance(path, str):
            return InputFilePath.from_string(path)
        else:
            return path

    @field_validator("coreorb", mode="before")
    @classmethod
    def coreorb_init(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
            Mapping of the spin channel (0 or 1) to an orbital index or a range ``[initial, final]``.
        """
        if isinstance(inp, dict):
            return IndexedNumList.from_mapping(inp)
        return inp
