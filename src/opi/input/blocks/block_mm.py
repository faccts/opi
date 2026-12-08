from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath
from opi.models import IntGroupEnd

__all__ = ("BlockMm",)


class BlockMm(BlockABC):
    """
    Class to model %mm block in ORCA.

    Controls ORCA's molecular mechanics (MM) implementation, e.g. the force field parameter
    file.
    """

    _name: str = "mm"

    # > Force field
    orcafffilename: InputFilePath | None = None
    """Filename of the ORCA Force Field prms file."""
    # > Nonbonded interactions (finite systems)
    shiftforcecoulomb: bool | None = None
    """
    Long range electrostatics – Use the Shift Force scheme (default ``true``). The Shift Force
    scheme for the Coulomb interaction shifts the Coulomb potential such that it becomes zero at the
    cutoff distance.
    """
    coulombcutoff: float | None = None
    """Cutoff distance for the Coulomb interaction in Å (default ``12``)."""
    switchforcelj: bool | None = None
    """
    Use the Switch Force scheme (default ``true``). With the Switch Force scheme the LJ interaction
    is unchanged up to ``LJCutOffInner``. Between ``LJCutOffInner`` and ``LJCutOffOuter`` a smooth
    switching function is applied onto the LJ potential so that the force goes down to zero at
    ``LJCutOffOuter``, without introducing discontinuities.
    """
    ljcutoffinner: float | None = None
    """
    Distance (in Å) at which the LJ switching function starts. Must be smaller than
    ``LJCutOffOuter`` (default ``10`` Å).
    """
    ljcutoffouter: float | None = None
    """Distance in Å at which the LJ interaction is truncated (default ``12``)."""
    dielecconst: float | None = None
    """Dielectric constant used in calc. of electrostatic interaction (default ``1``)."""
    coulomb14scaling: float | None = None
    """Scaling factor for electrostatic interaction between 1,4-bonded atoms (default ``1``)."""
    do_nb_for_fixed_fixed: bool | None = None
    """
    Compute MM-MM nonbonded interaction also within non-active region, i.e. for non-active atom
    pairs (default ``true``, ``false`` for ``GOAT`` and ``Crystal-QMMM``).
    """
    rigid_mm_water: bool | None = None
    """Optimization and MD of active MM waters as rigid bodies (default ``false``)."""
    # > Active region
    extendactiveregion: Literal["distance", "cov_bonds", "no"] | None = None
    """
    Scheme to extend the active region to activeRegionExt. Options are ``distance`` – Use a distance
    criterion (VDW distance plus ``Dist_AtomsAroundOpt``); ``cov_bonds`` – Add only atoms bonded
    covalently to active atoms; ``no`` – Do not add any atoms to activeRegionExt.
    """
    dist_atomsaroundopt: float | None = None
    """
    Distance to be added to VDW distance for ``ExtendActiveRegion`` in Å (default ``0.``).
    """
    optregion_fixedatoms: IntGroupEnd | None = None
    """List of atoms to define the extended active region (default empty)."""
    # > Printing
    printlevel: int | None = None
    """
    Printing options – can be 0 to 4, 0=nothing, 1=normal, ... (for PBC – 0=nothing, 1=minimal,
    2=normal, 3=verbose, 4=debug).
    """
    printoptregion: bool | None = None
    """Additionally print xyz and trj for opt region (default ``true``)."""
    printoptregionext: bool | None = None
    """Additionally print xyz and trj for extended opt region (default ``false``)."""
    printpdb: bool | None = None
    """
    Additionally print pdb file for entire system, is updated every iteration for optimization
    (default ``false``).
    """
    # > Periodic boundary conditions
    dopbc: bool | None = None
    """Treat the system as periodic (default ``false``)."""
    celllengtha: float | None = None
    """Length of cell vector a (in Å)."""
    celllengthb: float | None = None
    """Length of cell vector b (in Å)."""
    celllengthc: float | None = None
    """Length of cell vector c (in Å)."""
    cellanglealpha: float | None = None
    """Angle α between cell vectors b and c (in degrees)."""
    cellanglebeta: float | None = None
    """Angle β between cell vectors a and c (in degrees)."""
    cellanglegamma: float | None = None
    """Angle γ between cell vectors a and b (in degrees)."""
    pbccutoffcoul: float | None = None
    """Real-space cutoff for Coulomb (in Å; default 9.0)."""
    pbccutofflj: float | None = None
    """Real-space cutoff for Lennard-Jones (in Å; default 9.0)."""
    pbcepsiloncoul: float | None = None
    """
    Relative tolerance of the Coulomb direct sum at the cutoff. It determines the Ewald splitting
    parameter β for Coulomb terms (default: 1e-5).
    """
    pbcepsilonlj: float | None = None
    """
    Relative tolerance of the LJ direct sum at the cutoff. It determines the Ewald splitting
    parameter β for LJ terms (default: 1e-5).
    """
    maxspacingfft: float | None = None
    """
    Maximum grid spacing, i.e. the minimum number of grid points (in Å; default 1.2). Same grid is
    used for LJ and Coulomb.
    """
    bsorder: int | None = None
    """B-spline order (default 4)."""
    potshift: bool | None = None
    """Shift the potential so that the energy is zero at the cutoff (default ``false``)."""
    pbcpairsearch: Literal[0, 1] | None = None
    """Algorithm used to build the pair list; 0=simple search, 1=grid search (default 1)."""

    @field_validator("optregion_fixedatoms", mode="before")
    @classmethod
    def intgroupend_from_list(cls, inp: IntGroupEnd | list[int]) -> IntGroupEnd:
        """
        Parameters
        ----------
        inp : IntGroupEnd | list[int]
        """
        if isinstance(inp, list):
            return IntGroupEnd.init(inp)
        return inp

    @field_validator("orcafffilename", mode="before")
    @classmethod
    def path_from_string(cls, path: str | InputFilePath) -> InputFilePath:
        """
        Parameters
        ----------
        path : str | InputFilePath
        """
        if isinstance(path, str):
            return InputFilePath.from_string(path)
        return path
