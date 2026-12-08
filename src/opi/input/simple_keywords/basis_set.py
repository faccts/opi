from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("BasisSet",)


class BasisSet(SimpleKeywordBox):
    """Enum to store all simple keywords of type BasisSet."""

    G3_21G = ORCAKeyword("3-21g")
    """ORCAKeyword: Basis set. Elements: H-Cs."""
    G3_21GSP = ORCAKeyword("3-21gsp")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    G4_22GSP = ORCAKeyword("4-22gsp")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    G6_31PLUSPLUSG_2D_2P = ORCAKeyword("6-31++g(2d,2p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSPLUSG_2D_P = ORCAKeyword("6-31++g(2d,p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSPLUSG_2DF_2P = ORCAKeyword("6-31++g(2df,2p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSPLUSG_2DF_2PD = ORCAKeyword("6-31++g(2df,2pd)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSPLUSG_D_P = ORCAKeyword("6-31++g(d,p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSPLUSGSTARSTAR = ORCAKeyword("6-31++g**")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSG_2D_2P = ORCAKeyword("6-31+g(2d,2p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSG_2D_P = ORCAKeyword("6-31+g(2d,p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSG_2D = ORCAKeyword("6-31+g(2d)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSG_2DF_2P = ORCAKeyword("6-31+g(2df,2p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSG_2DF_2PD = ORCAKeyword("6-31+g(2df,2pd)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSG_2DF = ORCAKeyword("6-31+g(2df)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSG_D_P = ORCAKeyword("6-31+g(d,p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSG_D = ORCAKeyword("6-31+g(d)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31PLUSGSTAR = ORCAKeyword("6-31+g*")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    G6_31PLUSGSTARSTAR = ORCAKeyword("6-31+g**")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_311PLUSPLUSG_2D_2P = ORCAKeyword("6-311++g(2d,2p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSPLUSG_2D_P = ORCAKeyword("6-311++g(2d,p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSPLUSG_2DF_2P = ORCAKeyword("6-311++g(2df,2p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSPLUSG_2DF_2PD = ORCAKeyword("6-311++g(2df,2pd)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSPLUSG_3DF_3PD = ORCAKeyword("6-311++g(3df,3pd)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSPLUSG_D_P = ORCAKeyword("6-311++g(d,p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSPLUSGSTARSTAR = ORCAKeyword("6-311++g**")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_2D_2P = ORCAKeyword("6-311+g(2d,2p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_2D_P = ORCAKeyword("6-311+g(2d,p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_2D = ORCAKeyword("6-311+g(2d)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_2DF_2P = ORCAKeyword("6-311+g(2df,2p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_2DF_2PD = ORCAKeyword("6-311+g(2df,2pd)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_2DF = ORCAKeyword("6-311+g(2df)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_3DF_2P = ORCAKeyword("6-311+g(3df,2p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_3DF_3PD = ORCAKeyword("6-311+g(3df,3pd)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_3DF = ORCAKeyword("6-311+g(3df)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_D_P = ORCAKeyword("6-311+g(d,p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSG_D = ORCAKeyword("6-311+g(d)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSGSTAR = ORCAKeyword("6-311+g*")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311PLUSGSTARSTAR = ORCAKeyword("6-311+g**")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G = ORCAKeyword("6-311g")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_2D_2P = ORCAKeyword("6-311g(2d,2p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_2D_P = ORCAKeyword("6-311g(2d,p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_2D = ORCAKeyword("6-311g(2d)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_2DF_2P = ORCAKeyword("6-311g(2df,2p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_2DF_2PD = ORCAKeyword("6-311g(2df,2pd)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_2DF = ORCAKeyword("6-311g(2df)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_3DF_3PD = ORCAKeyword("6-311g(3df,3pd)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_3DF = ORCAKeyword("6-311g(3df)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_D_P = ORCAKeyword("6-311g(d,p)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311G_D = ORCAKeyword("6-311g(d)")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311GSTAR = ORCAKeyword("6-311g*")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_311GSTARSTAR = ORCAKeyword("6-311g**")
    """ORCAKeyword: Basis set. Elements: H-Br."""
    G6_31G = ORCAKeyword("6-31g")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31G_2D_2P = ORCAKeyword("6-31g(2d,2p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31G_2D_P = ORCAKeyword("6-31g(2d,p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31G_2D = ORCAKeyword("6-31g(2d)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31G_2DF_2P = ORCAKeyword("6-31g(2df,2p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31G_2DF_2PD = ORCAKeyword("6-31g(2df,2pd)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31G_2DF = ORCAKeyword("6-31g(2df)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31G_D_P = ORCAKeyword("6-31g(d,p)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31G_D = ORCAKeyword("6-31g(d)")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    G6_31GSTAR = ORCAKeyword("6-31g*")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    G6_31GSTARSTAR = ORCAKeyword("6-31g**")
    """ORCAKeyword: Basis set. Elements: H-Zn."""
    AHGBS_5 = ORCAKeyword("ahgbs-5")
    """ORCAKeyword: Augmented by diffuse functions. Elements: H-Og."""
    AHGBS_7 = ORCAKeyword("ahgbs-7")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    AHGBS_9 = ORCAKeyword("ahgbs-9")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    AHGBSP1_5 = ORCAKeyword("ahgbsp1-5")
    """ORCAKeyword: Polarized variant augmented by diffuse functions. Elements: H-Og."""
    AHGBSP1_7 = ORCAKeyword("ahgbsp1-7")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    AHGBSP1_9 = ORCAKeyword("ahgbsp1-9")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    AHGBSP2_5 = ORCAKeyword("ahgbsp2-5")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    AHGBSP2_7 = ORCAKeyword("ahgbsp2-7")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    AHGBSP2_9 = ORCAKeyword("ahgbsp2-9")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    AHGBSP3_5 = ORCAKeyword("ahgbsp3-5")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    AHGBSP3_7 = ORCAKeyword("ahgbsp3-7")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    AHGBSP3_9 = ORCAKeyword("ahgbsp3-9")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    ANO_PC_0 = ORCAKeyword("ano-pc-0")
    """ORCAKeyword: BasisSet."""
    ANO_PC_0_POL = ORCAKeyword("ano-pc-0-pol")
    """ORCAKeyword: BasisSet."""
    ANO_PV5Z = ORCAKeyword("ano-pv5z")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Zn."""
    ANO_PV6Z = ORCAKeyword("ano-pv6z")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Zn."""
    ANO_PVDZ = ORCAKeyword("ano-pvdz")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Zn."""
    ANO_PVQZ = ORCAKeyword("ano-pvqz")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Zn."""
    ANO_PVTZ = ORCAKeyword("ano-pvtz")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Zn."""
    ANO_RCC_DZP = ORCAKeyword("ano-rcc-dzp")
    """ORCAKeyword: Double-ζ contraction of ``ANO-RCC-Full``. Elements: H-Cm."""
    ANO_RCC_FULL = ORCAKeyword("ano-rcc-full")
    """ORCAKeyword: Complete ANO-RCC basis sets. Elements: H-Cm."""
    ANO_RCC_MB = ORCAKeyword("ano-rcc-mb")
    """ORCAKeyword: Minimal basis (MB) contraction of the ANO-RCC basis set."""
    ANO_RCC_QZP = ORCAKeyword("ano-rcc-qzp")
    """ORCAKeyword: Quadruple-ζ contraction of ``ANO-RCC-Full``. Elements: H-Cm."""
    ANO_RCC_TZP = ORCAKeyword("ano-rcc-tzp")
    """ORCAKeyword: Triple-ζ contraction of ``ANO-RCC-Full``. Elements: H-Cm."""
    ANO_SZ = ORCAKeyword("ano-sz")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Zn."""
    ANO_SZ_DKH_SMALL = ORCAKeyword("ano-sz-dkh-small")
    """ORCAKeyword: BasisSet."""
    APR_CC_PV_QPLUSD_Z = ORCAKeyword("apr-cc-pv(q+d)z")
    """ORCAKeyword: Augmented with sp diffuse functions on Li-Ca. Elements: H-Ar."""
    AUG_ANO_PV5Z = ORCAKeyword("aug-ano-pv5z")
    """ORCAKeyword: ``ANO-pV5Z`` augmented by diffuse functions. Elements: H-Ar, Sc-Zn."""
    AUG_ANO_PVDZ = ORCAKeyword("aug-ano-pvdz")
    """ORCAKeyword: ``ANO-pVDZ`` augmented by diffuse functions. Elements: H-Ar, Sc-Zn."""
    AUG_ANO_PVQZ = ORCAKeyword("aug-ano-pvqz")
    """ORCAKeyword: ``ANO-pVQZ`` augmented by diffuse functions. Elements: H-Ar, Sc-Zn."""
    AUG_ANO_PVTZ = ORCAKeyword("aug-ano-pvtz")
    """ORCAKeyword: ``ANO-pVTZ`` augmented by diffuse functions. Elements: H-Ar, Sc-Zn."""
    AUG_CC_PCV5Z = ORCAKeyword("aug-cc-pcv5z")
    """
    ORCAKeyword: ``cc-pCV5Z`` augmented by diffuse functions, equals ``aug-cc-pV5Z`` for H and He.
    Elements: H-Ar, Ga-Kr.
    """
    AUG_CC_PCV5Z_PP = ORCAKeyword("aug-cc-pcv5z-pp")
    """ORCAKeyword: ``cc-pCV5Z-PP`` augmented by diffuse functions. Elements: Ca, Sr, Ba, Ra."""
    AUG_CC_PCV6Z = ORCAKeyword("aug-cc-pcv6z")
    """
    ORCAKeyword: ``cc-pCV6Z`` augmented by diffuse functions, equals ``aug-cc-pV6Z`` for H and He.
    Elements: H-He, B-Ne, Al-Ar.
    """
    AUG_CC_PCVDZ = ORCAKeyword("aug-cc-pcvdz")
    """
    ORCAKeyword: ``cc-pCVDZ`` augmented by diffuse functions, equals ``aug-cc-pVDZ`` for H and He.
    Elements: H-Ar, Ga-Kr.
    """
    AUG_CC_PCVDZ_PP = ORCAKeyword("aug-cc-pcvdz-pp")
    """ORCAKeyword: ``cc-pCVDZ-PP`` augmented by diffuse functions. Elements: Ca, Sr, Ba, Ra."""
    AUG_CC_PCVQZ = ORCAKeyword("aug-cc-pcvqz")
    """
    ORCAKeyword: ``cc-pCVQZ`` augmented by diffuse functions, equals ``aug-cc-pVQZ`` for H and He.
    Elements: H-Ar, Ga-Kr.
    """
    AUG_CC_PCVQZ_PP = ORCAKeyword("aug-cc-pcvqz-pp")
    """ORCAKeyword: ``cc-pCVQZ-PP`` augmented by diffuse functions. Elements: Ca, Sr, Ba, Ra."""
    AUG_CC_PCVTZ = ORCAKeyword("aug-cc-pcvtz")
    """
    ORCAKeyword: ``cc-pCVTZ`` augmented by diffuse functions, equals ``aug-cc-pVTZ`` for H and He.
    Elements: H-Ar, Ga-Kr.
    """
    AUG_CC_PCVTZ_PP = ORCAKeyword("aug-cc-pcvtz-pp")
    """ORCAKeyword: ``cc-pCVTZ-PP`` augmented by diffuse functions. Elements: Ca, Sr, Ba, Ra."""
    AUG_CC_PV5_PLUSD_Z = ORCAKeyword("aug-cc-pv5(+d)z")
    """ORCAKeyword: ``cc-pV5(+d)Z`` augmented by diffuse functions. Elements: Al-Ar."""
    AUG_CC_PV5Z = ORCAKeyword("aug-cc-pv5z")
    """ORCAKeyword: ``cc-pV5Z`` augmented by diffuse functions. Elements: H-Ar, Sc-Kr."""
    AUG_CC_PV5Z_DK = ORCAKeyword("aug-cc-pv5z-dk")
    """ORCAKeyword: ``cc-pV5Z-DK`` augmented by diffuse functions. Elements: H-Ar, Sc-Kr."""
    AUG_CC_PV5Z_PP = ORCAKeyword("aug-cc-pv5z-pp")
    """
    ORCAKeyword: ``cc-pV5Z-PP`` augmented by diffuse functions. Elements: Ca, Cu-Kr, Sr-Xe, Ba,
    Hf-Rn, Ra.
    """
    AUG_CC_PV6_PLUSD_Z = ORCAKeyword("aug-cc-pv6(+d)z")
    """ORCAKeyword: ``cc-pV6(+d)Z`` augmented by diffuse functions. Elements: Al-Ar."""
    AUG_CC_PV6Z = ORCAKeyword("aug-cc-pv6z")
    """ORCAKeyword: ``cc-pV6Z`` augmented by diffuse functions. Elements: H-He, B-Ne, Al-Ar."""
    AUG_CC_PV7Z = ORCAKeyword("aug-cc-pv7z")
    """ORCAKeyword: Augmented correlation-consistent polarized valence 7-zeta basis set."""
    AUG_CC_PVD_PLUSD_Z = ORCAKeyword("aug-cc-pvd(+d)z")
    """ORCAKeyword: ``cc-pVD(+d)Z`` augmented by diffuse functions. Elements: Al-Ar."""
    AUG_CC_PVDZ = ORCAKeyword("aug-cc-pvdz")
    """ORCAKeyword: ``cc-pVDZ`` augmented by diffuse functions. Elements: H-Ar, Sc-Kr."""
    AUG_CC_PVDZ_DK = ORCAKeyword("aug-cc-pvdz-dk")
    """ORCAKeyword: ``cc-pVDZ-DK`` augmented by diffuse functions. Elements: H-Ar, Sc-Kr."""
    AUG_CC_PVDZ_PP = ORCAKeyword("aug-cc-pvdz-pp")
    """
    ORCAKeyword: ``cc-pVDZ-PP`` augmented by diffuse functions. Elements: Ca, Cu-Kr, Sr-Xe, Ba,
    Hf-Rn, Ra.
    """
    AUG_CC_PVQ_PLUSD_Z = ORCAKeyword("aug-cc-pvq(+d)z")
    """ORCAKeyword: ``cc-pVQ(+d)Z`` augmented by diffuse functions. Elements: Al-Ar."""
    AUG_CC_PVQZ = ORCAKeyword("aug-cc-pvqz")
    """ORCAKeyword: ``cc-pVQZ`` augmented by diffuse functions. Elements: H-Ar, Sc-Kr."""
    AUG_CC_PVQZ_DK = ORCAKeyword("aug-cc-pvqz-dk")
    """
    ORCAKeyword: ``cc-pVQZ-DK`` augmented by diffuse functions. Elements: H-Ar, Sc-Kr, In-Xe, Tl-Rn.
    """
    AUG_CC_PVQZ_PP = ORCAKeyword("aug-cc-pvqz-pp")
    """
    ORCAKeyword: ``cc-pVQZ-PP`` augmented by diffuse functions. Elements: Ca, Cu-Kr, Sr-Xe, Ba,
    Hf-Rn, Ra.
    """
    AUG_CC_PVT_PLUSD_Z = ORCAKeyword("aug-cc-pvt(+d)z")
    """ORCAKeyword: ``cc-pVT(+d)Z`` augmented by diffuse functions. Elements: Al-Ar."""
    AUG_CC_PVTZ = ORCAKeyword("aug-cc-pvtz")
    """ORCAKeyword: ``cc-pVTZ`` augmented by diffuse functions. Elements: H-Ar, Sc-Kr, Ag, Au."""
    AUG_CC_PVTZ_DK = ORCAKeyword("aug-cc-pvtz-dk")
    """
    ORCAKeyword: ``cc-pVTZ-DK`` augmented by diffuse functions. Elements: H-Ar, Sc-Kr, Y-Xe, Hf-Rn.
    """
    AUG_CC_PVTZ_J = ORCAKeyword("aug-cc-pvtz-j")
    """
    ORCAKeyword: Sauer's basis set for accurate hyperfine coupling. Elements: H, B-F, Al-Cl, Sc-Zn,
    Se.
    """
    AUG_CC_PVTZ_PP = ORCAKeyword("aug-cc-pvtz-pp")
    """
    ORCAKeyword: ``cc-pVTZ-PP`` augmented by diffuse functions. Elements: Ca, Cu-Kr, Sr-Xe, Ba,
    Hf-Rn, Ra.
    """
    AUG_CC_PWCV5Z = ORCAKeyword("aug-cc-pwcv5z")
    """
    ORCAKeyword: ``cc-pwCV5Z`` augmented by diffuse functions, equals ``aug-cc-pV5Z`` for H and He.
    Elements: H-Ar, Sc-Kr.
    """
    AUG_CC_PWCV5Z_DK = ORCAKeyword("aug-cc-pwcv5z-dk")
    """
    ORCAKeyword: ``cc-pwCV5Z-DK`` augmented by diffuse functions, equals ``aug-cc-pV5Z-DK`` for H
    and He. Elements: H-Be, Na-Mg, Sc-Zn.
    """
    AUG_CC_PWCV5Z_PP = ORCAKeyword("aug-cc-pwcv5z-pp")
    """
    ORCAKeyword: ``cc-pwCV5Z-PP`` augmented by diffuse functions. Elements: Ca, Cu-Kr, Sr-Xe, Ba,
    Hf-Rn, Ra.
    """
    AUG_CC_PWCVDZ = ORCAKeyword("aug-cc-pwcvdz")
    """
    ORCAKeyword: ``cc-pwCVDZ`` augmented by diffuse functions, equals ``aug-cc-pVDZ`` for H and He.
    Elements: H-Ar, Ga-Kr.
    """
    AUG_CC_PWCVDZ_DK = ORCAKeyword("aug-cc-pwcvdz-dk")
    """
    ORCAKeyword: ``cc-pwCVDZ-DK`` augmented by diffuse functions, equals ``aug-cc-pVDZ-DK`` for H
    and He. Elements: H-Be, Na-Mg, Sc-Zn.
    """
    AUG_CC_PWCVDZ_PP = ORCAKeyword("aug-cc-pwcvdz-pp")
    """
    ORCAKeyword: ``cc-pwCVDZ-PP`` augmented by diffuse functions. Elements: Ca, Cu-Kr, Sr-Xe, Ba,
    Hf-Rn, Ra.
    """
    AUG_CC_PWCVQZ = ORCAKeyword("aug-cc-pwcvqz")
    """
    ORCAKeyword: ``cc-pwCVQZ`` augmented by diffuse functions, equals ``aug-cc-pVQZ`` for H and He.
    Elements: H-Ar, Sc-Kr.
    """
    AUG_CC_PWCVQZ_DK = ORCAKeyword("aug-cc-pwcvqz-dk")
    """
    ORCAKeyword: ``cc-pwCVQZ-DK`` augmented by diffuse functions, equals ``aug-cc-pVQZ-DK`` for H
    and He. Elements: H-Be, Na-Mg, Sc-Zn, In-Xe, Tl-Rn.
    """
    AUG_CC_PWCVQZ_PP = ORCAKeyword("aug-cc-pwcvqz-pp")
    """
    ORCAKeyword: ``cc-pwCVQZ-PP`` augmented by diffuse functions. Elements: Ca, Cu-Kr, Sr-Xe, Ba,
    Hf-Rn, Ra.
    """
    AUG_CC_PWCVTZ = ORCAKeyword("aug-cc-pwcvtz")
    """
    ORCAKeyword: ``cc-pwCVTZ`` augmented by diffuse functions, equals ``aug-cc-pVTZ`` for H and He.
    Elements: H-Ar, Sc-Kr, Ag, Au.
    """
    AUG_CC_PWCVTZ_DK = ORCAKeyword("aug-cc-pwcvtz-dk")
    """
    ORCAKeyword: ``cc-pwCVTZ-DK`` augmented by diffuse functions, equals ``aug-cc-pVTZ-DK`` for H
    and He. Elements: H-Be, Na-Mg, Sc-Zn, Y-Xe, Hf-Rn.
    """
    AUG_CC_PWCVTZ_PP = ORCAKeyword("aug-cc-pwcvtz-pp")
    """
    ORCAKeyword: ``cc-pwCVTZ-PP`` augmented by diffuse functions. Elements: Ca, Cu-Kr, Sr-Xe, Ba,
    Hf-Rn, Ra.
    """
    AUG_PC_0 = ORCAKeyword("aug-pc-0")
    """ORCAKeyword: ``pc-0`` augmented by diffuse functions. Elements: H-Ca, Ga-Kr."""
    AUG_PC_1 = ORCAKeyword("aug-pc-1")
    """ORCAKeyword: ``pc-1`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PC_2 = ORCAKeyword("aug-pc-2")
    """ORCAKeyword: ``pc-2`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PC_3 = ORCAKeyword("aug-pc-3")
    """ORCAKeyword: ``pc-3`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PC_4 = ORCAKeyword("aug-pc-4")
    """ORCAKeyword: ``pc-4`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCH_1 = ORCAKeyword("aug-pch-1")
    """ORCAKeyword: ``pcH-1`` augmented by diffuse functions. Elements: H, He, B-Ne, Al-Ar."""
    AUG_PCH_2 = ORCAKeyword("aug-pch-2")
    """ORCAKeyword: ``pcH-2`` augmented by diffuse functions. Elements: H, He, B-Ne, Al-Ar."""
    AUG_PCH_3 = ORCAKeyword("aug-pch-3")
    """ORCAKeyword: ``pcH-3`` augmented by diffuse functions. Elements: H, He, B-Ne, Al-Ar."""
    AUG_PCH_4 = ORCAKeyword("aug-pch-4")
    """ORCAKeyword: ``pcH-4`` augmented by diffuse functions. Elements: H, He, B-Ne, Al-Ar."""
    AUG_PCJ_0 = ORCAKeyword("aug-pcj-0")
    """ORCAKeyword: ``pcJ-0`` augmented by diffuse functions. Elements: H-He, B-Ne, Al-Ar."""
    AUG_PCJ_1 = ORCAKeyword("aug-pcj-1")
    """ORCAKeyword: ``pcJ-1`` augmented by diffuse functions. Elements: H-He, B-Ne, Al-Ar."""
    AUG_PCJ_2 = ORCAKeyword("aug-pcj-2")
    """ORCAKeyword: ``pcJ-2`` augmented by diffuse functions. Elements: H-He, B-Ne, Al-Ar."""
    AUG_PCJ_3 = ORCAKeyword("aug-pcj-3")
    """ORCAKeyword: ``pcJ-3`` augmented by diffuse functions. Elements: H-He, B-Ne, Al-Ar."""
    AUG_PCJ_4 = ORCAKeyword("aug-pcj-4")
    """ORCAKeyword: ``pcJ-4`` augmented by diffuse functions. Elements: H-He, B-Ne, Al-Ar."""
    AUG_PCSEG_0 = ORCAKeyword("aug-pcseg-0")
    """ORCAKeyword: ``pcseg-0`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCSEG_1 = ORCAKeyword("aug-pcseg-1")
    """ORCAKeyword: ``pcseg-1`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCSEG_2 = ORCAKeyword("aug-pcseg-2")
    """ORCAKeyword: ``pcseg-2`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCSEG_3 = ORCAKeyword("aug-pcseg-3")
    """ORCAKeyword: ``pcseg-3`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCSEG_4 = ORCAKeyword("aug-pcseg-4")
    """ORCAKeyword: ``pcseg-4`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCSSEG_0 = ORCAKeyword("aug-pcsseg-0")
    """ORCAKeyword: ``pcSseg-0`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCSSEG_1 = ORCAKeyword("aug-pcsseg-1")
    """ORCAKeyword: ``pcSseg-1`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCSSEG_2 = ORCAKeyword("aug-pcsseg-2")
    """ORCAKeyword: ``pcSseg-2`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCSSEG_3 = ORCAKeyword("aug-pcsseg-3")
    """ORCAKeyword: ``pcSseg-3`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCSSEG_4 = ORCAKeyword("aug-pcsseg-4")
    """ORCAKeyword: ``pcSseg-4`` augmented by diffuse functions. Elements: H-Kr."""
    AUG_PCX_1 = ORCAKeyword("aug-pcx-1")
    """ORCAKeyword: ``pcX-1`` augmented by diffuse functions. Elements: Li-Ar."""
    AUG_PCX_2 = ORCAKeyword("aug-pcx-2")
    """ORCAKeyword: ``pcX-2`` augmented by diffuse functions. Elements: Li-Ar."""
    AUG_PCX_3 = ORCAKeyword("aug-pcx-3")
    """ORCAKeyword: ``pcX-3`` augmented by diffuse functions. Elements: Li-Ar."""
    AUG_PCX_4 = ORCAKeyword("aug-pcx-4")
    """ORCAKeyword: ``pcX-4`` augmented by diffuse functions. Elements: Li-Ar."""
    CC_PCV5Z = ORCAKeyword("cc-pcv5z")
    """ORCAKeyword: Equals ``cc-pV5Z`` for H and He. Elements: H-Ar, Ca, Ga-Kr."""
    CC_PCV5Z_PP = ORCAKeyword("cc-pcv5z-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Sr, Ba, Ra."""
    CC_PCV6Z = ORCAKeyword("cc-pcv6z")
    """ORCAKeyword: Equals ``cc-pV6Z`` for H and He. Elements: H-He, B-Ne, Al-Ar."""
    CC_PCVDZ = ORCAKeyword("cc-pcvdz")
    """ORCAKeyword: Equals ``cc-pVDZ`` for H and He. Elements: H-Ar, Ca, Ga-Kr."""
    CC_PCVDZ_F12 = ORCAKeyword("cc-pcvdz-f12")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    CC_PCVDZ_PP = ORCAKeyword("cc-pcvdz-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Sr, Ba, Ra."""
    CC_PCVQZ = ORCAKeyword("cc-pcvqz")
    """ORCAKeyword: Equals ``cc-pVQZ`` for H and He. Elements: H-Ar, Ca, Ga-Kr."""
    CC_PCVQZ_F12 = ORCAKeyword("cc-pcvqz-f12")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    CC_PCVQZ_PP = ORCAKeyword("cc-pcvqz-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Sr, Ba, Ra."""
    CC_PCVTZ = ORCAKeyword("cc-pcvtz")
    """ORCAKeyword: Equals ``cc-pVTZ`` for H and He. Elements: H-Ar, Ca, Ga-Kr."""
    CC_PCVTZ_F12 = ORCAKeyword("cc-pcvtz-f12")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    CC_PCVTZ_PP = ORCAKeyword("cc-pcvtz-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Sr, Ba, Ra."""
    CC_PV5_PLUSD_Z = ORCAKeyword("cc-pv5(+d)z")
    """ORCAKeyword: Basis set. Elements: Na-Ar."""
    CC_PV5Z = ORCAKeyword("cc-pv5z")
    """ORCAKeyword: Dunning correlation-consistent polarized quintuple-ζ. Elements: H-Ar, Ca-Kr."""
    CC_PV5Z_DK = ORCAKeyword("cc-pv5z-dk")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Kr."""
    CC_PV5Z_PP = ORCAKeyword("cc-pv5z-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Cu-Kr, Sr-Xe, Ba, Hf-Rn, Ra."""
    CC_PV6Z = ORCAKeyword("cc-pv6z")
    """
    ORCAKeyword: Dunning correlation-consistent polarized sextuple-ζ. Elements: H-He, Be-Ne, Al-Ar.
    """
    CC_PV7Z = ORCAKeyword("cc-pv7z")
    """ORCAKeyword: Correlation-consistent polarized valence 7-zeta basis set."""
    CC_PV8Z = ORCAKeyword("cc-pv8z")
    """ORCAKeyword: Correlation-consistent polarized valence 8-zeta basis set."""
    CC_PVD_PLUSD_Z = ORCAKeyword("cc-pvd(+d)z")
    """ORCAKeyword: Basis set. Elements: Na-Ar."""
    CC_PVDZ = ORCAKeyword("cc-pvdz")
    """ORCAKeyword: Dunning correlation-consistent polarized double-ζ. Elements: H-Kr."""
    CC_PVDZ_DK = ORCAKeyword("cc-pvdz-dk")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Kr."""
    CC_PVDZ_DK3 = ORCAKeyword("cc-pvdz-dk3")
    """ORCAKeyword: For use with 3rd-order DKH. Elements: Cs-Lu, Fr-Lr."""
    CC_PVDZ_F12 = ORCAKeyword("cc-pvdz-f12")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    CC_PVDZ_PP = ORCAKeyword("cc-pvdz-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Cu-Kr, Sr-Xe, Ba, Hf-Rn, Ra, U."""
    CC_PVDZ_PP_F12 = ORCAKeyword("cc-pvdz-pp-f12")
    """ORCAKeyword: Basis set. Elements: Ga-Kr, In-Xe, Tl-Rn."""
    CC_PVQ_PLUSD_Z = ORCAKeyword("cc-pvq(+d)z")
    """ORCAKeyword: Basis set. Elements: Na-Ar."""
    CC_PVQZ = ORCAKeyword("cc-pvqz")
    """ORCAKeyword: Dunning correlation-consistent polarized quadruple-ζ. Elements: H-Kr."""
    CC_PVQZ_DK = ORCAKeyword("cc-pvqz-dk")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Kr, In-Xe, Tl-Rn."""
    CC_PVQZ_DK3 = ORCAKeyword("cc-pvqz-dk3")
    """ORCAKeyword: Basis set. Elements: In-Xe, Cs-Lu, Tl-Rn, Fr-Lr."""
    CC_PVQZ_F12 = ORCAKeyword("cc-pvqz-f12")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    CC_PVQZ_PP = ORCAKeyword("cc-pvqz-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Cu-Kr, Sr-Xe, Ba, Hf-Rn, Ra, U."""
    CC_PVQZ_PP_F12 = ORCAKeyword("cc-pvqz-pp-f12")
    """ORCAKeyword: Basis set. Elements: Ga-Kr, In-Xe, Tl-Rn."""
    CC_PVT_PLUSD_Z = ORCAKeyword("cc-pvt(+d)z")
    """ORCAKeyword: Basis set. Elements: Na-Ar."""
    CC_PVTZ = ORCAKeyword("cc-pvtz")
    """ORCAKeyword: Dunning correlation-consistent polarized triple-ζ. Elements: H-Kr, Y, Ag, Au."""
    CC_PVTZ_DK = ORCAKeyword("cc-pvtz-dk")
    """ORCAKeyword: Basis set. Elements: H-Ar, Sc-Kr, Y-Xe, Hf-Rn."""
    CC_PVTZ_DK3 = ORCAKeyword("cc-pvtz-dk3")
    """ORCAKeyword: Basis set. Elements: In-Xe, Cs-Lu, Tl-Rn, Fr-Lr."""
    CC_PVTZ_F12 = ORCAKeyword("cc-pvtz-f12")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    CC_PVTZ_PP = ORCAKeyword("cc-pvtz-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Cu-Kr, Sr-Xe, Ba, Hf-Rn, Ra, U."""
    CC_PVTZ_PP_F12 = ORCAKeyword("cc-pvtz-pp-f12")
    """ORCAKeyword: Basis set. Elements: Ga-Kr, In-Xe, Tl-Rn."""
    CC_PWCV5Z = ORCAKeyword("cc-pwcv5z")
    """ORCAKeyword: Equals ``cc-pV5Z`` for H and He. Elements: H-Ar, Ca-Kr."""
    CC_PWCV5Z_DK = ORCAKeyword("cc-pwcv5z-dk")
    """ORCAKeyword: Equals ``cc-pV5Z-DK`` for H and He. Elements: H-Be, Na-Mg, Ca-Zn."""
    CC_PWCV5Z_PP = ORCAKeyword("cc-pwcv5z-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Cu-Kr, Sr-Xe, Ba, Hf-Rn, Ra."""
    CC_PWCVDZ = ORCAKeyword("cc-pwcvdz")
    """ORCAKeyword: Equals ``cc-pVDZ`` for H and He. Elements: H-Ar, Ca, Ga-Kr."""
    CC_PWCVDZ_DK = ORCAKeyword("cc-pwcvdz-dk")
    """ORCAKeyword: Equals ``cc-pVDZ-DK`` for H and He. Elements: H-Be, Na-Mg, Ca-Zn."""
    CC_PWCVDZ_DK3 = ORCAKeyword("cc-pwcvdz-dk3")
    """ORCAKeyword: Basis set. Elements: U."""
    CC_PWCVDZ_PP = ORCAKeyword("cc-pwcvdz-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Cu-Kr, Sr-Xe, Ba, Hf-Rn, Ra, U."""
    CC_PWCVQZ = ORCAKeyword("cc-pwcvqz")
    """ORCAKeyword: Equals ``cc-pVQZ`` for H and He. Elements: H-Ar, Ca-Kr."""
    CC_PWCVQZ_DK = ORCAKeyword("cc-pwcvqz-dk")
    """
    ORCAKeyword: Equals ``cc-pVQZ-DK`` for H and He. Elements: H-Be, Na-Mg, Ca-Zn, In-Xe, Tl-Rn.
    """
    CC_PWCVQZ_DK3 = ORCAKeyword("cc-pwcvqz-dk3")
    """ORCAKeyword: Basis set. Elements: U."""
    CC_PWCVQZ_PP = ORCAKeyword("cc-pwcvqz-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Cu-Kr, Sr-Xe, Ba, Hf-Rn, Ra, U."""
    CC_PWCVTZ = ORCAKeyword("cc-pwcvtz")
    """ORCAKeyword: Equals ``cc-pVTZ`` for H and He. Elements: H-Ar, Ca-Kr, Ag, Au."""
    CC_PWCVTZ_DK = ORCAKeyword("cc-pwcvtz-dk")
    """
    ORCAKeyword: Equals ``cc-pVTZ-DK`` for H and He. Elements: H-Be, Na-Mg, Ca-Zn, Y-Xe, Hf-Rn.
    """
    CC_PWCVTZ_DK3 = ORCAKeyword("cc-pwcvtz-dk3")
    """ORCAKeyword: Basis set. Elements: U."""
    CC_PWCVTZ_PP = ORCAKeyword("cc-pwcvtz-pp")
    """ORCAKeyword: Basis set. Elements: Ca, Cu-Kr, Sr-Xe, Ba, Hf-Rn, Ra, U."""
    CP = ORCAKeyword("cp")
    """ORCAKeyword: Basis set. Elements: Sc-Zn."""
    CP_PPP = ORCAKeyword("cp(ppp)")
    """ORCAKeyword: Basis set. Elements: Sc-Zn."""
    CRENBL = ORCAKeyword("crenbl")
    """ORCAKeyword: *Large* basis version for use with *small*-core ECP. Elements: H, Li-Og."""
    D95 = ORCAKeyword("d95")
    """ORCAKeyword: Dunning's double-ζ basis set. Elements: H, Li, B-Ne, Al-Cl."""
    D95P = ORCAKeyword("d95p")
    """ORCAKeyword: Polarized version of ``D95``. Elements: H, Li, B-Ne, Al-Cl."""
    DEF_SV_P = ORCAKeyword("def-sv(p)")
    """ORCAKeyword: Valence double-zeta with polarization only on heavy elements. Elements: H-Lr."""
    DEF_SVP = ORCAKeyword("def-svp")
    """ORCAKeyword: Polarized valence double-zeta basis set. Elements: H-Lr."""
    DEF_TZVP = ORCAKeyword("def-tzvp")
    """ORCAKeyword: Valence triple-zeta basis set with polarization functions. Elements: H-Lr."""
    DEF_TZVPP = ORCAKeyword("def-tzvpp")
    """ORCAKeyword: Doubly polarized triple-zeta basis set. Elements: H-Lr."""
    DEF2_MSVP = ORCAKeyword("def2-msvp")
    """ORCAKeyword: Used in PBEh-3c and B3LYP-3c. Elements: H-Lr."""
    DEF2_MTZVP = ORCAKeyword("def2-mtzvp")
    """ORCAKeyword: Used in B97-3c. Elements: H-Lr."""
    DEF2_MTZVPP = ORCAKeyword("def2-mtzvpp")
    """ORCAKeyword: Used in r²SCAN-3c. Elements: H-Lr."""
    DEF2_QZVP = ORCAKeyword("def2-qzvp")
    """ORCAKeyword: Polarized valence quadruple-ζ. Elements: H-Rn."""
    DEF2_QZVPD = ORCAKeyword("def2-qzvpd")
    """ORCAKeyword: Diffuse def2-QZVP basis set for property calculations. Elements: H-Rn."""
    DEF2_QZVPP = ORCAKeyword("def2-qzvpp")
    """ORCAKeyword: Doubly polarized valence quadruple-ζ. Elements: H-Rn."""
    DEF2_QZVPPD = ORCAKeyword("def2-qzvppd")
    """ORCAKeyword: Diffuse def2-QZVPP basis set for property calculations. Elements: H-Rn."""
    DEF2_SV_P = ORCAKeyword("def2-sv(p)")
    """ORCAKeyword: ``def2-SVP`` with slightly reduced polarization. Elements: H-Rn."""
    DEF2_SVP = ORCAKeyword("def2-svp")
    """ORCAKeyword: Polarized valence double-ζ. Elements: H-Rn."""
    DEF2_SVPD = ORCAKeyword("def2-svpd")
    """ORCAKeyword: Diffuse def2-SVP basis set for property calculations. Elements: H-Rn."""
    DEF2_TZVP = ORCAKeyword("def2-tzvp")
    """
    ORCAKeyword: Polarized valence triple-ζ. Quite similar to the older def-TZVPP for main group
    elements and TZVP for H. Elements: H-Rn.
    """
    DEF2_TZVP_F = ORCAKeyword("def2-tzvp(-f)")
    """
    ORCAKeyword: ``def2-TZVP`` with f polarization removed from main group elements. Elements: H-Rn.
    """
    DEF2_TZVPD = ORCAKeyword("def2-tzvpd")
    """ORCAKeyword: Diffuse def2-TZVP basis set for property calculations. Elements: H-Rn."""
    DEF2_TZVPP = ORCAKeyword("def2-tzvpp")
    """ORCAKeyword: Doubly polarized valence triple-ζ. Elements: H-Rn."""
    DEF2_TZVPPD = ORCAKeyword("def2-tzvppd")
    """ORCAKeyword: Diffuse def2-TZVPP basis set for property calculations. Elements: H-Rn."""
    DHF_QZVP = ORCAKeyword("dhf-qzvp")
    """ORCAKeyword: Based on def2-QZVP. Elements: H-Rn."""
    DHF_QZVP_2C = ORCAKeyword("dhf-qzvp-2c")
    """ORCAKeyword: Based on def2-QZVP. Elements: H-Rn."""
    DHF_QZVPP = ORCAKeyword("dhf-qzvpp")
    """ORCAKeyword: Based on def2-QZVPP. Elements: H-Rn."""
    DHF_QZVPP_2C = ORCAKeyword("dhf-qzvpp-2c")
    """ORCAKeyword: Based on def2-QZVPP. Elements: H-Rn."""
    DHF_SV_P = ORCAKeyword("dhf-sv(p)")
    """ORCAKeyword: Based on def2-SV(P). Elements: H-Rn."""
    DHF_SV_P_2C = ORCAKeyword("dhf-sv(p)-2c")
    """
    ORCAKeyword: Two-component dhf-SV(P) basis set for relativistic two-component calculations.
    """
    DHF_SVP = ORCAKeyword("dhf-svp")
    """ORCAKeyword: Based on def2-SVP. Elements: H-Rn."""
    DHF_SVP_2C = ORCAKeyword("dhf-svp-2c")
    """ORCAKeyword: Based on def2-SVP. Elements: H-Rn."""
    DHF_TZVP = ORCAKeyword("dhf-tzvp")
    """ORCAKeyword: Based on def2-TZVP. Elements: H-Rn."""
    DHF_TZVP_2C = ORCAKeyword("dhf-tzvp-2c")
    """ORCAKeyword: Based on def2-TZVP. Elements: H-Rn."""
    DHF_TZVPP = ORCAKeyword("dhf-tzvpp")
    """ORCAKeyword: Based on def2-TZVPP. Elements: H-Rn."""
    DHF_TZVPP_2C = ORCAKeyword("dhf-tzvpp-2c")
    """ORCAKeyword: Based on def2-TZVPP. Elements: H-Rn."""
    DKH_DEF2_QZVPP = ORCAKeyword("dkh-def2-qzvpp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    DKH_DEF2_SV_P = ORCAKeyword("dkh-def2-sv(p)")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    DKH_DEF2_SVP = ORCAKeyword("dkh-def2-svp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    DKH_DEF2_TZVP = ORCAKeyword("dkh-def2-tzvp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    DKH_DEF2_TZVP_F = ORCAKeyword("dkh-def2-tzvp(-f)")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    DKH_DEF2_TZVPP = ORCAKeyword("dkh-def2-tzvpp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    DKH_MA_DEF2_QZVPP = ORCAKeyword("dkh-ma-def2-qzvpp")
    """ORCAKeyword: BasisSet."""
    DKH_MA_DEF2_SV_P = ORCAKeyword("dkh-ma-def2-sv(p)")
    """ORCAKeyword: BasisSet."""
    DKH_MA_DEF2_SVP = ORCAKeyword("dkh-ma-def2-svp")
    """ORCAKeyword: BasisSet."""
    DKH_MA_DEF2_TZVP = ORCAKeyword("dkh-ma-def2-tzvp")
    """ORCAKeyword: BasisSet."""
    DKH_MA_DEF2_TZVP_F = ORCAKeyword("dkh-ma-def2-tzvp(-f)")
    """ORCAKeyword: BasisSet."""
    DKH_MA_DEF2_TZVPP = ORCAKeyword("dkh-ma-def2-tzvpp")
    """ORCAKeyword: BasisSet."""
    DKH_QZVP = ORCAKeyword("dkh-qzvp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    DKH_QZVPP = ORCAKeyword("dkh-qzvpp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    DKH_SV_P = ORCAKeyword("dkh-sv(p)")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    DKH_SVP = ORCAKeyword("dkh-svp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    DKH_TZV_P = ORCAKeyword("dkh-tzv(p)")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    DKH_TZVP = ORCAKeyword("dkh-tzvp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    DKH_TZVPP = ORCAKeyword("dkh-tzvpp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    EPR_II = ORCAKeyword("epr-ii")
    """ORCAKeyword: Barone's double-ζ basis set for EPR calculations. Elements: H, B-F."""
    EPR_III = ORCAKeyword("epr-iii")
    """ORCAKeyword: Barone's triple-ζ basis set for EPR calculations. Elements: H, B-F."""
    GFN1BASIS = ORCAKeyword("gfn1Basis")
    """ORCAKeyword: BasisSet."""
    GFN2BASIS = ORCAKeyword("gfn2Basis")
    """ORCAKeyword: BasisSet."""
    HAV_5PLUSD_Z = ORCAKeyword("hav(5+d)z")
    """
    ORCAKeyword: ``cc-pV5Z`` (H-Be, Na, Mg), ``aug-cc-pV5Z`` (B-Ne), ``aug-cc-pV5(+d)Z`` (Al-Ar).
    Elements: H-Ar.
    """
    HAV_QPLUSD_Z = ORCAKeyword("hav(q+d)z")
    """
    ORCAKeyword: ``cc-pVQZ`` (H-Be, Na, Mg), ``aug-cc-pVQZ`` (B-Ne), ``aug-cc-pVQ(+d)Z`` (Al-Ar).
    Elements: H-Ar.
    """
    HAV_TPLUSD_Z = ORCAKeyword("hav(t+d)z")
    """
    ORCAKeyword: ``cc-pVTZ`` (H-Be, Na, Mg), ``aug-cc-pVTZ`` (B-Ne), ``aug-cc-pVT(+d)Z`` (Al-Ar).
    Elements: H-Ar.
    """
    HAV5Z_PLUSD = ORCAKeyword("hav5z(+d)")
    """ORCAKeyword: BasisSet."""
    HAVQZ_PLUSD = ORCAKeyword("havqz(+d)")
    """ORCAKeyword: BasisSet."""
    HAVTZ_PLUSD = ORCAKeyword("havtz(+d)")
    """ORCAKeyword: BasisSet."""
    HGBS_5 = ORCAKeyword("hgbs-5")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBS_7 = ORCAKeyword("hgbs-7")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBS_9 = ORCAKeyword("hgbs-9")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBSP1_5 = ORCAKeyword("hgbsp1-5")
    """ORCAKeyword: Polarized variant. Elements: H-Og."""
    HGBSP1_7 = ORCAKeyword("hgbsp1-7")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBSP1_9 = ORCAKeyword("hgbsp1-9")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBSP2_5 = ORCAKeyword("hgbsp2-5")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBSP2_7 = ORCAKeyword("hgbsp2-7")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBSP2_9 = ORCAKeyword("hgbsp2-9")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBSP3_5 = ORCAKeyword("hgbsp3-5")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBSP3_7 = ORCAKeyword("hgbsp3-7")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    HGBSP3_9 = ORCAKeyword("hgbsp3-9")
    """ORCAKeyword: Basis set. Elements: H-Og."""
    IGLO_II = ORCAKeyword("iglo-ii")
    """ORCAKeyword: Kutzelnigg's basis set for NMR and EPR calculations. Elements: H, B-F, Al-Cl."""
    IGLO_III = ORCAKeyword("iglo-iii")
    """
    ORCAKeyword: Kutzelnigg's larger basis set for NMR and EPR calculations. Elements: H, B-F,
    Al-Cl.
    """
    JUL_CC_PV_DPLUSD_Z = ORCAKeyword("jul-cc-pv(d+d)z")
    """ORCAKeyword: Augmented with spd diffuse functions on Li-Ca. Elements: H-Ar."""
    JUL_CC_PV_QPLUSD_Z = ORCAKeyword("jul-cc-pv(q+d)z")
    """ORCAKeyword: Augmented with spdfg diffuse functions on Li-Ca. Elements: H-Ar."""
    JUL_CC_PV_TPLUSD_Z = ORCAKeyword("jul-cc-pv(t+d)z")
    """ORCAKeyword: Augmented with spdf diffuse functions on Li-Ca. Elements: H-Ar."""
    JUN_CC_PV_DPLUSD_Z = ORCAKeyword("jun-cc-pv(d+d)z")
    """ORCAKeyword: Augmented with sp diffuse functions on Li-Ca. Elements: H-Ar."""
    JUN_CC_PV_QPLUSD_Z = ORCAKeyword("jun-cc-pv(q+d)z")
    """ORCAKeyword: Augmented with spdf diffuse functions on Li-Ca. Elements: H-Ar."""
    JUN_CC_PV_TPLUSD_Z = ORCAKeyword("jun-cc-pv(t+d)z")
    """ORCAKeyword: Augmented with spd diffuse functions on Li-Ca. Elements: H-Ar."""
    LANL08 = ORCAKeyword("lanl08")
    """ORCAKeyword: Uncontracted. Elements: Na-La, Hf-Bi."""
    LANL08_F = ORCAKeyword("lanl08(f)")
    """ORCAKeyword: Uncontracted + polarization. Elements: Sc-Cu, Y-Ag, La, Hf-Au."""
    LANL2DZ = ORCAKeyword("lanl2dz")
    """ORCAKeyword: Double-ζ, D95V for H-Ne. Elements: H, Li-La, Hf-Bi, U-Pu."""
    LANL2TZ = ORCAKeyword("lanl2tz")
    """ORCAKeyword: Triple-ζ. Elements: Sc-Zn, Y-Cd, La, Hf-Hg."""
    LANL2TZ_F = ORCAKeyword("lanl2tz(f)")
    """ORCAKeyword: Triple-ζ + polarization. Elements: Sc-Cu, Y-Ag, La, Hf-Au."""
    M6_31G = ORCAKeyword("m6-31g")
    """ORCAKeyword: Modified 6-31G for 3d transition metals (Sc-Cu). Elements: Sc-Cu."""
    M6_31GSTAR = ORCAKeyword("m6-31g*")
    """ORCAKeyword: Basis set. Elements: Sc-Cu."""
    MA_DEF_TZVP = ORCAKeyword("ma-def-tzvp")
    """ORCAKeyword: Minimally augmented def-TZVP basis set. Elements: Fr-Lr."""
    MA_DEF2_MSVP = ORCAKeyword("ma-def2-msvp")
    """ORCAKeyword: Minimally augmented def2-mSVP basis set. Elements: H-Rn."""
    MA_DEF2_QZVP = ORCAKeyword("ma-def2-qzvp")
    """ORCAKeyword: Minimally augmented def2-QZVP basis set."""
    MA_DEF2_QZVPP = ORCAKeyword("ma-def2-qzvpp")
    """ORCAKeyword: Minimally augmented def2-QZVPP basis set. Elements: H-Rn."""
    MA_DEF2_SV_P = ORCAKeyword("ma-def2-sv(p)")
    """ORCAKeyword: Minimally augmented def2-SV(P) basis set. Elements: H-Rn."""
    MA_DEF2_SVP = ORCAKeyword("ma-def2-svp")
    """ORCAKeyword: Minimally augmented def2-SVP basis set. Elements: H-Rn."""
    MA_DEF2_TZVP = ORCAKeyword("ma-def2-tzvp")
    """ORCAKeyword: Minimally augmented def2-TZVP basis set. Elements: H-Rn."""
    MA_DEF2_TZVP_F = ORCAKeyword("ma-def2-tzvp(-f)")
    """ORCAKeyword: Minimally augmented def2-TZVP(-f) basis set. Elements: H-Rn."""
    MA_DEF2_TZVPP = ORCAKeyword("ma-def2-tzvpp")
    """ORCAKeyword: Minimally augmented def2-TZVPP basis set. Elements: H-Rn."""
    MA_DKH_DEF2_QZVPP = ORCAKeyword("ma-dkh-def2-qzvpp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_DKH_DEF2_SV_P = ORCAKeyword("ma-dkh-def2-sv(p)")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_DKH_DEF2_SVP = ORCAKeyword("ma-dkh-def2-svp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_DKH_DEF2_TZVP = ORCAKeyword("ma-dkh-def2-tzvp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_DKH_DEF2_TZVP_F = ORCAKeyword("ma-dkh-def2-tzvp(-f)")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_DKH_DEF2_TZVPP = ORCAKeyword("ma-dkh-def2-tzvpp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_ZORA_DEF2_QZVPP = ORCAKeyword("ma-zora-def2-qzvpp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_ZORA_DEF2_SV_P = ORCAKeyword("ma-zora-def2-sv(p)")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_ZORA_DEF2_SVP = ORCAKeyword("ma-zora-def2-svp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_ZORA_DEF2_TZVP = ORCAKeyword("ma-zora-def2-tzvp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_ZORA_DEF2_TZVP_F = ORCAKeyword("ma-zora-def2-tzvp(-f)")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MA_ZORA_DEF2_TZVPP = ORCAKeyword("ma-zora-def2-tzvpp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    MAUG_CC_PV_DPLUSD_Z = ORCAKeyword("maug-cc-pv(d+d)z")
    """ORCAKeyword: Equals ``jun-cc-pV(D+d)Z``. Elements: H-Ar."""
    MAUG_CC_PV_QPLUSD_Z = ORCAKeyword("maug-cc-pv(q+d)z")
    """ORCAKeyword: Equals ``apr-cc-pV(Q+d)Z``. Elements: H-Ar."""
    MAUG_CC_PV_TPLUSD_Z = ORCAKeyword("maug-cc-pv(t+d)z")
    """ORCAKeyword: Equals ``may-cc-pV(T+d)Z``. Elements: H-Ar."""
    MAY_CC_PV_QPLUSD_Z = ORCAKeyword("may-cc-pv(q+d)z")
    """ORCAKeyword: Augmented with spd diffuse functions on Li-Ca. Elements: H-Ar."""
    MAY_CC_PV_TPLUSD_Z = ORCAKeyword("may-cc-pv(t+d)z")
    """ORCAKeyword: Augmented with sp diffuse functions on Li-Ca. Elements: H-Ar."""
    MIDI = ORCAKeyword("midi")
    """ORCAKeyword: Huzinaga's valence double-ζ basis set. Elements: H-Na, Al-K."""
    MINAO = ORCAKeyword("minao")
    """ORCAKeyword: MINAO minimal basis set."""
    MINAO_AUTO_PP = ORCAKeyword("minao-auto-pp")
    """ORCAKeyword: MINAO-AUTO-PP minimal basis set (presumes ECPs beyond Kr)."""
    MINI = ORCAKeyword("mini")
    """ORCAKeyword: Huzinaga’s minimal basis set. Elements: H-Ca."""
    MINIS = ORCAKeyword("minis")
    """ORCAKeyword: Scaled version of the MINI. Elements: H-Ca."""
    MINIX = ORCAKeyword("minix")
    """ORCAKeyword: Combination of small basis sets by Grimme. Used in HF-3c. Elements: H-Lr."""
    OLD_DKH_SV_P = ORCAKeyword("old-dkh-sv(p)")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_DKH_SVP = ORCAKeyword("old-dkh-svp")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_DKH_TZV_P = ORCAKeyword("old-dkh-tzv(p)")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_DKH_TZVP = ORCAKeyword("old-dkh-tzvp")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_DKH_TZVPP = ORCAKeyword("old-dkh-tzvpp")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_SV = ORCAKeyword("old-sv")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_SV_P = ORCAKeyword("old-sv(p)")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_SVP = ORCAKeyword("old-svp")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_TZV = ORCAKeyword("old-tzv")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_TZV_P = ORCAKeyword("old-tzv(p)")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_TZVP = ORCAKeyword("old-tzvp")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_TZVPP = ORCAKeyword("old-tzvpp")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_ZORA_SV_P = ORCAKeyword("old-zora-sv(p)")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_ZORA_SVP = ORCAKeyword("old-zora-svp")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_ZORA_TZV_P = ORCAKeyword("old-zora-tzv(p)")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_ZORA_TZVP = ORCAKeyword("old-zora-tzvp")
    """ORCAKeyword: Basis set. Elements: H-I."""
    OLD_ZORA_TZVPP = ORCAKeyword("old-zora-tzvpp")
    """ORCAKeyword: Basis set. Elements: H-I."""
    PARTRIDGE_1 = ORCAKeyword("partridge-1")
    """ORCAKeyword: Basis set. Elements: H, Li-Sr."""
    PARTRIDGE_2 = ORCAKeyword("partridge-2")
    """ORCAKeyword: Basis set. Elements: H, Li-Kr."""
    PARTRIDGE_3 = ORCAKeyword("partridge-3")
    """ORCAKeyword: Basis set. Elements: H, Li-Zn."""
    PARTRIDGE_4 = ORCAKeyword("partridge-4")
    """ORCAKeyword: Basis set. Elements: Sc-Zn."""
    PC_0 = ORCAKeyword("pc-0")
    """ORCAKeyword: Basis set. Elements: H-Ca, Ga-Kr."""
    PC_1 = ORCAKeyword("pc-1")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PC_2 = ORCAKeyword("pc-2")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PC_3 = ORCAKeyword("pc-3")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PC_4 = ORCAKeyword("pc-4")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCH_1 = ORCAKeyword("pch-1")
    """ORCAKeyword: Basis set. Elements: H, He, B-Ne, Al-Ar."""
    PCH_2 = ORCAKeyword("pch-2")
    """ORCAKeyword: Basis set. Elements: H, He, B-Ne, Al-Ar."""
    PCH_3 = ORCAKeyword("pch-3")
    """ORCAKeyword: Basis set. Elements: H, He, B-Ne, Al-Ar."""
    PCH_4 = ORCAKeyword("pch-4")
    """ORCAKeyword: Basis set. Elements: H, He, B-Ne, Al-Ar."""
    PCJ_0 = ORCAKeyword("pcj-0")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar."""
    PCJ_1 = ORCAKeyword("pcj-1")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar."""
    PCJ_2 = ORCAKeyword("pcj-2")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar."""
    PCJ_3 = ORCAKeyword("pcj-3")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar."""
    PCJ_4 = ORCAKeyword("pcj-4")
    """ORCAKeyword: Basis set. Elements: H-He, B-Ne, Al-Ar."""
    PCSEG_0 = ORCAKeyword("pcseg-0")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCSEG_1 = ORCAKeyword("pcseg-1")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCSEG_2 = ORCAKeyword("pcseg-2")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCSEG_3 = ORCAKeyword("pcseg-3")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCSEG_4 = ORCAKeyword("pcseg-4")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCSSEG_0 = ORCAKeyword("pcsseg-0")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCSSEG_1 = ORCAKeyword("pcsseg-1")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCSSEG_2 = ORCAKeyword("pcsseg-2")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCSSEG_3 = ORCAKeyword("pcsseg-3")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCSSEG_4 = ORCAKeyword("pcsseg-4")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    PCX_1 = ORCAKeyword("pcx-1")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    PCX_2 = ORCAKeyword("pcx-2")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    PCX_3 = ORCAKeyword("pcx-3")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    PCX_4 = ORCAKeyword("pcx-4")
    """ORCAKeyword: Basis set. Elements: Li-Ar."""
    QZVP = ORCAKeyword("qzvp")
    """ORCAKeyword: Polarized valence quadruple-zeta basis set. Elements: H-Kr."""
    QZVPP = ORCAKeyword("qzvpp")
    """ORCAKeyword: Doubly polarized quadruple-zeta basis set. Elements: H-Kr."""
    SAPPORO_DKH3_DZP_2012 = ORCAKeyword("sapporo-dkh3-dzp-2012")
    """ORCAKeyword: Optimized for DKH3 and finite nucleus. Elements: K-Rn."""
    SAPPORO_DKH3_QZP_2012 = ORCAKeyword("sapporo-dkh3-qzp-2012")
    """ORCAKeyword: Basis set. Elements: K-Rn."""
    SAPPORO_DKH3_TZP_2012 = ORCAKeyword("sapporo-dkh3-tzp-2012")
    """ORCAKeyword: Basis set. Elements: K-Rn."""
    SAPPORO_DZP_2012 = ORCAKeyword("sapporo-dzp-2012")
    """ORCAKeyword: Basis set. Elements: H-Xe."""
    SAPPORO_QZP_2012 = ORCAKeyword("sapporo-qzp-2012")
    """ORCAKeyword: Basis set. Elements: H-Xe."""
    SAPPORO_TZP_2012 = ORCAKeyword("sapporo-tzp-2012")
    """ORCAKeyword: Basis set. Elements: H-Xe."""
    SARC_DKH_SVP = ORCAKeyword("sarc-dkh-svp")
    """ORCAKeyword: Basis set. Elements: Hf-Hg."""
    SARC_DKH_TZVP = ORCAKeyword("sarc-dkh-tzvp")
    """ORCAKeyword: Basis set. Elements: Rb-Rn, Ac-Lr."""
    SARC_DKH_TZVPP = ORCAKeyword("sarc-dkh-tzvpp")
    """ORCAKeyword: Basis set. Elements: Rb-Rn, Ac-Lr."""
    SARC_ZORA_SVP = ORCAKeyword("sarc-zora-svp")
    """ORCAKeyword: Basis set. Elements: Hf-Hg."""
    SARC_ZORA_TZVP = ORCAKeyword("sarc-zora-tzvp")
    """ORCAKeyword: Basis set. Elements: Rb-Rn, Ac-Lr."""
    SARC_ZORA_TZVPP = ORCAKeyword("sarc-zora-tzvpp")
    """ORCAKeyword: Basis set. Elements: Rb-Rn, Ac-Lr."""
    SARC2_DKH_QZV = ORCAKeyword("sarc2-dkh-qzv")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    SARC2_DKH_QZVP = ORCAKeyword("sarc2-dkh-qzvp")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    SARC2_ZORA_QZV = ORCAKeyword("sarc2-zora-qzv")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    SARC2_ZORA_QZVP = ORCAKeyword("sarc2-zora-qzvp")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    SAUG_ANO_PV5Z = ORCAKeyword("saug-ano-pv5z")
    """
    ORCAKeyword: ``ANO-pV5Z`` augmented by by a single set of diffuse sp functions. Elements: H-Ar,
    Sc-Zn.
    """
    SAUG_ANO_PVDZ = ORCAKeyword("saug-ano-pvdz")
    """
    ORCAKeyword: ``ANO-pVDZ`` augmented by by a single set of diffuse sp functions. Elements: H-Ar,
    Sc-Zn.
    """
    SAUG_ANO_PVQZ = ORCAKeyword("saug-ano-pvqz")
    """
    ORCAKeyword: ``ANO-pVQZ`` augmented by by a single set of diffuse sp functions. Elements: H-Ar,
    Sc-Zn.
    """
    SAUG_ANO_PVTZ = ORCAKeyword("saug-ano-pvtz")
    """
    ORCAKeyword: ``ANO-pVTZ`` augmented by by a single set of diffuse sp functions. Elements: H-Ar,
    Sc-Zn.
    """
    STO_3G = ORCAKeyword("sto-3g")
    """ORCAKeyword: Minimal basis set. Elements: H-Xe."""
    SV = ORCAKeyword("sv")
    """ORCAKeyword: Valence double-zeta basis set. Elements: H-Kr."""
    SV_P = ORCAKeyword("sv(p)")
    """ORCAKeyword: Valence double-zeta with polarization only on heavy elements. Elements: H-Kr."""
    SVP = ORCAKeyword("svp")
    """ORCAKeyword: Polarized valence double-zeta basis set. Elements: H-Kr."""
    TZV = ORCAKeyword("tzv")
    """ORCAKeyword: Valence triple-zeta basis set. Elements: H-Kr."""
    TZV_P = ORCAKeyword("tzv(p)")
    """ORCAKeyword: Valence triple-zeta with polarization on heavy elements. Elements: H-Kr."""
    TZVP = ORCAKeyword("tzvp")
    """ORCAKeyword: Polarized valence triple-zeta basis set. Elements: H-Kr."""
    TZVPP = ORCAKeyword("tzvpp")
    """ORCAKeyword: Doubly polarized triple-zeta basis set. Elements: H-Kr."""
    UGBS = ORCAKeyword("ugbs")
    """ORCAKeyword: Universal Gaussian basis set. Elements: H-Th, Pu-Am, Cf-Lr."""
    VDZP = ORCAKeyword("vdzp")
    """
    ORCAKeyword: Molecule-optimized polarized valence double-ζ basis set by Grimme et al. Used in
    ωB97X-3c. Elements: H-Rn.
    """
    W1_DZ = ORCAKeyword("w1-dz")
    """ORCAKeyword: W1 theory basis set. Elements: H-Ar."""
    W1_MTSMALL = ORCAKeyword("w1-mtsmall")
    """ORCAKeyword: W1 theory basis set. Elements: H-Ar."""
    W1_OPT = ORCAKeyword("w1-opt")
    """ORCAKeyword: W1 theory basis set. Elements: H-Ar."""
    W1_QZ = ORCAKeyword("w1-qz")
    """ORCAKeyword: W1 theory basis set. Elements: H-Ar."""
    W1_TZ = ORCAKeyword("w1-tz")
    """ORCAKeyword: W1 theory basis set. Elements: H-Ar."""
    WACHTERSPLUSF = ORCAKeyword("wachters+f")
    """ORCAKeyword: Basis set. Elements: Sc-Cu."""
    X2C_QZVPALL = ORCAKeyword("x2c-qzvpall")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_QZVPALL_2C = ORCAKeyword("x2c-qzvpall-2c")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_QZVPALL_2C_S = ORCAKeyword("x2c-qzvpall-2c-s")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_QZVPALL_S = ORCAKeyword("x2c-qzvpall-s")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_QZVPPALL = ORCAKeyword("x2c-qzvppall")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_QZVPPALL_2C = ORCAKeyword("x2c-qzvppall-2c")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_QZVPPALL_2C_S = ORCAKeyword("x2c-qzvppall-2c-s")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_QZVPPALL_S = ORCAKeyword("x2c-qzvppall-s")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_SV_P_ALL = ORCAKeyword("x2c-sv(p)all")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_SV_P_ALL_2C = ORCAKeyword("x2c-sv(p)all-2c")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_SV_P_ALL_S = ORCAKeyword("x2c-sv(p)all-s")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_SVPALL = ORCAKeyword("x2c-svpall")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_SVPALL_2C = ORCAKeyword("x2c-svpall-2c")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_SVPALL_S = ORCAKeyword("x2c-svpall-s")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_TZVPALL = ORCAKeyword("x2c-tzvpall")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_TZVPALL_2C = ORCAKeyword("x2c-tzvpall-2c")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_TZVPALL_S = ORCAKeyword("x2c-tzvpall-s")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_TZVPPALL = ORCAKeyword("x2c-tzvppall")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_TZVPPALL_2C = ORCAKeyword("x2c-tzvppall-2c")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    X2C_TZVPPALL_S = ORCAKeyword("x2c-tzvppall-s")
    """ORCAKeyword: Basis set. Elements: H-Rn."""
    ZORA_DEF2_QZVPP = ORCAKeyword("zora-def2-qzvpp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    ZORA_DEF2_SV_P = ORCAKeyword("zora-def2-sv(p)")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    ZORA_DEF2_SVP = ORCAKeyword("zora-def2-svp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    ZORA_DEF2_TZVP = ORCAKeyword("zora-def2-tzvp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    ZORA_DEF2_TZVP_F = ORCAKeyword("zora-def2-tzvp(-f)")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    ZORA_DEF2_TZVPP = ORCAKeyword("zora-def2-tzvpp")
    """ORCAKeyword: Basis set. Elements: H-Kr."""
    ZORA_MA_DEF2_QZVPP = ORCAKeyword("zora-ma-def2-qzvpp")
    """ORCAKeyword: BasisSet."""
    ZORA_MA_DEF2_SV_P = ORCAKeyword("zora-ma-def2-sv(p)")
    """ORCAKeyword: BasisSet."""
    ZORA_MA_DEF2_SVP = ORCAKeyword("zora-ma-def2-svp")
    """ORCAKeyword: BasisSet."""
    ZORA_MA_DEF2_TZVP = ORCAKeyword("zora-ma-def2-tzvp")
    """ORCAKeyword: BasisSet."""
    ZORA_MA_DEF2_TZVP_F = ORCAKeyword("zora-ma-def2-tzvp(-f)")
    """ORCAKeyword: BasisSet."""
    ZORA_MA_DEF2_TZVPP = ORCAKeyword("zora-ma-def2-tzvpp")
    """ORCAKeyword: BasisSet."""
    ZORA_QZVP = ORCAKeyword("zora-qzvp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    ZORA_QZVPP = ORCAKeyword("zora-qzvpp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    ZORA_SV_P = ORCAKeyword("zora-sv(p)")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    ZORA_SVP = ORCAKeyword("zora-svp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    ZORA_TZV_P = ORCAKeyword("zora-tzv(p)")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    ZORA_TZVP = ORCAKeyword("zora-tzvp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    ZORA_TZVPP = ORCAKeyword("zora-tzvpp")
    """ORCAKeyword: Basis set. Elements: H–Kr."""
    AUG_PECS_1 = ORCAKeyword("aug-pecs-1")
    """ORCAKeyword: Basis set. Elements: H, C, N, O, P."""
    AUG_PECS_2 = ORCAKeyword("aug-pecs-2")
    """ORCAKeyword: Basis set. Elements: H, C, N, O, P."""
    AUG_SIGMADZ0 = ORCAKeyword("aug-sigmadz0")
    """ORCAKeyword: Augmented by diffuse functions. Elements: H-Ar."""
    AUG_SIGMADZ2 = ORCAKeyword("aug-sigmadz2")
    """ORCAKeyword: Augmented by diffuse functions. Elements: H-Ar."""
    AUG_SIGMAQZ0 = ORCAKeyword("aug-sigmaqz0")
    """ORCAKeyword: Augmented by diffuse functions. Elements: H-Ar."""
    AUG_SIGMAQZ2 = ORCAKeyword("aug-sigmaqz2")
    """ORCAKeyword: Augmented by diffuse functions. Elements: H-Ar."""
    AUG_SIGMATZ0 = ORCAKeyword("aug-sigmatz0")
    """ORCAKeyword: Augmented by diffuse functions. Elements: H-Ar."""
    AUG_SIGMATZ2 = ORCAKeyword("aug-sigmatz2")
    """ORCAKeyword: Augmented by diffuse functions. Elements: H-Ar."""
    CC_PVDZ_X2C = ORCAKeyword("cc-pvdz-x2c")
    """ORCAKeyword: For use with X2C. Elements: K, Ca, Rb, Sr, Cs, Ba, Fr, Ra, La-Lu, Ac-Lr."""
    CC_PVQZ_X2C = ORCAKeyword("cc-pvqz-x2c")
    """ORCAKeyword: For use with X2C. Elements: K, Ca, Rb, Sr, Cs, Ba, Fr, Ra, La-Lu, Ac-Lr."""
    CC_PVTZ_X2C = ORCAKeyword("cc-pvtz-x2c")
    """ORCAKeyword: For use with X2C. Elements: K, Ca, Rb, Sr, Cs, Ba, Fr, Ra, La-Lu, Ac-Lr."""
    DH_SVPD = ORCAKeyword("dh-svpd")
    """
    ORCAKeyword: Def2-SVPD basis set modified for double-hybrid calculations of weak non-covalent
    systems by Adamo and co-workers. Elements: H-Rn.
    """
    LCECP_0_QZVP = ORCAKeyword("lcecp-0-qzvp")
    """ORCAKeyword: Basis set. Elements: La-Yb."""
    LCECP_0_QZVPP = ORCAKeyword("lcecp-0-qzvpp")
    """ORCAKeyword: Basis set. Elements: La-Yb."""
    LCECP_0_SVP = ORCAKeyword("lcecp-0-svp")
    """ORCAKeyword: Basis set. Elements: La-Yb."""
    LCECP_0_SV_P = ORCAKeyword("lcecp-0-sv(p)")
    """
    ORCAKeyword: Large-core ECP basis sets for the lanthanides by Weigend and co-workers. Elements:
    La-Yb.
    """
    LCECP_0_TZVP = ORCAKeyword("lcecp-0-tzvp")
    """ORCAKeyword: Basis set. Elements: La-Yb."""
    LCECP_0_TZVPP = ORCAKeyword("lcecp-0-tzvpp")
    """ORCAKeyword: Basis set. Elements: La-Yb."""
    LCECP_1_QZVP = ORCAKeyword("lcecp-1-qzvp")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    LCECP_1_QZVPP = ORCAKeyword("lcecp-1-qzvpp")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    LCECP_1_SVP = ORCAKeyword("lcecp-1-svp")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    LCECP_1_SV_P = ORCAKeyword("lcecp-1-sv(p)")
    """
    ORCAKeyword: Large-core ECP basis sets for the lanthanides by Weigend and co-workers. Elements:
    La-Lu.
    """
    LCECP_1_TZVP = ORCAKeyword("lcecp-1-tzvp")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    LCECP_1_TZVPP = ORCAKeyword("lcecp-1-tzvpp")
    """ORCAKeyword: Basis set. Elements: La-Lu."""
    LCECP_2_QZVP = ORCAKeyword("lcecp-2-qzvp")
    """ORCAKeyword: Basis set. Elements: Ce-Nd, Tb-Dy."""
    LCECP_2_QZVPP = ORCAKeyword("lcecp-2-qzvpp")
    """ORCAKeyword: Basis set. Elements: Ce-Nd, Tb-Dy."""
    LCECP_2_SVP = ORCAKeyword("lcecp-2-svp")
    """ORCAKeyword: Basis set. Elements: Ce-Nd, Tb-Dy."""
    LCECP_2_SV_P = ORCAKeyword("lcecp-2-sv(p)")
    """
    ORCAKeyword: Large-core ECP basis sets for the lanthanides by Weigend and co-workers. Elements:
    Ce-Nd, Tb-Dy.
    """
    LCECP_2_TZVP = ORCAKeyword("lcecp-2-tzvp")
    """ORCAKeyword: Basis set. Elements: Ce-Nd, Tb-Dy."""
    LCECP_2_TZVPP = ORCAKeyword("lcecp-2-tzvpp")
    """ORCAKeyword: Basis set. Elements: Ce-Nd, Tb-Dy."""
    MP_SVP = ORCAKeyword("mp-svp")
    """
    ORCAKeyword: Def2-SVP basis set modified for MP calculations by Adamo and co-workers. Elements:
    H-Rn.
    """
    PECJ_1 = ORCAKeyword("pecj-1")
    """ORCAKeyword: Basis set. Elements: H, C, N, F, Si, P, Se."""
    PECJ_2 = ORCAKeyword("pecj-2")
    """ORCAKeyword: Basis set. Elements: H, C, N, F, Si, P, Se."""
    PECS_1 = ORCAKeyword("pecs-1")
    """ORCAKeyword: Modified versions for C, N, O. Elements: H, C, N, O, P."""
    PECS_2 = ORCAKeyword("pecs-2")
    """ORCAKeyword: Modified versions for C, N, O. Elements: H, C, N, O, P."""
    QAVG_VSZPS = ORCAKeyword("qavg-vszps")
    """
    ORCAKeyword: Polarized, minimal Gaussian basis set by Grimme et al. Non-adaptive variant.
    Elements: H-La, Hf-Rn.
    """
    SIGMADZ0 = ORCAKeyword("sigmadz0")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    SIGMADZ2 = ORCAKeyword("sigmadz2")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    SIGMAQZ0 = ORCAKeyword("sigmaqz0")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    SIGMAQZ2 = ORCAKeyword("sigmaqz2")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    SIGMATZ0 = ORCAKeyword("sigmatz0")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
    SIGMATZ2 = ORCAKeyword("sigmatz2")
    """ORCAKeyword: Basis set. Elements: H-Ar."""
