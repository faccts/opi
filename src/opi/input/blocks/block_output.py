from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath, format_option

__all__ = ("BlockOutput",)


class BlockOutput(BlockABC):
    """
    Class to model the %output block in ORCA.

    Controls what is printed to the output file, e.g. the details of population analyses.
    """

    _name: str = "output"
    # > Print control
    printlevel: (
        Literal["nothing", "mini", "small", "normal", "maxi", "large", "huge", "debug"] | None
    ) = None
    """
    Selects default settings for the print array. Options are ``nothing`` – deactivates output
    printing; ``mini``, ``small``, ``normal`` (default), ``maxi``, ``large``, ``huge``, ``debug`` –
    sets the respective print level. ``Print`` settings modify these defaults.
    """
    print: dict[str, int] | None = None
    """
    Print flags, written as ``Print[ <option> ] <value>``, mapping the flag name to its value
    (``0``: turn print off, ``1``: turn print on, some flags accept larger values for more detail),
    e.g. ``{"P_MOs": 1, "P_Basis": 2}``. See the manual for the list of options (``P_InputFile``,
    ``P_Cartesian``, ``P_Basis``, ``P_MOs``, ``P_Mulliken``, ``P_Loewdin``, ``P_Mayer``, ...).
    """
    # > Files
    propfile: bool | None = None
    """Write the property file ``basename.property.txt`` (default ``true``)."""
    jsonpropfile: bool | None = None
    """Additionally write the property file in JSON format (``basename.property.json``)."""
    jsongbwfile: bool | None = None
    """Convert the gbw file to JSON (runs ``orca_2json BaseName.gbw``)."""
    xyzfile: bool | None = None
    """Write the coordinates to an ``.xyz`` file (used for surface plots with gOpenMol)."""
    pickettname: InputFilePath | None = None
    """
    Name of the file that receives the computed VPT2 data and templates for ``.var`` files (input
    for codes like SPCAT).
    """
    dumpactints: bool | None = None
    """Dump the active integrals from a CASSCF calculation in an FCIDUMP file."""
    tcutactints: float | None = None
    """
    Threshold below which active-space Hamiltonian elements are discarded when they are written to
    the FCIDUMP file (default: all integrals are written).
    """

    @field_validator("pickettname", mode="before")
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

    def format_orca(self) -> str:
        """
        Method to convert instance of BlockABC into a formatted string for the ORCA input file.
        The `print` flags are written as ``Print[ <option> ] <value>`` lines.

        Returns
        -------
        str
            Formatted string.
        """
        formatted_string = BlockABC.format_orca(self.model_copy(update={"print": None}))
        if self.print:
            lines = "".join(
                format_option(f"print[ {key} ]", str(value)) for key, value in self.print.items()
            )
            formatted_string = formatted_string.removesuffix("end") + lines + "end"
        return formatted_string
