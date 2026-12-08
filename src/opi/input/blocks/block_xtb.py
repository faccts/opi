from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputString
from opi.input.simple_keywords import Solvent

__all__ = ("BlockXtb",)


class BlockXtb(BlockABC):
    """
    Class to model %xtb block in ORCA.

    Controls the extended tight-binding (xTB) methods, e.g. implicit solvation.
    """

    _name: str = "xtb"
    xtbversion: int | None = None
    xtbinputstring: InputString | None = None
    """Parse a string to the ``otool_xtb`` call."""
    xtbinputstring2: InputString | None = None
    """Parse a second string to the ``otool_xtb`` call."""
    etemp: float | None = None
    """Control the electronic temperature ``--etemp`` in ``otool_xtb``."""
    doalpb: bool | None = None
    """Activate ALPB solvation in the ``xtb`` run."""
    alpbsolvent: InputString | None = None
    """Control the ``<solvent>`` used for ALPB."""
    doddcosmo: bool | None = None
    """Activate DDCOSMO solvation in the ``xtb`` run."""
    ddcosmosolvent: InputString | None = None
    """Control the ``<solvent>`` used for DDCOSMO."""
    docpcmx: bool | None = None
    """Activate CPCMX solvation in the ``xtb`` run."""
    cpcmxsolvent: InputString | None = None
    """Control the ``<solvent>`` used in CPCMX."""
    epsilon: float | None = None
    """Control the dielectric constant, only for ddCOSMO."""
    ceh: bool | None = None
    accuracy: float | None = None
    """Accuracy setting for ``--acc`` in ``otool_xtb``; default is ORCA's accuracy × 1.e6."""
    acc: float | None = None
    maxcore: int | None = None
    """Memory in MB reserved for the ``xtb`` run; default is ORCA's ``maxcore`` setting."""
    nprocs: int | None = None
    """
    Control the number of processors for the ``otool_xtb`` run; default is ORCA's ``PAL`` setting.
    """
    randomseed: bool | None = None
    bhess: bool | None = None

    @field_validator(
        "xtbinputstring",
        "xtbinputstring2",
        "alpbsolvent",
        "ddcosmosolvent",
        "cpcmxsolvent",
        mode="before",
    )
    @classmethod
    def init_inputstring(cls, string: str | Solvent | InputString) -> InputString:
        """
        Parameters
        ----------
        string : str | Solvent | InputString
            Plain string or solvent, written in quotes.
        """
        if isinstance(string, Solvent):
            return InputString(string=string.value.lower())
        elif isinstance(string, str):
            return InputString(string=string)
        else:
            return string
