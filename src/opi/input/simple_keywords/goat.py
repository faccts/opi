from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Goat",)


class Goat(SimpleKeywordBox):
    """Enum to store all simple keywords of type Goat."""

    GOAT = ORCAKeyword("goat")
    """ORCAKeyword: Request a default GOAT run."""
    GOAT_COARSE = ORCAKeyword("goat-coarse")
    """ORCAKeyword: Request a GOAT-COARSE run."""
    GOAT_DIVERSITY = ORCAKeyword("goat-diversity")
    """ORCAKeyword: Request a GOAT-DIVERSITY run."""
    GOAT_ENTROPY = ORCAKeyword("goat-entropy")
    """ORCAKeyword: Request a GOAT-ENTROPY run."""
    GOAT_EXPLORE = ORCAKeyword("goat-explore")
    """ORCAKeyword: Request a GOAT-EXPLORE run."""
    GOAT_REACT = ORCAKeyword("goat-react")
    """ORCAKeyword: Request a GOAT-REACT run."""
    GOAT_TS = ORCAKeyword("goat-ts")
    """ORCAKeyword: GOAT Methods."""
