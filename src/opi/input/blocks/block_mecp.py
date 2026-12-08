from typing import Any

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath, NumList, format_option

__all__ = ("BlockMecp",)


class BlockMecp(BlockABC):
    """
    Class to model %mecp block in ORCA.

    Controls the optimization of minimum energy crossing points (MECP), where two potential
    energy surfaces cross each other.
    """

    _name: str = "mecp"

    surfcrossopt: bool | None = None
    """Switches on the MECP optimization (alternatively use ``! SurfCrossOpt``)."""
    surfcrossnumfreq: bool | None = None
    """
    Switches on the MECP effective Hessian calculation (alternatively use ``! SurfCrossNumFreq``).
    """
    # > Electronic structure of PES2
    moinp: InputFilePath | None = None
    """Separate MO input (e.g. ``"Myfile.gbw"``) for the second spin state (PES2)."""
    mult: int | None = None
    """Multiplicity of PES2."""
    brokensym: NumList | None = None
    """Broken symmetry for PES2 (e.g. ``1,1``)."""
    # > CASSCF options for PES2
    casscf_nel: int | None = None
    """Number of active space electrons."""
    casscf_norb: int | None = None
    """Number of active orbitals."""
    casscf_mult: NumList | None = None
    """Multiplicities of the CASSCF states (e.g. ``1,3`` for singlet and triplet)."""
    casscf_nroots: NumList | None = None
    """Number of roots for each multiplicity (e.g. ``4,2``)."""
    casscf_bweight: NumList | None = None
    """Relative weights for different multiplicities (e.g. ``2,1``)."""
    casscf_weights: list[NumList] | None = None
    """
    State weights per multiplicity block; entry ``n`` is written as ``CASSCF_Weights[n] = ...``
    (e.g. ``[[0.5, 0.2, 0.2, 0.2], [0.7, 0.3]]``).
    """

    @field_validator("moinp", mode="before")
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

    @field_validator("brokensym", "casscf_mult", "casscf_nroots", "casscf_bweight", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: NumList | list[int] | list[float]) -> NumList:
        """
        Parameters
        ----------
        inp : NumList | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp

    @field_validator("casscf_weights", mode="before")
    @classmethod
    def numlists_from_lists(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : list[NumList | list[int] | list[float]]
        """
        if isinstance(inp, list):
            return [NumList(item) if isinstance(item, list) else item for item in inp]
        return inp

    def format_orca(self) -> str:
        """
        Method to convert instance of BlockABC into a formatted string for the ORCA input file.
        The `casscf_weights` are written as ``casscf_weights[n] = <weights>`` lines.

        Returns
        -------
        str
            Formatted string.
        """
        formatted_string = BlockABC.format_orca(self.model_copy(update={"casscf_weights": None}))
        if self.casscf_weights:
            lines = "".join(
                format_option(f"casscf_weights[{n}]", f"= {weights}")
                for n, weights in enumerate(self.casscf_weights)
            )
            formatted_string = formatted_string.removesuffix("end") + lines + "end"
        return formatted_string
