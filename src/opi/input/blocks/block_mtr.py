from pathlib import Path
from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath, NumList

__all__ = ("BlockMtr",)


class BlockMtr(BlockABC):
    """
    Class to model %mtr block in ORCA.

    Controls scans of ground and excited state potential energy surfaces along normal
    coordinates (normal mode trajectory runs).
    """

    _name: str = "mtr"

    hessname: InputFilePath | None = None
    """
    Name of the file which contains the nuclear Hessian matrix calculated in the frequency run. It
    is used to construct the normal mode trajectories.
    """
    modetype: Literal["normal"] | None = None
    """Type of the modes along which the trajectories are constructed."""
    mlist: NumList | None = None
    """List of the normal modes to be scanned."""
    rsteps: NumList | None = None
    """Number of steps in positive direction along each mode in ``MList``."""
    lsteps: NumList | None = None
    """Number of steps in negative direction along each mode in ``MList``."""
    ddnc: NumList | None = None
    """
    Increments for the respective normal modes in ``MList`` in terms of dimensionless normal
    coordinates.
    """
    dxyz: NumList | None = None
    """
    Cartesian increments (in Å) for the respective normal modes in ``MList``, instead of ``ddnc``.
    """
    enstep: NumList | None = None
    """
    Expected changes in the total energy (in Eh) used to select the increments for the respective
    normal modes in ``MList``, instead of ``ddnc``.
    """

    @field_validator("mlist", "rsteps", "lsteps", "ddnc", "dxyz", "enstep", mode="before")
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

    @field_validator("hessname", mode="before")
    @classmethod
    def path_from_string(cls, path: str | Path | InputFilePath) -> InputFilePath:
        """
        Parameters
        ----------
        path : str | Path | InputFilePath
        """
        if isinstance(path, str | Path):
            return InputFilePath(file=Path(path))
        return path
