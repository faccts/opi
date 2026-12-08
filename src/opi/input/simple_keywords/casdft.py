from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("CasDft",)


class CasDft(SimpleKeywordBox):
    """
    Enum to store all simple keywords of type CasDft: functionals for CAS-DFT on top of a CASSCF
    wavefunction (MCPDFT, srDFT and CI-DFT), which require the TRAH-CASSCF module (``! TRAH``).
    """

    TLDA = ORCAKeyword("tlda")
    """ORCAKeyword: MCPDFT with translated LDA (defaults to VWN5)."""
    TPBE = ORCAKeyword("tpbe")
    """ORCAKeyword: MCPDFT with translated PBE."""
    TPBE0 = ORCAKeyword("tpbe0")
    """ORCAKeyword: MCPDFT with translated PBE0 (75 % PBE exchange, 25 % exact HF exchange)."""
    CTLDA = ORCAKeyword("ctlda")
    """ORCAKeyword: MCPDFT with complex translated LDA (defaults to VWN5)."""
    CTPBE = ORCAKeyword("ctpbe")
    """ORCAKeyword: MCPDFT with complex translated PBE."""
    CTPBE0 = ORCAKeyword("ctpbe0")
    """ORCAKeyword: MCPDFT with complex translated PBE0 (75 % PBE, 25 % exact HF exchange)."""
    SRLDA = ORCAKeyword("srlda")
    """ORCAKeyword: Long-range CASSCF/short-range DFT (srDFT) with srLDA (VWN5)."""
    SRPBE = ORCAKeyword("srpbe")
    """ORCAKeyword: srDFT with short-range PBE (also known as GWS)."""
    SRPBE0 = ORCAKeyword("srpbe0")
    """ORCAKeyword: srDFT with short-range PBE0 (75 % srPBE exchange, 25 % exact sr HF exchange)."""
    SR_CTLDA = ORCAKeyword("sr-ctlda")
    """ORCAKeyword: srDFT with complex translated srLDA."""
    SR_CTPBE = ORCAKeyword("sr-ctpbe")
    """ORCAKeyword: srDFT with complex translated srPBE."""
    SR_CTPBE0 = ORCAKeyword("sr-ctpbe0")
    """ORCAKeyword: srDFT with complex translated srPBE0."""
    CI_CTLDA = ORCAKeyword("ci-ctlda")
    """ORCAKeyword: CI-DFT variant of the ctLDA MCPDFT functional."""
    CI_CTPBE = ORCAKeyword("ci-ctpbe")
    """ORCAKeyword: CI-DFT variant of the ctPBE MCPDFT functional."""
    CI_CTPBE0 = ORCAKeyword("ci-ctpbe0")
    """ORCAKeyword: CI-DFT variant of the ctPBE0 MCPDFT functional."""
    CI_SRLDA = ORCAKeyword("ci-srlda")
    """ORCAKeyword: CI-DFT variant of the srLDA functional."""
    CI_SRPBE = ORCAKeyword("ci-srpbe")
    """ORCAKeyword: CI-DFT variant of the srPBE functional."""
    CI_SRPBE0 = ORCAKeyword("ci-srpbe0")
    """ORCAKeyword: CI-DFT variant of the srPBE0 functional."""
    CI_SR_CTLDA = ORCAKeyword("ci-sr-ctlda")
    """ORCAKeyword: CI-DFT variant of the sr-ctLDA functional."""
    CI_SR_CTPBE = ORCAKeyword("ci-sr-ctpbe")
    """ORCAKeyword: CI-DFT variant of the sr-ctPBE functional."""
    CI_SR_CTPBE0 = ORCAKeyword("ci-sr-ctpbe0")
    """ORCAKeyword: CI-DFT variant of the sr-ctPBE0 functional."""
