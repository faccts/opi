from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputString

__all__ = ("BlockSymmetry",)


class BlockSymmetry(BlockABC):
    """
    Class to model %symmetry block in ORCA.

    Controls the use of molecular symmetry, e.g. the threshold for the point group detection.
    """

    _name: str = "symmetry"

    usesymmetry: bool | None = None
    """
    By setting this option to ``false``, symmetry may be switched off even though the ``%Symmetry``
    block is present in the input file (default: ``true``).
    """
    usesym: bool | None = None
    """Same as ``UseSymmetry`` (default ``true``)."""
    symthresh: float | None = None
    """
    Two vertices with a distance shorter than this threshold (in atomic units) are considered
    identical during point group recognition (default: 10^-4).
    """
    preferc2v: bool | None = None
    """
    Indicates whether to prefer subgroup C2v over D2 for electronic-structure calculations where
    both choices are appropriate (point groups Dnd with odd n and Td) (default: ``false``).
    """
    pointgroup: InputString | None = None
    """
    If the user specifies a point group using this option (e.g. ``"C2v"``), point group recognition
    will be skipped and the user must make sure that the molecule is oriented in the coordinate
    system in agreement with ORCA's default alignment conventions. The label is written in double
    quotes (default: empty string).
    """
    symrelaxscf: bool | None = None
    """
    Indicates whether orbital occupation numbers of each irreducible representation are allowed to
    change during SCF (default: ``false``).
    """
    symrelaxopt: bool | None = None
    """
    Indicates whether the point group will be determined from scratch in every step of a geometry
    optimization. A value of ``true`` will allow the point group to change in an arbitrary manner.
    Otherwise the initial point group will be imposed at every step no matter how far the distances
    between the current and the ideal structure exceed ``SymThresh`` (default: ``true``).
    """
    cleanupcoords: bool | None = None
    """
    Determines whether the molecular geometry will be cleaned up using the automatically detected or
    user-specified point group. Even if ``CleanUpCoords`` is ``false``, symmetrized coordinates will
    still be computed temporarily and a warning will be printed if the largest deviation from the
    original geometry exceeds ``SymThresh`` (default: ``true``).
    """
    cleanupgeom: bool | None = None
    """Same as ``CleanUpCoords`` (default ``true``)."""
    cleanupgrad: bool | None = None
    """
    Indicates whether the full point group of the molecule shall be used to remove all non-totally
    symmetric components from the gradient. This ensures that the point group will not decrease
    throughout the optimization (default: ``true``).
    """
    cleanupgradient: bool | None = None
    """Same as ``CleanUpGrad`` (default ``true``)."""
    print: int | None = None
    """
    Determines the output size for symmetry handling in general and point group detection in
    particular: 0 -- no output during point group detection; 1 -- normal output (default); 2 --
    detailed information; 3 -- debug print.
    """
    prtsalc: int | None = None
    """
    Specifies the output size for the construction of symmetry-adapted linear combinations (SALCs)
    of atomic orbitals: 0 -- no output for symmetry-adapted orbitals (default); 1 -- normal output;
    2 -- detailed information (e.g. the SALCs themselves); 3 -- debug print.
    """

    @field_validator("pointgroup", mode="before")
    @classmethod
    def init_inputstring(cls, string: str | InputString) -> InputString:
        """
        Parameters
        ----------
        string : str | InputString
        """
        if isinstance(string, str):
            return InputString(string=string.strip())
        return string
