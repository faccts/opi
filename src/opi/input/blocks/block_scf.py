from typing import Any, Literal

from pydantic import BaseModel, field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import BLOCK_INDENT, InputFilePath, NumList, SubBlock

__all__ = (
    "DIIS",
    "Shift",
    "Damp",
    "SOSCF",
    "Trah",
    "Stab",
    "Rotate",
    "AvasSystem",
    "Avas",
    "RohfRef",
    "BlockScf",
)


class DIIS(SubBlock):
    """Sub-block ``diis ... end`` of the `%scf` block (LeanSCF AO-DIIS settings)."""

    start: float | None = None
    """DIIS-error threshold for starting DIIS (same as ``DIISStart``, default ``0.2``)."""
    maxit: int | None = None
    """
    Latest iteration at which DIIS is started even if ``Start`` was not reached (same as
    ``DIISMaxIt``, default ``12``).
    """
    maxeq: int | None = None
    """
    Maximum number of stored DIIS equations/Fock matrices (same as ``DIISMaxEq``, default ``5``).
    """
    bfac: float | None = None
    """
    Bias factor in favor of the lowest-energy DIIS vector (same as ``DIISBfac``, default ``1.05``).
    """
    maxc: float | None = None
    """Maximum allowed DIIS coefficient magnitude (same as ``DIISMaxC``, default ``10.0``)."""


class Shift(SubBlock):
    """Sub-block ``shift ... end`` of the `%scf` block (LeanSCF level shifting)."""

    shift: float | None = None
    """
    Shift (in Eh) applied to the virtual orbital block during stabilization (same as ``LevelShift``,
    default ``0.25``).
    """
    erroff: float | None = None
    """
    DIIS-error threshold below which level shifting is turned off (same as ``ShiftErr``, default
    ``0.001``).
    """


class Damp(SubBlock):
    """Sub-block ``damp ... end`` of the `%scf` block (LeanSCF damping)."""

    fac: float | None = None
    """
    Fraction of the old density mixed into the new density (same as ``DampFac``, default ``0.7``).
    """
    erroff: float | None = None
    """
    DIIS-error threshold below which damping is turned off (same as ``DampErr``, default ``0.1``).
    """
    min: float | None = None
    """
    Minimum allowed damping factor for algorithms that adjust the damping factor (same as
    ``DampMin``, default ``0.0``).
    """
    max: float | None = None
    """
    Maximum allowed damping factor for algorithms that adjust the damping factor (same as
    ``DampMax``, default ``0.98``).
    """


class SOSCF(SubBlock):
    """Sub-block ``soscf ... end`` of the `%scf` block (LeanSCF SOSCF settings)."""

    start: float | None = None
    """
    Gradient/DIIS-error threshold for starting SOSCF (same as ``SOSCFStart``, default ``0.0033``).
    """
    maxit: int | None = None
    """Latest iteration at which SOSCF may start (same as ``SOSCFMaxIt``, default ``150``)."""


class Trah(SubBlock):
    """Sub-block ``trah ... end`` of the `%scf` block (TRAH-SCF settings)."""

    maxred: int | None = None
    """
    Maximum number of Davidson microiterations / maximum reduced-space dimension (default ``24``).
    """
    maxrej: int | None = None
    """Maximum number of rejected macro steps (alias – ``MaxReject``)."""
    nstart: int | None = None
    """Number of Davidson start vectors. At least two are recommended (default ``2``)."""
    tolfacmicro: float | None = None
    """
    Microiteration convergence factor; target is approximately ``TolFacMicro * ||G||`` (default
    ``0.1``).
    """
    mintolmicro: float | None = None
    """Minimum accuracy of the microiterations (default ``1e-2``)."""
    quadregionstart: float | None = None
    """Start Newton-Raphson behavior when ``||G||`` is below this value (default ``1e-4``)."""
    tradius: float | None = None
    """Initial trust radius (default ``0.4``)."""
    hessroot: int | None = None
    """Augmented-Hessian root to follow."""
    alphamin: float | None = None
    """Lower bound of the gradient-scaling parameter (default ``0.1``)."""
    alphamax: float | None = None
    """Upper bound of the gradient-scaling parameter (default ``1000.0``)."""
    qcalg: Literal["ah", "nr"] | None = None
    """
    Quadratic-convergence algorithm. Options are ``ah`` – augmented Hessian; ``nr`` – Newton-Raphson
    (default ``ah``).
    """
    steplenalg: Literal["bisection", "brent"] | None = None
    """Trust-step length algorithm, ``Bisection`` or ``Brent``."""
    randomize: bool | None = None
    """Adds white noise to Davidson start vectors (default ``true``)."""
    pseudorand: bool | None = None
    """Uses pseudo-random numbers for reproducibility (default ``false``)."""
    maxnoise: float | None = None
    """Maximum random-number magnitude (default ``1e-2``)."""
    trahx: bool | None = None
    """Uses COSX-like machinery in the TRAH microiterations when applicable."""
    orbupdate: Literal["taylor", "cayley"] | None = None
    """Orbital update algorithm, ``Taylor`` or ``Cayley`` (default ``taylor``)."""
    inactivemos: Literal["canonical", "notset"] | None = None
    """Treatment of inactive MOs, ``Canonical`` or ``NotSet`` (default ``canonical``)."""
    precond: Literal["diag", "full", "none"] | None = None
    """
    Preconditioner type, ``Diag``, ``Full`` or ``None``. ``Full`` uses the exact Hessian for a
    subset of important MO pairs (requires RI and an auxiliary ``/C`` basis, default ``diag``).
    """
    preconmaxred: int | None = None
    """Maximum dimension of the full Hessian used for preconditioning (default ``250``)."""
    startiter: int | None = None
    """Force-start iteration (same as ``AutoTRAHForceStartIter``)."""
    startgrad: float | None = None
    """Force-start gradient threshold (same as ``TRAHStart``)."""


