from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath, NumList
from opi.models import IntGroup

__all__ = ("AtomList", "BlockGoat")


class AtomList(IntGroup):
    """
    Class to model `uphillatoms`, `topobreak`, `reactiveatoms` attributes in `BlockGeom`.
    """

    def __str__(self) -> str:
        return super().__str__() + " end"


class BlockGoat(BlockABC):
    """
    Class to model %goat block in ORCA.

    Controls GOAT, the global geometry optimizer and ensemble generator.
    """

    _name: str = "goat"
    usegoat: bool | None = None
    fac: float | None = None
    gradcompmu: float | None = None
    gradcompsigma: float | None = None
    initemp: float | None = None
    mintemp: float | None = None
    tempmult: float | None = None
    convcrit: int | None = None
    templist: float | NumList | None = None
    """
    A list of temperatures, defines the number of basic workers, in Kelvin. do not change unless you
    know what to do.
    """
    maxgradruns: int | None = None
    maxiter: int | None = None
    """Defines an arbitrary number of max GOAT geom opt iters per worker."""
    maxnatomsring: int | None = None
    """
    The maximum number of atoms per ring (default is 12). This quantity is used by the ring detector
    algorithm.
    """
    maxstruc: int | None = None
    randomtype: int | None = None
    randomangle: float | None = None
    endiff: float | None = None
    """Minimum energy difference needed to differentiate conformers, in kcal/mol."""
    rmsd: float | None = None
    """Minimum RMSD to differentiate conformers, in Angstroem."""
    rotconstdiff: float | None = None
    """Maximum difference for the rotational constant, in %."""
    maxrotconstdiff: float | None = None
    enperatom: float | None = None
    maxenperatom: float | None = None
    """
    The maximum height of a barrier a molecule is allow to go during the uphill step, given in
    kcal/mol per atom (default ``3``).
    """
    freeze: bool | None = None
    freezebonds: bool | None = None
    """Freeze bonds uphill (default true)."""
    freezeangles: bool | None = None
    """Freeze sp2 angles and dihedrals uphill (default true)."""
    freezecistrans: bool | None = None
    """Freeze cis-trans isomers outside rings (default false)."""
    freezeamides: bool | None = None
    """Freeze amide cis/trans chirality (default false)."""
    autofrag: bool | None = None
    updateinternals: bool | None = None
    maxoptiter: int | None = None
    """Maximum number of geometry optimizations per GOAT iter."""
    minglobaliter: int | None = None
    """The minimum number of global iterations needed for the run."""
    maxglobaliter: int | None = None
    """A maximum number of global iterations (default ``100``)."""
    checktopo: bool | None = None
    maxtopodiff: int | None = None
    """
    The maximum topological difference that is allow. Topodiff is simply defined based on number of
    broken + number of formed bonds using ORCA's regular distance based criteria [1.3 * (sum of Cov.
    Radii)].
    """
    keeptoporeact: bool | None = None
    randommaxgradcomp: bool | None = None
    align: bool | None = None
    """Align all final conformers with respect to the lowest energy one."""
    comparefull: bool | None = None
    explore: bool | None = None
    react: bool | None = None
    optts: bool | None = None
    diversity: bool | None = None
    autocoarsegrain: bool | None = None
    randomseed: bool | None = None
    """
    Set it to false to have a deterministic GOAT run. since the geometry optimization can change due
    to numerical differences it might not be fully deterministic in some cases.
    """
    maxcoresopt: int | None = None
    """The max. number of cores used during the very first opt."""
    splitworkers: int | None = None
    autosplit: bool | None = None
    maxuphilliter: int | None = None
    uphilltrust: float | None = None
    uphillmaxrmsd: float | None = None
    keepdata: bool | None = None
    keepworkerdata: bool | None = None
    """Set to true to keep the worker outputs (might be a lot of data!)."""
    nworkers: int | Literal["auto"] | None = None
    """
    Define the number of workers (default auto). auto for an automatic ideal assignment, or give any
    number multiple of 4 (number of temperatures).
    """
    maxitermult: float | None = None
    """
    A simple keyword to multiply the number of geometry optimizations per worker. will quickly
    increase MAXITER.
    """
    rmsdmetric: int | Literal["eigenvalue"] | None = None
    """
    Use eigenvalues of distance matrix for RMSD? default is RMSD in general and eigenvalue for
    GOAT-EXPLORE.
    """
    maxentropy: bool | None = None
    """Add delta Gconf as convergence criteria (default false)."""
    conftemp: float | None = None
    """Temperature used to compute the free energy, in Kelvin."""
    mindels: float | None = None
    """
    The minimum entropy difference between two iterations to signal convergence, in cal/(molK).
    """
    rotdegen: int | None = None
    confdegen: int | Literal["auto", "automax"] | None = None
    """
    Set an arbitrary degeneracy per conformer? auto find that automatically based on the RMSD.
    automax same as auto, but take the largest value as reference for all conformers.
    """
    rmsdboost: float | None = None
    gradboostminstruc: int | None = None
    rejectprevious: bool | None = None
    reduceinternals: bool | None = None
    sortbytopo: bool | None = None
    pushfraguphill: bool | None = None
    gfnuphill: Literal["xtb0", "xtb1", "xtb2", "gfnff", "gfn0xtb", "gfn1xtb", "gfn2xtb"] | None = (
        None
    )
    """
    Use GFN-FF (``gfnff``) only during the uphill steps? GFN2-xTB (``gfn2xtb``), GFN1-xTB
    (``gfn1xtb``) or GFN0-xTB (``gfn0xtb``) are also valid options for the respective methods.
    ``gfnff`` cannot be used for ``GOAT-EXPLORE`` or ``GOAT-REACT``, which need bond breaking.
    """
    printinternals: bool | None = None
    """
    Print all the internal coordinates on the worker outputs? default false, can significantly
    improve the output size!
    """
    freeheteroatoms: bool | None = None
    """Free all atoms besides H and C."""
    freenonhatoms: bool | None = None
    """Free all non H atoms."""
    freefragments: bool | None = None
    """
    Free interfragment topology, i.e., bonds between fragments might be formed or broken during the
    search but bonds within the same fragment will be kept.
    """
    maxen: float | None = None
    """
    The maximum relative energy of a conformer to be taken, in kcal/mol. 6 kcal/mol by default.
    """
    bondfactor: float | None = None
    """The multiplier for the sum of covalent radii which defines the basic chemical bond."""
    skipinitopt: bool | None = None
    skipinitialopt: bool | None = None
    """If you want to skip the initial optimization (default FALSE)."""
    writereactfile: bool | None = None
    maxcoordnumber: int | NumList | None = None
    """
    A list of "atom number, coordination number" that will define the maximum coordination number
    for those listed atoms, taken from distance-based criteria. in this case atom 10 will have a
    maximum of 4 and atom 11 a maximum of 6. others follow defaults.
    """
    fixcoordnumber: int | None = None
    workerrandomstart: bool | None = None
    """
    After the first cycle, each worker starts with a random structure from the previous set up to 3
    kcal/mol instead of the lowest energy only. at least one starts from the lowest (default true).
    """
    autowall: bool | None = None
    """
    Automatically create an ellipsoid wall potential around the structure (+5 Angs). (default is
    false).
    """
    restartfromfirst: bool | None = None
    uphillatoms: AtomList | None = None
    """If given, only those atoms listed will be pushed, uphill others will just respond to it."""
    topobreak: AtomList | None = None
    """A list of atom for which the topology *might* break."""
    reactiveatoms: AtomList | None = None
    """
    Define bond coordinates between these atoms to help GOAT-REACT to find respective reactions.
    Setting these does not guarantee a reaction and are not required for reactions to take place.
    """
    ensemblefile: InputFilePath | None = None
    readensemble: InputFilePath | None = None
    """
    An ensemble file to be read. the comment line should have the format "Energy (float)", as
    generated by GOAT. nothing will be done, except that the filters will be reapplied.
    """

    @field_validator("uphillatoms", "topobreak", "reactiveatoms", mode="before")
    @classmethod
    def atomlist_instantiate(
        cls, inp: str | list[int | tuple[int, int]] | AtomList | None
    ) -> AtomList | None:
        """
        Parameters
        ----------
        inp : str | list[int | tuple[int, int]] | AtomList | None
        """
        if inp is None:
            return None
        if isinstance(inp, AtomList):
            return inp
        else:
            return AtomList.init(inp)

    @field_validator("templist", "maxcoordnumber", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: float | NumList | list[int] | list[float]) -> float | NumList:
        """
        Parameters
        ----------
        inp : float | NumList | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp

    @field_validator("ensemblefile", "readensemble", mode="before")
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
