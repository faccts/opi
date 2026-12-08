from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("ForceField",)


class ForceField(SimpleKeywordBox):
    """Enum to store all simple keywords of type ForceField."""

    GFN_FF = ORCAKeyword("gfn-ff", alias="xtbff")
    """ORCAKeyword: Activates GFN-FF (synonym ``XTBFF``)."""
    MM = ORCAKeyword("mm")
    """ORCAKeyword: Molecular mechanics."""
    SURFF = ORCAKeyword("surff")
    """
    ORCAKeyword: SURFF (Simple, Universal and Robust Force Field), a general-purpose force field
    for all 118 elements that is built automatically from the structure and the total charge.
    """
