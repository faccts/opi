from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockQgprop",)


class BlockQgprop(BlockABC):
    """
    Class to model %qgprop block in ORCA.

    Controls the quantized geometry properties module, which computes numerical derivatives of
    properties along normal modes, e.g. of the spin-orbit Hamiltonian for magnetic relaxation.
    """

    _name: str = "qgprop"

    mode: Literal["deriv"] | None = None
    """Calculation mode. Options are ``deriv`` – calculate (numerical) derivatives."""
    coordstype: Literal["enwnormal"] | None = None
    """
    Displacement coordinates. Options are ``enwnormal`` – use energy weighted displacements for
    normal modes.
    """
    stepsize: float | None = None
    """Scaling of the unweighted step size (base displacement of 1 Å)."""
    hessian: InputFilePath | None = None
    """Hessian file name."""
    derhsoc: bool | None = None
    """Calculate derivatives of the QDPT Hamiltonian with SOC."""

    @field_validator("hessian", mode="before")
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
