from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("AuxBasisSet",)


class AuxBasisSet(SimpleKeywordBox):
    """Enum to store all simple keywords of type AuxBasisSet."""

    AUTOAUX = ORCAKeyword("autoaux")
    """ORCAKeyword: Automatically generate AuxJ, AuxJK, and AuxC auxiliary basis sets."""
    AUTOAUXTRIM = ORCAKeyword("autoauxtrim")
    """ORCAKeyword: trims the autoaux basis."""
    AUG_CC_PV5Z_C = ORCAKeyword("aug-cc-pv5z/c")
    """ORCAKeyword: Basis set. Elements: H-Ne, Al-Ar, Ga-Kr."""
    AUG_CC_PV5Z_JK = ORCAKeyword("aug-cc-pv5z/jk")
    """ORCAKeyword: Basis set. Elements: H, B-F, Al-Cl, Ga-Br."""
    AUG_CC_PV5Z_PP_OPTRI = ORCAKeyword("aug-cc-pv5z-pp-optri")
    """ORCAKeyword: Basis set. Elements: Cu-Zn, Ag-Cd, Au-Hg."""
    AUG_CC_PV6Z_C = ORCAKeyword("aug-cc-pv6z/c")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar."""
    AUG_CC_PVDZ_PP_C = ORCAKeyword("aug-cc-pvdz-pp/c")
    """
    ORCAKeyword: For use with the respective aug-cc-pVnZ-PP orbital basis. Elements: Cu-Kr, Y-Xe,
    Hf-Rn.
    """
    AUG_CC_PVDZ_C = ORCAKeyword("aug-cc-pvdz/c")
    """
    ORCAKeyword: For use with the respective aug-cc-pVnZ orbital basis. Elements: H-He, Be-Ne,
    Mg-Ar, Ga-Kr.
    """
    AUG_CC_PVDZ_PP_OPTRI = ORCAKeyword("aug-cc-pvdz-pp-optri")
    """
    ORCAKeyword: For use with the respective aug-cc-pVnZ-PP-F12 orbital basis. Elements: Cu-Zn,
    Ag-Cd, Au-Hg.
    """
    AUG_CC_PVQZ_PP_C = ORCAKeyword("aug-cc-pvqz-pp/c")
    """ORCAKeyword: Basis set. Elements: Cu-Kr, Y-Xe, Hf-Rn."""
    AUG_CC_PVQZ_C = ORCAKeyword("aug-cc-pvqz/c")
    """ORCAKeyword: Basis set. Elements: H-He, Be-Ne, Mg-Ar, Sc-Kr."""
    AUG_CC_PVQZ_JK = ORCAKeyword("aug-cc-pvqz/jk")
    """ORCAKeyword: Basis set. Elements: H, B-F, Al-Cl, Ga-Br."""
    AUG_CC_PVQZ_PP_OPTRI = ORCAKeyword("aug-cc-pvqz-pp-optri")
    """ORCAKeyword: Basis set. Elements: Cu-Zn, Ag-Cd, Au-Hg."""
    AUG_CC_PVTZ_PP_C = ORCAKeyword("aug-cc-pvtz-pp/c")
    """ORCAKeyword: Basis set. Elements: Cu-Kr, Y-Xe, Hf-Rn."""
    AUG_CC_PVTZ_C = ORCAKeyword("aug-cc-pvtz/c")
    """ORCAKeyword: Basis set. Elements: H-He, Be-Ne, Mg-Ar, Sc-Kr."""
    AUG_CC_PVTZ_JK = ORCAKeyword("aug-cc-pvtz/jk")
    """
    ORCAKeyword: For use with the respective aug-cc-pVnZ orbital basis. Elements: H, B-F, Al-Cl,
    Ga-Br.
    """
    AUG_CC_PVTZ_PP_OPTRI = ORCAKeyword("aug-cc-pvtz-pp-optri")
    """ORCAKeyword: Basis set. Elements: Cu-Zn, Ag-Cd, Au-Hg."""
    AUG_CC_PWCV5Z_C = ORCAKeyword("aug-cc-pwcv5z/c")
    """ORCAKeyword: Basis set. Elements: H-Ne, Al-Ar."""
    AUG_CC_PWCV5Z_PP_OPTRI = ORCAKeyword("aug-cc-pwcv5z-pp-optri")
    """ORCAKeyword: Basis set. Elements: Cu-Zn, Ag-Cd, Au-Hg."""
    AUG_CC_PWCVDZ_PP_C = ORCAKeyword("aug-cc-pwcvdz-pp/c")
    """
    ORCAKeyword: For use with the respective aug-cc-pwCVnZ-PP orbital basis. Elements: Cu-Kr, Y-Xe,
    Hf-Rn.
    """
    AUG_CC_PWCVDZ_C = ORCAKeyword("aug-cc-pwcvdz/c")
    """
    ORCAKeyword: For use with the respective aug-cc-pwCVnZ orbital basis, equals ``aug-cc-pVnZ/C``
    for H and He. Elements: H-He, B-Ne, Al-Ar, Ga-Kr.
    """
    AUG_CC_PWCVDZ_PP_OPTRI = ORCAKeyword("aug-cc-pwcvdz-pp-optri")
    """
    ORCAKeyword: For use with the respective aug-cc-pwCVnZ-PP-F12 orbital basis. Elements: Cu-Zn,
    Ag-Cd, Au-Hg.
    """
    AUG_CC_PWCVQZ_PP_C = ORCAKeyword("aug-cc-pwcvqz-pp/c")
    """ORCAKeyword: Basis set. Elements: Cu-Kr, Y-Xe, Hf-Rn."""
    AUG_CC_PWCVQZ_C = ORCAKeyword("aug-cc-pwcvqz/c")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar, Ga-Kr."""
    AUG_CC_PWCVQZ_PP_OPTRI = ORCAKeyword("aug-cc-pwcvqz-pp-optri")
    """ORCAKeyword: Basis set. Elements: Cu-Zn, Ag-Cd, Au-Hg."""
    AUG_CC_PWCVTZ_PP_C = ORCAKeyword("aug-cc-pwcvtz-pp/c")
    """ORCAKeyword: Basis set. Elements: Cu-Kr, Y-Xe, Hf-Rn."""
    AUG_CC_PWCVTZ_C = ORCAKeyword("aug-cc-pwcvtz/c")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar, Sc-Kr."""
    AUG_CC_PWCVTZ_PP_OPTRI = ORCAKeyword("aug-cc-pwcvtz-pp-optri")
    """ORCAKeyword: Basis set. Elements: Cu-Zn, Ag-Cd, Au-Hg."""
    CC_PCVDZ_F12_MP2FIT = ORCAKeyword("cc-pcvdz-f12-mp2fit")
    """ORCAKeyword: For use with the respective cc-pCVnZ-F12 orbital basis. Elements: Li-Ar."""
    CC_PCVDZ_F12_OPTRI = ORCAKeyword("cc-pcvdz-f12-optri")
    """ORCAKeyword: For use with the respective cc-pCVnZ-PP-F12 orbital basis. Elements: Li-Ar."""
    CC_PCVQZ_F12_MP2FIT = ORCAKeyword("cc-pcvqz-f12-mp2fit")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    CC_PCVQZ_F12_OPTRI = ORCAKeyword("cc-pcvqz-f12-optri")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    CC_PCVTZ_F12_MP2FIT = ORCAKeyword("cc-pcvtz-f12-mp2fit")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    CC_PCVTZ_F12_OPTRI = ORCAKeyword("cc-pcvtz-f12-optri")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    CC_PV5Z_C = ORCAKeyword("cc-pv5z/c")
    """ORCAKeyword: Basis set. Elements: H-Ar, Ga-Kr."""
    CC_PV5Z_JK = ORCAKeyword("cc-pv5z/jk")
    """ORCAKeyword: Basis set. Elements: H, B-F, Al-Cl, Ga-Br."""
    CC_PV6Z_C = ORCAKeyword("cc-pv6z/c")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar."""
    CC_PVDZ_F12_MP2FIT = ORCAKeyword("cc-pvdz-f12-mp2fit")
    """ORCAKeyword: For use with the respective cc-pVnZ-F12 orbital basis. Elements: H-Ar."""
    CC_PVDZ_PP_F12_MP2FIT = ORCAKeyword("cc-pvdz-pp-f12-mp2fit")
    """
    ORCAKeyword: For use with the respective cc-pVnZ-PP-F12 orbital basis. Elements: Ga-Kr, In-Xe,
    Tl-Rn.
    """
    CC_PVDZ_PP_C = ORCAKeyword("cc-pvdz-pp/c")
    """
    ORCAKeyword: For use with the respective cc-pVnZ-PP orbital basis. Elements: Cu-Kr, Y-Xe, Hf-Rn.
    """
    CC_PVDZ_C = ORCAKeyword("cc-pvdz/c")
    """ORCAKeyword: For use with the respective cc-pVnZ orbital basis. Elements: H-Ar, Ga-Kr."""
    CC_PVDZ_F12_CABS = ORCAKeyword("cc-pvdz-f12-cabs")
    """
    ORCAKeyword: For use with the respective cc-pVnZ-F12 orbital basis. Elements: H, B-Ne, Al-Ar.
    """
    CC_PVDZ_F12_OPTRI = ORCAKeyword("cc-pvdz-f12-optri")
    """ORCAKeyword: Identical to the ``cc-pVDZ-F12-CABS`` basis. Elements: H-Ar."""
    CC_PVDZ_PP_F12_OPTRI = ORCAKeyword("cc-pvdz-pp-f12-optri")
    """
    ORCAKeyword: For use with the respective cc-pVnZ-PP-F12 orbital basis. Elements: Ga-Kr, In-Xe,
    Tl-Rn.
    """
    CC_PVQZ_F12_MP2FIT = ORCAKeyword("cc-pvqz-f12-mp2fit")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    CC_PVQZ_PP_F12_MP2FIT = ORCAKeyword("cc-pvqz-pp-f12-mp2fit")
    """ORCAKeyword: Basis set. Elements: Ga-Kr, In-Xe, Tl-Rn."""
    CC_PVQZ_PP_C = ORCAKeyword("cc-pvqz-pp/c")
    """ORCAKeyword: Basis set. Elements: Cu-Kr, Y-Xe, Hf-Rn."""
    CC_PVQZ_C = ORCAKeyword("cc-pvqz/c")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Kr."""
    CC_PVQZ_F12_CABS = ORCAKeyword("cc-pvqz-f12-cabs")
    """ORCAKeyword: Basis set. Elements: H, B-Ne, Al-Ar."""
    CC_PVQZ_F12_OPTRI = ORCAKeyword("cc-pvqz-f12-optri")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    CC_PVQZ_JK = ORCAKeyword("cc-pvqz/jk")
    """ORCAKeyword: Basis set. Elements: H, B-F, Al-Cl, Ga-Br."""
    CC_PVQZ_PP_F12_OPTRI = ORCAKeyword("cc-pvqz-pp-f12-optri")
    """ORCAKeyword: Basis set. Elements: Ga-Kr, In-Xe, Tl-Rn."""
    CC_PVTZ_F12_MP2FIT = ORCAKeyword("cc-pvtz-f12-mp2fit")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    CC_PVTZ_PP_F12_MP2FIT = ORCAKeyword("cc-pvtz-pp-f12-mp2fit")
    """ORCAKeyword: Basis set. Elements: Ga-Kr, In-Xe, Tl-Rn."""
    CC_PVTZ_PP_C = ORCAKeyword("cc-pvtz-pp/c")
    """ORCAKeyword: Basis set. Elements: Cu-Kr, Y-Xe, Hf-Rn."""
    CC_PVTZ_C = ORCAKeyword("cc-pvtz/c")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Kr."""
    CC_PVTZ_F12_CABS = ORCAKeyword("cc-pvtz-f12-cabs")
    """ORCAKeyword: Basis set. Elements: H, B-Ne, Al-Ar."""
    CC_PVTZ_F12_OPTRI = ORCAKeyword("cc-pvtz-f12-optri")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    CC_PVTZ_JK = ORCAKeyword("cc-pvtz/jk")
    """
    ORCAKeyword: For use with the respective cc-pVnZ orbital basis. Elements: H, B-F, Al-Cl, Ga-Br.
    """
    CC_PVTZ_PP_F12_OPTRI = ORCAKeyword("cc-pvtz-pp-f12-optri")
    """ORCAKeyword: Basis set. Elements: Ga-Kr, In-Xe, Tl-Rn."""
    CC_PWCV5Z_C = ORCAKeyword("cc-pwcv5z/c")
    """ORCAKeyword: Basis set. Elements: H-Ne, Al-Ar."""
    CC_PWCVDZ_PP_C = ORCAKeyword("cc-pwcvdz-pp/c")
    """
    ORCAKeyword: For use with the respective cc-pwCVnZ-PP orbital basis. Elements: Cu-Kr, Y-Xe,
    Hf-Rn.
    """
    CC_PWCVDZ_C = ORCAKeyword("cc-pwcvdz/c")
    """
    ORCAKeyword: For use with the respective cc-pwCVnZ orbital basis, equals ``cc-pVnZ/C`` for H and
    He. Elements: H-He, B-Ne, Al-Ar, Ga-Kr.
    """
    CC_PWCVQZ_PP_C = ORCAKeyword("cc-pwcvqz-pp/c")
    """ORCAKeyword: Basis set. Elements: Cu-Kr, Y-Xe, Hf-Rn."""
    CC_PWCVQZ_C = ORCAKeyword("cc-pwcvqz/c")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar, Ga-Kr."""
    CC_PWCVTZ_PP_C = ORCAKeyword("cc-pwcvtz-pp/c")
    """ORCAKeyword: Basis set. Elements: Cu-Kr, Y-Xe, Hf-Rn."""
    CC_PWCVTZ_C = ORCAKeyword("cc-pwcvtz/c")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar, Sc-Kr."""
    DEF_J = ORCAKeyword("def/j")
    """ORCAKeyword: AuxBasisSet."""
    DEF2_MSVP_J = ORCAKeyword("def2-msvp/j")
    """ORCAKeyword: AuxBasisSet."""
    DEF2_MTZVP_J = ORCAKeyword("def2-mtzvp/j")
    """ORCAKeyword: Basis set. Elements: H-Lr."""
    DEF2_MTZVPP_J = ORCAKeyword("def2-mtzvpp/j")
    """ORCAKeyword: Basis set. Elements: H-Lr."""
    DEF2_QZVPP_C = ORCAKeyword("def2-qzvpp/c")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    DEF2_QZVPPD_C = ORCAKeyword("def2-qzvppd/c")
    """ORCAKeyword: Basis set. Elements: H-La, Hf-Rn."""
    DEF2_SVP_C = ORCAKeyword("def2-svp/c")
    """ORCAKeyword: For use with the respective def2 orbital basis. Elements: H-Rn."""
    DEF2_SVPD_C = ORCAKeyword("def2-svpd/c")
    """ORCAKeyword: Basis set. Elements: H-La, Hf-Rn."""
    DEF2_TZVP_C = ORCAKeyword("def2-tzvp/c")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    DEF2_TZVPD_C = ORCAKeyword("def2-tzvpd/c")
    """ORCAKeyword: Basis set. Elements: H-La, Hf-Rn."""
    DEF2_TZVPP_C = ORCAKeyword("def2-tzvpp/c")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    DEF2_TZVPPD_C = ORCAKeyword("def2-tzvppd/c")
    """ORCAKeyword: Basis set. Elements: H-La, Hf-Rn."""
    DEF2_J = ORCAKeyword("def2/j")
    """
    ORCAKeyword: Weigend's "universal" Coulomb-fitting basis suitable for all def2 and def type
    basis sets. Assumes the use of ECPs beyond Kr (do not use with DKH/ZORA/X2C). Elements: H-Lr.
    """
    DEF2_JK = ORCAKeyword("def2/jk")
    """ORCAKeyword: Coulomb+Exchange fitting for all def2 basis sets. Elements: H-Rn."""
    DEF2_JKSMALL = ORCAKeyword("def2/jksmall")
    """ORCAKeyword: Reduced version of ``def2/JK``. Elements: H-Ra, Th-Lr."""
    DGAUSS_A1_J = ORCAKeyword("dgauss-a1/j")
    """ORCAKeyword: DGauss A1 Coulomb fitting basis set."""
    DGAUSS_A2_J = ORCAKeyword("dgauss-a2/j")
    """ORCAKeyword: DGauss A2 Coulomb fitting basis set."""
    MIN_J = ORCAKeyword("min/j")
    """ORCAKeyword: AuxBasisSet."""
    SARC_J = ORCAKeyword("sarc/j")
    """
    ORCAKeyword: General-purpose Coulomb-fitting basis set for all-electron calculations. Consists
    of the decontracted def2/J up to Kr and of our own auxiliary basis sets for the rest of the
    periodic table. Appropriate for use in DKH or ZORA calculations with the recontracted versions
    of the all-electron def2 basis sets (up to Kr) and the SARC basis sets for the heavier elements.
    Elements: H-Rn, Ac-Lr.
    """
    SARC2_DKH_QZV_JK = ORCAKeyword("sarc2-dkh-qzv/jk")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    SARC2_DKH_QZVP_JK = ORCAKeyword("sarc2-dkh-qzvp/jk")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    SARC2_ZORA_QZV_JK = ORCAKeyword("sarc2-zora-qzv/jk")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    SARC2_ZORA_QZVP_JK = ORCAKeyword("sarc2-zora-qzvp/jk")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    X2C_J = ORCAKeyword("x2c/j")
    """
    ORCAKeyword: Weigend's Coulomb-fitting basis for the all-electron x2c-XVPall basis sets.
    Elements: H-Rn.
    """
    XFIT_1 = ORCAKeyword("xfit/1")
    """ORCAKeyword: Selects ``XFit/1`` fitting basis."""
    XFIT_2 = ORCAKeyword("xfit/2")
    """ORCAKeyword: Selects ``XFit/2`` fitting basis."""
    XFIT_3 = ORCAKeyword("xfit/3")
    """ORCAKeyword: Selects ``XFit/3`` fitting basis (recommended)."""
    XFIT_4 = ORCAKeyword("xfit/4")
    """ORCAKeyword: Selects ``XFit/4`` fitting basis (recommended)."""
