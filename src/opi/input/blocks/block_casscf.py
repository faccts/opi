from typing import Any, Literal

from pydantic import BaseModel, field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.block_mrci import QdptRel
from opi.input.blocks.util import IndexedNumList, NumList, SubBlock, format_sub_block

__all__ = (
    "BlockCasscf",
    "CasscfAilft",
    "CasscfAugHess",
    "CasscfCi",
    "CasscfDmrg",
    "CasscfPtSettings",
    "CasscfRefs",
)


class CasscfRefs(BaseModel):
    """
    Sub-block ``refs ... end`` of the `%casscf` block: defines an incomplete model space (arbitrary
    configurations, RAS or ORMAS) instead of the full CAS.

    Attributes
    ----------
    entries: list[str]
        One entry per line, written verbatim, e.g. ``{2 2 2 0 0 0}`` (a CFG given as occupation
        numbers of the active orbitals), ``RAS(6:2 1/2/2 1)`` (``RAS(NEl: NRAS1 MaxHoles / NRAS2 /
        NRAS3 MaxParticles)``) or ``ORMAS(10: 3 4 6 / 2 0 4/ 10 0 2)`` (``ORMAS(NEl: m1 min1 max1 /
        m2 min2 max2 / ...)``, overwrites ``NEl``/``NOrb``).
    """

    entries: list[str]

    def __str__(self) -> str:
        return format_sub_block(self.entries)


class CasscfCi(SubBlock):
    """
    Sub-block ``ci ... end`` of the `%casscf` block (settings of the CSFCI, ACCCI and ICE solvers).
    """

    maxiter: int | None = None
    """Max. no. of CI iterations."""
    maxdim: int | None = None
    """Davidson expansion space = MaxDim * NRoots."""
    guesstype: int | Literal["guessmat", "restart"] | None = None
    """
    CI guess. Options are ``-1`` – automatic (default); ``GuessMat`` – submatrix guess;
    ``Restart`` – restart from the old CI solution.
    """
    nguessmat: int | None = None
    """Dimension of the initial guess matrix, e.g. ``2048`` for a 2048x2048 matrix."""
    printlevel: int | None = None
    """Amount of output during CI iterations."""
    etol: float | None = None
    """Energy convergence tolerance of the CI (default 0.1*ETol of CASSCF)."""
    rtol: float | None = None
    """Residual convergence tolerance of the CI (default 0.1*ETol of CASSCF)."""
    tprint: float | None = None
    """Threshold to print the CI coefficients / CI weights."""
    printwf: int | Literal["csf", "det"] | None = None
    """
    Printing of the wave function. Options are ``0`` – prints only the CFGs (default); ``csf`` – in
    the basis of CSFs; ``det`` – in the basis of determinants.
    """
    # > ICE/CIPSI specific settings
    icetype: Literal["cfgs", "csfs", "dets"] | None = None
    """
    ICE expansion type. Options are ``CFGs`` – CFG based (default); ``CSFs`` – CSF based; ``DETs`` –
    determinant based.
    """
    cipsitype: int | None = None
    """ICE/CIPSI expansion type. Options are ``0`` – CFG based (default); ``1`` – CSF based."""
    tgen: float | None = None
    """ICE generator threshold (default ``1e-4``); controls the accuracy."""
    tvar: float | None = None
    """ICE variational selection threshold. Negative means 1e-7*TGen (default)."""
    riter: int | None = None
    """
    Iteration number to start the ICE CI iteration from the previous CI solution (default ``-1``
    – automatic).
    """
    cibufferlength: int | None = None
    """
    ICE scratch space dimension (number of singles/double excitations per CSF). If the scratch is
    too small, the program may crash.
    """


