from collections.abc import Sequence
from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.block_geom import Bias, Biases
from opi.input.blocks.util import InputFilePath, NumList
from opi.models import IntGroupEnd

__all__ = ("BlockDocker",)


class BlockDocker(BlockABC):
    """
    Class to model %docker block in ORCA.

    Controls the DOCKER, which places a guest molecule around a host system in its best
    interaction pose.
    """

    _name: str = "docker"
    guest: InputFilePath | None = None
    """
    An ``.xyz`` file, which can be multi-structure, from where the guest(s) will be read. It can
    contain different charges and multiplicities for each guest on the comment line. These are only
    read if exactly two integer numbers are given; otherwise they are ignored.
    """
    docklevel: Literal["screening", "normal", "quick", "complete"] | None = None
    """
    Defines a general strategy for docking. Will alter things like population density and the final
    number of optimized structures. Options: ``screening``, ``quick``, ``normal`` (default),
    ``complete``.
    """
    printlevel: Literal["low", "normal", "high"] | None = None
    """
    Print level. Options are ``low``; ``normal`` (default); ``high`` – prints many extra files.
    """
    nrepeatguest: int | None = None
    """Number of times to repeat the content of the ``Guest`` file."""
    cumulative: bool | None = None
    """
    Add the contents of the ``Guest`` file one on top of each other. The default is ``false``,
    meaning each will be done independently.
    """
    guestcharge: int | None = None
    """Can be used to define a charge for the guest (default ``0``)."""
    guestmult: int | None = None
    """
    Same for multiplicity (default ``1``). Both can also be given via the comment line of the
    ``Guest`` file.
    """
    randomseed: bool | None = None
    """
    Whether to allow the process to be truly random and give different results every time
    (default: ``false``).
    """
    fixhost: bool | None = None
    """Freeze coordinates for the host during all steps (default ``false``)."""
    optlevel: Literal["sloppyopt", "looseopt", "normalopt"] | None = None
    """Default optimization level inside the DOCKER."""
    evoptlevel: Literal["sloppyopt", "looseopt", "normalopt"] | None = None
    """Optimization thresholds."""
    autocoordsys: bool | None = None
    """Automatically use Cartesian coordinates for the docking process (default ``false``)."""
    allowmetalcoord: bool | None = None
    """
    Allow the DOCKER to place atoms close enough to metals to create coordination bonds. By default
    this is ``false``, and such bonds will only occur through optimization.
    """
    mbondfac: float | None = None
    """
    A multiplying factor for the radii when defining a bond with metals. The default is ``1.0``.
    """
    bias: Biases | None = None
    """
    Bond bias potentials during the docking process, e.g. ``{ B 2 19 }``. The atom numbers refer to
    the first atom number of the guest and of the host, in that order, not to the final complex. The
    same parameters and defaults as in the ``%geom`` block are used. Overrides any bias from the
    ``%geom`` block.
    """
    # > Grid options
    gridcenter: NumList | None = None
    """Cartesian coordinates for the center of the grid in Angström."""
    gridcenteratoms: IntGroupEnd | None = None
    """A list of atoms from which the centroid will be taken as the center of the grid."""
    gridextent: float | None = None
    """The extent of the grid, from the center, in one dimension in Angström."""
    # > Swarm-intelligence step
    popdensity: float | None = None
    """Population density per Angström squared. The default depends on the docking level."""
    popsize: int | None = None
    """A fixed number for the population size."""
    swarmmaxiter: int | None = None
    """Maximum number of iterations."""
    swarmminiter: int | None = None
    """
    Minimum number of iterations before checking for convergence, and the minimum number of
    unchanged steps required to signal convergence.
    """
    swarmpopdensity: float | None = None
    """The population density based on the host grid."""
    swarmpopsize: int | None = None
    """A fixed number for the swarm population size."""
    swarmpes: Literal["cdp", "gfnff", "gfn0xtb", "gfn1xtb", "gfn2xtb", "surff", "extopt"] | None = (
        None
    )
    """
    Which PES to use only during the evolution step. Can be different from the final optimization.
    The default, ``cdp``, is much faster than the others.
    """
    evpes: Literal["gfnff", "gfn0xtb", "gfn1xtb", "gfn2xtb"] | None = None
    """PES for the evolution step."""
    maxiter: int | None = None
    """Maximum number of swarm iterations."""
    miniter: int | None = None
    """Minimum number of swarm iterations."""
    checktopo: bool | None = None
    """
    Check the topology of both host and guest during the docking process. The default is ``true``.
    """
    checkguesttopo: bool | None = None
    """Check the guest's topology and discard structures if topology changed during docking."""
    # > Preoptimizations
    preopt: bool | None = None
    """Controls whether the preoptimization step will be done (default ``true``)."""
    preoptpes: Literal["surff", "gfnff", "extopt"] | None = None
    """
    PES for the preoptimization. Can be different from the final optimization. The default is
    ``surff``.
    """
    # > Final optimizations
    nopt: int | None = None
    """A fixed number of structures to be optimized."""
    noopt: bool | None = None
    """Do not optimize any structure at all (default ``false``)."""
    opt: bool | None = None
    """Whether optimizations should be performed."""

    @field_validator("gridcenter", mode="before")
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

    @field_validator("gridcenteratoms", mode="before")
    @classmethod
    def intgroup_from_list(
        cls, inp: str | Sequence[int | tuple[int, int]] | IntGroupEnd | None
    ) -> IntGroupEnd | None:
        """
        Parameters
        ----------
        inp : str | Sequence[int | tuple[int, int]] | IntGroupEnd | None
        """
        if inp is None:
            return None
        if isinstance(inp, IntGroupEnd):
            return inp
        return IntGroupEnd.init(inp)

    @field_validator("bias", mode="before")
    @classmethod
    def bias_init(cls, inp: Bias | list[Bias] | Biases | None) -> Biases | None:
        """
        Parameters
        ----------
        inp : Bias | list[Bias] | Biases | None
        """
        if inp is None:
            return None
        return Biases.init(inp)

    @field_validator("guest", mode="before")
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
