from pathlib import Path
from typing import Any, Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath, NumList

__all__ = ("BlockAutoCI",)


class BlockAutoCI(BlockABC):
    """
    Class to model %autoci block in ORCA.

    Controls the AUTOCI module, which provides automatically generated CI and related correlated
    methods for RHF, ROHF, UHF and CASSCF reference wave functions.
    """

    _name: str = "autoci"
    # > options
    citype: (
        Literal[
            "cid",
            "cisd",
            "cisdt",
            "ccd",
            "ccsd",
            "ccsdt",
            "cepa(0)",
            "qcisd",
            "cc2",
            "cc3",
            "ccsd[t]",
            "ccsd(t)",
            "ccsdt-1",
            "ccsdt-2",
            "ccsdt-3",
            "ccsdt-4",
            "eom-ccsd",
            "fic-mrci",
            "fic-cepa(0)",
            "fic-acpf",
            "fic-aqcc",
            "fic-ddci3",
            "fic-mrcc",
            "ric-mrccsd",
            "fic-nevpt2",
            "fic-nevpt3",
            "fic-nevpt4(sd)",
            "fic-nevptx(sd)",
            "mp2",
            "mp3",
            "mp4(sdq)",
            "mp4",
            "mp5",
        ]
        | None
    ) = None
    """
    Correlation method. Single-reference methods (HF reference) – ``CID``, ``CISD``, ``CISDT``,
    ``CCD``, ``CCSD``, ``CCSDT``, ``CEPA(0)``, ``QCISD``, ``CC2``, ``CC3``, ``CCSD[T]``,
    ``CCSD(T)``, ``CCSDT-1`` to ``CCSDT-4``, ``MP2``, ``MP3``, ``MP4(SDQ)``, ``MP4``, ``MP5``, and
    ``EOM-CCSD`` for excited states. Multi-reference methods (CAS reference) – ``FIC-MRCI``,
    ``FIC-CEPA(0)``, ``FIC-ACPF``, ``FIC-AQCC``, ``FIC-DDCI3``, ``FIC-MRCC``, ``RIC-MRCCSD``,
    ``FIC-NEVPT2``, ``FIC-NEVPT3``, ``FIC-NEVPT4(SD)``, ``FIC-NEVPTX(SD)`` (maximum order set with
    ``NEVPTOrder``).
    """
    stol: float | None = None
    """Residue convergence tolerance (default 1e-6)."""
    flow: float | None = None
    """RIC-MRCCSD flow parameter s (default 0.5)."""
    nevptorder: int | None = None
    """Maximum energy order of the FIC-NEVPTX(SD) expansion."""
    levelshift: float | None = None
    """LevelShift in the DIIS update / denominators (default 0.2)."""
    maxiter: int | None = None
    """Maximum number of iterations (default 50)."""
    maxdiis: int | None = None
    """Depth of the DIIS memory (default 5)."""
    lambdasolver: Literal["diis", "pople", "bhp22"] | None = None
    """
    Solver for the unperturbed CC multiplier equations. ``BHP22`` selects the Davidson-type linear
    solver.
    """
    respsolver: Literal["diis", "pople", "bhp22", "gmres"] | None = None
    """
    Solver for the CC response equations (default ``Pople``). ``GMRES`` is an alternative for
    non-Hermitian response equations when convergence is difficult.
    """
    soc2: bool | None = None
    """
    Explicit two-electron SOC for the CC g-tensor (requires a common gauge origin, not available
    with ``Ori GIAO``).
    """
    diisstartiter: int | None = None
    """Apply DIIS starting at this iteration (default 2, counting starts with 0)."""
    excludehigherexcdiis: bool | None = None
    """Exclude triples and higher excitations from DIIS procedure (default ``false``)."""
    # > CAS reference
    nel: int | None = None
    """Number of active electrons (CAS only)."""
    norb: int | None = None
    """Number of active orbitals (CAS only)."""
    mult: int | NumList | None = None
    """Requested multiplicity block(s) (CAS only), e.g. ``1,3``."""
    nroots: int | NumList | None = None
    """Number of roots for each mult block (CAS only), e.g. ``3,1``."""
    irrep: int | NumList | None = None
    """Requested irrep for each mult block (CAS only)."""
    nthresh: float | None = None
    """Threshold for lin. dependencies in the IC-CSFs basis (CAS only, default 1e-6)."""
    d3tpre: float | None = None
    """Density truncation in D3 (CAS only, default 1e-14)."""
    d4tpre: float | None = None
    """Density truncation in D4 (CAS only, default 1e-14)."""
    d5tpre: float | None = None
    """Density truncation of the 5-RDM (FIC-MRCC only, default 1e-14)."""
    d4step: Literal["efficient"] | None = None
    """
    ``efficient`` avoids the explicit construction of the 4-RDM, which needs less memory but more
    time (FIC-NEVPT4(SD) only, default: 4-RDM kept in memory).
    """
    davidsonopt: int | None = None
    """
    Davidson correction for the FIC-MRCI – ``0`` – none (default); ``1`` – Davidson correction.
    """
    # > technical
    printlevel: int | None = None
    """Amount of printing (1-7, default 3)."""
    trafotype: Literal["nori", "ritrafo"] | None = None
    """Type of integral transformation (default ``NoRI``)."""
    keepints: bool | None = None
    """Keep the transformed integrals on disk (default ``false``)."""
    useoldints: bool | None = None
    """Use the transformed integrals found on disk (default ``false``)."""
    runrohfasuhf: bool | None = None
    """Invokes AUTOCI UHF modules with orbitals from ROHF calculation (default ``false``)."""
    # > EOM-CCSD excited states
    eomcc_guess: Literal["cis", "orbediff"] | None = None
    """Guess vectors of the EOM-CCSD Davidson solver (default ``CIS``)."""
    eomcc_maxdim: int | None = None
    """Davidson expansion space of EOM-CCSD, ``EOMCC_MaxDim`` * ``NRoots`` (default 10)."""
    eomcc_rtol: float | None = None
    """Residual convergence tolerance of EOM-CCSD (default 1e-5)."""
    iroot: int | None = None
    """
    Excited state (``1`` to ``NRoots``) whose gradient is computed or that is optimized
    (default 1).
    """
    followiroot: bool | None = None
    """
    Update ``IRoot`` along a geometry optimization to the root whose transition densities overlap
    most with those of the previous geometry (default ``true``).
    """
    firsthresh: float | None = None
    """Minimum overlap of the transition densities accepted by ``FollowIRoot`` (default 0.5)."""
    # > densities
    density: Literal["none", "linearized", "unrelaxed", "relaxed"] | None = None
    """Type of 1-body density requested (default ``none``)."""
    density2: Literal["none", "linearized", "unrelaxed", "relaxed"] | None = None
    """Type of 2-body density requested (default ``none``)."""
    quintetdensity: Literal["relaxed"] | None = None
    """
    Request the orbital-relaxed quintet density for ``%eprnmr DTensor ss`` with ``DSS quintet``.
    """
    keepdens2: bool | None = None
    """Keep the 2-body density (2RDM) files on disk after the calculation (default ``false``)."""
    natorbs: bool | None = None
    """Generate natural orbitals (not available for all methods, default ``false``)."""
    # > FCIDUMP import
    fc_firstinternal: int | None = None
    """First internal orbital (default -1, deactivated). Orbital numbering starts from 0."""
    fc_lastvirtual: int | None = None
    """Last virtual orbital (default -1, deactivated). Orbital numbering starts from 0."""
    fcidumpfile: InputFilePath | None = None
    """Name of file with MO integrals in FCIDUMP format."""

    @field_validator("mult", "nroots", "irrep", mode="before")
    @classmethod
    def list_to_numlist(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp

    @field_validator("fcidumpfile", mode="before")
    @classmethod
    def path_from_string(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, str | Path):
            return InputFilePath(file=Path(inp))
        return inp
