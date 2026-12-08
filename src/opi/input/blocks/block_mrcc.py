from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputString

__all__ = ("BlockMrcc",)


class BlockMrcc(BlockABC):
    """
    Class to model %mrcc block in ORCA.

    Controls the interface to the MRCC program for higher-order coupled cluster methods.
    """

    _name: str = "mrcc"

    method: InputString | None = None
    """
    Method string passed to Kallay's MRCC program, e.g. ``CCSDT``, ``CCSD(T)``, ``CCSD[T]``,
    ``CCSD(T)_L`` (the lambda version), ``CC3``, ``CCSDT-1a``, ``CCSDT-1b`` or ``CISDT``. The
    excitation level specification can be anything like SD, SDT, SDTQ, SDTQP etc.
    """
    etol: int | None = None
    """Energy convergence tolerance passed to MRCC (the manual's example uses ``9``)."""

    @field_validator("method", mode="before")
    @classmethod
    def init_inputstring(cls, string: str | InputString) -> InputString:
        """
        Parameters
        ----------
        string : str | InputString
        """
        if isinstance(string, str):
            return InputString(string=string.strip())
        return string
