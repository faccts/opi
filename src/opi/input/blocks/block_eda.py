from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockEda",)


class BlockEda(BlockABC):
    """
    Class to model %eda block in ORCA.

    Controls the energy decomposition analysis (EDA-NOCV), e.g. the methods used for the
    fragments.
    """

    _name: str = "eda"
    frag1_c: int | None = None
    """Charge of molecular fragment 1 (default ``0``)."""
    frag2_c: int | None = None
    """Charge of molecular fragment 2 (default ``0``)."""
    frag1_m: int | None = None
    """Multiplicity of molecular fragment 1 (default ``1``)."""
    frag2_m: int | None = None
    """Multiplicity of molecular fragment 2 (default ``1``)."""
    frag1_sf: bool | None = None
    frag2_sf: bool | None = None
    printinfo: bool | None = None
    frag1_fs: bool | None = None
    """If ``True``, flips the spin of the unpaired electrons in fragment 1 (default ``false``)."""
    frag2_fs: bool | None = None
    """If ``True``, flips the spin of the unpaired electrons in fragment 2 (default ``false``)."""
    orbital_approx: int | None = None
    """
    Numerical approximation used to calculate the orbital interaction contribution – ``0`` for the
    mid-point rule, ``1`` for Simpson's rule, and ``2`` for Boole's rule (default ``1``).
    """
    bsse: bool | None = None
    """
    Enables BSSE correction by evaluating the fragments in the complete adduct basis using ghost
    atoms (default ``true``).
    """
    nocvprint: int | None = None
    """Number of NOCV deformation-density contributions to be saved (default ``5``)."""
    frag1: InputFilePath | None = None
    """Method for fragment 1, specified using simple-input keywords, e.g. ``"BP86 TZVP"``."""
    frag2: InputFilePath | None = None
    """Method for fragment 2, specified using simple-input keywords, e.g. ``"BP86 TZVP"``."""
    frag1_methodfile: InputFilePath | None = None
    """
    File containing the method specification for fragment 1, including simple-input keywords and/or
    input blocks.
    """
    frag2_methodfile: InputFilePath | None = None
    """
    File containing the method specification for fragment 2, including simple-input keywords and/or
    input blocks.
    """

    @field_validator("frag1", "frag2", "frag1_methodfile", "frag2_methodfile", mode="before")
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
