from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("AtomicCharge",)


class AtomicCharge(SimpleKeywordBox):
    """Enum to store all simple keywords of type AtomicCharge."""

    AIM = ORCAKeyword("aim")
    """ORCAKeyword: Produce a WFN file."""
    ALLPOP = ORCAKeyword("allpop")
    """ORCAKeyword: Activates all population analyses."""
    CHELPG = ORCAKeyword("chelpg")
    """ORCAKeyword: Requests calculation of CHELPG charges."""
    CHELPG_LARGE = ORCAKeyword("chelpg(large)")
    """ORCAKeyword: Requests calculation of CHELPG charges with large grid."""
    DENSITYANALYSIS = ORCAKeyword("densityanalysis")
    """ORCAKeyword: Perform density analysis for fragments."""
    FMOPOP = ORCAKeyword("fmopop")
    """ORCAKeyword: Request population analyses for HOMO and LUMO."""
    HIRSHFELD = ORCAKeyword("hirshfeld")
    """ORCAKeyword: Calculate Hirshfeld charges."""
    LOEWDIN = ORCAKeyword("loewdin")
    """ORCAKeyword: Activates Löwdin population analysis."""
    MAYER = ORCAKeyword("mayer")
    """ORCAKeyword: Activates Mayer population analysis."""
    MBIS = ORCAKeyword("mbis")
    """ORCAKeyword: Activates MBIS population analysis."""
    MULLIKEN = ORCAKeyword("mulliken")
    """ORCAKeyword: Activates Mulliken population analysis."""
    NBO = ORCAKeyword("nbo")
    """ORCAKeyword: Activates NPA and NBO analyses. NBO program required."""
    NOAIM = ORCAKeyword("noaim")
    """ORCAKeyword: Do not create a WFN file for usage in AIM analysis."""
    NOFMOPOP = ORCAKeyword("nofmopop")
    """ORCAKeyword: Do not request population analyses for HOMO and LUMO."""
    NOHIRSHFELD = ORCAKeyword("nohirshfeld")
    """ORCAKeyword: Do not calculate Hirshfeld charges."""
    NOLOEWDIN = ORCAKeyword("noloewdin")
    """ORCAKeyword: Deactivates Löwdin population analysis."""
    NOMAYER = ORCAKeyword("nomayer")
    """ORCAKeyword: Deactivates Mayer population analysis."""
    NOMBIS = ORCAKeyword("nombis")
    """ORCAKeyword: Do not calculate Minimal Basis Iterative Stockholder (MBIS) charges."""
    NOMULLIKEN = ORCAKeyword("nomulliken")
    """ORCAKeyword: Deactivates Mulliken population analysis."""
    NONBO = ORCAKeyword("nonbo")
    """ORCAKeyword: Deactivates NBO."""
    NONPA = ORCAKeyword("nonpa")
    """ORCAKeyword: Deactivates NPA and NBO."""
    NOPOP = ORCAKeyword("nopop")
    """ORCAKeyword: Deactivates all population analyses."""
    NOREDUCEDPOP = ORCAKeyword("noreducedpop")
    """ORCAKeyword: Deactivate printing of Loewdin reduced orbital population per MO."""
    NPA = ORCAKeyword("npa")
    """ORCAKeyword: Activates NPA. NBO program required."""
    REDUCEDPOP = ORCAKeyword("reducedpop")
    """ORCAKeyword: Print Loewdin reduced orbital population per MO."""
    RESP = ORCAKeyword("resp")
    """ORCAKeyword: Calculate RESP charges (special CHELPG variant)"""
