from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("RelativisticCorrection",)


class RelativisticCorrection(SimpleKeywordBox):
    """Enum to store all simple keywords of type RelativisticCorrection."""

    AMFI = ORCAKeyword("amfi")
    """ORCAKeyword: SOC with the atomic mean-field approximation and one-center integrals."""
    DKH = ORCAKeyword("dkh")
    """ORCAKeyword: Activate the second-order DKH Hamiltonian."""
    DKH1 = ORCAKeyword("dkh1")
    """ORCAKeyword: Activate the first-order DKH Hamiltonian."""
    DKH2 = ORCAKeyword("dkh2")
    """ORCAKeyword: Activate the second-order DKH Hamiltonian."""
    DLU_X2C = ORCAKeyword("dlu-x2c")
    """ORCAKeyword: Activate the X2C Hamiltonian in the DLU approximation."""
    IORA = ORCAKeyword("iora")
    """ORCAKeyword: Activate the IORA Hamiltonian."""
    IORA_RI = ORCAKeyword("iora/ri")
    """ORCAKeyword: RelativisticCorrection."""
    IORAMM_RI = ORCAKeyword("ioramm/ri")
    """ORCAKeyword: RelativisticCorrection."""
    NESC = ORCAKeyword("nesc")
    """
    ORCAKeyword: Activate the normalized elimination of the small component (NESC) Hamiltonian.
    """
    NOSOCENERGY = ORCAKeyword("nosocenergy")
    """ORCAKeyword: RelativisticCorrection."""
    REL1C = ORCAKeyword("rel1c")
    """ORCAKeyword: Enable the one-center approximation."""
    RELDLU = ORCAKeyword("reldlu")
    """ORCAKeyword: Enable the DLU approximation (X2C only)."""
    RELFULL = ORCAKeyword("relfull")
    """ORCAKeyword: Disable the one-center and DLU approximations."""
    RIJCOSX_SOMF = ORCAKeyword("rijcosx-somf")
    """ORCAKeyword: SOMF with RI-J Coulomb and COSX exchange contributions."""
    RIJK_SOMF = ORCAKeyword("rijk-somf")
    """ORCAKeyword: SOMF with RI-J Coulomb and RI-K exchange contributions."""
    RIJONX_SOMF = ORCAKeyword("rijonx-somf")
    """ORCAKeyword: SOMF with RI-J Coulomb and fully analytical exchange contributions."""
    RI_SOMF = ORCAKeyword("ri-somf")
    """
    ORCAKeyword: SOMF with RI-J Coulomb and one-center exchange contributions (alias of ``RI-
    SOMF(1X)``).
    """
    RI_SOMF_1X = ORCAKeyword("ri-somf(1x)")
    """ORCAKeyword: SOMF with RI-J Coulomb and one-center exchange contributions."""
    RI_SOMF_4X = ORCAKeyword("ri-somf(4x)")
    """
    ORCAKeyword: SOMF with RI-J Coulomb and fully analytical exchange contributions (equivalent
    to ``RIJONX-SOMF``).
    """
    RI_SOMF_4XS = ORCAKeyword("ri-somf(4xs)")
    """ORCAKeyword: RelativisticCorrection."""
    SOCENERGY = ORCAKeyword("socenergy")
    """ORCAKeyword: RelativisticCorrection."""
    SOMF = ORCAKeyword("somf")
    """ORCAKeyword: SOMF with fully analytical Coulomb and exchange contributions."""
    SOMF_1X = ORCAKeyword("somf(1x)")
    """ORCAKeyword: SOMF with seminumerical Coulomb and one-center exchange contributions."""
    SOMF_4X = ORCAKeyword("somf(4x)")
    """ORCAKeyword: SOMF with seminumerical Coulomb and fully analytical exchange contributions."""
    SOMF_4XS = ORCAKeyword("somf(4xs)")
    """ORCAKeyword: RelativisticCorrection."""
    VEFF_SOC = ORCAKeyword("veff-soc")
    """
    ORCAKeyword: SOC effective potential with RI-J Coulomb, local X-alpha exchange and local DFT
    correlation contributions.
    """
    VEFF_2X_SOC = ORCAKeyword("veff(-2x)-soc")
    """
    ORCAKeyword: SOC effective potential as with ``VEFF-SOC``, but with the sign of the local
    exchange contribution reversed.
    """
    X2C = ORCAKeyword("x2c")
    """ORCAKeyword: Activate the X2C Hamiltonian."""
    ZEFF_SOC = ORCAKeyword("zeff-soc")
    """ORCAKeyword: SOC with the effective nuclear charge approximation."""
    ZORA = ORCAKeyword("zora")
    """ORCAKeyword: Activate the ZORA Hamiltonian."""
    ZORA_RI = ORCAKeyword("zora/ri")
    """ORCAKeyword: RelativisticCorrection."""
