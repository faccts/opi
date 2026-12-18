"""
External program that ORCA calls for energies, gradients and Hessians (`! ExtOpt`).

`ExternalMethod` adds the program to an ORCA input. The servers of the external methods return
one from their `method()`.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from opi.input import Input
    from opi.input.blocks import BlockMethod

__all__ = ("ExternalMethod",)

# > Characters that cannot be passed safely to ORCA within the `Ext_Params` string.
_FORBIDDEN_ARG_CHARS = frozenset(" \t\n\r\"'")


@dataclass(frozen=True)
class ExternalMethod:
    """
    External program that ORCA calls for energies and gradients (`! ExtOpt`).

    Attributes
    ----------
    executable : Path
        Program called by ORCA (`ProgExt`). Its path must not contain whitespace or quotes, as ORCA
        does not quote it when calling the program.
    args : tuple[str, ...], default: ()
        Command line arguments passed to the program (`Ext_Params`).
    max_ncores : int | None, default: None
        Largest number of cores per ORCA calculation that the program accepts. None means no limit.
    """

    executable: Path
    args: tuple[str, ...] = ()
    max_ncores: int | None = None

    def __post_init__(self) -> None:
        if _FORBIDDEN_ARG_CHARS.intersection(str(self.executable)):
            raise ValueError(
                f"The path of the external program {str(self.executable)!r} contains whitespace or"
                " quotes, which ORCA cannot call. Use a path without them, e.g. a symbolic link to"
                " the program."
            )
        for arg in self.args:
            if not arg or _FORBIDDEN_ARG_CHARS.intersection(arg):
                raise ValueError(
                    f"Argument {arg!r} for the external method is empty or contains whitespace or"
                    " quotes, which cannot be passed to the program by ORCA."
                )

    def block(self) -> BlockMethod:
        """
        Create the %method block that points ORCA to the program.

        Returns
        -------
        BlockMethod
        """
        # > Imported here, so that the clients that ORCA starts for every calculation do not
        # > import the input models.
        from opi.input.blocks import BlockMethod

        ext_params = f'"{" ".join(self.args)}"' if self.args else None
        return BlockMethod(ProgExt=str(self.executable), Ext_Params=ext_params)

    def add_to(self, inp: Input, /) -> None:
        """
        Add `! ExtOpt` and the %method block for the program to an input.

        An existing %method block is merged with the new one. Arguments of a program that was
        added before are removed.

        Parameters
        ----------
        inp : Input
            Input to which the external method is added.

        Raises
        ------
        ValueError
            If the input requests more cores than the program accepts.
        """
        from opi.input.blocks import BlockMethod
        from opi.input.simple_keywords import ExternalTools

        if self.max_ncores is not None and inp.ncores is not None and inp.ncores > self.max_ncores:
            raise ValueError(
                f"The input requests {inp.ncores} cores, but the external method accepts at most"
                f" {self.max_ncores}."
            )
        inp.add_simple_keywords(ExternalTools.EXTOPT)
        inp.add_blocks(self.block())
        if not self.args:
            # > Merging keeps the arguments of an earlier program, which the new one must not get
            for block in inp.get_blocks(BlockMethod).values():
                if isinstance(block, BlockMethod):
                    block.Ext_Params = None
