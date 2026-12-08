from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockSurff",)


class BlockSurff(BlockABC):
    """
    Class to model %surff block in ORCA.

    Controls the SURFF force field (Simple, Universal and Robust Force Field), e.g. the topology
    file and the print level.
    """

    _name: str = "surff"

    topofile: InputFilePath | None = None
    """
    A structure file (``.mol``, ``.sdf`` or the ``.surff.tmp`` file generated after the initial
    build) with the same atom ordering as the input to fix a certain topology.
    """
    elecshift: float | None = None
    """
    Multiplier of sum of vdW radii to set the cutoff for charge-transfer and polarization (default
    ``3.5``).
    """
    vdwshift: float | None = None
    """
    Multiplier of sum of vdW radii to set the cutoff for van der Waals interactions (default
    ``6.0``).
    """
    paulishift: float | None = None
    """
    Multiplier of sum of vdW radii to set the cutoff for the Pauli repulsion (default ``2.0``).
    """
    densitythresh: float | None = None
    """Convergence criterion for density and charge models (default ``1e-3``)."""
    bondtype: Literal["harmonic", "morse"] | None = None
    """Type of bond function (default ``Harmonic``)."""
    printlevel: Literal["low", "normal", "high"] | None = None
    """Print level of the output (default ``Low``)."""
    elecengradmine: float | None = None
    """
    An internal threshold for the multipole method. Set it to zero together with ``ElecEnGradMinF``
    to recover full pairwise Coulomb. Do not change otherwise.
    """
    elecengradminf: float | None = None
    """
    An internal threshold for the multipole method. Set it to zero together with ``ElecEnGradMinE``
    to recover full pairwise Coulomb. Do not change otherwise.
    """

    @field_validator("topofile", mode="before")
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
