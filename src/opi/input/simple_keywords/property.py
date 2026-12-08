from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Property",)


class Property(SimpleKeywordBox):
    """Enum to store all simple keywords of type Property."""

    NMR = ORCAKeyword("nmr")
    """ORCAKeyword: Calculate NMR parameters."""
    G_TENSOR = ORCAKeyword("g-tensor")
    """ORCAKeyword: Calculate EPR parameters."""
    UCO = ORCAKeyword("uco")
    """
    ORCAKeyword: Generate unrestricted corresponding orbitals and related open-shell analysis files.
    """
    NOUCO = ORCAKeyword("nouco")
    """ORCAKeyword: Do not produce the UHF corresponding orbitals (counterpart of ``UCO``)."""
    UNO = ORCAKeyword("uno")
    """ORCAKeyword: Produce a UHF natural orbitals."""
    NOUNO = ORCAKeyword("nouno")
    """ORCAKeyword: Do not produce the UHF natural orbitals (counterpart of ``UNO``)."""
    RAMAN = ORCAKeyword("raman")
    """ORCAKeyword: Calculate Raman spectrum (Determines default algorithm from context)."""
    RAMAN_1 = ORCAKeyword("raman(1)")
    """ORCAKeyword: Calculate Raman spectrum (Enforces 2n+1 rule)."""
    RAMAN_2 = ORCAKeyword("raman(2)")
    """ORCAKeyword: Calculate Raman spectrum (Enforces asymmetric second-order expression)."""
    DBOC = ORCAKeyword("dboc")
    """ORCAKeyword: Activates calculation of the diagonal Born-Oppenheimer correction."""
    NODBOC = ORCAKeyword("nodboc")
    """ORCAKeyword: Deactivates the diagonal Born-Oppenheimer correction."""
