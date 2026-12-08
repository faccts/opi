from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.block_frag import FragProc
from opi.input.blocks.util import InputFilePath, InputString, SubBlock
from opi.input.simple_keywords import ORCAKeyword
from opi.models import IntGroupEnd

__all__ = ("QmmmFrag", "BlockQmmm")


class QmmmFrag(SubBlock):
    """
    Sub-block ``frag ... end`` of the `%qmmm` block: fragmentation used for the automated setup of
    the QM and active regions (same options as the ``%frag`` block).
    """

    printlevel: int | None = None
    """Verbose output control for automated fragmentation (default ``1``)."""
    storefrags: bool | None = None
    """Stores assigned fragments in a ``.fragments.xyz`` file (default ``false``)."""
    xyzfraglib: InputString | None = None
    """Filenames used in ``FragProc Extlib``."""
    fragproc: FragProc | None = None
    """Fragmentation procedures to be applied automatically (default ``extlib,connectivity``)."""
    usetopology: bool | None = None
    """Generate main geometry graph based on ``.prms`` file (default ``false``)."""
    topolfile: InputFilePath | None = None
    """Topology file name to be used when ``UseTopology true``."""

    @field_validator("fragproc", mode="before")
    @classmethod
    def init_fragproc(cls, inp: FragProc | str) -> FragProc:
        """
        Parameters
        ----------
        inp : FragProc | str
        """
        if isinstance(inp, str):
            return FragProc.from_string(inp)
        else:
            return inp

    @field_validator("topolfile", mode="before")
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

    @field_validator("xyzfraglib", mode="before")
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