class Stab(SubBlock):
    """
    Sub-block ``stab ... end`` of the `%scf` block (SCF stability analysis). Alternative to the
    ``Stab*`` options of `BlockScf`.
    """

    restartuhfifunstable: bool | None = None
    """Restart the UHF-SCF if unstable."""
    nroots: int | None = None
    """Number of eigenpairs sought (default = ``3``)."""
    maxdim: int | None = None
    """Davidson expansion space = MaxDim * NRoots (default = ``3``)."""
    maxiter: int | None = None
    """Maximum number of Davidson iterations (default = ``100``)."""
    nguess: int | None = None
    """Size of initial guess matrix – 4096 x 4096 (default = ``4096``)."""
    dtol: float | None = None
    """Convergence criterion from iteration to iteration (default = ``0.0001``)."""
    rtol: float | None = None
    """Convergence criterion max residual norm (default = ``0.0001``)."""
    stablambda: float | None = None
    """Mixing parameter (default = ``+0.5``). Written as ``lambda`` to the ORCA input."""
    orbwin: NumList | None = None
    """
    Defines the donor/acceptor spaces, 4 parameters for RHF, 8 parameters for UHF (4 alpha, 4
    beta) orbital window, -1 refers to automatic determination.
    """
    ewin: NumList | None = None
    """Lower and upper cutoff in Eh for automatic freezing (default = ``-5.0, 5.0``)."""

    @classmethod
    def from_dict(cls, entries: dict[str, Any]) -> "Stab":
        """
        Parameters
        ----------
        entries : dict[str | Any]
        """
        if "orbwin" in entries and entries["orbwin"] is not None:
            entries["orbwin"] = NumList(entries["orbwin"])
        if "ewin" in entries and entries["ewin"] is not None:
            entries["ewin"] = NumList(entries["ewin"])

            # Filter fields as before
        filtered_data = {k: v for k, v in entries.items() if k in cls.model_fields.keys()}
        return cls.model_validate(filtered_data)

    @field_validator("orbwin", "ewin", mode="before")
    @classmethod
    def list_validator(cls, inp: list[int] | list[float] | None) -> NumList | None:
        """
        Parameters
        ----------
        inp : list[int] | list[float] | None
        """
        if inp is None:
            return None
        return NumList(inp)

    def __str__(self) -> str:
        s = " ".join(
            f"{str(key)} {str(value)}" for key, value in self.__dict__.items() if value is not None
        )
        s = s.replace("stablambda", "lambda")
        return s + " end"


class Rotate(BaseModel):
    """
    Class to model `rotate` attribute for `BlockScf`

    Attributes
    ------------
    rotate: list[list[int | float]]
        One or several rotations; a single rotation is a flat list
    """

    rotate: list[list[int | float]]

    @field_validator("rotate", mode="before")
    @classmethod
    def wrap_single(cls, v: Any) -> Any:
        """
        Parameters
        ----------
        v : Any
            A single rotation as a flat list, or a list of rotations.
        """
        if isinstance(v, list) and not (v and isinstance(v[0], list)):
            return [v]
        return v

    @field_validator("rotate")
    @classmethod
    def validate_rotate(cls, v: list[list[int | float]]) -> list[list[int | float]]:
        """
        Parameters
        ----------
        v : list[list[int | float]]
        """
        for rot in v:
            # > Check valid lengths (2, 3, or 5 elements)
            if len(rot) not in (2, 3, 5):
                raise ValueError("Rotate must have either 2, 3, or 5 elements")

            # > For all formats, first two elements must be integers
            if not isinstance(rot[0], int):
                raise ValueError("First element must be an integer")
            if not isinstance(rot[1], int):
                raise ValueError("Second element must be an integer")

            # > If we have at least 3 elements, third must be of type float
            if len(rot) >= 3 and not isinstance(rot[2], float):
                raise ValueError("Third element must be a float")

            # > If we have 5 elements, fourth and fifth must be integers
            if len(rot) == 5:
                if not isinstance(rot[3], int):
                    raise ValueError("Fourth element must be an integer")
                if not isinstance(rot[4], int):
                    raise ValueError("Fifth element must be an integer")

        return v

    def __str__(self) -> str:
        return " ".join("{" + ", ".join(str(x) for x in rot) + "}" for rot in self.rotate) + " end"


