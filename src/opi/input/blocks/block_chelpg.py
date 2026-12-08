from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockChelpg",)


class BlockChelpg(BlockABC):
    """
    Class to model %chelpg block in ORCA.

    Controls the calculation of CHELPG atomic charges, e.g. the spacing of the grid.
    """

    _name: str = "chelpg"

    # > CHELPG charges
    grid: float | None = None
    """Spacing of the regular grid in Å (default 0.3)."""
    rmax: float | None = None
    """Maximum distance of all atoms to any gridpoint in Å (default 2.8)."""
    vdwradii: Literal["cosmo", "bw"] | None = None
    """
    VdW radii of the atoms used for the exclusion of gridpoints near the nuclei. Options are
    ``cosmo`` – COSMO VdW radii, defined for all atoms (default); ``bw`` – Breneman, Wiberg radii,
    only defined for very few atom types.
    """
    dipole: bool | None = None
    """If true, the charges also reproduce the total dipole moment (default ``false``)."""
    # > RESP charges
    respwa: float | None = None
    """Penalty value a of the RESP restraint (default 0.0005)."""
    respwb: float | None = None
    """Penalty value b of the RESP restraint (default 0.1)."""
    resppenalty: Literal["hyperbolic", "quadratic"] | None = None
    """Penalty function of the RESP restraint (default ``hyperbolic``)."""
    respwfile: InputFilePath | None = None
    """
    File with the individual weights (a parameters) for each atom. Format similar to a ``.xyz``
    file: number of atoms, a comment line, then one value per atom.
    """
    respqreffile: InputFilePath | None = None
    """
    File with reference charges q0 per atom (default zero). Same format as ``RESPWFile``; weights
    and reference charges must be given in two different files.
    """

    @field_validator("respwfile", "respqreffile", mode="before")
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
