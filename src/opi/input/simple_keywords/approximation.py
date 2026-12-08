from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Approximation",)


class Approximation(SimpleKeywordBox):
    """Enum to store all simple keywords of type Approximation."""

    CLUSTERALL = ORCAKeyword("clusterall")
    """ORCAKeyword: Cluster all grids."""
    COSXCLUSTERALL = ORCAKeyword("cosxclusterall")
    """ORCAKeyword: Cluster cosx grid."""
    COSJXC = ORCAKeyword("cosjxc")
    """ORCAKeyword: Fast but blurry DFT."""
    FMM = ORCAKeyword("fmm")
    """ORCAKeyword: Use FFM approximation."""
    FROZENCORE = ORCAKeyword("frozencore")
    """ORCAKeyword: Frozen core approx. in correlated WFT."""
    NOFROZENCORE = ORCAKeyword("nofrozencore")
    """ORCAKeyword: Do not use frozen core approximation."""
    RI_BUPO_J = ORCAKeyword("ri-bupo/j")
    """ORCAKeyword: Invoke the BUPO approximation."""
    NOBUPO = ORCAKeyword("nobupo")
    """ORCAKeyword: Do not use BUPO approximation."""
    NOCOSX = ORCAKeyword("nocosx")
    """ORCAKeyword: Deactivates RIJCOSX; RIJONX will be activated instead."""
    RCSINGLESFOCK = ORCAKeyword("rcsinglesfock")
    """ORCAKeyword: Use COSX for Fock like single terms in CC."""
    NORCSINGLESFOCK = ORCAKeyword("norcsinglesfock")
    """ORCAKeyword: Do not use COSX for Fock like single terms in CC."""
    RI = ORCAKeyword("ri")
    """ORCAKeyword: Activates RI-J (uses Split-RI-J by default)."""
    NORI = ORCAKeyword("nori")
    """ORCAKeyword: Deactivates RI treatments."""
    RIJCOSX = ORCAKeyword("rijcosx")
    """ORCAKeyword: Activates RIJCOSX."""
    NORIJCOSX = ORCAKeyword("norijcosx")
    """ORCAKeyword: Deactivates RIJCOSX; RIJONX will be activated instead."""
    RIJKSINGLESFOCK = ORCAKeyword("rijksinglesfock")
    """ORCAKeyword: Use RIJK for Fock like single terms in CC."""
    NORIJKSINGLESFOCK = ORCAKeyword("norijksinglesfock")
    """ORCAKeyword: Do not use RIJK for Fock like single terms in CC."""
    USESFITTING = ORCAKeyword("usesfitting")
    """ORCAKeyword: Use overlap fitting in cosx."""
    NOSFITTING = ORCAKeyword("nosfitting")
    """ORCAKeyword: Deactivates SFitting."""
    SPLITRIJ = ORCAKeyword("splitrij")
    """ORCAKeyword: Activates Split-RI-J."""
    NOSPLITRIJ = ORCAKeyword("nosplitrij")
    """ORCAKeyword: Approximation for two-electron integrals."""
    RIAO = ORCAKeyword("riao")
    """ORCAKeyword: Approximation for two-electron integrals."""
    RICOSJ = ORCAKeyword("ricosj")
    """ORCAKeyword: Approximation for two-electron integrals."""
    RICOSJX = ORCAKeyword("ricosjx")
    """ORCAKeyword: Approximation for two-electron integrals."""
    RIJK = ORCAKeyword("rijk")
    """ORCAKeyword: Activates RI-JK."""
    RIJONX = ORCAKeyword("rijonx")
    """ORCAKeyword: Activates RIJONX."""
    RIJXC = ORCAKeyword("rijxc")
    """ORCAKeyword: Approximation for two-electron integrals."""
    ADFT = ORCAKeyword("adft")
    """ORCAKeyword: Activates the ADFT approximation with default parameters."""
    ADFT_CC = ORCAKeyword("adft(cc)")
    """
    ORCAKeyword: Activates ADFT with parameters optimized for coupled-cluster calculations (default
    parameterization for elements H–Zn).
    """
    ADFT_HF = ORCAKeyword("adft(hf)")
    """
    ORCAKeyword: Activates ADFT with parameters optimized for Hartree–Fock (default parameterization
    for elements H–Kr).
    """
    ADFT_XALPHA = ORCAKeyword("adft(xalpha)")
    """ORCAKeyword: Activates ADFT with the Xα model."""
    NOSPLITRIJK = ORCAKeyword("nosplitrijk")
    """ORCAKeyword: Deactivates Split-RI-J."""
    NOSPLIT_RI_J = ORCAKeyword("nosplit-ri-j")
    """ORCAKeyword: Deactivates Split-RI-J."""
    RIJDX = ORCAKeyword("rijdx")
    """ORCAKeyword: Activates RIJONX."""
    RI_JK = ORCAKeyword("ri-jk")
    """ORCAKeyword: Activates RI-JK."""
    SPLIT_RI_J = ORCAKeyword("split-ri-j")
    """ORCAKeyword: Activates Split-RI-J."""
