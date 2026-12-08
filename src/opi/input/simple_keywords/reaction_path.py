from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Dhs", "Irc", "Neb", "ReactionPath")


class Neb(SimpleKeywordBox):
    """Nudged elastic band (NEB) keywords for minimum energy paths and transition states."""

    NEB = ORCAKeyword("neb")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    NEB_CI = ORCAKeyword("neb-ci")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    NEB_IDPP = ORCAKeyword("neb-idpp")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    NEB_MMFTS = ORCAKeyword("neb-mmfts")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    NEB_TS = ORCAKeyword("neb-ts")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    FAST_NEB_TS = ORCAKeyword("fast-neb-ts")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    LOOSE_NEB_TS = ORCAKeyword("loose-neb-ts")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    TIGHT_NEB_TS = ORCAKeyword("tight-neb-ts")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    ZOOM_NEB = ORCAKeyword("zoom-neb")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    ZOOM_NEB_CI = ORCAKeyword("zoom-neb-ci")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    ZOOM_NEB_TS = ORCAKeyword("zoom-neb-ts")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""
    FLAT_NEB_TS = ORCAKeyword("flat-neb-ts")
    """ORCAKeyword: NEB for finding minimal energy pathways (and transition states)."""


class Dhs(SimpleKeywordBox):
    """Dewar-Healy-Stewart (DHS) keywords for bracketing transition state searches."""

    DHS = ORCAKeyword("dhs")
    """
    ORCAKeyword: Dewar-Healy-Stewart (DHS) method, a double-ended "bracket" search for the
    transition state between reactant and product (product given in the ``%dhs`` block).
    """
    DHS_TS = ORCAKeyword("dhs-ts")
    """ORCAKeyword: DHS calculation followed by a transition-state optimization."""


class Irc(SimpleKeywordBox):
    """Intrinsic reaction coordinate (IRC) keywords."""

    IRC = ORCAKeyword("irc")
    """
    ORCAKeyword: Follow the intrinsic reaction coordinate from a transition state to reactant and
    product.
    """
    LOOSEIRC = ORCAKeyword("looseirc")
    """ORCAKeyword: IRC with looser convergence tolerance."""
    NORMALIRC = ORCAKeyword("normalirc")
    """ORCAKeyword: IRC with normal convergence tolerance."""
    TIGHTIRC = ORCAKeyword("tightirc")
    """ORCAKeyword: IRC with tight convergence tolerance."""
    VERYTIGHTIRC = ORCAKeyword("verytightirc")
    """ORCAKeyword: IRC with very tight convergence tolerance."""


class ReactionPath(Neb, Dhs, Irc):
    """All keywords for reaction paths and transition state searches between structures."""

    SCANTS = ORCAKeyword("scants")
    """ORCAKeyword: Scan along a coordinate and optimize the transition state from its maximum."""
