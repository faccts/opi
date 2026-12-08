from typing import Literal

from opi.input.blocks import BlockABC

__all__ = ("BlockNumgrad",)


class BlockNumgrad(BlockABC):
    """
    Class to model %numgrad block in ORCA.

    Controls the numerical differentiation used for numerical gradients.
    """

    _name: str = "numgrad"

    centraldiff: bool | None = None
    """
    Use two-sided (``true``) or one-sided (``false``) numerical differentiation. Higher order of
    accuracy cannot be combined with ``CentralDiff false``.
    """
    dx: float | None = None
    """Increment in bohr for the differentiation (e.g. 0.005)."""
    transinvar: bool | None = None
    """Take advantage of translational invariance (``true``) or not (``false``)."""
    accuracy: Literal[2, 4, 6, 8] | None = None
    """
    Number of points used for numerical differentiation – ``2`` – two-point; ``4`` – four-point;
    ``6`` – six-point; ``8`` – eight-point numerical differentiation.
    """
