from typing import Literal, Self

from pydantic import BaseModel, field_validator, model_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import (
    NESTED_INDENT,
    CaseInsensitiveLiteralModel,
    NumList,
    SubBlock,
    format_option,
)

__all__ = ("BlockMrci", "MrciNewBlock", "MrciRefs", "QdptRel")

MrciCIType = Literal[
    "mrci",
    "mrddci1",
    "mrddci2",
    "mrddci3",
    "mracpf",
    "mracpf2",
    "mracpf2a",
    "mraqcc",
    "mrcepa_r",
    "mrcepa_0",
    "sorci",
    "sorcp",
    "mrmp2",
    "mrmp3",
    "mrmp4",
]
"""Multireference methods available in the `%mrci` block (``CIType``)."""

MrciExcitations = Literal["none", "cis", "cid", "cisd", "ddci1", "ddci2", "ddci3"]
"""Excitation schemes of the `%mrci` block (``Excitations``)."""

MrciExcitationClass = Literal[
    "ss",
    "sa",
    "is",
    "ia",
    "ijss",
    "ijsa",
    "ijab",
    "isss",
    "issa",
    "isab",
    "ssss",
    "sssa",
    "ssab",
]
"""
Excitation classes for ``Flags[class]``: ``s`` stands for any SOMO, ``i``, ``j`` for internal
orbitals and ``a``, ``b`` for external orbitals.
"""


