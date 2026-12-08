from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Sqm",)


class Sqm(SimpleKeywordBox):
    """Enum to store all simple keywords of type Sqm."""

    AM1 = ORCAKeyword("am1")
    """ORCAKeyword: Activates AM1."""
    GFN0_XTB = ORCAKeyword("gfn0-xtb")
    """ORCAKeyword: Activates GFN0-xTB."""
    GFN1_XTB = ORCAKeyword("gfn1-xtb")
    """ORCAKeyword: GFN1-xTB also known as GFN-xTB or XTB1."""
    GFN2_XTB = ORCAKeyword("gfn2-xtb")
    """ORCAKeyword: Activates GFN2-xTB."""
    G_XTB = ORCAKeyword("g-xtb")
    """ORCAKeyword: Activates g-xTB. Experimental, requires a g-xTB xtb binary."""
    MNDO = ORCAKeyword("mndo")
    """ORCAKeyword: Activates MNDO."""
    NATIVE_GFN1_XTB = ORCAKeyword("native-gfn1-xtb")
    """ORCAKeyword: Activates native GFN1-xTB."""
    NATIVE_GFN2_XTB = ORCAKeyword("native-gfn2-xtb")
    """ORCAKeyword: Activates native GFN2-xTB."""
    NDDO_1 = ORCAKeyword("nddo/1")
    """ORCAKeyword: SQM: Semiempirical quantum mechanical methods."""
    NDDO_2 = ORCAKeyword("nddo/2")
    """ORCAKeyword: SQM: Semiempirical quantum mechanical methods."""
    NDDO_MK = ORCAKeyword("nddo/mk")
    """ORCAKeyword: SQM: Semiempirical quantum mechanical methods."""
    PM3 = ORCAKeyword("pm3")
    """ORCAKeyword: Activates PM3."""
    ZINDO_1 = ORCAKeyword("zindo/1")
    """ORCAKeyword: Activates ZINDO/1."""
    ZINDO_2 = ORCAKeyword("zindo/2")
    """ORCAKeyword: Activates ZINDO/2."""
    ZINDO_S = ORCAKeyword("zindo/s")
    """ORCAKeyword: Activates ZINDO/S."""
    ZNDDO_1 = ORCAKeyword("znddo/1")
    """ORCAKeyword: Activates ZNDDO/1."""
    ZNDDO_2 = ORCAKeyword("znddo/2")
    """ORCAKeyword: Activates ZNDDO/2."""
    GFN_XTB = ORCAKeyword("gfn-xtb")
    """ORCAKeyword: Activates GFN1-xTB."""
    NATIVE_GFN_XTB = ORCAKeyword("native-gfn-xtb")
    """ORCAKeyword: Activates native GFN1-xTB."""
    NATIVE_SPGFN1_XTB = ORCAKeyword("native-spgfn1-xtb")
    """ORCAKeyword: Activates native spGFN1-xTB."""
    NATIVE_SPGFN2_XTB = ORCAKeyword("native-spgfn2-xtb")
    """ORCAKeyword: Activates native spGFN2-xTB."""
    NATIVE_SPGFN_XTB = ORCAKeyword("native-spgfn-xtb")
    """ORCAKeyword: Activates native spGFN1-xTB."""
    NATIVE_SPXTB = ORCAKeyword("native-spxtb")
    """ORCAKeyword: Activates native spGFN2-xTB."""
    NATIVE_SPXTB1 = ORCAKeyword("native-spxtb1")
    """ORCAKeyword: Activates native spGFN1-xTB."""
    NATIVE_SPXTB2 = ORCAKeyword("native-spxtb2")
    """ORCAKeyword: Activates native spGFN2-xTB."""
    NATIVE_XTB = ORCAKeyword("native-xtb")
    """ORCAKeyword: Activates native GFN2-xTB."""
    NATIVE_XTB1 = ORCAKeyword("native-xtb1")
    """ORCAKeyword: Activates native GFN1-xTB."""
    NATIVE_XTB2 = ORCAKeyword("native-xtb2")
    """ORCAKeyword: Activates native GFN2-xTB."""
    XTB = ORCAKeyword("xtb")
    """ORCAKeyword: Activates GFN2-xTB."""
    XTB0 = ORCAKeyword("xtb0")
    """ORCAKeyword: Activates GFN0-xTB."""
    XTB1 = ORCAKeyword("xtb1")
    """ORCAKeyword: Activates GFN1-xTB."""
    XTB2 = ORCAKeyword("xtb2")
    """ORCAKeyword: Activates GFN2-xTB."""
