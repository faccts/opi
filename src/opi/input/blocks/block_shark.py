from typing import Literal

from opi.input.blocks import BlockABC

__all__ = ("BlockShark",)


class BlockShark(BlockABC):
    """
    Class to model %shark block in ORCA.

    Controls the SHARK integral package, e.g. the general contraction algorithm and the print
    level.
    """

    _name: str = "shark"

    # > General Keywords
    usegeneralcontraction: bool | None = None
    """
    Turns the general contraction algorithm on or off. Normally this should not be set manually
    since the program determines the contraction case automatically.
    """
    printlevel: int | None = None
    """
    SHARK print level. Options are ``0`` – Suppress SHARK output; ``1`` – Default amount of output;
    ``2`` – Increased output level; ``>2`` – Debug-level printing (not recommended; produces very
    large amounts of output).
    """
    partialgcflag: Literal[-1, 0, 1] | None = None
    """
    Use of partial general contraction (PGC). Options are ``-1`` – Let the program decide whether to
    use PGC; ``0`` – Do not use PGC; ``1`` – Enforce PGC (even for ANO basis sets).
    """
    fockflag: Literal["shark_libint_hybrid", "force_shark", "force_libint"] | None = None
    """
    Fock matrix implementation. Options are ``SHARK_libint_hybrid`` – Default hybrid mode using both
    SHARK and libint; ``force_shark`` – Force SHARK implementation where possible; ``force_libint``
    – Force libint implementation where possible.
    """
    rijflag: Literal["rij_auto", "split_rij", "split_rij_2003", "rij_regular"] | None = None
    """
    RI-J algorithm. Options are ``RIJ_Auto`` – Default program automatically chooses the best
    algorithm; ``Split_rij`` – SHARK Split-RI-J algorithm; ``Split_rij_2003`` – Highly efficient
    re-implementation of the original 2003 algorithm (most commonly used); ``rij_regular`` –
    Traditional three-center integral evaluation (not recommended).
    """
    # > Distance-dependent pre-screening
    prescreening: Literal["schwartz", "ovlr", "qqr", "csam", "multipole"] | None = None
    """
    Select the prescreening estimator. Options are ``Schwartz``, ``OVLR``, ``QQR``, ``CSAM``,
    ``Multipole``. In practice OVLR and Multipole are highly unstable and are not recommended.
    """
    # > BUPO (RI-BUPO/J)
    extentopt: Literal["ext_seminumeric", "ext_analytic", "ext_numeric"] | None = None
    """
    Define how extents are calculated for BUPO. Options are ``Ext_SemiNumeric`` (default),
    ``Ext_Analytic``, ``Ext_Numeric``.
    """
    tsphere: float | None = None
    """Shell-pair extent cutoff (default 1e-15)."""
    mp_labsmax_bas: int | None = None
    """Maximum L allowed in BAS multipoles (default 32)."""
    mp_labsmin_bas: int | None = None
    """Minimum L allowed in BAS multipoles (default 0)."""
    mp_lmax_bas: int | None = None
    """Bottom-level expansion length (default 10)."""
    mp_lincr_bas: int | None = None
    """Expansion-length increase for subsequent bubble levels (default 4)."""
    mp_rallow_bas: float | None = None
    """Effective-bubble-distance threshold for the far field in bohr (default 1.0)."""
    mp_tscreen_bas: float | None = None
    """Multipole-elimination threshold (default 1e-10)."""
    mp_clusterdim_bas: int | None = None
    """Number of objects in a bottom-level bubble (default 150)."""
    mp_clusterdim2_bas: int | None = None
    """Number of bubbles in a super-bubble in higher levels of the hierarchy (default 3)."""
    mp_nlevels_bas: int | None = None
    """Maximum number of bubble levels in the hierarchy (default 15)."""