class CasscfAugHess(SubBlock):
    """
    Sub-block ``aughess ... end`` of the `%casscf` block (settings of the ``NR`` orbital step).
    """

    solver: int | None = None
    """
    Solver for the augmented Hessian equations. Options are ``0`` – Davidson (default); ``1`` –
    Pople (pure NR steps); ``2`` – DIIS.
    """
    maxiter: int | None = None
    """Max. no. of iterations."""
    maxdim: int | None = None
    """Davidson expansion space."""
    maxdiis: int | None = None
    """Max. number of DIIS vectors."""
    usesubmatrixguess: bool | None = None
    """Diagonalize a submatrix of the Hessian as an initial guess."""
    nguessmat: int | None = None
    """Size of initial guess matrix (part of the Hessian exactly diagonalized)."""
    exactdiagswitch: int | None = None
    """Up to this dimension the Hessian is exactly diagonalized (small problems)."""
    printlevel: int | None = None
    """Amount of output during AH iterations."""
    tol: float | None = None
    """Convergence tolerance."""
    compress: bool | None = None
    """Use compressed storage."""
    diagshift: float | None = None
    """Shift of the diagonal elements of the Hessian."""
    usediagprec: bool | None = None
    """Use the diagonal in updating."""
    secshift: float | None = None
    """Shift the higher roots in the Davidson secular equations."""
    updateshift: float | None = None
    """Shift of the denominator in the update of the AH coefficients."""


class CasscfDmrg(SubBlock):
    """Sub-block ``dmrg ... end`` of the `%casscf` block (settings of the BLOCK DMRG solver)."""

    startm: int | None = None
    """
    Number of renormalized states for a single root at the start of the schedule (default ``25`` in
    CASSCF mode, ``250`` in CASCI mode).
    """
    maxm: int | None = None
    """
    Maximum number of renormalized states for a single root (default ``25`` in CASSCF mode, ``250``
    in CASCI mode).
    """
    dryrun: bool | None = None
    """Just create an input for ``BLOCK`` (default ``false``)."""
    sweeptol: float | None = None
    """Energy tolerance for the sweeps (default ``1e-9``)."""
    auto_ordering: Literal["fiedler", "noreorder", "gaopt"] | None = None
    """
    Active-orbital ordering. Options are ``Fiedler`` – let ``BLOCK`` optimize the ordering with the
    Fiedler-vector method (default); ``NoReorder`` – skip orbital reordering; ``GAOpt`` – let
    ``BLOCK`` optimize the ordering using a genetic algorithm.
    """
    hf_occ: int | None = None
    """
    Initial Hartree-Fock occupancy. Options are ``0`` – user-defined manually; ``1`` – based on the
    values of the one-electron integrals (default); ``2`` – based on the energy ordering of
    canonical orbitals.
    """
    twodot_to_onedot: int | None = None
    """Sweep at which the switch from two-dot expressions to one-dot is made."""
    onedot: int | None = None
    """Only one-dot expressions (``OneDot 1``); in CASCI mode only."""
    twodot: int | None = None
    """Only two-dot expressions (``TwoDot 1``); in CASCI mode only."""
    switch_rst: float | None = None
    """
    Threshold of orbital gradient below which DMRG switches to the one-dot expression by reading
    the previous wavefunction (default: ``1e-3``).
    """
    warmup: int | None = None
    """
    Wilson warm-up type (``1``-``4``, default ``3``). ``1`` – use the full configuration space of
    the ``n`` sites next to the system as environment states during warm-up.
    """
    nonspinadapted: int | None = None
    """
    Options are ``0`` – use spin-adapted DMRG (default); ``1`` – use non-spin-adapted DMRG, in which
    spin-density calculations are available.
    """
    # > Define a schedule for DMRG
    maxiter: int | None = None
    """Maximum number of DMRG iterations or sweeps."""
    nschedule: int | None = None
    """
    Number of schedule parameters. ``-1`` – default sweep schedule in CASSCF mode (``0`` for CASCI
    mode). For values > 0 a manually specified number of schedule parameters is used; all schedule
    parameters must then be set manually.
    """
    sche_iteration: NumList | None = None
    """Vector with sweep numbers at which schedule parameters are changed (counting from 0)."""
    sche_m: NumList | None = None
    """Vector with corresponding ``M`` values in the manual schedule."""
    sche_sweeptol: NumList | None = None
    """Vector with sweep tolerances in the manual schedule."""
    sche_noise: NumList | None = None
    """Vector with noise levels in the manual schedule."""
    # > DMRG-NEVPT2
    nevpt2_maxm: int | None = None
    """Maximum number of renormalized states for DMRG-NEVPT2 (default ``MaxM``)."""

    @field_validator("sche_iteration", "sche_m", "sche_sweeptol", "sche_noise", mode="before")
    @classmethod
    def numlist_fromlist(cls, inp: list[int] | list[float] | NumList) -> NumList:
        """
        Parameters
        ----------
        inp : list[int] | list[float] | NumList
        """
        if isinstance(inp, list):
            return NumList(inp)
        else:
            return inp


