from pathlib import Path

from pydantic import FilePath, field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import NumList
from opi.models.intgroup import IntGroup

__all__ = ("HessList", "BlockFreq")


class HessList(IntGroup):
    """
    Class to model `hybrid_hess` and `partial_hess` attributes in `BlockFreq`
    """

    def __str__(self) -> str:
        return super().__str__() + " end"


class BlockFreq(BlockABC):
    """
    Class to model %freq block in ORCA.

    Controls vibrational frequency calculations.
    """

    _name: str = "freq"
    numfreq: bool | None = None
    """Request numerical frequencies."""
    anfreq: bool | None = None
    """Request analytical frequencies."""
    dovcd: bool | None = None
    """Request a VCD calculation (together with analytical frequencies, ``AnFreq``)."""
    centraldiff: bool | None = None
    """Use central differences instead of one-sided differences."""
    restart: bool | None = None
    """Restart a numerical frequency calculation."""
    dx: float | None = None
    """Numerical increment h (default ``0.005``)."""
    increment: float | None = None
    """Alias for ``DX``."""
    quasirrho: bool | None = None
    """Evaluate vibrational entropy with the Quasi-RRHO model."""
    cutofffreq: float | None = None
    """Threshold frequency used in spectra, thermochemistry and printout, in cm^-1."""
    qrrhoreffreq: float | None = None
    """Reference frequency used in QuasiRRHO, in cm^-1. (default ``100``)."""
    scalfreq: float | None = None
    """Frequency scaling factor applied after the frequencies are calculated. (default ``1``)."""
    transinvar: bool | None = None
    """Enforce translation invariance after calculating the Hessian."""
    numhesstransinvar: bool | None = None
    """
    Enforce translation invariance while calculating the Hessian. Reduces the number of gradients
    that need to be calculated for numeric Hessians, but has no effect for analytic Hessians.
    """
    projecttr: bool | None = None
    """
    Project out translation and rotation degrees of freedom in the frequency calculation and
    thermochemistry analysis.
    """
    finitediff: bool | None = None
    accuracy: int | None = None
    hessgridx: int | NumList | None = None
    """Define the COSX grids used in the Hessian (four numbers, e.g. ``2,2,2,2``)."""
    dryrun: bool | None = None
    nearir: bool | None = None
    xtbvpt2: bool | None = None
    """Use XTB for the VPT2 correction of the near-IR."""
    delq: float | None = None
    """Displacement in dimensionless coordinates used during VPT2."""
    temp: float | NumList | None = None
    """User-defined temperatures for thermochemistry calculations, in Kelvin."""
    t: float | NumList | None = None
    """Alias for ``Temp``."""
    pressure: float | NumList | None = None
    """User-defined pressures for thermochemistry calculations, in atm."""
    hybrid_hess: HessList | None = None
    """Calculate a numerical hybrid Hessian."""
    partial_hess: HessList | None = None
    """Calculate a numerical partial Hessian."""
    inhessname: FilePath | None = None

    @field_validator("inhessname")
    @classmethod
    def check_inhessname(cls, path: FilePath | str) -> FilePath:
        """
        Parameters
        ----------
        path : FilePath | str
        """
        file_path = Path(path) if isinstance(path, str) else path
        return file_path

    @field_validator("hessgridx", "temp", "t", "pressure", mode="before")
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

    @field_validator("hybrid_hess", "partial_hess", mode="before")
    @classmethod
    def hessian_list(cls, ints: list[int] | HessList | None) -> HessList | None:
        """
        Parameters
        ----------
        ints : list[int] | HessList | None
        """
        if ints is None:
            return None
        if isinstance(ints, HessList):
            return ints
        else:
            return HessList.init(ints)
