from typing import Literal

from pydantic import BaseModel, field_validator

from opi.input.blocks import BlockABC

__all__ = ("BlockIce", "IceRefs")


class IceRefs(BaseModel):
    """
    Sub-block ``refs ... end`` of the `%ice` block: starting configurations given as orbital
    occupation numbers of the active orbitals, e.g. ``refs { 2 2 2 2 0 } { 2 2 2 0 2 } end``.

    Attributes
    ----------
    configs: list[list[int]]
        One list of active orbital occupations (0, 1 or 2) per starting configuration.
    """

    configs: list[list[int]]

    def __str__(self) -> str:
        return " ".join("{ " + " ".join(map(str, cfg)) + " }" for cfg in self.configs) + " end"


class BlockIce(BlockABC):
    """
    Class to model %ice block in ORCA.

    Controls ICE-CI, an approximation to full CI in a subspace.
    """

    _name: str = "ice"

    # > Options
    nel: int | None = None
    """Define the number of active electrons."""
    norb: int | None = None
    """Define the number of active orbitals."""
    nroots: int | None = None
    """Number of roots."""
    mult: int | None = None
    """Requested multiplicity."""
    irrep: int | None = None
    """Requested irrep (only supported for ``ICEType CFGs``)."""
    tgen: float | None = None
    """Generator selection threshold controlling the ICE accuracy (default 1e-4)."""
    tvar: float | None = None
    """Variational selection threshold; a negative value means 1e-7*TGen (default 1e-11)."""
    etol: float | None = None
    """Energy convergence tolerance."""
    icetype: Literal["cfgs", "csfs", "dets"] | None = None
    """
    ICE expansion type. Options are ``CFGs`` – The configuration based ICE-CI (default); ``CSFs`` –
    The CSF based ICE-CI; ``DETs`` – The determinant based ICE-CI.
    """
    # > selection
    selstart: bool | None = None
    """Perform the selection in the start-up step; turn off to converge to the lowest state."""
    seliter: bool | None = None
    """Perform the selection in the ICE iterations; turn off to converge to the lowest state."""
    # > automatic active space selection (Auto-ICE)
    nmin: float | None = None
    """
    Upper bound of the MP2 natural orbital occupation number for including an orbital in the
    automatically chosen active space (Auto-ICE).
    """
    nmax: float | None = None
    """
    Lower bound of the MP2 natural orbital occupation number for including an orbital in the
    automatically chosen active space (Auto-ICE).
    """
    # > algorithm details
    usemp2nat: bool | None = None
    """Use MP2 natural orbitals (default ``false``)."""
    useivos: bool | None = None
    """Use improved virtual orbitals (default ``false``)."""
    useqros: bool | None = None
    """For UHF – use quasi-restricted MOs (default ``false``)."""
    integrals: Literal["exact", "ri"] | None = None
    """Exact or RI integral transformation."""
    cimaxiter: int | None = None
    """Max. number of CI iterations in the Davidson procedure (default 64)."""
    cinguessmat: int | None = None
    """Size of the CI guess matrix in the Davidson procedure (default 512)."""
    cimaxdim: int | None = None
    """
    Max. size of expansion space in the Davidson procedure (default 10); Davidson expansion space =
    CIMaxDim * NRoots.
    """
    cimode: int | None = None
    """CI mode (default ``3``, accelerated CI). Other settings are not recommended."""
    csfciwithri: int | None = None
    """``1`` = with RI, ``0`` = without RI; use without RI when NOrb >> NEl (e.g. (30e, 120o))."""
    cipsiorbsweepwindow: int | None = None
    """
    Use in case of large size of the S+D list and small available memory. MOs can be divided into
    chunks (e.g. MOblock = MO/CIPSIOrbSweepWindow).
    """
    cibufferlength: int | None = None
    """
    Scratch space dimension (number of singles/double excitations per CSF), e.g. 10240 ≈ 82 kB
    (factor 8/10³ to get the memory in kB). If the scratch is too small, the program may crash.
    """
    # > startup configurations
    refs: IceRefs | None = None
    """Optional startup configurations, given as occupation numbers of the active orbitals."""
    # > natural orbitals
    natorbs: int | None = None
    """Generates the ``.cipsi.nat`` GBW file containing the natural orbitals (``1``)."""

    @field_validator("refs", mode="before")
    @classmethod
    def refs_from_list(cls, inp: list[list[int]] | IceRefs) -> IceRefs:
        """
        Parameters
        ----------
        inp : list[list[int]] | IceRefs
        """
        if isinstance(inp, list):
            return IceRefs(configs=inp)
        return inp
