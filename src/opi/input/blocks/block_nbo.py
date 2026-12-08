from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputString

__all__ = ("BlockNbo",)


class BlockNbo(BlockABC):
    """
    Class to model %nbo block in ORCA.

    Controls the natural bond orbital (NBO) analysis with the external NBO program.
    """

    _name: str = "nbo"

    nbokeylist: InputString | None = None
    """
    ``$NBO`` keylist passed to the NBO program, given in full including ``$NBO`` and ``$END``,
    e.g. ``"$NBO NBO NPA AONBO=C ARCHIVE $END"`` (what ``! NBO`` sets). The syntax is given by the
    NBO6.x/NBO7.x manual.
    """
    delkeylist: InputString | None = None
    """
    ``$DEL`` keylist for NBO deletions, e.g. ``"$DEL LEWIS DELETE 1 ELEMENT 3 11 $END"``. Per
    deletion ORCA calculates a new Fock matrix on the basis of an NBO density corresponding to the
    deletions.
    """
    corekeylist: InputString | None = None
    """``$CORE`` keylist passed to the NBO program (``"$CORE ... $END"``)."""
    nrtstrkeylist: InputString | None = None
    """``$NRTSTR`` keylist passed to the NBO program (``"$NRTSTR ... $END"``)."""
    npepakeylist: InputString | None = None
    """``$NPEPA`` keylist passed to the NBO program (``"$NPEPA ... $END"``)."""

    @field_validator(
        "nbokeylist", "delkeylist", "corekeylist", "nrtstrkeylist", "npepakeylist", mode="before"
    )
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
