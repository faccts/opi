from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Dft",)


class Dft(SimpleKeywordBox):
    """Enum to store all simple keywords of type Dft."""

    B3LYP3C = ORCAKeyword("b3lyp3c")
    """ORCAKeyword: DFT 3c methods, does not require dispersion correction or basis set separately."""
    B973C = ORCAKeyword("b973c")
    """ORCAKeyword: DFT 3c methods, does not require dispersion correction or basis set separately."""
    PBEH3C = ORCAKeyword("pbeh3c")
    """ORCAKeyword: DFT 3c methods, does not require dispersion correction or basis set separately."""
    WB97X3C = ORCAKeyword("wb97x3c")
    """ORCAKeyword: DFT 3c methods, does not require dispersion correction or basis set separately."""
    B3LYP_GCP_D3_6_31G_D = ORCAKeyword("b3lyp-gcp-d3/6-31g(d)")
    """
    ORCAKeyword: B3LYP/6-31G(d) with the D3 dispersion and gCP basis set superposition
    corrections.
    """
    B3LYP_GCP_D3_6_31GSTAR = ORCAKeyword("b3lyp-gcp-d3/6-31g*")
    """ORCAKeyword: DFT - similar to 3c methods, does not require dispersion correction or basis set separately."""
    FOD = ORCAKeyword("fod")
    """ORCAKeyword: Perform FOD analysis with default settings."""
    B1LYP = ORCAKeyword("b1lyp")
    """
    ORCAKeyword: The one-parameter hybrid functional with Becke '88 exchange and Lee-Yang-Parr
    correlation (25% HF exchange).
    """
    B1P = ORCAKeyword("b1p")
    """ORCAKeyword: DFT functional."""
    B1P86 = ORCAKeyword("b1p86")
    """ORCAKeyword: The one-parameter hybrid version of BP86."""
    B1PBE = ORCAKeyword("b1pbe")
    """ORCAKeyword: DFT functional."""
    B1PW = ORCAKeyword("b1pw")
    """ORCAKeyword: DFT functional."""
    B1PW91 = ORCAKeyword("b1pw91")
    """ORCAKeyword: DFT functional."""
    B2GP_PLYP = ORCAKeyword("b2gp-plyp")
    """ORCAKeyword: Global double-hybrid functional: B2GP-PLYP."""
    B2K_PLYP = ORCAKeyword("b2k-plyp")
    """ORCAKeyword: Global double-hybrid functional: B2K-PLYP."""
    B2PLYP = ORCAKeyword("b2plyp")
    """ORCAKeyword: Global double-hybrid functional: B2PLYP."""
    B2T_PLYP = ORCAKeyword("b2t-plyp")
    """ORCAKeyword: Global double-hybrid functional: B2T-PLYP."""
    B3LYP = ORCAKeyword("b3lyp")
    """
    ORCAKeyword: The popular B3LYP functional (20% HF exchange) as defined in the TurboMole program
    system (``LDAOPT C_VWN5``).
    """
    B3LYP_G = ORCAKeyword("b3lyp_g")
    """ORCAKeyword: DFT functional."""
    B3P = ORCAKeyword("b3p")
    """ORCAKeyword: DFT functional."""
    B3P86 = ORCAKeyword("b3p86")
    """ORCAKeyword: The three-parameter hybrid version of BP86."""
    B3PBE = ORCAKeyword("b3pbe")
    """ORCAKeyword: DFT functional."""
    B3PW = ORCAKeyword("b3pw")
    """ORCAKeyword: DFT functional."""
    B3PW91 = ORCAKeyword("b3pw91")
    """ORCAKeyword: The three-parameter hybrid version of PW91."""
    B97 = ORCAKeyword("b97")
    """ORCAKeyword: Hybrid functional by Becke."""
    B97_D = ORCAKeyword("b97-d")
    """ORCAKeyword: DFT functional."""
    B97_D3 = ORCAKeyword("b97-d3")
    """ORCAKeyword: DFT functional."""
    B97_D4 = ORCAKeyword("b97-d4")
    """ORCAKeyword: DFT functional."""
    B97M_D3BJ = ORCAKeyword("b97m-d3bj")
    """ORCAKeyword: Modified version of B97M-V with D3BJ correction by Najibi and Goerigk."""
    B97M_D4 = ORCAKeyword("b97m-d4")
    """ORCAKeyword: Modified version of B97M-V with DFT-D4 correction by Najibi and Goerigk."""
    B97M_V = ORCAKeyword("b97m-v")
    """ORCAKeyword: Head-Gordon's DF B97M-V with VV10 non-local correlation."""
    BHANDHLYP = ORCAKeyword("bhandhlyp")
    """ORCAKeyword: Half-and-half hybrid functional by Becke."""
    BHLYP = ORCAKeyword("bhlyp")
    """ORCAKeyword: DFT functional."""
    BLYP = ORCAKeyword("blyp")
    """ORCAKeyword: Becke '88 exchange and Lee-Yang-Parr correlation."""
    BNULL = ORCAKeyword("bnull")
    """ORCAKeyword: DFT functional."""
    BP86 = ORCAKeyword("bp86")
    """ORCAKeyword: Becke '88 exchange and Perdew '86 correlation."""
    BPBE = ORCAKeyword("bpbe")
    """ORCAKeyword: DFT functional."""
    BPW = ORCAKeyword("bpw")
    """ORCAKeyword: DFT functional."""
    BPW91 = ORCAKeyword("bpw91")
    """ORCAKeyword: DFT functional."""
    BVWN = ORCAKeyword("bvwn")
    """ORCAKeyword: DFT functional."""
    CAM_B3LYP = ORCAKeyword("cam-b3lyp")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): CAM-B3LYP."""
    DLPNO_B2GP_PLYP = ORCAKeyword("dlpno-b2gp-plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_B2K_PLYP = ORCAKeyword("dlpno-b2k-plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_B2PLYP = ORCAKeyword("dlpno-b2plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_B2T_PLYP = ORCAKeyword("dlpno-b2t-plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_DSD_BLYP = ORCAKeyword("dlpno-dsd-blyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_DSD_PBEB95 = ORCAKeyword("dlpno-dsd-pbeb95")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_DSD_PBEP86 = ORCAKeyword("dlpno-dsd-pbep86")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_KPR2SCAN50 = ORCAKeyword("dlpno-kpr2scan50")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_MPW2PLYP = ORCAKeyword("dlpno-mpw2plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_PBE_QIDH = ORCAKeyword("dlpno-pbe-qidh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_PBE0_2 = ORCAKeyword("dlpno-pbe0-2")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_PBE0_DH = ORCAKeyword("dlpno-pbe0-dh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_PR2SCAN50 = ORCAKeyword("dlpno-pr2scan50")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_PR2SCAN69 = ORCAKeyword("dlpno-pr2scan69")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_PWPB95 = ORCAKeyword("dlpno-pwpb95")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_R2SCAN_CIDH = ORCAKeyword("dlpno-r2scan-cidh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_R2SCAN_QIDH = ORCAKeyword("dlpno-r2scan-qidh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_R2SCAN0_2 = ORCAKeyword("dlpno-r2scan0-2")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_R2SCAN0_DH = ORCAKeyword("dlpno-r2scan0-dh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_RSX_0DH = ORCAKeyword("dlpno-rsx-0dh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_RSX_QIDH = ORCAKeyword("dlpno-rsx-qidh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SCS_B2GP_PLYP21 = ORCAKeyword("dlpno-scs-b2gp-plyp21")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SCS_PBE_QIDH = ORCAKeyword("dlpno-scs-pbe-qidh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SCS_RSX_QIDH = ORCAKeyword("dlpno-scs-rsx-qidh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SCS_WB2GP_PLYP = ORCAKeyword("dlpno-scs-wb2gp-plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SCS_WB88PP86 = ORCAKeyword("dlpno-scs-wb88pp86")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SCS_WPBEPP86 = ORCAKeyword("dlpno-scs-wpbepp86")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SCS_SOS_B2PLYP21 = ORCAKeyword("dlpno-scs/sos-b2plyp21")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SCS_SOS_WB2PLYP = ORCAKeyword("dlpno-scs/sos-wb2plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SOS_B2GP_PLYP21 = ORCAKeyword("dlpno-sos-b2gp-plyp21")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SOS_PBE_QIDH = ORCAKeyword("dlpno-sos-pbe-qidh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SOS_RSX_QIDH = ORCAKeyword("dlpno-sos-rsx-qidh")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SOS_WB2GP_PLYP = ORCAKeyword("dlpno-sos-wb2gp-plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SOS_WB88PP86 = ORCAKeyword("dlpno-sos-wb88pp86")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_SOS_WPBEPP86 = ORCAKeyword("dlpno-sos-wpbepp86")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_WB2GP_PLYP = ORCAKeyword("dlpno-wb2gp-plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_WB2PLYP = ORCAKeyword("dlpno-wb2plyp")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_WB88PP86 = ORCAKeyword("dlpno-wb88pp86")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_WB97M_2 = ORCAKeyword("dlpno-wb97m(2)")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_WB97X_2 = ORCAKeyword("dlpno-wb97x-2")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_WB97X_2_TQZ = ORCAKeyword("dlpno-wb97x-2(tqz)")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_WPBEPP86 = ORCAKeyword("dlpno-wpbepp86")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DLPNO_WPR2SCAN50 = ORCAKeyword("dlpno-wpr2scan50")
    """ORCAKeyword: Double-hybrid DFT with DLPNO approximation."""
    DSD_BLYP = ORCAKeyword("dsd-blyp")
    """ORCAKeyword: DFT functional."""
    DSD_PBEB95 = ORCAKeyword("dsd-pbeb95")
    """ORCAKeyword: Global double-hybrid functional: DSD-PBEB95-NoDisp."""
    DSD_PBEP86 = ORCAKeyword("dsd-pbep86")
    """ORCAKeyword: DFT functional."""
    G1LYP = ORCAKeyword("g1lyp")
    """ORCAKeyword: DFT functional."""
    G1P = ORCAKeyword("g1p")
    """ORCAKeyword: DFT functional."""
    G3LYP = ORCAKeyword("g3lyp")
    """ORCAKeyword: DFT functional."""
    G3P = ORCAKeyword("g3p")
    """ORCAKeyword: DFT functional."""
    GLYP = ORCAKeyword("glyp")
    """ORCAKeyword: Gill's '96 exchange and Lee-Yang-Parr correlation."""
    GP = ORCAKeyword("gp")
    """ORCAKeyword: DFT functional."""
    HFLDA = ORCAKeyword("hflda")
    """ORCAKeyword: DFT functional."""
    HFS = ORCAKeyword("hfs")
    """ORCAKeyword: Hartree-Fock-Slater exchange only functional."""
    KPR2SCAN50 = ORCAKeyword("kpr2scan50")
    """ORCAKeyword: Global double-hybrid functional: κPr²SCAN50."""
    LB94 = ORCAKeyword("lb94")
    """ORCAKeyword: DFT functional."""
    LC_BLYP = ORCAKeyword("lc-blyp")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): LC-BLYP."""
    LC_PBE = ORCAKeyword("lc-pbe")
    """ORCAKeyword: DFT functional."""
    LDA = ORCAKeyword("lda")
    """ORCAKeyword: Local density approximation (defaults to VWN5)."""
    LRC_PBE = ORCAKeyword("lrc-pbe")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): LRC-PBE."""
    LSD = ORCAKeyword("lsd")
    """ORCAKeyword: Local density approximation (defaults to VWN5)."""
    M06 = ORCAKeyword("m06")
    """ORCAKeyword: Global hybrid functional (hybrid meta-GGAs): M06."""
    M062X = ORCAKeyword("m062x")
    """ORCAKeyword: Global hybrid functional (hybrid meta-GGAs): M06-2X."""
    M06L = ORCAKeyword("m06l")
    """ORCAKeyword: The Minnesota M06-L meta-GGA functional."""
    MPW1LYP = ORCAKeyword("mpw1lyp")
    """ORCAKeyword: One-parameter hybrid version of mPWLYP."""
    MPW1PW = ORCAKeyword("mpw1pw")
    """ORCAKeyword: One-parameter hybrid version of mPWPW."""
    MPW2PLYP = ORCAKeyword("mpw2plyp")
    """ORCAKeyword: Global double-hybrid functional: MPW2PLYP."""
    MPWLYP = ORCAKeyword("mpwlyp")
    """ORCAKeyword: Modified PW exchange and LYP correlation."""
    MPWPW = ORCAKeyword("mpwpw")
    """ORCAKeyword: Modified PW exchange and PW correlation."""
    O3LYP = ORCAKeyword("o3lyp")
    """ORCAKeyword: The Handy hybrid functional."""
    OLYP = ORCAKeyword("olyp")
    """ORCAKeyword: Handy's "optimal" exchange and Lee-Yang-Parr correlation."""
    OPBE = ORCAKeyword("opbe")
    """ORCAKeyword: DFT functional."""
    PBE = ORCAKeyword("pbe")
    """ORCAKeyword: Perdew-Burke-Erzerhoff GGA functional."""
    PBE_QIDH = ORCAKeyword("pbe-qidh")
    """ORCAKeyword: Global double-hybrid functional: PBE-QIDH."""
    PBE0 = ORCAKeyword("pbe0")
    """ORCAKeyword: One-parameter hybrid version of PBE."""
    PBE0_2 = ORCAKeyword("pbe0-2")
    """ORCAKeyword: DFT functional."""
    PBE0_DH = ORCAKeyword("pbe0-dh")
    """ORCAKeyword: Global double-hybrid functional: PBE0-DH."""
    PR2SCAN50 = ORCAKeyword("pr2scan50")
    """ORCAKeyword: Global double-hybrid functional: Pr²SCAN50."""
    PR2SCAN69 = ORCAKeyword("pr2scan69")
    """ORCAKeyword: Global double-hybrid functional: Pr²SCAN69."""
    PW1PW = ORCAKeyword("pw1pw")
    """ORCAKeyword: One-parameter hybrid version of PW91."""
    PW6B95 = ORCAKeyword("pw6b95")
    """ORCAKeyword: Global hybrid functional (hybrid meta-GGAs): PW6B95."""
    PW86PBE = ORCAKeyword("pw86pbe")
    """ORCAKeyword: DFT functional."""
    PW91 = ORCAKeyword("pw91")
    """ORCAKeyword: Perdew-Wang '91 GGA functional."""
    PW91_0 = ORCAKeyword("pw91_0")
    """ORCAKeyword: DFT functional."""
    PWLDA = ORCAKeyword("pwlda")
    """ORCAKeyword: Perdew-Wang parameterization of LDA."""
    PWP = ORCAKeyword("pwp")
    """ORCAKeyword: Perdew-Wang '91 exchange and Perdew '86 correlation."""
    PWP1 = ORCAKeyword("pwp1")
    """ORCAKeyword: DFT functional."""
    PWPB95 = ORCAKeyword("pwpb95")
    """ORCAKeyword: Global double-hybrid functional: PWPB95."""
    R2SCAN = ORCAKeyword("r2scan")
    """ORCAKeyword: Regularized and restored SCAN functional by Furness, Sun et al."""
    R2SCAN_3C = ORCAKeyword("r2scan-3c")
    """ORCAKeyword: Invokes the r^2SCAN-3c method."""
    R2SCAN_CIDH = ORCAKeyword("r2scan-cidh")
    """ORCAKeyword: Global double-hybrid functional: SOS1-r²SCAN-CIDH."""
    R2SCAN_QIDH = ORCAKeyword("r2scan-qidh")
    """ORCAKeyword: Global double-hybrid functional: SOS1-r²SCAN-QIDH."""
    R2SCAN0 = ORCAKeyword("r2scan0")
    """ORCAKeyword: Global hybrid variant of r²SCAN with 25% HF exchange."""
    R2SCAN0_2 = ORCAKeyword("r2scan0-2")
    """ORCAKeyword: Global double-hybrid functional: SOS1-r²SCAN0-2."""
    R2SCAN0_DH = ORCAKeyword("r2scan0-dh")
    """ORCAKeyword: Global double-hybrid functional: SOS1-r²SCAN0-DH."""
    R2SCAN50 = ORCAKeyword("r2scan50")
    """ORCAKeyword: Global hybrid variant of r²SCAN with 50% HF exchange."""
    R2SCANH = ORCAKeyword("r2scanh")
    """ORCAKeyword: Global hybrid variant of r²SCAN with 10% HF exchange."""
    REVDOD_PBEP86_D4_2021 = ORCAKeyword("revdod-pbep86-d4/2021")
    """ORCAKeyword: Global double-hybrid functional: RevDOD-PBEP86-D4(2021)."""
    REVDOD_PBEP86_2021 = ORCAKeyword("revdod-pbep86/2021")
    """ORCAKeyword: Global double-hybrid functional: RevDOD-PBEP86(2021)."""
    REVDSD_PBEP86_D4_2021 = ORCAKeyword("revdsd-pbep86-d4/2021")
    """ORCAKeyword: Global double-hybrid functional: RevDSD-PBEP86-D4(2021)."""
    REVDSD_PBEP86_2021 = ORCAKeyword("revdsd-pbep86/2021")
    """ORCAKeyword: Global double-hybrid functional: RevDSD-PBEP86(2021)."""
    REVPBE = ORCAKeyword("revpbe")
    """ORCAKeyword: "Revised" PBE."""
    REVPBE0 = ORCAKeyword("revpbe0")
    """ORCAKeyword: "Revised" PBE0."""
    REVPBE38 = ORCAKeyword("revpbe38")
    """ORCAKeyword: "Revised" PBE0 with 37.5% HF exchange."""
    REVTPSS = ORCAKeyword("revtpss")
    """ORCAKeyword: Revised TPSS meta-GGA functional."""
    RPBE = ORCAKeyword("rpbe")
    """ORCAKeyword: "Modified" PBE."""
    RPW86PBE = ORCAKeyword("rpw86pbe")
    """ORCAKeyword: PBE correlation with refitted Perdew '86 exchange."""
    RSCAN = ORCAKeyword("rscan")
    """ORCAKeyword: Regularized SCAN functional."""
    RSX_0DH = ORCAKeyword("rsx-0dh")
    """ORCAKeyword: Range-separated double-hybrid functional: RSX-0DH."""
    RSX_QIDH = ORCAKeyword("rsx-qidh")
    """ORCAKeyword: Range-separated double-hybrid functional: RSX-QIDH."""
    SCANFUNC = ORCAKeyword("scanfunc")
    """ORCAKeyword: Perdew's SCAN functional."""
    SCS_B2GP_PLYP21 = ORCAKeyword("scs-b2gp-plyp21")
    """ORCAKeyword: Global double-hybrid functional (excited state opt.): SCS-B2GP-PLYP21."""
    SCS_PBE_QIDH = ORCAKeyword("scs-pbe-qidh")
    """ORCAKeyword: Global double-hybrid functional (excited state opt.): SCS-PBE-QIDH."""
    SCS_RSX_QIDH = ORCAKeyword("scs-rsx-qidh")
    """ORCAKeyword: Range-separated double-hybrid functional (excited state opt.): SCS-RSX-QIDH."""
    SCS_WB2GP_PLYP = ORCAKeyword("scs-wb2gp-plyp")
    """
    ORCAKeyword: Range-separated double-hybrid functional (excited state opt.): SCS-ωB2GP-PLYP.
    """
    SCS_WB88PP86 = ORCAKeyword("scs-wb88pp86")
    """ORCAKeyword: Range-separated double-hybrid functional (excited state opt.): SCS-ωB88PP86."""
    SCS_WPBEPP86 = ORCAKeyword("scs-wpbepp86")
    """ORCAKeyword: Range-separated double-hybrid functional (excited state opt.): SCS-ωPBEPP86."""
    SCS_SOS_B2PLYP21 = ORCAKeyword("scs/sos-b2plyp21")
    """ORCAKeyword: Global double-hybrid functional (excited state opt.): SCS/SOS-B2PLYP21."""
    SCS_SOS_WB2PLYP = ORCAKeyword("scs/sos-wb2plyp")
    """
    ORCAKeyword: Range-separated double-hybrid functional (excited state opt.): SCS/SOS-ωB2PLYP.
    """
    SOS_B2GP_PLYP21 = ORCAKeyword("sos-b2gp-plyp21")
    """ORCAKeyword: Global double-hybrid functional (excited state opt.): SOS-B2GP-PLYP21."""
    SOS_PBE_QIDH = ORCAKeyword("sos-pbe-qidh")
    """ORCAKeyword: Global double-hybrid functional (excited state opt.): SOS-PBE-QIDH."""
    SOS_RSX_QIDH = ORCAKeyword("sos-rsx-qidh")
    """ORCAKeyword: Range-separated double-hybrid functional (excited state opt.): SOS-RSX-QIDH."""
    SOS_WB2GP_PLYP = ORCAKeyword("sos-wb2gp-plyp")
    """
    ORCAKeyword: Range-separated double-hybrid functional (excited state opt.): SOS-ωB2GP-PLYP.
    """
    SOS_WB88PP86 = ORCAKeyword("sos-wb88pp86")
    """ORCAKeyword: Range-separated double-hybrid functional (excited state opt.): SOS-ωB88PP86."""
    SOS_WPBEPP86 = ORCAKeyword("sos-wpbepp86")
    """ORCAKeyword: Range-separated double-hybrid functional (excited state opt.): SOS-ωPBEPP86."""
    TPSS = ORCAKeyword("tpss")
    """ORCAKeyword: The TPSS meta-GGA functional."""
    TPSS0 = ORCAKeyword("tpss0")
    """ORCAKeyword: A 25% exchange version of TPSSh that yields improved energetics."""
    TPSSH = ORCAKeyword("tpssh")
    """ORCAKeyword: The hybrid version of TPSS (10% HF exchange)."""
    VWN = ORCAKeyword("vwn")
    """ORCAKeyword: Vosko-Wilk-Nusair local density approx. parameter set "V"."""
    VWN3 = ORCAKeyword("vwn3")
    """ORCAKeyword: Vosko-Wilk-Nusair local density approx. parameter set "III"."""
    VWN5 = ORCAKeyword("vwn5")
    """ORCAKeyword: Vosko-Wilk-Nusair local density approx. parameter set "V"."""
    WB2GP_PLYP = ORCAKeyword("wb2gp-plyp")
    """ORCAKeyword: Range-separated double-hybrid functional: ωB2GP-PLYP."""
    WB2PLYP = ORCAKeyword("wb2plyp")
    """ORCAKeyword: Range-separated double-hybrid functional: ωB2PLYP."""
    WB88PP86 = ORCAKeyword("wb88pp86")
    """ORCAKeyword: Range-separated double-hybrid functional: ωB88PP86."""
    WB97 = ORCAKeyword("wb97")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): ωB97."""
    WB97M_D3BJ = ORCAKeyword("wb97m-d3bj")
    """ORCAKeyword: Range-separated hybrid functional (hybrid meta-GGAs): ωB97M-D3(BJ)."""
    WB97M_D4 = ORCAKeyword("wb97m-d4")
    """ORCAKeyword: Range-separated hybrid functional (hybrid meta-GGAs): ωB97M-D4."""
    WB97M_D4REV = ORCAKeyword("wb97m-d4rev")
    """ORCAKeyword: Range-separated hybrid functional (hybrid meta-GGAs): ωB97M-D4rev."""
    WB97M_V = ORCAKeyword("wb97m-v")
    """ORCAKeyword: Range-separated hybrid functional (hybrid meta-GGAs): ωB97M-V."""
    WB97M_2 = ORCAKeyword("wb97m(2)")
    """ORCAKeyword: Range-separated double-hybrid functional: ωB97M(2)[^f]."""
    WB97X = ORCAKeyword("wb97x")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): ωB97X."""
    WB97X_2 = ORCAKeyword("wb97x-2")
    """ORCAKeyword: Range-separated double-hybrid functional: ωB97X-2(TQZ)."""
    WB97X_2_TQZ = ORCAKeyword("wb97x-2(tqz)")
    """ORCAKeyword: DFT functional."""
    WB97X_D3 = ORCAKeyword("wb97x-d3")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): ωB97X-D3."""
    WB97X_D3BJ = ORCAKeyword("wb97x-d3bj")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): ωB97X-D3(BJ)."""
    WB97X_D4 = ORCAKeyword("wb97x-d4")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): ωB97X-D4."""
    WB97X_D4REV = ORCAKeyword("wb97x-d4rev")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): ωB97X-D4rev."""
    WB97X_V = ORCAKeyword("wb97x-v")
    """ORCAKeyword: Range-separated hybrid functional (hybrid GGAs): ωB97X-V."""
    WPBEPP86 = ORCAKeyword("wpbepp86")
    """ORCAKeyword: Range-separated double-hybrid functional: ωPBEPP86."""
    WPR2SCAN50 = ORCAKeyword("wpr2scan50")
    """ORCAKeyword: Range-separated double-hybrid functional: ωPr2SCAN50."""
    WR2SCAN = ORCAKeyword("wr2scan")
    """ORCAKeyword: Range-separated hybrid functional (hybrid meta-GGAs): ωr²SCAN."""
    X3LYP = ORCAKeyword("x3lyp")
    """ORCAKeyword: The Xu and Goddard hybrid functional."""
    XHF = ORCAKeyword("xhf")
    """ORCAKeyword: DFT functional."""
    XLYP = ORCAKeyword("xlyp")
    """ORCAKeyword: The Xu and Goddard exchange and Lee-Yang-Parr correlation."""
    B2NC_PLYP = ORCAKeyword("b2nc-plyp")
    """ORCAKeyword: Global double-hybrid functional: B2NC-PLYP."""
    B3LYP_3C = ORCAKeyword("b3lyp-3c")
    """ORCAKeyword: Invokes the B3LYP-3c method."""
    B97_3C = ORCAKeyword("b97-3c")
    """ORCAKeyword: Invokes the B97-3c method."""
    COACH = ORCAKeyword("coach")
    """ORCAKeyword: Range-separated hybrid functional (hybrid meta-GGAs): COACH."""
    DSD_BLYP_2013 = ORCAKeyword("dsd-blyp/2013")
    """ORCAKeyword: Global double-hybrid functional: DSD-BLYP-NoDisp(2013)."""
    DSD_PBEP86_2013 = ORCAKeyword("dsd-pbep86/2013")
    """ORCAKeyword: Global double-hybrid functional: DSD-PBEP86-NoDisp(2013)."""
    PBEH_3C = ORCAKeyword("pbeh-3c")
    """ORCAKeyword: Invokes the PBEh-3c method."""
    PZ81 = ORCAKeyword("pz81")
    """
    ORCAKeyword: Perdew-Zunger '81 LDA correlation functional with (Hartree-Fock--)Slater exchange.
    """
    SKALA = ORCAKeyword("skala")
    """ORCAKeyword: The Skala deep-learning meta-GGA functional."""
    WB97X_3C = ORCAKeyword("wb97x-3c")
    """ORCAKeyword: Invokes the ωB97X-3c method."""
