from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Dlpno",)


class PNOThresh(SimpleKeywordBox):
    LOOSEPNO = ORCAKeyword("loosepno")
    """ORCAKeyword: Selects loose thresholds for DLPNO-MP2."""
    NORMALPNO = ORCAKeyword("normalpno")
    """ORCAKeyword: (Default) Selects default thresholds for DLPNO-MP2."""
    TIGHTPNO = ORCAKeyword("tightpno")
    """ORCAKeyword: Selects tight thresholds for DLPNO-MP2."""
    MEDIUMPNO = ORCAKeyword("mediumpno")
    """ORCAKeyword: Selects medium DLPNO thresholds proposed by Hansen et al."""
    NORMALPNO_2026 = ORCAKeyword("normalpno/2026")
    """
    ORCAKeyword: Slightly more accurate than the default DLPNO thresholds (closed-shell only, uses the
    iterative MP2 guess for the PNO construction).
    """
    TIGHTPNO_2026 = ORCAKeyword("tightpno/2026")
    """
    ORCAKeyword: More accurate than the tight DLPNO thresholds (closed-shell only, uses the
    iterative MP2 guess for the PNO construction).
    """
    VERYTIGHTPNO = ORCAKeyword("verytightpno")
    """ORCAKeyword: Selects very tight DLPNO thresholds."""


class Dlpno(PNOThresh):
    """Enum to store all simple keywords of type Dlpno."""

    HFLD = ORCAKeyword("hfld")
    """ORCAKeyword: Activates the Hartree Fock plus London Dispersion method."""
    LED = ORCAKeyword("led")
    """ORCAKeyword: Activates LED scheme."""
    ADLD = ORCAKeyword("adld")
    """ORCAKeyword: Activates atomic decomposition of LD."""
    ADEX = ORCAKeyword("adex")
    """ORCAKeyword: Activates atomic decomposition of exchange energy."""
    PNOEXTRAPOLATION = ORCAKeyword("pnoextrapolation")
    """ORCAKeyword: Automatic extrapolation of PNO space.."""
