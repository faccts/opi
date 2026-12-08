from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockLoc",)


class BlockLoc(BlockABC):
    """
    Class to model %loc block in ORCA.

    Controls the localization of molecular orbitals, e.g. the localization method.
    """

    _name: str = "loc"
    locmet: (
        Literal[
            "pipekmezey",
            "pm",
            "fosterboys",
            "fb",
            "iaoibo",
            "iaoboys",
            "newboys",
            "ahfb",
            "pmvvo",
            "livvo",
        ]
        | None
    ) = None
    """
    Localization method. Options are ``PipekMezey``/``PM`` – Pipek-Mezey; ``FosterBoys``/``FB`` –
    Foster-Boys; ``IAOIBO`` – IAOIBO; ``IAOBOYS`` – IAOBOYS; ``NEWBOYS`` – Foster-Boys; ``AHFB`` –
    augmented Hessian Foster-Boys; ``PMVVO`` – PM-localized valence virtual orbitals; ``LIVVO`` –
    localized intrinsic valence virtual orbitals.
    """
    locmetvirt: (
        Literal[
            "pipekmezey",
            "pm",
            "fosterboys",
            "fb",
            "iaoibo",
            "iaoboys",
            "newboys",
            "ahfb",
            "pmvvo",
            "livvo",
        ]
        | None
    ) = None
    """If given, used for the virtual space instead of LocMet; the same options are available."""
    printlevel: int | None = None
    """Amount of printing."""
    maxiter: int | None = None
    """Max number of iterations."""
    randomize: bool | None = None
    random: int | None = None
    """
    Seed for the start of the localization. Options are ``0`` – always take the same seed (for
    testing/debug purposes); ``1`` – take a random seed (default).
    """
    occ: bool | None = None
    """Localize the occupied space."""
    virt: bool | None = None
    """Localize the virtual space."""
    t_core: float | None = None
    """
    Energy (in a.u.) defining the first occupied MO to be localized; e.g. ``-99.9`` localizes all
    occupied MOs including core orbitals.
    """
    t_strong: float | None = None
    """Thresh that classifies orbitals into strongly-localized at the printing."""
    t_bond: float | None = None
    """Thresh that classifies orbitals in bond-like at the printing."""
    tol: float | None = None
    """
    Absolute convergence tolerance for the localization sum (default ``1e-6``). In the case of AHFB,
    this is the gradient threshold.
    """
    orbspread: bool | None = None
    """Whether to compute and print the localized orbital spread – sqrt(<i|(r-<i|r|i>)^2|i>)."""
    popmethod: Literal["mulliken", "loewdin"] | None = None
    """
    Population method for the final analysis of the localized orbitals. Options are ``MULLIKEN``
    (default); ``LOEWDIN``.
    """
    iaobasis: (
        Literal["scf_sv", "sto_3g", "mini", "ano_sz", "ano_rcc_mb", "minao_auto_pp"] | None
    ) = None
    """
    Minimal basis for the IAOs. Options are ``SCF_SV`` – basis of MOs obtained from HF/SV
    calculations (default); ``STO_3G`` – STO-3G; ``MINI`` – MINI; ``ANO_SZ`` – ANO-SZ;
    ``ANO_RCC_MB`` – ANO-RCC-MB; ``MINAO_AUTO_PP`` – MINAO-AUTO-PP basis (presumes ECPs beyond Kr).
    """
    loctol: float | None = None
    loctolled: float | None = None
    loctolrel: float | None = None
    dvdnroots: int | None = None
    dvdnrootsfinal: int | None = None
    dvdmaxdim: int | None = None
    dvdmaxiter: int | None = None
    file: InputFilePath | None = None

    @field_validator("file", mode="before")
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