class CasscfPtSettings(SubBlock):
    """
    Sub-block ``PTSettings ... end`` of the `%casscf` block (detailed settings of NEVPT2/CASPT2
    selected with ``PTMethod``).
    """

    printlevel: int | None = None
    """Amount of printing."""
    ewin: NumList | None = None
    """Energy window for the frozencore setting fc_ewin, e.g. ``-3,1000``."""
    nthresh: float | None = None
    """FIC-NEVPT2/FIC-CASPT2 cut off for linear dependencies."""
    # > Handling of reduced density matrices
    d4step: Literal["efficient", "fly", "cu4", "cu34"] | None = None
    """
    Handling of the 4-RDM. Options are ``efficient`` – default 4-RDM handling; ``fly`` – memory
    saving algorithm for larger active spaces; ``cu4`` – cumulant approximation of the 4-RDM;
    ``cu34`` – cumulant approximation of the 3-RDM and 4-RDM.
    """
    d4tpre: float | None = None
    """PS approximation (truncation) of the 4-RDM (default ``1e-12``)."""
    d3tpre: float | None = None
    """PS approximation (truncation) of the 3-RDM (default ``1e-14``)."""
    casci_approx: bool | None = None
    """Set FR-NEVPT2 (full rank NEVPT2), for approximate CAS-CI references such as ICE."""
    # > False intruder states
    tsmalldenom: float | None = None
    """Printing threshold for small denominators."""
    maxwarnings: int | None = None
    """Max number of denominator warnings before going silent (default ``5``)."""
    imaginary: float | None = None
    """Imaginary shift, only for FIC-NEVPT2 (default ``0.0``)."""
    # > SC-NEVPT2 specific
    qdtype: Literal["qd_vanvleck", "qd_bloch"] | int | None = None
    """
    Quasi-degenerate SC-NEVPT2. Options are ``QD_VanVleck`` – Van Vleck (recommended); ``QD_Bloch``
    – Bloch Hamiltonian; ``0`` – disabled.
    """
    qdnatorbs: bool | None = None
    """Get revised density and natural orbitals (QD-NEVPT2)."""
    qdpopulationanalysis: bool | None = None
    """Get revised density and repeat population analysis (QD-NEVPT2)."""
    canonstep: Literal["canonical", "averaged", "relaxed"] | int | None = None
    """
    SC-NEVPT2 state-average orbital canonicalization. Options are ``canonical`` – canonical for each
    state (default); ``averaged`` – state-averaged orbitals and orbital energies; ``relaxed`` –
    canonical and partially relaxed for each state; ``0`` – state-averaged orbitals, but
    state-specific orbital energies.
    """
    gscaling: float | None = None
    """Damping factor for the stepsize (``canonstep relaxed``)."""
    gstep: Literal["nr", "soscf", "superci_pt"] | None = None
    """
    Orbital relaxation for ``canonstep relaxed``. Options are ``NR`` – relax with NR; ``SOSCF`` –
    relax with SOSCF; ``SUPERCI_PT`` – relax with perturbation based SuperCI.
    """
    # > FIC-NEVPT2 specific
    f12: bool | None = None
    """Add F12 correction and CABSSingles correction for CASSCF."""
    density: Literal["unrelaxed", "cu4", "cu34", "firstorder"] | None = None
    """
    Densities (disabled by default). Options are ``unrelaxed`` – unrelaxed density <0+1|E(p,q)|0+1>
    for each state; ``cu4`` – cumulant 4-RDM approximated unrelaxed density; ``cu34`` – cumulant
    3/4-RDM approximated unrelaxed density; ``firstorder`` – approximate unrelaxed density
    <0|E(p,q)|1>.
    """
    natorbs: bool | None = None
    """Computes the natural orbitals (default ``false``)."""
    # > DLPNO specific settings
    tcutpno: float | None = None
    """Cutoff for PNO occupation numbers."""
    tcutpno_core: float | None = None
    """Cutoff for PNO occupation numbers for core orbitals."""
    tcutmkn: float | None = None
    """Cutoff for Mulliken populations in the PNO integral transformation."""
    tcutdo: float | None = None
    """Cutoff for the sparse map construction of domain."""
    tcutdoij: float | None = None
    """Cutoff for the differential overlap matrix of ij pairs in the Prescreen step."""
    # > Iterative solver settings (DLPNO, CASPT2)
    maxiter: int | None = None
    """Maximum number of iterations."""
    maxdiis: int | None = None
    """Maximum dimension of the DIIS expansion."""
    diisdamp1: float | None = None
    """Damping of the residual before DIIS is switched on."""
    diisdamp2: float | None = None
    """Damping of the residual after DIIS is switched on."""
    levelshift: float | None = None
    """Level shift during update."""
    lmp2damp: float | None = None
    """Damping for the LMP2 amplitude update."""
    lmp2tole: float | None = None
    """LMP2 energy convergence criteria."""
    lmp2tolr: float | None = None
    """LMP2 residual convergence criteria."""
    # > CASPT2 specific
    caspt2_ishift: float | None = None
    """CASPT2 imaginary level-shift."""
    caspt2_rshift: float | None = None
    """CASPT2 real level-shift."""
    caspt2_ipeashift: float | None = None
    """CASPT2 IPEA shift."""
    treg: float | None = None
    """Tikhonov regularization of CASPT2-K."""

    @field_validator("ewin", mode="before")
    @classmethod
    def numlist_fromlist(cls, inp: list[int] | list[float] | NumList) -> NumList:
        """
        Parameters
        ----------
        inp : list[int] | list[float] | NumList
        """
        if isinstance(inp, list):
            return NumList(inp)
        else:
            return inp


