from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockSolvator",)


class BlockSolvator(BlockABC):
    """
    Class to model %solvator block in ORCA.

    Controls the SOLVATOR, which automatically adds explicit solvent molecules to a system.
    """

    _name: str = "solvator"
    nsolv: int | None = None
    """Number of explicit solvent molecules to be added."""
    solventfile: InputFilePath | None = None
    """
    File for custom solvents; not needed for the regular solvents available via ``ALPB(<solvent>)``.
    Charge and multiplicity can be given on the comment line.
    """
    randomsolvation: bool | None = None
    """Make the process completely random (default = ``false``)."""
    randomsolv: bool | None = None
    droplet: bool | None = None
    """Create a spherical droplet (default = ``false``)."""
    radius: float | None = None
    """
    Radius in Angström for the droplet; solvent molecules will be added until the target radius is
    reached.
    """
    fixsolute: bool | None = None
    """Keep the solute constrained (default = ``true``)."""
    clustermode: Literal["stochastic", "docking"] | None = None
    """
    Method for adding new solvent molecules. Options are ``docking`` – docking method (default);
    ``stochastic`` – stochastic method.
    """
    solvwallfac: float | None = None
    """
    Factor used to define the initial size of the wall potential (docking method, default ``1.0``).
    """
    wallfac: float | None = None
    printlevel: Literal["low", "normal", "high"] | None = None
    """Level of print verbosity. Options are ``low``, ``normal`` (default), ``high``."""
    vacuumsearch: bool | None = None
    """Activate the search in vacuum (default = ``false``)."""
    useeeqcharges: bool | None = None
    """Use EEQ charges during the stochastic mode (default = ``true``)."""
    solvatorfile: InputFilePath | None = None

    @field_validator("solventfile", "solvatorfile", mode="before")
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