class BlockQmmm(BlockABC):
    """
    Class to model %qmmm block in ORCA.

    Controls QM/MM and other multiscale calculations, e.g. the definition of the QM region.
    """

    _name: str = "qmmm"
    nsubsystems: int | None = None
    systemtype: Literal["protein", "crystal"] | None = None
    hflayers: int | None = None
    ecplayers: int | None = None
    outerpclayers: int | None = None
    chargealteration: Literal["z0", "z1", "z2", "z3", "rcd", "cs"] | None = None
    """
    Charge alteration at the QM-MM boundary to prevent overpolarization. Options are ``cs`` – Charge
    Shift (default) – Shift the charge of the MM atom away to the MM2 atoms so that the overall
    charge is conserved; ``rcd`` – Redistributed Charge and Dipole – Shift the charge of the MM atom
    so that the overall charge and dipole are conserved; ``z0`` – Keep charges as they are. This MM
    atom will probably lead to overpolarization; ``z1`` – Delete the charge on the MM1 atom (no
    overall charge conservation); ``z2`` – Delete the charges on the MM1 atom and on its first (MM2)
    neighbors (no overall charge conservation); ``z3`` – Delete the charges on the MM1 atom and on
    its first (MM2) and second (MM3) neighbors (no overall charge conservation).
    """
    coupling: Literal["additive", "subtractive"] | None = None
    embedding: Literal["electrostatic", "mechanical"] | None = None
    """
    Embedding scheme. Options are ``electrostatic`` (default) – the electrostatic interaction
    between the QM and MM system is computed at the QM level; ``mechanical`` – it is computed at the
    MM level.
    """
    deleteladoublecounting: bool | None = None
    """Neglect bends (QM2-QM1-MM1) and torsions (QM3-QM2-QM1-MM1) (default ``true``)."""
    deletelabonddoublecounting: bool | None = None
    """Neglect bonds (QM1-MM1) (default ``true``)."""
    lagraddistribution: Literal["lever", "full"] | None = None
    dist_atomsaroundopt: float | None = None
    """
    Distance (in Å) to add to the VDW radius for ``ExtendActiveRegion distance`` (default ``0.``).
    """
    dist_atomsaroundunitcell: float | None = None
    qmcoreatoms: IntGroupEnd | None = None
    """
    Defines the core atoms of the QM region (e.g. ``{183 2745} end``). Single indices and ranges
    (``int:int``) can be combined.
    """
    activecoreatoms: IntGroupEnd | None = None
    """Defines the core atoms of the active region."""
    frag: QmmmFrag | None = None
    """Fragmentation (sub-block ``frag ... end``) used for the automated region setup."""
    qmcore_extension: float | None = None
    """Distance by how much the QM core is extended to yield ``QMAtoms`` (default ``3.``)."""
    qmcore_type: Literal["atoms", "fragments"] | None = None
    """
    (Default) Take as QM core the atoms that the user defines plus all atoms of the fragments which
    they belong to. Options: ``atoms``: Take as QM core only the atoms that the user defines.
    """
    qmcoreextension_type: Literal["fragments", "atoms"] | None = None
    """
    Options are ``fragments`` (default) – Take as ``QMAtoms`` the atoms that belong to fragments
    which have at least one atom which has a distance of less than ``QMCore_Extension`` to any of
    the ``QMCoreAtoms``; ``atoms`` – Take as ``QMAtoms`` the atoms that have a distance of less than
    ``QMCore_Extension`` to any of the ``QMCoreAtoms``.
    """
    checkautofragforqmgaps: bool | None = None
    """
    Check whether two QM atoms show a QM gap, i.e. which are topologically connected by more than
    ``QMGap_MinLength`` MM atoms and if so, add the connecting fragments to ``QMAtoms``.
    """
    qmgap_minlength: int | None = None
    """
    Topological distance (``0`` to ``6``) between two QM atoms which determines whether the
    connecting MM atoms are considered as a QM gap (default ``3``).
    """
    checkautofragboundaries: bool | None = None
    """
    Check whether a QM-MM bond is an unpolar single bond. If not, add the MM atom's fragment to
    ``QMAtoms``.
    """
    activecore_extension: float | None = None
    """
    Distance by how much the active core is extended to yield ``ActiveAtoms`` (default ``5.``).
    """
    activecore_type: Literal["atoms", "fragments"] | None = None
    """
    (Default) Take as active core the atoms that the user defines plus all atoms of the fragments
    which they belong to. Options: ``atoms``: Take as active core only the atoms that the user
    defines.
    """
    activecoreextension_type: Literal["fragments", "atoms"] | None = None
    """
    Options are ``fragments`` (default) – Take as ``ActiveAtoms`` the atoms that belong to fragments
    which have at least one atom which has a distance of less than ``ActiveCore_Extension`` to any
    of the ``ActiveCoreAtoms``; ``atoms`` – Take as ``ActiveAtoms`` the atoms that have a distance
    of less than ``ActiveCore_Extension`` to any of the ``ActiveCoreAtoms``.
    """
    checkautofragforqmgaps_active: bool | None = None
    """
    Check whether two active atoms show a gap, i.e. they are topologically connected by more than
    ``QMGap_MinLength`` non-active atoms and if so, add the connecting fragments to ``ActiveAtoms``.
    """
    checkautofragboundaries_active: bool | None = None
    """
    Check whether an active-nonactive bond is an unpolar single bond. If not, add the non-active
    atom's fragment to ``ActiveAtoms``.
    """
    scale_rcd: float | None = None
    """
    For ``RCD`` scheme, defines where on the bond between MM1 and MM2 the shifted charge is
    positioned (default ``0.5``, i.e., midpoint).
    """
    scale_cs: float | None = None
    """
    For ``CS`` scheme, defines where on the bond between MM2 and MM1/MM3 the shifted charge is
    positioned (default ``0.06 × bond``).
    """
    printlevel: int | None = None
    """Can be 0 to 4, 0=nothing, 1=normal, ... (default ``1``)."""
    printoptregion: bool | None = None
    """Additionally print xyz and trj for opt region (default ``true``)."""
    printoptregionext: bool | None = None
    """Additionally print xyz and trj for extended opt region (default ``false``)."""
    printqmregion: bool | None = None
    """Additionally print xyz and trj for QM region (default ``true``)."""
    printqm2region: bool | None = None
    printpdb: bool | None = None
    """
    Additionally print pdb file for entire system, is updated every iteration for optimization
    (default ``false``).
    """
    printfulltrj: bool | None = None
    """Print trajectory of full system (default ``true``)."""
    use_active_infofrompdb: bool | None = None
    """
    Get the ``ActiveAtoms`` definition from the pdb file (B-factor column; 1 – active, 0 –
    non-active) (default ``false``). If ``true``, the ``ActiveAtoms`` input is ignored.
    """
    use_qm_infofrompdb: bool | None = None
    """
    Get the ``QMAtoms`` definition from the pdb file (occupancy column; 1 – QM, 0 – MM) (default
    ``false``). If ``true``, the ``QMAtoms`` input is ignored.
    """
    use_qm2_infofrompdb: bool | None = None
    use_qm3_infofrompdb: bool | None = None
    use_mm2_infofrompdb: bool | None = None
    dist_c_hla: float | None = None
    """Standard equilibrium bond length d0_C-H used for link atoms."""
    dist_o_hla: float | None = None
    """Standard equilibrium bond length d0_O-H used for link atoms."""
    dist_n_hla: float | None = None
    """Standard equilibrium bond length d0_N-H used for link atoms."""
    qmla_dist_scheme: Literal["standard"] | None = None
    h_dist_input: Literal["read", "qm2"] | None = None
    forcefieldinput: Literal["orca", "charmm", "amber"] | None = None
    do_nb_for_fixed_fixed: bool | None = None
    """
    Compute MM-MM nonbonded interaction also within non-active region, i.e. for non-active atom
    pairs (default ``true``, ``false`` for ``GOAT`` and ``Crystal-QMMM``).
    """
    rigid_mm_water: bool | None = None
    """Optimization and MD of active MM waters (default ``false``)."""
    extendactiveregion: Literal["cov_bonds", "distance", "no"] | None = None
    """
    Rule to choose the atoms of the extended active region (activeRegionExt). Options are
    ``distance`` (default) – use a distance criterion (VDW distance plus ``Dist_AtomsAroundOpt``);
    ``cov_bonds`` – add only atoms covalently bonded to active atoms; ``no`` – do not add any atoms.
    """
    conv_charges: bool | None = None
    conv_charges_maxncycles: int | None = None
    conv_charges_convthresh: float | None = None
    enforcetotalcharge: bool | None = None
    mult_total: int | None = None
    charge_total: float | None = None
    mult_medium: int | None = None
    charge_medium: float | None = None
    charge_hflayer: int | None = None
    scale_formalcharge_ecpatom: float | None = None
    scale_formalcharge_mmatom: float | None = None
    scale_qm2charges_mmatom: float | None = None
    """Scaling factor for the QM2 point charges (default ``1.``)."""
    autodetectqccharge: bool | None = None
    nunitcellatoms: int | None = None
    conv_charge_useqmcoreonly: bool | None = None
    mmgrad_prescreen: bool | None = None
    solv_scheme: Literal["cpcm_b", "cpcm_c"] | None = None
    oniom_boundary: Literal["bonded", "nonbonded"] | None = None
    autoff_qm2_optlarge: bool | None = None
    autoff_qm2_optsmall: bool | None = None
    autoff_qm2_method: (
        Literal[
            "simple_eq",
            "xtb",
            "xtb0",
            "xtb1",
            "xtb2",
            "gfnff",
            "hf3c",
            "pbeh3c",
            "r2scan3c",
            "pm3",
            "am1",
            "surff",
            "qm2",
        ]
        | None
    ) = None
    """
    Method for creating the initial topology of the full (QM/QM2) or medium (QM/QM2/MM) system.
    Options: ``simple_eq`` (default), ``xtb``, ``xtb1``, ``xtb0``, ``gfnff``, ``hf3c``, ``pbeh3c``,
    ``r2scan3c``, ``pm3``, ``am1``, ``qm2``.
    """
    charge_method: Literal["hirshfeld", "mbis", "chelpg", "mulliken", "loewdin"] | None = None
    """
    Method for determining the atomic charges of the QM2 atoms. Options are ``hirshfeld`` (default),
    ``mbis``, ``chelpg``, ``mulliken``, ``loewdin`` (default if QM2 is AM1 or PM3).
    """
    keep_qmmm_files: bool | None = None
    autofrag_useqm1region: bool | None = None
    dofmm: bool | None = None
    dovfmm: bool | None = None
    mam: int | None = None
    levels: int | None = None
    doboxdimopt: bool | None = None
    boxdiminp: float | None = None
    hflayergto: ORCAKeyword | None = None
    hflayerecp: ORCAKeyword | None = None
    ecplayerecp: ORCAKeyword | None = None
    qmatoms: IntGroupEnd | None = None
    """Atoms of the QM region (counting starts from 0), e.g. ``{0:3} end``."""
    activeatoms: IntGroupEnd | None = None
    """Active atoms (counting starts from 0); single indices and ranges (``start:end``)."""
    optregion_fixedatoms: IntGroupEnd | None = None
    """Atoms that manually define the extended active region (default empty)."""
    qm2atoms: IntGroupEnd | None = None
    hflayeratoms: IntGroupEnd | None = None
    qm3atoms: IntGroupEnd | None = None
    h_dist_filename: InputFilePath | None = None
    """File with the d0_X-H values (equilibrium bond lengths to hydrogen) specific to all atoms."""
    qmqm2_qmlink_offfilename: InputFilePath | None = None
    oniom3_qmqm2_offfilename: InputFilePath | None = None
    forcefieldfilename: InputFilePath | None = None
    fffilename: InputFilePath | None = None
    orcafffilename: InputFilePath | None = None
    """Filename of the ORCA Force Field prms file."""
    gfnff_topo_qm1: InputFilePath | None = None
    gfnff_topo_qm2: InputFilePath | None = None
    gfnff_topo_qm3: InputFilePath | None = None
    atomtype_filename: InputFilePath | None = None
    qm2custommethod: ORCAKeyword | None = None
    """User-defined QM2 method, e.g. ``"B3LYP"``."""
    qm2custombasis: ORCAKeyword | None = None
    """User-defined QM2 basis set, e.g. ``"def2-SVP def2/J"``."""
    qm2customfile: InputFilePath | None = None
    """File with a custom QM2 method / basis set input (methods and basis sets only)."""

    @field_validator(
        "qmatoms",
        "activeatoms",
        "qmcoreatoms",
        "activecoreatoms",
        "optregion_fixedatoms",
        "qm2atoms",
        "hflayeratoms",
        "qm3atoms",
        mode="before",
    )
    @classmethod
    def intgroupend_from_list(cls, inp: IntGroupEnd | list[int]) -> IntGroupEnd:
        """
        Parameters
        ----------
        inp : IntGroupEnd | list[int]
        """
        if isinstance(inp, list):
            return IntGroupEnd.init(inp)
        else:
            return inp

    @field_validator(
        "h_dist_filename",
        "qmqm2_qmlink_offfilename",
        "oniom3_qmqm2_offfilename",
        "forcefieldfilename",
        "fffilename",
        "orcafffilename",
        "gfnff_topo_qm1",
        "gfnff_topo_qm2",
        "gfnff_topo_qm3",
        "atomtype_filename",
        "qm2customfile",
        mode="before",
    )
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
