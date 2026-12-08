from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.fragment import FragList, Fragment, Frags
from opi.input.blocks.util import CaseInsensitiveLiteralModel, InputFilePath, InputString

__all__ = ("FragDefinition", "BlockFrag")


class FragDefinition(Frags):
    """
    Class to model definition `attribute` in `BlockFrag`
    """

    def __str__(self) -> str:
        return super().__str__() + "\nend"


class FragProc(CaseInsensitiveLiteralModel):
    """
    Class to model `fragproc` attribute in `BlockFrag`
    """

    flags: list[
        Literal[
            "extlib",
            "connectivity",
            "atomic",
            "functionalgroups",
            "coarsegrained",
            "notassigned",
            "backbone",
            "seqbackbone",
            "aabackbone",
            "aminoacids",
            "aasidechains",
            "aascfinegrained",
            "nabackbone",
            "nabbfinegrained",
            "seqnabackbone",
            "nucleoticacid",
            "nasidechains",
            "solvents",
            "water",
            "extend",
            "fusebyatoms",
            "delextlib",
            "delconnectivity",
            "delatomic",
            "delfunctionalgroups",
            "delcoarsegrained",
            "delbackbone",
            "delseqbackbone",
            "delaabackbone",
            "delaminoacids",
            "delaasidechains",
            "delaascfinegrained",
            "delnabackbone",
            "delnabbfinegrained",
            "delseqnabackbone",
            "delnucleoticacid",
            "delnasidechains",
            "delsolvents",
            "delwater",
        ]
    ]

    def __str__(self) -> str:
        return ",".join(self.flags)

    @classmethod
    def from_string(cls, inp: str) -> "FragProc":
        """
        Parameters
        ----------
        inp: str

        Returns
        -------
        FragProc
        """
        parts = [part.strip() for part in inp.split(",")]
        return cls(flags=parts)


class BlockFrag(BlockABC):
    """
    Class to model %frag block in ORCA.

    Defines the fragments of the system, e.g. as lists of atoms per fragment.
    """

    _name: str = "frag"

    printlevel: int | None = None
    """Verbose output control for automated fragmentation (default ``1``)."""
    storefrags: bool | None = None
    """Stores assigned fragments in a ``.fragments.xyz`` file (default ``false``)."""
    dointerfragbonds: bool | None = None
    """Automatically detects bonds between fragments for CoVaLED analysis (default ``false``)."""
    fragproc: FragProc | str | None = None
    """Fragmentation procedures to be applied automatically (default ``extlib,connectivity``)."""
    usetopology: bool | None = None
    """Generate main geometry graph based on ``.prms`` file (default ``false``)."""
    printinputflags: bool | None = None
    printinputfrags: bool | None = None
    """Writes a ``%frag`` block equivalent to current calculation fragments (default ``true``)."""
    topolfile: InputFilePath | None = None
    """Topology file name to be used when ``UseTopology true``."""
    definition: FragDefinition | None = None
    """
    Explicit fragment definitions – per fragment the fragment number followed by the list of atoms
    (starting from 0) in curly brackets, e.g. ``1 {0} end`` and ``2 {1:4} end``.
    """
    ghostfrags: FragList | None = None
    """
    Fragments whose atoms are turned into ghost atoms (counterpoise corrections), e.g. ``{1} end``.
    """
    xyzfraglib: InputString | str | None = None
    """Filenames used in ``FragProc Extlib``."""

    @field_validator("definition", mode="before")
    @classmethod
    def frags_str(cls, strings: list[str] | str | None) -> Frags | None:
        """
        Parameters
        ----------
        strings : list[str] | str | None
        """
        if strings is None:
            return None
        try:
            if isinstance(strings, list):
                frags = [Fragment.from_string(s) for s in strings]
            else:
                frags = [Fragment.from_string(strings)]
        except Exception as e:
            raise ValueError(f"Failed to parse constraints: {e}")

        return FragDefinition(frags=frags)

    @field_validator("ghostfrags", mode="before")
    @classmethod
    def frags_from_list(cls, frags: list[int] | FragList | None) -> FragList | None:
        """
        Initializes FragList object given a list of integers

        Parameters
        ----------
        frags : list[int] | FragList | None
        """
        if frags is None:
            return None
        if isinstance(frags, FragList):
            return frags
        else:
            return FragList.init(frags)

    @field_validator("topolfile", mode="before")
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

    @field_validator("xyzfraglib", mode="before")
    @classmethod
    def init_inputstring(cls, string: str | InputString) -> InputString:
        """
        Parameters
        ----------
        string : str | InputString
        """
        if isinstance(string, str):
            return InputString(string=string.strip())
        else:
            return string

    @field_validator("fragproc", mode="before")
    @classmethod
    def init_fragproc(cls, inp: FragProc | str) -> FragProc:
        """
        Parameters
        ----------
        inp: FragProc | str

        Returns
        -------
        FragProc
        """
        if isinstance(inp, str):
            return FragProc.from_string(inp)
        else:
            return inp
