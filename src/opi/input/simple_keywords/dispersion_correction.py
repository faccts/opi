from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("DispersionCorrection",)


class DispersionCorrection(SimpleKeywordBox):
    """Enum to store all simple keywords of type DispersionCorrection."""

    ABC = ORCAKeyword("abc")
    """ORCAKeyword: Activates three-body term."""
    D2 = ORCAKeyword("d2")
    """ORCAKeyword: Activates D2 correction."""
    D3 = ORCAKeyword("d3")
    """ORCAKeyword: Activates D3 correction with BJ damping (D3(BJ))."""
    D3ZERO = ORCAKeyword("d3zero")
    """ORCAKeyword: Activates D3 correction with zero damping (D3(0))."""
    D3BJ = ORCAKeyword("d3bj")
    """ORCAKeyword: Activates D3 correction with BJ damping (D3(BJ))."""
    D3TZ = ORCAKeyword("d3tz")
    """ORCAKeyword: Activates special triple-ζ D3 parameterization (only with ``D3ZERO``)."""
    D4 = ORCAKeyword("d4")
    """ORCAKeyword: Activates D4 correction (BJ and ATM included)."""
    NL = ORCAKeyword("nl")
    """ORCAKeyword: Activates non-self-consistent NL correction."""
    SCNL = ORCAKeyword("scnl")
    """ORCAKeyword: Activates self-consistent NL correction."""
    ATM = ORCAKeyword("atm")
    """ORCAKeyword: Activates three-body term, equivalent to ``ABC``."""
    D30 = ORCAKeyword("d30")
    """ORCAKeyword: Activates D3 correction with zero damping (D3(0)), equivalent to ``D3ZERO``."""
    NOVDW = ORCAKeyword("novdw")
    """ORCAKeyword: Deactivates DFT-D dispersion corrections."""
