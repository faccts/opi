from typing import Any, Literal

from pydantic import BaseModel, field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.block_mrci import QdptRel
from opi.input.blocks.util import NumList

__all__ = ("BlockRasci", "RasciRefs")


class RasciRefs(BaseModel):
    """
    Reference space ``refs ... end`` of the `%rasci` block, given as ORCA expression, e.g.
    ``RAS(14: 6 2 / 2 / 18 2)`` (number of correlated electrons: RAS1 orbitals and maximum
    number of holes / RAS2 electrons / RAS3 orbitals and maximum number of electrons),
    ``ORMAS(14: 6 10 12 / 2 0 2 / 18 0 2)`` (up to 25 subspaces given as orbitals, minimum and
    maximum number of electrons) or individual configurations such as ``{ 2 2 2 1 1 0 }``.
    """

    refs: str
    """Reference space expression."""

    def __str__(self) -> str:
        return f"{self.refs} end"


class BlockRasci(BlockABC):
    """
    Class to model %rasci block in ORCA.

    Controls the RASCI/ORMAS module for general CI expansions on top of configuration, RAS or
    ORMAS reference spaces.
    """

    _name: str = "rasci"

    refs: RasciRefs | None = None
    """
    Reference space: RAS, ORMAS or individual configurations, e.g. ``"RAS(14: 6 2 / 2 / 18 2)"``
    for an MRCISD-type expansion (``RAS(14: 6 3 / 2 / 18 3)`` would be MRCISDT).
    """
    irrep: int | NumList | None = None
    """Irreducible representation(s) of the roots (lists as in CASSCF)."""
    mult: int | NumList | None = None
    """Multiplicities of the roots (lists as in CASSCF)."""
    nroots: int | NumList | None = None
    """Number of roots per multiplicity (lists as in CASSCF)."""
    cistep: Literal["accci", "csfci", "treecsf"] | None = None
    """
    CI solver. Options are ``ACCCI`` – accelerated CI as in CASSCF; ``CSFCI`` – CI in CSFs as in
    CASSCF; ``TreeCSF`` – CI in CSFs as in ICE.
    """
    exclevel: int | None = None
    """Excitation level on top of the references (``0`` – none)."""
    rejectinvalidrefs: bool | None = None
    """Reject references of invalid spin and space symmetry before the excitations (as in MRCI)."""
    douv: bool | None = None
    """Compute optical spectra (UV, CD, MCD)."""
    rel: QdptRel | None = None
    """Relativistic sub-block ``rel ... end`` for magnetic properties (e.g. ``DoSOC``)."""

    @field_validator("refs", mode="before")
    @classmethod
    def refs_from_string(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, str):
            return RasciRefs(refs=inp)
        return inp

    @field_validator("irrep", "mult", "nroots", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp
