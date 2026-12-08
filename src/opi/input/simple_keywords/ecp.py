from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Ecp",)


class Ecp(SimpleKeywordBox):
    """Enum to store all simple keywords of type Ecp."""

    CRENBL_ECP = ORCAKeyword("crenbl-ecp")
    """ORCAKeyword: CRENBL effective core potential. Elements: Li-Og."""
    DEFECP = ORCAKeyword("defecp")
    """ORCAKeyword: effective core potentials."""
    DEF2ECP = ORCAKeyword("def2ecp")
    """ORCAKeyword: effective core potentials."""
    DEF2_SD = ORCAKeyword("def2-sd")
    """ORCAKeyword: Basis set. Elements: Rb-Cd."""
    DHF_ECP = ORCAKeyword("dhf-ecp")
    """ORCAKeyword: Basis set. Elements: Rb-Xe."""
    DHFECP = ORCAKeyword("dhfecp")
    """ORCAKeyword: effective core potentials."""
    HAYWADT = ORCAKeyword("haywadt")
    """ORCAKeyword: Hay-Wadt effective core potential. Elements: Na-La, Hf-Bi, U-Pu."""
    LANL1 = ORCAKeyword("lanl1")
    """ORCAKeyword: Basis set. Elements: Na-Ar."""
    LANL2 = ORCAKeyword("lanl2")
    """ORCAKeyword: Basis set. Elements: K-Cu."""
    SDD = ORCAKeyword("sdd")
    """ORCAKeyword: Basis set. Elements: Li, Be."""
    SK_MCDHF_RSC = ORCAKeyword("sk-mcdhf-rsc")
    """ORCAKeyword: Basis set. Elements: Ca, Cu-Kr."""
    VDZP_ECP = ORCAKeyword("vdzp-ecp")
    """ORCAKeyword: Basis set. Elements: B-Mg."""
    DEF2ECP_DEFECP_R2SCAN3C = ORCAKeyword("def2ecp/defecp/r2scan3c")
    """ORCAKeyword: effective core potentials (for r²SCAN-3c)s."""
    DEF2_ECP = ORCAKeyword("def2-ecp")
    """ORCAKeyword: Basis set. Elements: Rb-Xe."""
    DEF_ECP = ORCAKeyword("def-ecp")
    """ORCAKeyword: Basis set. Elements: Fr-Ra."""
    DEF_SD = ORCAKeyword("def-sd")
    """ORCAKeyword: Basis set. Elements: Rb-Cd."""
    LCECP_0 = ORCAKeyword("lcecp-0")
    """ORCAKeyword: Basis set. Elements: La."""
    LCECP_1 = ORCAKeyword("lcecp-1")
    """ORCAKeyword: Basis set. Elements: La."""
    LCECP_2 = ORCAKeyword("lcecp-2")
    """ORCAKeyword: Basis set. Elements: Ce."""
    NOECP = ORCAKeyword("noecp")
    """ORCAKeyword: Remove the default ECP."""
    Q_VSZP_ECP = ORCAKeyword("q-vszp-ecp")
    """ORCAKeyword: Basis set. Elements: Li-Ne."""
