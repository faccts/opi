from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Esd",)


class Esd(SimpleKeywordBox):
    """Enum to store all simple keywords of type Esd."""

    ESD = ORCAKeyword("esd")
    """ORCAKeyword: Excited state dynamics calculation."""
    ESD_ABS = ORCAKeyword("esd(abs)")
    """ORCAKeyword: Excited state dynamics: absorption spectrum."""
    ESD_CPF = ORCAKeyword("esd(cpf)")
    """ORCAKeyword: Excited state dynamics: circularly polarized fluorescence spectrum."""
    ESD_CPP = ORCAKeyword("esd(cpp)")
    """ORCAKeyword: Excited state dynamics: circularly polarized phosphorescence spectrum."""
    ESD_ECD = ORCAKeyword("esd(ecd)")
    """ORCAKeyword: Excited state dynamics: electronic circular dichroism spectrum."""
    ESD_FLUOR = ORCAKeyword("esd(fluor)")
    """ORCAKeyword: Excited state dynamics: fluorescence spectrum and rate."""
    ESD_IC = ORCAKeyword("esd(ic)")
    """ORCAKeyword: Excited state dynamics: internal conversion rate."""
    ESD_ISC = ORCAKeyword("esd(isc)")
    """ORCAKeyword: Excited state dynamics: intersystem crossing rate."""
    ESD_MCD = ORCAKeyword("esd(mcd)")
    """ORCAKeyword: Excited state dynamics: magnetic circular dichroism spectrum."""
    ESD_PHOSP = ORCAKeyword("esd(phosp)")
    """ORCAKeyword: Excited state dynamics: phosphorescence spectrum and rate."""
    ESD_RR = ORCAKeyword("esd(rr)")
    """ORCAKeyword: Excited state dynamics: resonance Raman spectrum."""
    ESD_RRAMAN = ORCAKeyword("esd(rraman)")
    """ORCAKeyword: Excited state dynamics: resonance Raman spectrum."""
