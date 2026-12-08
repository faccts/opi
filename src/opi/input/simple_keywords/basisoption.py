from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("BasisOption",)


class BasisOption(SimpleKeywordBox):
    """Enum to store all simple keywords of type BasisOption."""

    ANOBASIS = ORCAKeyword("anobasis")
    """ORCAKeyword: Modifies a selected basis."""
    DECONTRACT = ORCAKeyword("decontract")
    """ORCAKeyword: Decontract all (orbital and auxiliary) basis sets."""
    DECONTRACTAUX = ORCAKeyword("decontractaux")
    """ORCAKeyword: Modifies a selected basis."""
    DECONTRACTAUXC = ORCAKeyword("decontractauxc")
    """ORCAKeyword: Decontract the AuxC basis set."""
    DECONTRACTAUXJ = ORCAKeyword("decontractauxj")
    """ORCAKeyword: Decontract the AuxJ basis set."""
    DECONTRACTAUXJK = ORCAKeyword("decontractauxjk")
    """ORCAKeyword: Decontract the AuxJK basis set."""
    DECONTRACTBAS = ORCAKeyword("decontractbas")
    """ORCAKeyword: Decontract the orbital basis sets."""
    DECONTRACTCABS = ORCAKeyword("decontractcabs")
    """ORCAKeyword: Modifies a selected basis."""
    NOANOBASIS = ORCAKeyword("noanobasis")
    """ORCAKeyword: Modifies a selected basis."""
    NODECONTRACT = ORCAKeyword("nodecontract")
    """ORCAKeyword: Modifies a selected basis."""
    NODECONTRACTAUX = ORCAKeyword("nodecontractaux")
    """ORCAKeyword: Modifies a selected basis."""
    NODECONTRACTAUXC = ORCAKeyword("nodecontractauxc")
    """ORCAKeyword: Do not decontract the AuxC basis."""
    NODECONTRACTAUXJ = ORCAKeyword("nodecontractauxj")
    """ORCAKeyword: Do not decontract the AuxJ basis."""
    NODECONTRACTAUXJK = ORCAKeyword("nodecontractauxjk")
    """ORCAKeyword: Do not decontract the AuxJK basis."""
    NODECONTRACTBAS = ORCAKeyword("nodecontractbas")
    """ORCAKeyword: Do not decontract the basis set."""
    NODECONTRACTCABS = ORCAKeyword("nodecontractcabs")
    """ORCAKeyword: Modifies a selected basis."""
    NOUNCONTRACT = ORCAKeyword("nouncontract")
    """ORCAKeyword: Modifies a selected basis."""
    NOUNCONTRACTAUX = ORCAKeyword("nouncontractaux")
    """ORCAKeyword: Modifies a selected basis."""
    NOUNCONTRACTAUXC = ORCAKeyword("nouncontractauxc")
    """ORCAKeyword: Modifies a selected basis."""
    NOUNCONTRACTAUXJ = ORCAKeyword("nouncontractauxj")
    """ORCAKeyword: Modifies a selected basis."""
    NOUNCONTRACTAUXJK = ORCAKeyword("nouncontractauxjk")
    """ORCAKeyword: Modifies a selected basis."""
    NOUNCONTRACTBAS = ORCAKeyword("nouncontractbas")
    """ORCAKeyword: Modifies a selected basis."""
    NOUNCONTRACTCABS = ORCAKeyword("nouncontractcabs")
    """ORCAKeyword: Modifies a selected basis."""
    UNCONTRACT = ORCAKeyword("uncontract")
    """ORCAKeyword: Modifies a selected basis."""
    UNCONTRACTAUX = ORCAKeyword("uncontractaux")
    """ORCAKeyword: Modifies a selected basis."""
    UNCONTRACTAUXC = ORCAKeyword("uncontractauxc")
    """ORCAKeyword: Modifies a selected basis."""
    UNCONTRACTAUXJ = ORCAKeyword("uncontractauxj")
    """ORCAKeyword: Modifies a selected basis."""
    UNCONTRACTAUXJK = ORCAKeyword("uncontractauxjk")
    """ORCAKeyword: Modifies a selected basis."""
    UNCONTRACTBAS = ORCAKeyword("uncontractbas")
    """ORCAKeyword: Modifies a selected basis."""
    UNCONTRACTCABS = ORCAKeyword("uncontractcabs")
    """ORCAKeyword: Modifies a selected basis."""
    CHECKAUXDIFFUSE = ORCAKeyword("checkauxdiffuse")
    """
    ORCAKeyword: Augment auxiliary basis if diffuse functions are detected in orbital basis (maximum
    angular momentum 2).
    """
    CHECKAUXDIFFUSE_L = ORCAKeyword("checkauxdiffuse(l)")
    """
    ORCAKeyword: Augment auxiliary basis if diffuse functions are detected in orbital basis (maximum
    angular momentum ``L``).
    """