class AvasSystem(SubBlock):
    """
    Sub-block ``system ... end`` inside the ``avas`` sub-block of the `%scf` block. Defines the
    target atomic orbitals of one AVAS system.
    """

    norb: int | None = None
    """Number of active orbitals. If given together with ``NEl``, the AVAS ``Tol`` is ignored."""
    nel: int | None = None
    """Number of active electrons. If given together with ``NOrb``, the AVAS ``Tol`` is ignored."""
    shell: NumList | None = None
    """Principal quantum numbers of the target shells (one entry per target function)."""
    l: NumList | None = None  # noqa: E741
    """Angular momenta of the target shells (one entry per target function)."""
    m_l: NumList | None = None
    """Magnetic quantum numbers m_l of the target functions."""
    center: NumList | None = None
    """Atom indices (counting from 0) on which the target functions are centered."""
    type: list[str] | None = None
    """Types of the target functions, e.g. ``["pz", "pz"]`` or ``["d"]``."""

    @field_validator("shell", "l", "m_l", "center", mode="before")
    @classmethod
    def list_validator(cls, inp: list[int] | NumList) -> NumList:
        """
        Parameters
        ----------
        inp : list[int] | NumList
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp

    def __str__(self) -> str:
        parts = []
        for key, value in self.__dict__.items():
            if value is None:
                continue
            if isinstance(value, list):
                value = ", ".join(str(v) for v in value)
            parts.append(f"{key} {value}")
        return "system " + " ".join(parts) + " end"


class Avas(BaseModel):
    """
    Sub-block ``avas ... end`` of the `%scf` block. Generates starting orbitals with the Atomic
    Valence Active Space (AVAS) procedure for a CASSCF calculation.
    """

    tol: float | None = None
    """Singular-value threshold for selecting active orbitals (default ``0.4``)."""
    system: list[AvasSystem] | None = None
    """
    Target systems. AVAS start MO generation is done for every system independently and all MOs
    are re-orthonormalized at the end.
    """

    def __str__(self) -> str:
        parts = []
        if self.tol is not None:
            parts.append(f"tol {self.tol}")
        if self.system is not None:
            parts.extend(str(system) for system in self.system)
        return " ".join(parts) + " end"


class RohfRef(BaseModel):
    """
    Models the value of ``ROHF_Ref`` in `BlockScf`, written as ``{1 1 -1 -1} end``: the CSF to be
    converged to in a ``User_CSF`` CSF-ROHF calculation.
    """

    ref: list[int]
    """
    Occupation/coupling of the open-shell orbitals – ``1``/``-1`` for open-shell orbitals coupled
    parallel/antiparallel, ``2`` for a doubly occupied and ``0`` for a virtual orbital.
    """

    def __str__(self) -> str:
        return "{" + " ".join(str(val) for val in self.ref) + "} end"


class BlockScf(BlockABC):
    """
    Class to model %scf block in ORCA.

    Controls the self-consistent field (SCF) procedure, e.g. the wave function type and
    convergence settings.
    """

    _name: str = "scf"
    hftyp: Literal["rhf", "uhf", "rohf", "casscf", "rks", "uks", "roks"] | None = None
    """
    Type of the wavefunction. Options are ``rhf``/``rks`` – spin-restricted closed shell; ``uhf``/
    ``uks`` – spin-unrestricted; ``rohf``/``roks`` – restricted open shell; ``casscf`` – complete
    active space SCF. Default based on the multiplicity.
    """
    maxiter: int | None = None
    """Maximum number of SCF iterations (default ``125``)."""
    scfmode: Literal["direct", "semidirect", "conventional"] | None = None
    """
    Integral handling. ``direct`` – recompute all two-electron integrals in each iteration
    (default); ``conventional`` – store integrals above a threshold on disk.
    """
    directresetfreq: int | None = None
    """
    Number of incremental Fock matrix builds after which a full Fock matrix build is performed in
    a ``Direct`` SCF.
    """
    maxdisk: int | None = None
    """Maximum amount of disk (in MB) for the two-electron integral files (``Conventional``)."""
    maxintmem: int | None = None
    """Maximum amount of RAM (in MB) for two-electron integrals (``Conventional``)."""
    keepints: bool | None = None
    """Keep integrals on disk."""
    readints: bool | None = None
    """Read integrals from disk."""
    intname: InputFilePath | None = None
    """Name of the integral files without extension (used together with ``ReadInts``)."""
    keepdensity: bool | None = None
    keepfock: bool | None = None
    fracocc: bool | None = None
    """
    Enables automatic fractional occupations for degenerate UHF/UKS orbitals (default ``false``).
    """
    smeartemp: float | None = None
    """Electronic smearing temperature in Kelvin. Zero disables smearing (default ``0.0``)."""
    smeartempmax: float | None = None
    smeartempmin: float | None = None
    """Minimum smearing temperature used when annealing is active (default ``0.0``)."""
    doannealing: bool | None = None
    """Enables cooling of the electronic temperature during the SCF (default ``false``)."""
    annealthresh: float | None = None
    """Energy threshold for beginning the cooling process (default ``1.0``)."""
    reduceethresh: bool | None = None
    """Reduces the cooling threshold during the SCF (default ``false``)."""
    lscfalpha: NumList | None = None
    """
    Alpha-orbital intervals to freeze in the Local SCF method, e.g. ``0,1,4,4,10,12`` freezes
    orbitals 0-1, 4 and 10-12 (up to five intervals).
    """
    lscfbeta: NumList | None = None
    """Beta-orbital intervals to freeze in the Local SCF method, e.g. ``0,3,5,5``."""
    dryrun: bool | None = None
    """Perform a dry run to estimate the memory requirements of the job."""
    calcguessen: bool | None = None
    keepall4intsinmem: bool | None = None
    guess: Literal["hcore", "hueckel", "patom", "pmodel", "moread"] | None = None
    """
    Initial guess. Options are ``hcore`` – one-electron matrix guess; ``hueckel`` – extended Hückel
    guess; ``patom`` – polarized atomic density guess; ``pmodel`` – model potential guess;
    ``moread`` – restart using orbitals from a previous calculation.
    """
    guessmode: Literal["fmatrix", "cmatrix"] | None = None
    """
    Projection of the guess orbitals onto the actual basis. Options are ``fmatrix`` – Fock matrix
    projection; ``cmatrix`` – corresponding orbital projection.
    """
    autostart: bool | None = None
    """Try to use orbitals from an existing GBW file with the same name (default ``true``)."""
    convcheck: Literal["allchecks", "sloppycheck", "energycheck", "gradientcheck"] | None = None
    convcheckmode: int | None = None
    """
    Which convergence criteria are required. ``0`` – all criteria have to be satisfied; ``1`` – one
    criterion is enough; ``2`` – check the change in total energy and in the one-electron energy
    (default).
    """
    convforced: bool | None = None
    """
    Prevent post-SCF calculations on non-converged wavefunctions. Default depends on the method
    (true for post-HF, excited-state and broken-symmetry calculations).
    """
    tole: float | None = None
    """Energy change between iterations (default ``1e-6``)."""
    tolrmsp: float | None = None
    """RMS density change (default ``1e-6``)."""
    tolmaxp: float | None = None
    """Maximum density change (default ``1e-5``)."""
    tolx: float | None = None
    """Maximum orbital-rotation threshold (default ``5e-5``)."""
    tolg: float | None = None
    """Orbital-gradient threshold (default ``5e-5``)."""
    tolerr: float | None = None
    """DIIS error threshold (default ``1e-6``)."""
    z_tol: float | None = None
    """Convergence tolerance of the CP-SCF (Z-vector) equations; set by the convergence presets."""
    convergence: (
        Literal[
            "sloppy",
            "loose",
            "normal",
            "medium",
            "strong",
            "tight",
            "verytight",
            "extratight",
            "extreme",
            "scfconv6",
            "scfconv7",
            "scfconv8",
            "scfconv9",
            "scfconv10",
            "scfconv11",
            "scfconv12",
        ]
        | None
    ) = None
    """
    Compound convergence setting, equivalent to the ``!<Name>SCF`` simple keywords. ``scfconv<n>``
    sets ``TolE`` = 10^-n and most other tolerances.
    """
    sthresh: float | None = None
    """
    Threshold below which an eigenvalue of the overlap matrix is considered zero (linear dependence,
    default ``1e-7``).
    """
    diffsthresh: float | None = None
    """
    If the smallest overlap eigenvalue is below this value, ``Thresh`` and ``TCut`` are tightened to
    at least ``1e-12`` and ``1e-13``. ``-1`` turns this off (default ``1e-6``).
    """
    eda: bool | None = None
    cnvsmartscf: bool | None = None
    """Enables the SmartSCF driver (default ``false``)."""
    cnvdamp: bool | None = None
    """Enables static damping (default ``true``)."""
    cnvtrah: bool | None = None
    cnvnrscf: bool | None = None
    """LeanSCF solver-selection flag for Newton-Raphson SCF (not inherited by SmartSCF)."""
    nrscfstart: float | None = None
    """LeanSCF threshold for starting Newton-Raphson SCF (not inherited by SmartSCF)."""
    scflambda: float | None = None
    lambdamin: float | None = None
    lambdamax: float | None = None
    dampfac: float | None = None
    """Fraction of the old density mixed into the new density (default ``0.7``)."""
    dampmin: float | None = None
    """
    Minimum allowed damping factor for algorithms that adjust the damping factor (default ``0.0``).
    """
    dampmax: float | None = None
    """
    Maximum allowed damping factor for algorithms that adjust the damping factor (default ``0.98``).
    """
    damperr: float | None = None
    """DIIS-error threshold below which damping is turned off (default ``0.1``)."""
    cnvshift: bool | None = None
    """Enables level shifting (default ``true``)."""
    lshift: float | None = None
    """
    Shift (in Eh) applied to the virtual orbital block during stabilization (default ``0.25``).
    """
    levelshift: float | None = None
    """
    Shift (in Eh) applied to the virtual orbital block during stabilization (default ``0.25``).
    """
    shifterr: float | None = None
    """DIIS-error threshold below which level shifting is turned off (default ``0.001``)."""
    mingap: float | None = None
    minallowedgap: float | None = None
    scfminallowedgap: float | None = None
    """
    Minimum allowed HOMO-LUMO gap (in Eh) before conservative fallback behavior is triggered
    (default ``0.1``).
    """
    cnvdiis: bool | None = None
    """Enables AO-DIIS (default ``true``)."""
    diisstart: float | None = None
    """DIIS-error threshold for starting DIIS (default ``0.2``)."""
    diismaxc: float | None = None
    """Maximum allowed DIIS coefficient magnitude (default ``10.0``)."""
    diisbfac: float | None = None
    """Bias factor in favor of the lowest-energy DIIS vector (default ``1.05``)."""
    diismaxit: int | None = None
    """
    Latest iteration at which DIIS is started even if ``DIISStart`` was not reached (default
    ``12``).
    """
    diismaxeq: int | None = None
    """
    Maximum number of stored DIIS equations/Fock matrices used by ordinary DIIS (default ``5``).
    """
    diisadaptive: bool | None = None
    """Enables adaptive DIIS selection when requested (default ``false``)."""
    cnvkdiis: bool | None = None
    """Enables MO-DIIS/KDIIS (rotation-angle DIIS)."""
    kdiistransformation: Literal["kollmar", "cayley", "fullexp"] | None = None
    """Orbital-update transformation of MO-DIIS/KDIIS (``! KDIIS`` sets ``Cayley``)."""
    cnvsoscf: bool | None = None
    """Enables SOSCF availability (default ``true``)."""
    autososcf: bool | None = None
    """Allows LeanSCF to start SOSCF automatically when appropriate (default ``true``)."""
    soscfstart: float | None = None
    """Gradient/DIIS-error threshold for starting SOSCF (default ``0.0033``)."""
    soscfmaxit: int | None = None
    """Latest iteration at which SOSCF may start (default ``150``)."""
    soscfmaxstep: float | None = None
    """Maximum SOSCF orbital step (default ``0.2``)."""
    soscfconvfactor: float | None = None
    """
    Factor to multiply convergence criteria (e.g., 100 loosens by 2 orders of magnitude, default
    ``1``).
    """
    robustsoscf: bool | None = None
    """Enables robust positive-definite safeguards (default ``true``)."""
    soscfconstrainedhessup: Literal["lsr1", "lbfgs", "lpowell", "lbofill"] | int | None = None
    """
    Hessian update for the constrained minimization of freeze-and-release SOSCF. Options are
    ``lsr1`` – Limited-memory symmetric rank-1 update; ``lbfgs`` – Limited-memory
    Broyden-Fletcher-Goldfarb-Shanno update; ``lpowell`` – Limited-memory Powell update; ``lbofill``
    – Limited-memory Bofill update (combines L-SR1 and L-Powell, default ``lbfgs``).
    """
    deltascffromgs: bool | None = None
    """
    Start DeltaSCF from an input converged ground state solution or assume it is an excited state
    solution (default ``true``).
    """
    soscfhessup: Literal["lbfgs", "lsr1", "lpowell", "lbofill"] | None = None
    """
    Hessian-update formula (default ``lbfgs``, ``lsr1`` for DeltaSCF). Options are ``lsr1`` –
    Limited-memory symmetric rank-1 update; ``lbfgs`` – Limited-memory
    Broyden-Fletcher-Goldfarb-Shanno update; ``lpowell`` – Limited-memory Powell update;
    ``lbofill`` – Limited-memory Bofill update (combines L-SR1 and L-Powell).
    """
    soscfblockdiag: bool | None = None
    """
    Uses block-diagonal preconditioning/startup where applicable, i.e. diagonalizes the occupied
    and virtual orbital blocks of the Fock matrix at the start (default ``true``, ``false`` for
    DeltaSCF).
    """
    soscfconstraints: bool | None = None
    """Activate freeze-and-release SOSCF (default ``false``)."""
    alphaconstr: NumList | None = None
    """
    Manually set constrained orbitals for freeze-and-release SOSCF in the alpha spin channel. This
    overrides the automatic constraint detection algorithm based on the excitation. Options:
    ``0,1``: Constrain HOMO (0) and LUMO (1); ``-i,j``: Constrain HOMO-i (-i) and LUMO+j-1 (j).
    """
    betaconstr: NumList | None = None
    """
    Manually set constrained orbitals for freeze-and-release SOSCF in the beta spin channel. This
    overrides the automatic constraint detection algorithm based on the excitation. Options:
    ``0,1``: Constrain HOMO (0) and LUMO (1); ``-i,j``: Constrain HOMO-i (-i) and LUMO+j-1 (j).
    """
    soscfconstrainedmaxstep: float | None = None
    """Maximum step size for the constrained minimization (default ``0.2``)."""
    soscfwriteconstrainedgbw: bool | None = None
    """Write a GBW file for the constrained solution (default ``true``)."""
    soscfonlyconstrainedopt: bool | None = None
    soscfgmf: bool | None = None
    """Use generalized mode following (default ``false``)."""
    soscfdavidsonmaxit: int | None = None
    """Maximum number of Davidson iterations (default ``100``)."""
    soscfdavidsontolr: float | None = None
    """
    Davidson convergence tolerance for max component of each residual vector (default ``0.01``).
    """
    soscfdavidsonmaxred: int | None = None
    """Davidson max size of Krylov subspace per target eigenvector (default ``20``)."""
    soscfdavidsonfdmode: Literal["forward", "central"] | None = None
    """
    Davidson finite difference stencil to use. Options are ``forward`` – One displaced gradient
    evaluation (linear accuracy, default); ``central`` – Two displaced gradient evaluations
    (quadratic accuracy).
    """
    soscfdavidsonfdstep: float | None = None
    """Davidson finite difference step size (default ``0.001``)."""
    soscfspo: int | None = None
    """GMF optional user-defined target saddle point order."""
    soscfspoest: Literal["auto", "excitation", "hdiag", "davidson"] | None = None
    """
    GMF target saddle point order estimate. Options are ``auto`` – Let the algorithm decide
    (default); ``excitation`` – Use the excitation configuration; ``hdiag`` – Use diagonal Hessian
    approximation (only different from ``Excitation`` if freeze-and-release is used); ``davidson`` –
    Use number of negative eigenvalues in first Davidson run.
    """
    soscfupdatespoest: bool | None = None
    """
    GMF only – Update the SPO with the number of negative eigenvalues of the first Davidson (default
    ``true``).
    """
    soscfspoestntrial: int | None = None
    """How many eigenvectors of the Hessian to target more for the SPO (default ``3``)."""
    soscfupdatespothresh: float | None = None
    """
    Only eigenvalues below this threshold are considered negative enough for the SPO (default
    ``-1`` eV).
    """
    soscfprecondtype: Literal["orbitalenergydiff", "davidsonupdate", "gradientexpansion"] | None = (
        None
    )
    """
    SOSCF preconditioner to use. Options are ``orbitalenergydiff`` – Regular preconditioner based on
    the orbital energy (default); ``davidsonupdate`` – ``OrbitalEnergyDiff`` preconditioner, but the
    smallest elements (number given by ``SOSCFSPOEstNTrial``) are updated with the eigenvalues of
    one finite difference Davidson run at the start; ``gradientexpansion`` – GMF only – Mixes
    preconditioner with a gradient expansion (ratio given by ``SOSCFPrecondGamma``). This tends to
    force the preconditioner to be positive-definite.
    """
    soscfprecondgamma: float | None = None
    """Mixing factor for ``GradientExpansion`` (default ``0.25``)."""
    autotrah: bool | None = None
    """Enables automatic TRAH fallback (default ``true``)."""
    autotrahtol: float | None = None
    """Log-slope criterion for insufficient gradient decrease (default ``1.125``)."""
    autotrahiter: int | None = None
    """First iteration at which AutoTRAH monitoring may trigger (default ``50``)."""
    autotrahninter: int | None = None
    """Number of iterations used for the convergence-rate fit (default ``10``)."""
    autotrahforcestartiter: int | None = None
    """Iteration at which TRAH is force-started (default ``10000``)."""
    trahstart: float | None = None
    """Gradient threshold for AutoTRAH start (alias – ``StartGrad``, default ``1e-16``)."""
    firstinternal: int | None = None
    """
    First internal MO of the active MO window optimized by TRAH. All other orbitals are kept from
    the initial guess.
    """
    lastvirtual: int | None = None
    """
    Last virtual MO of the active MO window optimized by TRAH. All other orbitals are kept from the
    initial guess.
    """
    # > SmartSCF
    smartdiis: bool | None = None
    """
    Global permission flag for the SmartSCF first-order DIIS family. If it is false, both
    ``SmartAODIIS`` and ``SmartMODIIS`` are disabled irrespective of their individual values
    (default ``true``).
    """
    smartaodiis: bool | None = None
    """Enables AO-Fock/commutator DIIS when ``SmartDIIS=true`` (default ``true``)."""
    smartmodiis: bool | None = None
    """Enables orbital-rotation MO-DIIS/KDIIS when ``SmartDIIS=true`` (default ``true``)."""
    smartbfgs: bool | None = None
    """
    Enables the SmartSCF BFGS/SOSCF layer. Explicit AH or NR mode disables BFGS during the option
    transfer even if this flag is true (default ``true``).
    """
    smartbdiis: bool | None = None
    """
    Enables DIIS acceleration of BFGS/SOSCF steps. It is effective only when BFGS itself is active
    (default ``true``).
    """
    smartsecondordermode: (
        int
        | Literal[
            "off",
            "none",
            "no",
            "smartsooff",
            "auto",
            "smartsoauto",
            "ah",
            "smartsoah",
            "smartsotrah",
            "nr",
            "nrscf",
            "smartsonr",
            "smartsonrscf",
        ]
        | None
    ) = None
    """
    Selects the SmartSCF second-order solver. Options are ``0``/``off``/``none``/``no``/
    ``smartsooff`` – no second-order solver (default); ``1``/``auto``/``smartsoauto`` – automatic AH
    fallback (experimental); ``2``/``ah``/``smartsoah``/``smartsotrah`` – explicit AH finalizer;
    ``3``/``nr``/``nrscf``/``smartsonr``/``smartsonrscf`` – explicit NR finalizer.
    """
    smartdiismaxeq: int | None = None
    """
    Maximum number of AO-DIIS equations used in one extrapolation. The internal stored history is
    allocated as twice this value (default ``15``).
    """
    smartdiisbfac: float | None = None
    """
    Bias factor in favor of the lowest-energy Pulay vector. This is an alias for the common
    low-level ``DIISBfac`` field; it is not stored separately for SmartSCF (default ``1.05``).
    """
    smartdiismaxc: float | None = None
    """
    Maximum allowed Pulay coefficient magnitude. This is an alias for the common low-level
    ``DIISMaxC`` field and is also used as the MO-DIIS maximum coefficient (default ``10.0``).
    """
    smartmax1stordercoeff: float | None = None
    """
    Maximum first-order occupied-virtual coefficient used by the automatic level-shift safeguards in
    opening and MO-DIIS steps (default ``0.1``).
    """
    smartmonitor: bool | None = None
    """
    Enables SmartSCF convergence monitoring, policy changes and status diagnostics (default
    ``true``).
    """
    smartresetfreq: int | None = None
    """
    Frequency of full Fock rebuilds in an incremental/direct sequence. A value of ``1`` disables
    incremental updating and requests a full build every cycle. Values below ``1`` are reset to
    ``1`` (default ``25``).
    """
    smartconvcheckmode: Literal["all", "energy", "gradient", "sloppy"] | None = None
    """
    Selects the SmartSCF convergence criteria (thresholds ``TolE``, ``TolErr`` and ``TolG``).
    Options: ``all``: energy change, AO-DIIS error and orbital gradient; ``energy``: energy change
    only; ``gradient``: orbital gradient only (default); ``sloppy``: energy change and orbital
    gradient.
    """
    smartmodiismaxeq: int | None = None
    """Maximum MO-DIIS history length (default ``6``)."""
    smartmodiismineq: int | None = None
    """Minimum number of vectors before ordinary MO-DIIS extrapolation (default ``3``)."""
    smartmodiisstartiter: int | None = None
    """Earliest macroiteration at which MO-DIIS may start (default ``3``)."""
    smartmodiiscollect: float | None = None
    """
    Begin collecting MO-DIIS vectors when either the DIIS-error or orbital-gradient trigger enters
    this region (default ``3.33e-2``).
    """
    smartmodiisstart: float | None = None
    """
    Allow MO-DIIS proposals when either the DIIS-error or orbital-gradient trigger enters this
    region (default ``1.0e-2``).
    """
    smartmodiissemicanon: bool | None = None
    """
    Establish a semicanonical startup gauge for the common-reference rotation coordinates (default
    ``true``).
    """
    smartmodiisadaptive: bool | None = None
    """
    Enables adaptive removal of unproductive or nearly dependent Pulay vectors (default ``true``).
    """
    smartbfgscollect: float | None = None
    """
    Orbital-gradient threshold for collecting BFGS secant information. The transferred DIIS-error
    collection threshold is three times this value (default ``3.33e-3``).
    """
    smartbfgsstart: float | None = None
    """
    Value transferred to both the BFGS gradient and DIIS-error launch thresholds (alias –
    ``SmartSOSCFStart``, default ``1.0e-4``).
    """
    smartsubmatrixbfgs: bool | None = None
    """
    Initializes the BFGS inverse-Hessian model from an explicit active occupied-virtual Hessian
    submatrix when the required RI infrastructure is available (default ``true``).
    """
    smartsubmatrixnocc: int | None = None
    """Maximum number of occupied orbitals in the active-submatrix window (default ``20``)."""
    smartsubmatrixnvirt: int | None = None
    """Maximum number of virtual orbitals in the active-submatrix window (default ``50``)."""
    smartmaxbfgslinesearches: int | None = None
    """Maximum number of BFGS escape/troubleshooting line searches (default ``3``)."""
    smartcampking: bool | None = None
    """Enables the Camp-King troubleshooting step (default ``true``)."""
    smartsostart: float | None = None
    """
    Value transferred to both the DIIS-error and gradient launch thresholds for AH/NR (default
    ``5.0e-4``).
    """
    smarttrustradius: float | None = None
    """Initial trust radius for AH/NR trial steps (default ``5.0e-3``)."""
    smartmaxsosteps: int | None = None
    """
    Maximum number of unproductive second-order macrosteps before the finalizer is abandoned
    (default ``3``).
    """
    smartsubmatrixso: bool | None = None
    """Enables active-submatrix startup and preconditioning for AH/NR (default ``true``)."""
    smarthandover: bool | None = None
    """
    Start with LeanSCF and enter SmartSCF when the handover criterion is satisfied (alias –
    ``Lean2Smart``, default ``false``).
    """
    smarthandoverthresh: float | None = None
    """
    Handover threshold. The LeanSCF DIIS error or SOSCF maximum orbital gradient may satisfy it
    (alias: ``Lean2SmartThresh``, default ``3.33e-2``).
    """
    # > Stability analysis
    stabperform: bool | None = None
    """Activate/deactivate the SCF stability analysis."""
    stabrestartuhfifunstable: bool | None = None
    """Restart the UHF-SCF if unstable."""
    stabnroots: int | None = None
    """Number of eigenpairs sought (default = ``3``)."""
    stabmaxdim: int | None = None
    """Davidson expansion space = MaxDim * NRoots (default = ``3``)."""
    stabmaxiter: int | None = None
    """Maximum number of Davidson iterations (default = ``100``)."""
    stabmaxretries: int | None = None
    stabskip2ndstab: bool | None = None
    stabnguess: int | None = None
    """Size of initial guess matrix – 4096 x 4096 (default = ``4096``)."""
    stabdtol: float | None = None
    """Convergence criterion from iteration to iteration (default = ``0.0001``)."""
    stabrtol: float | None = None
    """Convergence criterion max residual norm (default = ``0.0001``)."""
    stabotol: float | None = None
    stablambda: float | None = None
    """Mixing parameter (default = ``+0.5``)."""
    stabewin: NumList | None = None
    """Lower and upper cutoff in Eh for automatic freezing (default = ``-5.0, 5.0``)."""
    thresh: float | None = None
    """
    Threshold (in Eh) for neglecting two-electron integrals and Fock matrix contributions. Depends
    on the chosen convergence tolerance.
    """
    tcut: float | None = None
    """
    Threshold for neglecting primitive integral batches – if the prefactor in the integral is
    smaller than ``TCut``, the batch is skipped.
    """
    bfcut: float | None = None
    """Basis function cutoff threshold; set by the convergence presets."""
    tsize: float | None = None
    tcost: float | None = None
    fmopt: int | None = None
    # > Broken symmetry
    apmethod: int | None = None
    """
    Approximate spin projection method for broken-symmetry calculations. ``0`` – normal BS
    calculation (default); ``1`` – Noodleman; ``2`` – Ruiz; ``3`` – Yamaguchi.
    """
    guessmix: float | None = None
    """
    Angle in degrees by which the alpha LUMO is mixed into the alpha HOMO to break the initial guess
    symmetry (default ``45``).
    """
    finalms: float | None = None
    """
    The desired Ms value of the broken-symmetry determinant (used with ``FlipSpin``). This value
    must be given since the program cannot determine it by itself.
    """
    uhfno: bool | None = None
    """Generate UHF natural orbitals."""
    # > ROHF
    rohf_case: Literal["highspin", "cahf", "sahf", "user_csf", "af_csf"] | None = None
    """
    ROHF treatment. Options are ``highspin`` – all unpaired electrons coupled parallel; ``cahf`` –
    configuration-averaged HF; ``sahf`` – spin-averaged HF; ``user_csf`` – user-defined CSF-ROHF
    (see ``ROHF_Ref``); ``af_csf`` – antiferromagnetically coupled CSF-ROHF (see ``ROHF_AFOrbs``).
    """
    rohf_numop: int | None = None
    """Number of ROHF operators (3, 2, or 1) in the CAHF/SAHF cases."""
    rohf_norb: NumList | None = None
    """
    Number of orbitals in each open shell. Written as ``ROHF_NOrb[1]`` to the ORCA input.
    """
    rohf_nel: NumList | None = None
    """
    Number of electrons in each open shell. Written as ``ROHF_NEl[1]`` to the ORCA input.
    """
    rohf_ref: RohfRef | None = None
    """
    User-specified CSF reference for ``ROHF_Case User_CSF``, e.g. ``[1, 1, -1, -1]`` for a
    2-open-shell antiferromagnetically coupled state.
    """
    rohf_aforbs: NumList | None = None
    """
    Number of orbitals per open shell for ``ROHF_Case AF_CSF``; each open shell couples with
    antiparallel spin to the previous one.
    """
    rohf_mode: int | None = None
    """
    Construction of the ROHF Fock operator. ``0`` – according to Pulay (default); ``1`` – as in the
    GAMESS program; ``2`` – according to Kollmar.
    """
    rohf_restrict: bool | None = None
    """Restrict orbital interchanges and off-diagonal elements (default ``false``)."""
    # > DeltaSCF
    deltascf: bool | None = None
    """Activate the Delta-SCF machinery."""
    domom: bool | None = None
    """Use the maximum overlap method (default ``true``)."""
    keepinitialref: bool | None = None
    """Always keep initial reference – IMOM (default ``true``)."""
    pmom: bool | None = None
    """Use the PMOM metric instead of the regular MOM (default ``false``)."""
    averageocc: bool | None = None
    keeporbitals: bool | None = None
    doreortho: bool | None = None
    usegramschmidt: bool | None = None
    # > xTB
    xtbfod: bool | None = None
    """Enable FOD printout (native xTB)."""
    usextbmixer: bool | None = None
    """Use special SCF settings similar to those in ``xtb`` (native xTB, default ``true``)."""
    moinp: InputFilePath | None = None
    """File containing orbitals used when ``MORead`` is selected."""
    restartfile: InputFilePath | None = None
    cmatinp: InputFilePath | None = None
    ledorb: NumList | None = None
    staborbwin: NumList | None = None
    """
    Defines the donor/acceptor spaces, 4 parameters for RHF, 8 parameters for UHF (4 alpha, 4
    beta) orbital window, -1 refers to automatic determination.
    """
    brokensym: NumList | None = None
    """
    Number of unpaired electrons ``NA,NB`` on sites A and B for a broken-symmetry calculation.
    Site A must be the site with the larger number of unpaired electrons.
    """
    decompositionpath: NumList | None = None
    """
    Number of unpaired electrons ``NA,NB`` on sites A and B for the decomposition of the magnetic
    exchange coupling.
    """
    flipspin: NumList | None = None
    """
    Atoms (counting from 0) on which the spin is flipped after converging the high-spin
    wavefunction to generate a broken-symmetry solution (used with ``FinalMs``).
    """
    alphaconf: NumList | None = None
    """
    Define the occupation of the frontier orbitals in the alpha spin channel. Options are ``0,1`` –
    HOMO→LUMO excitation; ``0,0,1`` – HOMO→LUMO+1 excitation; ``0,1,1`` – HOMO-1→LUMO excitation;
    ``0,2`` – Double HOMO→LUMO excitation (only valid for ``RHF`` and ``AlphaConf``!).
    """
    betaconf: NumList | None = None
    """
    Define the occupation of the frontier orbitals in the beta spin channel. Options are ``0,1`` –
    HOMO→LUMO excitation; ``0,0,1`` – HOMO→LUMO+1 excitation; ``0,1,1`` – HOMO-1→LUMO excitation.
    """
    setalpha: NumList | None = None
    setbeta: NumList | None = None
    removealpha: NumList | None = None
    removebeta: NumList | None = None
    ionizealpha: NumList | None = None
    """Remove electron from specified MOs in alpha spin channel."""
    ionizebeta: NumList | None = None
    """Remove electron from specified MOs in beta spin channel."""
    efield: NumList | None = None
    """Activates dipolar electric field with x, y, z components (in au)."""
    qfield: NumList | None = None
    """Activates quadrupolar electric field with xx, yy, zz, xz, xz, yz components (in au)."""
    fgrad: NumList | None = None
    adip: NumList | None = None
    fermi: NumList | None = None
    aiso: NumList | None = None
    efieldorigin: (
        NumList | Literal["centerofmass", "centerofnuccharge", "centerofnuclearcharge"] | None
    ) = None
    """
    Gauge origin of the electric field. Options are ``centerofmass`` – center of mass;
    ``centerofnuccharge`` – center of nuclear charge; ``<x,y,z>`` – given X,Y,Z coordinates in the
    units chosen for the coordinates (Angstrom/Bohr, default ``0,0,0``).
    """
    diis: DIIS | None = None
    """Sub-block with the LeanSCF AO-DIIS settings."""
    shift: Shift | None = None
    """Sub-block with the LeanSCF level-shift settings."""
    stab: Stab | None = None
    """Sub-block with the SCF stability analysis settings."""
    soscf: SOSCF | None = None
    """Sub-block with the LeanSCF SOSCF settings."""
    damp: Damp | None = None
    """Sub-block with the LeanSCF damping settings."""
    trah: Trah | None = None
    """Sub-block with the TRAH-SCF settings."""
    rotate: Rotate | None = None
    """
    Linearly transform a pair of initial guess MOs – ``[MO1, MO2]`` (swap), ``[MO1, MO2, Angle]`` or
    ``[MO1, MO2, Angle, Operator1, Operator2]``. MOs count from 0, angle in degrees.
    """
    avas: Avas | None = None
    """Sub-block for the AVAS guess of CASSCF active orbitals."""
    ignoreconv: bool | None = None
    """Continue the calculation even if the SCF does not converge (use with care)."""

    @field_validator(
        "staborbwin",
        "stabewin",
        "lscfalpha",
        "lscfbeta",
        "alphaconstr",
        "betaconstr",
        "rohf_norb",
        "rohf_nel",
        "rohf_aforbs",
        "ledorb",
        "brokensym",
        "decompositionpath",
        "flipspin",
        "alphaconf",
        "betaconf",
        "setalpha",
        "setbeta",
        "removealpha",
        "removebeta",
        "ionizealpha",
        "ionizebeta",
        "efield",
        "qfield",
        "fgrad",
        "adip",
        "fermi",
        "aiso",
        "efieldorigin",
        mode="before",
    )
    def intlist_val(
        cls,
        input_list: list[int]
        | list[float]
        | NumList
        | Literal["centerofmass", "centerofnuccharge", "centerofnuclearcharge"],
    ) -> NumList | Literal["centerofmass", "centerofnuccharge", "centerofnuclearcharge"]:
        """
        Parameters
        ----------
        input_list : list[int] | list[float] | NumList | Literal["centerofmass", "centerofnuccharge", "centerofnuclearcharge"]
        """
        if isinstance(input_list, list):
            if any(isinstance(i, float) for i in input_list):
                input_list = [float(i) for i in input_list]
            return NumList(input_list)

        return input_list

    @field_validator("diis", mode="before")
    @classmethod
    def init_diis(cls, val: dict[str, Any] | DIIS) -> DIIS:
        """
        Parameters
        ----------
        val : dict[str | Any] | DIIS
        """
        if isinstance(val, dict):
            return DIIS.from_dict(val)
        else:
            return val

    @field_validator("shift", mode="before")
    @classmethod
    def init_shift(cls, val: dict[str, Any] | Shift) -> Shift:
        """
        Parameters
        ----------
        val : dict[str | Any] | Shift
        """
        if isinstance(val, dict):
            return Shift.from_dict(val)
        else:
            return val

    @field_validator("stab", mode="before")
    @classmethod
    def init_stab(cls, val: dict[str, Any] | Stab) -> Stab:
        """
        Parameters
        ----------
        val : dict[str | Any] | Stab
        """
        if isinstance(val, dict):
            return Stab.from_dict(val)
        else:
            return val

    @field_validator("soscf", mode="before")
    @classmethod
    def init_soscf(cls, val: dict[str, Any] | SOSCF) -> SOSCF:
        """
        Parameters
        ----------
        val : dict[str |Any] | SOSCF
        """
        if isinstance(val, dict):
            return SOSCF.from_dict(val)
        else:
            return val

    @field_validator("trah", mode="before")
    @classmethod
    def init_trah(cls, val: dict[str, Any] | Trah) -> Trah:
        """
        Parameters
        ----------
        val : dict[str | Any] | Trah
        """
        if isinstance(val, dict):
            return Trah.from_dict(val)
        else:
            return val

    @field_validator("rotate", mode="before")
    @classmethod
    def init_rotate(cls, val: list[int | float] | list[list[int | float]] | Rotate) -> Rotate:
        """
        Parameters
        ----------
        val : list[int | float] | list[list[int | float]] | Rotate
        """
        if isinstance(val, list):
            return Rotate(rotate=val)
        else:
            return val

    @field_validator("rohf_ref", mode="before")
    @classmethod
    def init_rohf_ref(cls, val: list[int] | RohfRef) -> RohfRef:
        """
        Parameters
        ----------
        val : list[int] | RohfRef
        """
        if isinstance(val, list):
            return RohfRef(ref=val)
        else:
            return val

    @field_validator("moinp", "restartfile", "cmatinp", "intname", mode="before")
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

    def format_orca(self) -> str:
        """
        Method to convert instance of BlockABC into a formatted string for the ORCA input file.

        Returns
        -------
        str
            Formatted string.
        """
        formatted_string = super().format_orca()
        formatted_string = formatted_string.replace("scflambda", "lambda")
        for key in ("rohf_norb", "rohf_nel"):
            formatted_string = formatted_string.replace(
                f"\n{BLOCK_INDENT}{key} ", f"\n{BLOCK_INDENT}{key}[1] "
            )

        return formatted_string