class CasscfAilft(SubBlock):
    """Sub-block ``ailft ... end`` of the `%casscf` block (ab initio ligand field theory)."""

    ailft_skiporbopt: bool | None = None
    """Skip the orbital optimization (alternative to ``!NoIter``)."""
    ailft_slaterexponents: bool | None = None
    """Estimate F0 SCPs or Racah A from single zeta Slater exponents."""
    ailft_dimension: int | None = None
    """
    Hamiltonian reduction for 2-shell problems. Options are ``2`` – up to double excitations from
    the donor shell; ``1`` – up to single excitations from the donor shell; ``0`` – no excitations
    from the donor shell.
    """
    norbinternal: int | None = None
    """Number of orbitals in the extended space to be labelled as internal (esAILFT)."""
    norbexternal: int | None = None
    """Number of orbitals in the extended space to be labelled as external (esAILFT)."""
    minelectrons: int | None = None
    """Number of electrons in the active space after external + internal are cut (esAILFT)."""


class BlockCasscf(BlockABC):
    """
    Class to model %casscf block in ORCA.

    Controls complete active space self-consistent field (CASSCF) calculations, including the
    definition of the active space.
    """

    _name: str = "casscf"
    # > Definition of the active space
    nel: int | None = None
    """Number of active space electrons."""
    norb: int | None = None
    """Number of active orbitals."""
    dofci: bool | None = None
    """
    Automatically choose the full active space and solve the FCI problem in the ``%casscf`` module.
    """
    refs: CasscfRefs | None = None
    """Incomplete model space – arbitrary CFGs, RAS or ORMAS (sub-block ``refs ... end``)."""
    # > Definition of the states
    mult: int | NumList | None = None
    """Spin multiplicities of the multiplicity blocks, e.g. ``1,3``."""
    irrep: int | NumList | None = None
    """Irrep for each multiplicity block."""
    nroots: int | NumList | None = None
    """Number of roots for each multiplicity block, e.g. ``4,2``."""
    # > State-averaging
    bweight: float | NumList | None = None
    """Weights of the multiplicity blocks, e.g. ``2,1`` weights singlets and triplets 2 to 1."""
    weights: IndexedNumList | None = None
    """
    Weights of the roots per multiplicity block ``Weights[n]``, e.g. ``{0: [0.5, 0.2, 0.2, 0.2], 1:
    [0.7, 0.3]}`` for four singlets and two triplets. ORCA normalizes the weights so that their sum
    is unity.
    """
    printgstate: int | None = None
    """Optional printing of the state-specific orbital gradients."""
    # > Final orbitals (canonicalization)
    intorbs: Literal["canonorbs", "locorbs", "unchanged", "pmos", "osz", "doi"] | None = None
    """
    Final orbitals of the internal space. Options are ``CanonOrbs`` – canonical (default);
    ``LocOrbs`` – localized; ``unchanged`` – no changes; partner orbitals for the active space –
    ``PMOS`` – based on orthogonalization tails; ``OSZ`` – based on oscillator orbital; ``DOI`` –
    based on differential overlap.
    """
    extorbs: (
        Literal["canonorbs", "locorbs", "unchanged", "pmos", "osz", "doi", "doubleshell"] | None
    ) = None
    """
    Final orbitals of the external space. Options as for ``IntOrbs``, plus ``DoubleShell`` – based
    on the shell and angular momentum of the highest active orbitals, the first few virtual orbitals
    correspond to the doubled-shell (e.g. the 4d orbitals for 3d-metal complexes); all other virtual
    orbitals are canonicalized.
    """
    actorbs: (
        Literal[
            "natorbs",
            "canonorbs",
            "locorbs",
            "unchanged",
            "dorbs",
            "forbs",
            "sporbs",
            "psorbs",
            "sdorbs",
            "dsorbs",
            "sforbs",
            "fsorbs",
            "pdorbs",
            "dporbs",
            "pforbs",
            "fporbs",
            "dforbs",
            "fdorbs",
            "lmorbs",
            "sdo",
        ]
        | int
        | None
    ) = None
    """
    Final orbitals of the active space. Options are ``NatOrbs`` – natural (default); ``CanonOrbs`` –
    canonical; ``LocOrbs`` – localized; ``unchanged`` – no changes; ``dOrbs``/``fOrbs`` – purify
    metal d-/f-orbitals and call the AILFT (2-shell variants – ``spOrbs``, ``psOrbs``, ``sdOrbs``,
    ...); ``LMOrbs`` – calls extended AI-LFT; ``SDO`` – Single Determinant Orbitals, only possible
    if the active space has a single hole or a single electron.
    """
    refmo: int | None = None
    """Reference orbital for ``PMOS``, ``OSZ`` and ``DOI`` (default ``-1``)."""
    doubleshellmo: int | None = None
    """Reference orbital for ``DoubleShell`` (default ``-1``)."""
    lftcase: str | None = None
    """
    Requests a 1- or 2-shell AILFT problem, e.g. ``3d``, ``4f``, ``1s3d`` or ``2p3d``; overwrites
    ``ActOrbs``.
    """
    ailft: CasscfAilft | None = None
    """Detailed AILFT settings (sub-block ``ailft ... end``)."""
    # > Dry run / FCIDUMP
    dryrun: bool | None = None
    """Only dry run – export the active space Hamiltonian (FCIDUMP) without solving the CASSCF."""
    # > RI approximation
    trafostep: Literal["exact", "rimo", "ri"] | None = None
    """``RI`` enables the RI approximation for the integral transformation (with /C aux basis)."""
    # > CI settings
    cistep: (
        Literal[
            "csfci",
            "accci",
            "cipsi",
            "ice",
            "dmrgci",
            "qmcci",
            "molmpsci",
            "mccas",
            "detci",
            "treecsf",
        ]
        | None
    ) = None
    """
    CI solver. Options are ``CSFCI`` – CSF based CI (default); ``ACCCI`` – CSF based CI solver,
    faster algorithm for multi-root calculations; ``ICE`` – CSF based approximate CI (ICE/CIPSI
    algorithm); ``DMRGCI`` – density matrix renormalization group approach (``BLOCK`` program).
    """
    ci: CasscfCi | None = None
    """Settings of the CI solvers CSFCI, ACCCI and ICE (sub-block ``ci ... end``)."""
    dmrg: CasscfDmrg | None = None
    """Settings of the DMRG solver (sub-block ``dmrg ... end``)."""
    # > Numerical gradient state-selection
    hessroot: int | None = None
    iroot: int | None = None
    """Root for given ``IMult`` counting from zero."""
    jroot: int | None = None
    imult: int | None = None
    """Multiplicity block counting from zero."""
    followiroot: bool | None = None
    followirootno: bool | None = None
    followirootmix: bool | None = None
    followiroottdens: bool | None = None
    # > Orbital optimization
    orbstep: (
        Literal[
            "diis",
            "kdiis",
            "soscf",
            "superci",
            "superci_pt",
            "superci_ptno",
            "nr",
            "trah",
        ]
        | None
    ) = None
    """
    Orbital optimization method used far from convergence. Options are ``SuperCI_PT`` – perturbative
    SuperCI (default); ``TRAH`` – restricted-step augmented Hessian (second-order 1-step);
    ``SuperCI`` – SuperCI; ``DIIS`` – DIIS; ``KDIIS`` – KDIIS; ``SOSCF`` – approx. Newton-Raphson;
    ``NR`` – augmented Hessian Newton-Raphson.
    """
    switchstep: (
        Literal[
            "diis",
            "kdiis",
            "soscf",
            "superci",
            "superci_pt",
            "nr",
            "trah",
        ]
        | int
        | None
    ) = None
    """
    Orbital optimization method used after ``SwitchConv``/``SwitchIter`` is reached (same options
    as ``OrbStep``, default: ``SuperCI_PT``).
    """
    switchconv: float | None = None
    """Gradient norm ||g|| at which to switch to ``SwitchStep``."""
    switchiter: int | None = None
    """Iteration at which the switch takes place irrespective of the gradient."""
    parametrization: Literal["cayley", "expk"] | None = None
    etol: float | None = None
    """Convergence criterion for the energy."""
    gtol: float | None = None
    """Convergence criterion for the orbital gradient norm ||g||."""
    restart_gtol: float | None = None
    """
    Start the CI with the CI solution of the previous macro-iteration when ||g|| < Restart_GTol
    (default ``0.03``).
    """
    printlevel: int | None = None
    """Amount of printing."""
    printndo: int | None = None
    shiftup: float | None = None
    """Static up-shift of the virtual orbitals."""
    shiftdn: float | None = None
    """Static down-shift of the internal orbitals."""
    minshift: float | None = None
    """Minimum separation of the subspaces."""
    actconstraints: (
        Literal["unchanged", "canonorbs", "locorbs", "natorbs", "natural"] | int | None
    ) = None
    """
    Monitoring the active space. Options are ``0`` – no checks and no changes; ``1`` – maximize
    overlap of active orbitals and check sanity (default for DIIS); ``2`` – make natural orbitals in
    every iteration (default SuperCI); ``3`` – make canonical orbitals in every iteration; ``4`` –
    localize orbitals.
    """
    locmet: Literal["pipekmezey", "pm", "fosterboys", "fb", "iaoibo", "iaoboys", "ahfb"] | None = (
        None
    )
    # > SuperCI_PT specific settings
    maxrot: float | None = None
    """Cap of the step size (``SuperCI_PT``)."""
    dthresh: float | None = None
    """Threshold for critical occupation (``SuperCI_PT``, default ``1e-6``)."""
    # > NR specific settings
    aughess: CasscfAugHess | None = None
    """Settings of the ``NR`` orbital step (sub-block ``aughess ... end``)."""
    buildhessian: int | None = None
    resethessian: int | None = None
    maxdampiter: int | None = None
    # > Damping
    gradscaling: float | None = None
    """Constant damping in all steps."""
    convrate: float | None = None
    freezeie: float | None = None
    """
    Keep the active space until the internal-external rotations have a contribution of less than
    this fraction (e.g. ``0.4`` = 40%) to the ||g||.
    """
    freezeactive: float | None = None
    """
    Damp rotations of almost doubly occupied orbitals as long as their contribution is less than
    this fraction (e.g. ``0.03`` = 3%) to the ||g||.
    """
    freezegrad: float | None = None
    """Omit rotations with frozen core / deleted virtual orbitals once ||g|| is below this value."""
    superdiis: bool | None = None
    maxiter: int | None = None
    """Maximum number of macro-iterations. In CASCI mode, set ``MaxIter 1``."""
    maxmicroiter: int | None = None
    maxdiis: int | None = None
    """Max. no of DIIS vectors to keep (DIIS/KDIIS/SuperCI_PT)."""
    diisthresh: float | None = None
    """Overlap criterion for linear dependency (DIIS/KDIIS/SuperCI_PT)."""
    # > Fock options
    resetfreq: int | None = None
    """Reset frequency for direct SCF (incremental Fock build)."""
    switchdens: float | None = None
    """
    Approximate the active Fock matrix when the density is considered unchanged (``0`` enables the
    exact build).
    """
    # > Dynamic correlation (NEVPT2, CASPT2, AC0, NEVPTS)
    nevpt2: int | None = None
    ptmethod: (
        Literal[
            "sc",
            "fic",
            "pc",
            "dlpno",
            "dlpno_nevpt2",
            "fic_nevpt2",
            "sc_nevpt2",
            "fic_caspt2",
            "fic_caspt2k",
            "fic_caspt2s",
            "ac0",
            "nevpts",
        ]
        | None
    ) = None
    """
    Perturbation theory on top of CASSCF. Options are ``SC_NEVPT2`` – strongly contracted NEVPT2;
    ``FIC_NEVPT2`` – fully internally contracted / partially contracted NEVPT2; ``DLPNO_NEVPT2`` –
    FIC-NEVPT2 using the DLPNO framework; ``FIC_CASPT2`` – canonical CASPT2; ``FIC_CASPT2K`` –
    CASPT2-K with revised H0; ``AC0`` – linearized adiabatic connection method; ``NEVPTS`` –
    N-electron valence perturbation theory within singles.
    """
    ptsettings: CasscfPtSettings | None = None
    """Detailed settings of the PT2 approaches (sub-block ``PTSettings ... end``)."""
    rel: QdptRel | None = None
    """Relativistic sub-block ``rel ... end`` for the QDPT properties (e.g. ``DoSOC``)."""
    # > DCD-CAS(2)
    dcdcas: bool | None = None
    """Do a DCD-CAS(2) calculation."""
    diffded: bool | None = None
    """Use difference-dedicated DCD-CAS(2) for the ij -> ab class."""
    corrorder: int | None = None
    """Maximum order for the perturbative bias correction (lower orders come for free)."""
    dcd_ritrafo: bool | None = None
    """Use RI approximation for electron-repulsion integrals (default ``false``)."""
    dcd_soc: bool | None = None
    """Relativistic DCD-CAS(2) with spin-orbit coupling (default ``false``)."""
    dcd_ssc: bool | None = None
    """
    Relativistic DCD-CAS(2) with direct electronic spin-spin coupling (default ``false``). Requires
    an auxiliary basis set, since it is only implemented in conjunction with RI integrals.
    """
    dcd_domagfield: int | None = None
    """Number of user-specified finite magnetic fields (default ``0``)."""
    dcd_dtensor: bool | None = None
    """Calculate an effective-Hamiltonian D-tensor (default ``false``)."""
    dcd_nmultd: int | None = None
    """Number of nonrelativistic multiplets for which the D-tensor is calculated (default ``1``)."""
    dcd_gmatrix: bool | None = None
    """Calculate an effective Kramers-pair Zeeman g-matrix (default ``false``)."""
    dcd_amatrix: bool | None = None
    """Calculate an effective Kramers-pair hyperfine A-matrix (default ``false``)."""
    dcd_kramerspairs: int | None = None
    """Number of Kramers pairs for which g and/or A is calculated (default ``1``)."""
    dcd_magnetization: bool | None = None
    """
    Calculate the magnetization of the molecule in an external magnetic field (default ``false``).
    Temperatures and fields are set in the ``rel`` sub-block.
    """
    dcd_cascimode: bool | None = None
    """
    Run the relativistic calculation in CASCI mode, i.e. without the dynamic-correlation dressing
    (default: ``false``).
    """
    dcd_natorbs: bool | None = None
    """Calculate natural orbitals for each state and write them to disk (default ``false``)."""
    dcd_populations: bool | None = None
    """Perform population analysis on the DCD-CAS(2) states (default ``false``)."""
    # > Magnetic relaxation
    projecthsoc: bool | None = None
    """Project the QDPT matrix (H_SOC) to the lowest multiplet (required for ``%magrelax``)."""
    projectedstates: int | None = None
    """Number of states in the lowest multiplet, i.e. its multiplicity (``%magrelax``)."""
    # > NTO / NDO
    doipea: bool | None = None
    donto: bool | None = None
    """Generate Natural Transition Orbitals."""
    ntothresh: float | None = None
    """Threshold for printing occupation numbers."""
    nntostates: int | None = None
    ntostates: int | NumList | None = None
    """States to consider for NTO analysis, e.g. ``1,2,3``. If empty, all are done."""
    dondo: bool | None = None
    """Generate Natural Difference Density Orbitals."""
    nndostates: int | None = None
    ndostates: int | NumList | None = None
    """States to consider for NDO analysis, e.g. ``1,2,3``. If empty, all are done."""
    dotransdens: bool | None = None
    inistateenerrange: float | None = None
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
    dohighermoments: bool | None = None
    """Replaced by ``DecomposeFosc``."""
    decomposefosclength: bool | None = None
    """Replaced by ``DecomposeFosc``."""
    decomposefoscvelocity: bool | None = None
    """Replaced by ``DecomposeFosc``."""
    dotransient: int | None = None
    cas_ewin: NumList | None = None

    @field_validator("mult", "irrep", "nroots", "bweight", "ntostates", "ndostates", mode="before")
    @classmethod
    def numlist_fromlist(cls, inp: int | list[int] | NumList) -> int | NumList:
        """
        Parameters
        ----------
        inp : int | list[int] | NumList
        """
        if isinstance(inp, list):
            return NumList(inp)
        else:
            return inp

    @field_validator("weights", mode="before")
    @classmethod
    def indexed_numlist_from_mapping(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
            Mapping of the multiplicity block index to the list of root weights.
        """
        if isinstance(inp, dict):
            return IndexedNumList.from_mapping(inp)
        return inp

    @field_validator("cas_ewin", mode="before")
    @classmethod
    def qcas_ewin_init(cls, inp: list[float] | NumList) -> NumList:
        """
        Parameters
        ----------
        inp : list[float] | NumList
        """
        if isinstance(inp, list):
            return NumList(inp)
        else:
            return inp
