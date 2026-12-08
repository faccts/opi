from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockPropderi",)


class BlockPropderi(BlockABC):
    """
    Class to model %propderi block in ORCA.

    Controls the calculation of property derivatives, such as the polarizability gradient for
    Raman spectra.
    """

    _name: str = "propderi"

    polar: bool | Literal[1, 2] | None = None
    """
    Calculate the polarizability gradient. Options are ``1`` – 2n+1 rule; ``2`` – second-order
    algorithm (faster); ``true`` – default algorithm (2n+1 rule).
    """
    ramanhess: InputFilePath | None = None
    """Use the Hessian from this ``.hess`` file for the Raman spectrum."""

    @field_validator("ramanhess", mode="before")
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