class QdptRel(SubBlock):
    """
    Relativistic sub-block ``rel ... end`` (QDPT driver) shared by the methods connected to the QDPT
    driver (CASSCF, RASCI, MRCI, ROCIS, LFT). In the `%mrci` block, ``soc`` is an older alternative
    name of this sub-block.
    """

    # > SOC/SSC
    dosoc: bool | None = None
    """Include the spin-orbit coupling (SOC) contribution."""
    dossc: bool | None = None
    """Include the spin-spin coupling (SSC) contribution."""
    printlevel: int | None = None
    """Amount of output printed by the QDPT driver."""
    # > Magnetization and susceptibility
    domagnetization: bool | None = None
    """Calculate the magnetization (default ``false``)."""
    dosusceptibility: bool | None = None
    """Calculate the susceptibility (default ``false``)."""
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
    magfieldstep: float | None = None
    """Size of field step for numerical differentiation (default 100 Gauss)."""
    magtemperaturemin: float | None = None
    """Minimum temperature (K) for magnetization."""
    magtemperaturemax: float | None = None
    """Maximum temperature (K) for magnetization."""
    magtemperaturenpoints: int | None = None
    """Number of temperature points for magnetization."""
    magfieldmin: float | None = None
    """Minimum field (Gauss) for magnetization."""
    magfieldmax: float | None = None
    """Maximum field (Gauss) for magnetization."""
    magnpoints: int | None = None
    """Number of field points for magnetization."""
    sustempmin: float | None = None
    """Minimum temperature (K) for susceptibility."""
    sustempmax: float | None = None
    """Maximum temperature (K) for susceptibility."""
    susnpoints: int | None = None
    """Number of temperature points for susceptibility."""
    susstatfieldmin: float | None = None
    """Minimum static field (Gauss) for susceptibility."""
    susstatfieldmax: float | None = None
    """Maximum static field (Gauss) for susceptibility."""
    susstatfieldnpoints: int | None = None
    """Number of static fields for susceptibility."""
    # > Magnetic field perturbation (Zeeman effect)
    domagneticfield: bool | None = None
    """Calculate the splitting of the magnetic levels in an external magnetic field (Zeeman)."""
    magneticfield: bool | None = None
    """
    Calculate the splitting of the magnetic levels in an external magnetic field (spelling used in
    the MRCI chapter, default: ``false``); see ``domagneticfield``.
    """
    magneticfield_printlevel: int | None = None
    """
    Optional printing of the wave function for each magnetic field setting if larger than 0
    (default: ``0``, disabled).
    """
    tprint: float | None = None
    """Threshold to omit small contributions when printing the wave function."""
    temperature: NumList | None = None
    """Temperature(s) in K, e.g. for the magnetic field perturbation or MCD spectra."""
    b: NumList | None = None
    """Strength(s) of the external magnetic field in Gauss (default ``4000``)."""
    # > EPR g-tensor
    dogtensor: bool | None = None
    """Calculate the EPR g-tensor/matrix."""
    gtensor: bool | None = None
    """Calculate the EPR g-tensor (spelling used in the MRCI chapter); see ``dogtensor``."""
    ndoubgtensor: int | None = None
    """
    Number of Kramers doublets to account for in the g-tensor calculation; for every pair a separate
    calculation is performed.
    """
    # > EPR D-tensor (zero-field splitting)
    dodtensor: bool | None = None
    """Calculate the EPR D-tensor/matrix (zero-field splitting)."""
    dtensor: bool | None = None
    """
    Calculate the EPR D-tensor (spelling used in the MRCI chapter); see ``dodtensor``.
    """
    # > EPR A-tensor (hyperfine coupling)
    doamatrix: bool | None = None
    """Calculate the EPR A-tensor/matrix (hyperfine coupling); presently only in CASSCF and LFT."""
    amatrixnuc: NumList | None = None
    """Indices of the nuclei for which the A-matrix is calculated."""
    # > Sum over states
    dosos: bool | None = None
    """
    Calculate 2nd-order sum-over-states g- and A-tensors/matrices; presently only in CASSCF and
    MRCI.
    """
    istates: NumList | None = None
    """States of an excited state multiplet for which the ZFS is calculated."""
    # > Magnetic relaxation
    domagrelax: bool | None = None
    """Store the data from the QDPT driver needed for magrelax; presently only in CASSCF and MRCI."""
    projecthsoc: bool | None = None
    """Project the QDPT ground multiplet (always true)."""
    projectedstates: int | None = None
    """Multiplicity (number of states) of the ground multiplet."""
    # > Optical/X-ray spectroscopies
    domcd: bool | None = None
    """Perform the (X-ray) magnetic circular dichroism (MCD) calculation."""
    ninitstates: int | None = None
    """Number of SOC and SSC states to account for in the MCD calculation, starting from the lowest."""
    npointstheta: int | None = None
    """Number of integration points for the Euler angle θ (MCD)."""
    npointsphi: int | None = None
    """Number of integration points for the Euler angle φ (MCD)."""
    npointspsi: int | None = None
    """Number of integration points for the Euler angle ψ (MCD)."""
    doxessoc: bool | None = None
    """Calculate SOC corrected X-ray emission spectra (XES)."""
    xessoc: bool | None = None
    """
    Calculate SOC corrected X-ray emission spectra (spelling used in the MRCI chapter); see
    ``doxessoc``.
    """
    dorixssoc: bool | None = None
    """Calculate SOC corrected resonant inelastic X-ray scattering (RIXS) spectra."""
    doelastic: bool | None = None
    """Include the elastic scattering terms in the RIXS spectra."""

    @field_validator("temperature", "b", "amatrixnuc", "istates", mode="before")
    @classmethod
    def numlist_from_list(
        cls, inp: int | float | NumList | list[int] | list[float]
    ) -> NumList | int | float:
        """
        Parameters
        ----------
        inp : int | float | NumList | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        if isinstance(inp, int | float) and not isinstance(inp, bool):
            return NumList([inp])
        return inp


class MrciRefs(BaseModel):
    """
    Reference space ``refs ... end`` of a `%mrci` ``NewBlock``. Exactly one of ``cas``, ``ras`` or
    ``configs`` must be given.
    """

    cas: tuple[int, int] | None = None
    """Complete active space – CAS-CI reference with ``(nel, norb)`` electrons and orbitals."""
    ras: tuple[int, int, int, int, int, int] | None = None
    """
    Restricted active space ``RAS(nel: m1 h/ m2 / m3 p)`` given as ``(nel, m1, h, m2, m3, p)`` – nel
    electrons, m1 orbitals in RAS-1, h maximum number of holes in RAS-1, m2 orbitals in RAS-2 (any
    number of electrons or holes), m3 orbitals in RAS-3 and p maximum number of particles in RAS-3.
    """
    configs: list[list[int]] | None = None
    """
    Individually defined configurations given as occupation numbers (2, 1 or 0) of the active
    orbitals. The number of electrons must be the same in all references; the number of active
    orbitals is determined from the number of entries.
    """

    @model_validator(mode="after")
    def check_exactly_one(self) -> Self:
        n_set = sum(x is not None for x in (self.cas, self.ras, self.configs))
        if n_set != 1:
            raise ValueError("Exactly one of 'cas', 'ras' or 'configs' must be given.")
        return self

    def __str__(self) -> str:
        if self.cas is not None:
            s = f"cas({self.cas[0]},{self.cas[1]})"
        elif self.ras is not None:
            nel, m1, h, m2, m3, p = self.ras
            s = f"ras({nel}: {m1} {h}/ {m2} / {m3} {p})"
        else:
            assert self.configs is not None
            s = " ".join("{ " + " ".join(map(str, cfg)) + " }" for cfg in self.configs)
        return s + " end"


class MrciNewBlock(CaseInsensitiveLiteralModel):
    """
    Block of the CI matrix ``NewBlock Multiplicity Irrep ... end`` in the `%mrci` block. Each
    multiplicity (and irrep) defines a block of the CI matrix that is specified separately.
    """

    mult: int
    """Multiplicity of the block."""
    irrep: int | Literal["*"] = "*"
    """Irreducible representation of the block (``*`` – all irreps)."""
    nroots: int | None = None
    """Number of roots to be generated."""
    excitations: MrciExcitations | None = None
    """
    Type of excitations. Options are ``cis`` – CI with single excitations; ``cid`` – CI with double
    excitations; ``cisd`` – CI with single and double excitations; ``ddci1`` – DDCI list with one
    degree of freedom; ``ddci2`` – DDCI list with two degrees of freedom; ``ddci3`` – DDCI list with
    three degrees of freedom; ``none`` – no excitations (e.g. to set them via ``flags``).
    """
    flags: dict[MrciExcitationClass, bool] | None = None
    """
    Turn excitation classes on or off individually (``Flags[class] 0 or 1``). ``s`` stands for any
    SOMO, ``i``, ``j`` for internal orbitals and ``a``, ``b`` for external orbitals. Singles: ``ss``,
    ``sa``, ``is``, ``ia``; doubles: ``ijss``, ``ijsa``, ``ijab``, ``isss``, ``issa``, ``isab``,
    ``ssss``, ``sssa``, ``ssab``. ``Flags`` takes priority over ``Excitations``.
    """
    refs: MrciRefs | None = None
    """Reference space definition."""

    def __str__(self) -> str:
        options = []
        if self.nroots is not None:
            options.append(f"nroots {self.nroots}")
        if self.excitations is not None:
            options.append(f"excitations {self.excitations}")
        if self.flags is not None:
            options += [f"flags[{cls}] {int(on)}" for cls, on in self.flags.items()]
        if self.refs is not None:
            options.append(f"refs {self.refs}")
        lines = [f"{self.mult} {self.irrep}", *(NESTED_INDENT + o for o in options), "end"]
        return "\n".join(lines)


class BlockMrci(BlockABC):
    """
    Class to model %mrci block in ORCA.

    Controls the uncontracted multireference configuration interaction (MR-CI) and perturbation
    theory (MR-PT) methods of the orca_mrci module.
    """

    _name: str = "mrci"

    # > Method selection
    # > `CIType` sets defaults for other variables, so it must be written first.
    citype: MrciCIType | None = None
    """
    Multireference method (default ``mrci``). It selects default values for other variables, so it
    is written at the beginning of the block. Options are ``mrci`` – multireference CI; ``mrddci1``,
    ``mrddci2``, ``mrddci3`` – difference dedicated CI with 1, 2 or 3 degrees of freedom; ``mracpf``
    – average coupled-pair functional; ``mracpf2`` – modified version of ACPF; ``mracpf2a`` – a
    slightly modified version of ACPF-2a; ``mraqcc`` – average quadratic coupled-cluster;
    ``mrcepa_r`` – multireference CEPA due to Ruttink; ``mrcepa_0`` – CEPA-0 approximation;
    ``sorci`` – spectroscopy oriented CI; ``sorcp`` – spectroscopy oriented couplet pair
    approximation; ``mrmp2``, ``mrmp3`` – multireference Møller-Plesset at second/third order;
    ``mrmp4`` – multireference Møller-Plesset at fourth order but keeping only singles and doubles
    relative to the reference configurations.
    """
    # > Orbital selection
    loc: NumList | None = None
    """
    Localize orbitals in the internal (first flag), active (second flag) and external space (third
    flag), e.g. ``0,0,0``.
    """
    useivos: bool | None = None
    """
    Use improved virtual orbitals in the CI. Recommended to turn off for DFT orbitals.
    """
    ewin: NumList | None = None
    """Orbital energy window for the frozen core option ``FC_EWIN``, e.g. ``-40,1000``."""
    moranges: NumList | None = None
    """
    Alternative MO definition – first internal, last internal, first active, last active, first
    virtual and last virtual orbital.
    """
    xasmos: NumList | None = None
    """
    List of XAS donor (core) MOs. Restricts the generated CSFs to those that contain contributions
    from these orbitals; for RIXS and XES they define the intermediate or core ionized states.
    """
    # > Selection thresholds
    tsel: float | None = None
    """
    Selection threshold (in Eh) for inclusion in the CI based on 2nd order MP perturbation theory
    <0|H|I>/ΔE(MP) (default: ``1e-6``).
    """
    tpre: float | None = None
    """
    Selection of configurations in the reference space – after the initial diagonalization of the
    reference space only configurations with a weight larger than Tpre to any root are included
    (default ``1e-4``).
    """
    allsingles: bool | None = None
    """Include all singles in the CI (default ``true``)."""
    eunselopt: int | Literal["fullmp2"] | None = None
    """
    Perturbative estimate of the effect of the rejected configurations. Options are ``0`` – no
    correction; ``1`` – based on the overlap with the 0th order wavefunction; ``2`` – calculation
    with the relaxed reference space coefficients (the most accurate and only slightly more
    expensive); ``fullmp2`` – full MR-MP2 calculation of the missing contributions after the
    variational step.
    """
    davidsonopt: Literal["davidson1", "davidson2", "siegbahn", "pople"] | int | None = None
    """
    Approximate correction for higher excitations for ``CIType`` MRCI, MRDDCI and SORCI. Options are
    ``davidson1`` (default); ``davidson2`` – modified version; ``siegbahn`` – Siegbahn's
    approximation; ``pople`` – Pople's approximation. The manual also uses the numeric value ``0``.
    """
    nelcorr: int | None = None
    """
    Number of electrons used for computing the average coupled-pair correction (for MRACPF,
    MRACPF2, MRAQCC and SORCP). ``0``: set equal to all electrons in the CI (default); ``-1``: set
    equal to all active space electrons; ``-2``: set equal to active space electrons if inactive
    doubles are excluded (as in MRDDCI); ``>0``: user defined value.
    """
    linearresponse: bool | None = None
    """
    Use ground state correlation energy to compute the shift for higher roots (not recommended).
    """
    # > Natural orbital iterations
    natorbiters: int | None = None
    """Number of average natural orbital iterations (default ``0``)."""
    tnat: float | None = None
    """
    Cutoff of natural orbitals. NOs with an occupation number less than Tnat will not be included in
    the next iteration. Also, orbitals with occupation number closer than Tnat to 2.0 will be frozen
    in the next iteration (default: ``1e-4``).
    """
    tnat2: float | None = None
    """
    If chosen >0 then Tnat2 is the threshold for freezing the almost doubly occupied orbitals.
    Otherwise it is set equal to Tnat (default: ``-1``).
    """
    donatorbs: bool | None = None
    """Generate natural orbitals."""
    # > Additional flags and algorithmic details
    printlevel: int | None = None
    """Amount of output (default ``2``). Values between 1 and 4 are possible."""
    doddcimp2: bool | None = None
    """
    For DDCI calculations – if set to true the program computes an MP2 like correction for the
    effect of inactive double excitations which are not explicitly included in the CI. This is
    necessary if you compare molecules at different geometries or compute potential energy surfaces.
    """
    # > The SORCP model
    citype_in: MrciCIType | None = None
    """First step ``CIType`` of the SORCP model."""
    citype_fi: MrciCIType | None = None
    """Second step ``CIType`` of the SORCP model."""
    exc_in: MrciExcitations | None = None
    """First step excitation scheme of the SORCP model."""
    exc_fi: MrciExcitations | None = None
    """Second step excitation scheme of the SORCP model."""
    tsel_in: float | None = None
    """First step ``Tsel`` of the SORCP model."""
    tsel_fi: float | None = None
    """Second step ``Tsel`` of the SORCP model."""
    tpre_in: float | None = None
    """First step ``Tpre`` of the SORCP model."""
    tpre_fi: float | None = None
    """Second step ``Tpre`` of the SORCP model."""
    # > Multireference perturbation theory
    mrpt_b: float | None = None
    """
    Intruder state avoidance PT after Hirao (default ``0.0``). With this flag individual intruders
    are shifted away to some extent from the reference space.
    """
    mrpt_shift: float | None = None
    """
    Level shift introduced by Roos which shifts the entire excited manifold away in order to avoid
    intruder states. A correction is applied afterwards but results do depend on this (arbitrary)
    value to some extent.
    """
    h0opt: Literal["projected", "diagonal"] | None = None
    """
    Definition of H0. Options are ``projected`` – use an off-diagonal definition of H0; ``diagonal``
    – use a diagonal definition of H0 (much faster but maybe a little less reliable).
    """
    partitioning: Literal["mp", "en", "re"] | None = None
    """
    Partitioning of the Hamiltonian. Options are ``mp`` – Møller-Plesset partitioning; ``en`` –
    Epstein-Nesbet partitioning (not recommended); ``re`` – Fink's partitioning.
    """
    fopt: Literal["standard", "g3"] | None = None
    """
    Definition of the MR Fock operators. Options are ``standard`` – standard definition; ``g3`` –
    uses Andersson's g3 correction also used in CASPT2.
    """
    usepartialtrafo: bool | None = None
    """Speeds up MRMP2."""
    # > Restrict reference configurations
    rejectinvalidrefs: bool | None = None
    """Restrict reference CSFs to the target spin and spatial symmetry (default ``true``)."""
    # > Density matrix generation
    densities: NumList | None = None
    """
    Density matrix generation flags ``<state>,<transition>``. First key (state densities <I|D|I>) –
    ``0`` – none; ``1`` – ground state only (electron only); ``2`` – ground state only (electron and
    spin density); ``3`` – lowest root from each block (electron density); ``4`` – lowest root from
    each block (electron and spin density); ``5`` – all states (electron density); ``6`` – all
    states (electron and spin density). Second key (transition densities <I|D|J>, needed for all
    transition intensities, g-tensor etc.) – ``0`` – none; ``1`` – from the ground state into all
    excited states (el); ``2`` – same (el+spin); ``3`` – from all lowest states into all excited
    states (el); ``4`` – same (el+spin); ``5`` – all state pairs (el); ``6`` – all state pairs
    (el+spin).
    """
    # > Printing of the wavefunction
    printwf: int | Literal["det"] | None = None
    """
    Complete printing of the wavefunction. Options are ``1`` – CFG based printing (default); ``det``
    – determinant based wavefunction printing.
    """
    tprintwf: float | None = None
    """Threshold for the printing of the CFGs/Dets (default ``3e-3``)."""
    # > Solver
    solver: Literal["diag", "diis"] | None = None
    """
    Algorithm for the solver. Options are ``diag`` – Davidson like solver; ``diis`` – DIIS like
    solver. The DIIS may converge better or use less time since it only recomputes the vectors that
    have not yet converged and may be less sensitive to root flipping, but occasionally converges
    poorly. For perturbation theory and for methods with nonlinear terms like ACPF, DIIS is
    imperative.
    """
    maxiter: int | None = None
    """The maximum number of iterations (default ``100``)."""
    etol: float | None = None
    """Convergence tolerance for energies in Eh (default ``1e-6``)."""
    rtol: float | None = None
    """Convergence tolerance for the residual (default ``1e-6``)."""
    otol: float | None = None
    """Orthogonality threshold for the Schmidt process (Davidson solver, default ``1e-16``)."""
    nguessmat: int | None = None
    """
    Dimension of the guess matrix used to compute the initial guess of the actual MRCI calculation
    (Davidson solver, default: ``512``).
    """
    nguessmatrefci: int | None = None
    """Dimension of the guess matrix for the reference CI (default ``512``)."""
    maxdim: int | None = None
    """Davidson expansion space = MaxDim * NRoots (default ``3``)."""
    maxdiis: int | None = None
    """Maximum number of old vectors to be used in DIIS (default ``5``)."""
    relaxrefs: bool | None = None
    """
    Relax reference space coefficients in the CI or freeze them to their zeroth order values
    (DIIS solver, default: ``true``).
    """
    levelshift: float | None = None
    """Level shift for stabilizing the DIIS procedure (default ``0.4``)."""
    # > RI approximation
    intmode: Literal["ritrafo", "fulltrafo"] | None = None
    """
    Integral handling. Options are ``fulltrafo`` – exact four index transformation, no RI (default);
    ``ritrafo`` – use RI integrals (auxiliary basis sets) recomputed on the fly.
    """
    # > Integral storage, memory and files
    fourindexints: bool | None = None
    """
    Store all four index integrals over MOs in main memory; only possible for relatively small
    systems, perhaps up to 150-200 MOs included in the CI (default: ``false``).
    """
    maxmemint: int | None = None
    """
    Maximum amount of core memory (in MB) devoted to the storage of integrals. If not all three
    index integrals fit into main memory the program fails (default: ``256``).
    """
    maxmemvec: int | None = None
    """
    Maximum amount of memory (in MB) used for section of the trial and sigma vectors. This is not a
    particularly critical variable (default: ``16``).
    """
    keepfiles: bool | None = None
    """
    Keep integrals and CI program input file (``.mrciinp``). Then you can manually edit the
    ``.mrciinp`` file and run the MRCI program directly. The only thing you cannot change is the
    orbital window.
    """
    # > Spectroscopy tables
    dodipolelength: bool | None = None
    """Request the use of electric moments in a length formulation."""
    dodipolevelocity: bool | None = None
    """Request the use of electric moments in a velocity formulation."""
    decomposefosc: bool | None = None
    """Request the decomposition of the oscillator strengths in a multipolar expansion."""
    dofullsemiclassical: bool | None = None
    """Request the calculation of the full semiclassical transition moments."""
    # > Relativistic sub-block
    rel: QdptRel | None = None
    """
    Relativistic sub-block ``rel ... end`` for QDPT properties (SOC, magnetic properties, MCD, ...).
    """
    # > Blocks of the CI matrix
    newblock: list[MrciNewBlock] | None = None
    """
    Definitions of blocks of the CI matrix (``NewBlock Multiplicity Irrep ... end``); there can be as
    many blocks as you want.
    """

    @field_validator("loc", "ewin", "moranges", "xasmos", "densities", mode="before")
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

    @field_validator("newblock", mode="before")
    @classmethod
    def newblock_to_list(cls, inp: MrciNewBlock | list[MrciNewBlock]) -> list[MrciNewBlock]:
        """
        Parameters
        ----------
        inp : MrciNewBlock | list[MrciNewBlock]
        """
        if isinstance(inp, MrciNewBlock):
            return [inp]
        return inp

    def format_orca(self) -> str:
        """
        Method to convert instance of BlockABC into a formatted string for the ORCA input file.
        The ``newblock`` definitions are written last, one ``newblock ... end`` per entry.

        Returns
        -------
        str
            Formatted string.
        """
        formatted_string = BlockABC.format_orca(self.model_copy(update={"newblock": None}))
        if not self.newblock:
            return formatted_string
        # > Strip the final "end" of the block and append the CI matrix blocks
        formatted_string = formatted_string.removesuffix("end")
        for block in self.newblock:
            formatted_string += format_option("newblock", str(block))
        return formatted_string + "end"
