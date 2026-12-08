from typing import Literal

from opi.input.blocks import BlockABC

__all__ = ("BlockConical",)


class BlockConical(BlockABC):
    """
    Class to model %conical block in ORCA.

    Controls the optimization of minima in the conical intersection seam between two electronic
    states.
    """

    _name: str = "conical"

    method: Literal["gradient_projection", "gp", "gp_nonacme", "ubp"] | None = None
    """
    Method for conical intersection optimizations. Options are ``gradient_projection``/``gp`` – full
    gradient-projection approach, default when NACMEs are available; ``gp_nonacme`` – gradient
    projection without NACMEs; ``ubp`` – updated branching plane method, default when NACMEs are not
    available.
    """
    etol: float | None = None
    """Energy threshold (ΔE_IJ) for the CI optimization (default 1e-4)."""
