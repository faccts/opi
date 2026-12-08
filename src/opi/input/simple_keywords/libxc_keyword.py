from opi.input.simple_keywords import ORCAKeyword, SimpleKeywordBox

__all__ = ("LibXC",)


class LibXC(SimpleKeywordBox):
    """
    Class to model LibXC keywords.
    """

    B1LYP = ORCAKeyword("LibXC(B1LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b1lyp``."""
    B1PBE = ORCAKeyword("LibXC(B1PBE)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_pbe``. Custom mixing."""
    B1PW = ORCAKeyword("LibXC(B1PW)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_pw91``. Custom mixing."""
    B1PW91 = ORCAKeyword("LibXC(B1PW91)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b1pw91``."""
    B97 = ORCAKeyword("LibXC(B97)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b97``."""
    B97_D = ORCAKeyword("LibXC(B97-D)")
    """ORCAKeyword: LibXC functional ``gga_xc_b97_d``. Uses D2."""
    B97_D3 = ORCAKeyword("LibXC(B97-D3)")
    """ORCAKeyword: LibXC functional ``gga_xc_b97_d``. Uses D3(0)."""
    B97_D4 = ORCAKeyword("LibXC(B97-D4)")
    """ORCAKeyword: LibXC functional ``gga_xc_b97_d``. Uses D4."""
    B2GP_PLYP = ORCAKeyword("LibXC(B2GP-PLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_lyp``. Custom mixing."""
    B2K_PLYP = ORCAKeyword("LibXC(B2K-PLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_lyp``. Custom mixing."""
    B2NC_PLYP = ORCAKeyword("LibXC(B2NC-PLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_lyp``. Custom mixing."""
    B2PLYP = ORCAKeyword("LibXC(B2PLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_lyp``. Custom mixing."""
    B2T_PLYP = ORCAKeyword("LibXC(B2T-PLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_lyp``. Custom mixing."""
    B3LYP = ORCAKeyword("LibXC(B3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b3lyp5``."""
    B3LYP_G = ORCAKeyword("LibXC(B3LYP/G)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b3lyp``."""
    B3LYPS = ORCAKeyword("LibXC(B3LYPS)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b3lyps``. B3LYP*, 15% HFX."""
    B3PW91 = ORCAKeyword("LibXC(B3PW91)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b3pw91``. Custom mixing."""
    BHANDHLYP = ORCAKeyword("LibXC(BHANDHLYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_bhandhlyp``."""
    BLYP = ORCAKeyword("LibXC(BLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_lyp``."""
    BLYP35 = ORCAKeyword("LibXC(BLYP35)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_blyp35``."""
    BPBE = ORCAKeyword("LibXC(BPBE)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_pbe``."""
    BPW91 = ORCAKeyword("LibXC(BPW91)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``gga_c_pw91``."""
    BVWN = ORCAKeyword("LibXC(BVWN)")
    """ORCAKeyword: LibXC functional ``gga_x_b88`` + ``lda_c_vwn``."""
    CAM_B3LYP = ORCAKeyword("LibXC(CAM-B3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_cam_b3lyp``. Custom mixing."""
    CASE21 = ORCAKeyword("LibXC(CASE21)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_case21``."""
    DSD_PBEB95_D3 = ORCAKeyword("LibXC(DSD-PBEB95-D3)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe`` + ``mgga_c_bc95``. Custom mixing, uses D3(BJ)."""
    DSD_PBEB95_D4 = ORCAKeyword("LibXC(DSD-PBEB95-D4)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe`` + ``mgga_c_bc95``. Custom mixing, uses D4."""
    G1LYP = ORCAKeyword("LibXC(G1LYP)")
    """ORCAKeyword: LibXC functional ``gga_x_g96`` + ``gga_c_lyp``. Custom mixing."""
    GAS22 = ORCAKeyword("LibXC(GAS22)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_gas22``."""
    GLYP = ORCAKeyword("LibXC(GLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_g96`` + ``gga_c_lyp``."""
    HFLDA = ORCAKeyword("LibXC(HFLDA)")
    """ORCAKeyword: LibXC functional ``lda_x`` + ``lda_c_pw``."""
    HSE03 = ORCAKeyword("LibXC(HSE03)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hse03``."""
    HSE12 = ORCAKeyword("LibXC(HSE12)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hse12``."""
    HSE12S = ORCAKeyword("LibXC(HSE12S)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hse12s``."""
    HSESOL = ORCAKeyword("LibXC(HSESOL)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hse_sol``."""
    KMLYP = ORCAKeyword("LibXC(KMLYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_kmlyp``."""
    KT2 = ORCAKeyword("LibXC(KT2)")
    """ORCAKeyword: LibXC functional ``gga_xc_kt2``."""
    KT3 = ORCAKeyword("LibXC(KT3)")
    """ORCAKeyword: LibXC functional ``gga_xc_kt3``."""
    LB07 = ORCAKeyword("LibXC(LB07)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lb07``."""
    LC_BLYP = ORCAKeyword("LibXC(LC-BLYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_blyp``."""
    LC_TMLYP = ORCAKeyword("LibXC(LC-TMLYP)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_lc_tmlyp``."""
    M05 = ORCAKeyword("LibXC(M05)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_m05`` + ``mgga_c_m05``."""
    M052X = ORCAKeyword("LibXC(M052X)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_m05_2x`` + ``mgga_c_m05_2x``."""
    M06 = ORCAKeyword("LibXC(M06)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_m06`` + ``mgga_c_m06``."""
    M06L = ORCAKeyword("LibXC(M06L)")
    """ORCAKeyword: LibXC functional ``mgga_x_m06_l`` + ``mgga_c_m06_l``."""
    M062X = ORCAKeyword("LibXC(M062X)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_m06_2x`` + ``mgga_c_m06_2x``."""
    M06SX = ORCAKeyword("LibXC(M06SX)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_m06_sx`` + ``mgga_c_m06_sx``."""
    MN15 = ORCAKeyword("LibXC(MN15)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_mn15`` + ``mgga_c_mn15``."""
    MN15L = ORCAKeyword("LibXC(MN15L)")
    """ORCAKeyword: LibXC functional ``mgga_x_mn15_l`` + ``mgga_c_mn15_l``."""
    MPW1LYP = ORCAKeyword("LibXC(MPW1LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_mpw1lyp``."""
    MPW1PW = ORCAKeyword("LibXC(MPW1PW)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_mpw1pw``."""
    MPW2_PLYP = ORCAKeyword("LibXC(MPW2-PLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_mpw91`` + ``gga_c_lyp``. Custom mixing."""
    MPWLYP = ORCAKeyword("LibXC(MPWLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_mpw91`` + ``gga_c_lyp``."""
    MPWPW = ORCAKeyword("LibXC(MPWPW)")
    """ORCAKeyword: LibXC functional ``gga_x_mpw91`` + ``gga_c_pw91``."""
    OLYP = ORCAKeyword("LibXC(OLYP)")
    """ORCAKeyword: LibXC functional ``gga_x_optx`` + ``gga_c_lyp``."""
    OPBE = ORCAKeyword("LibXC(OPBE)")
    """ORCAKeyword: LibXC functional ``gga_x_optx`` + ``gga_c_pbe``."""
    PBE = ORCAKeyword("LibXC(PBE)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe`` + ``gga_c_pbe``."""
    PBE0 = ORCAKeyword("LibXC(PBE0)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_pbeh``."""
    PBE0_2 = ORCAKeyword("LibXC(PBE0-2)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe`` + ``gga_c_pbe``. Custom mixing."""
    PBE0_DH = ORCAKeyword("LibXC(PBE0-DH)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe`` + ``gga_c_pbe``. Custom mixing."""
    PBE_QIDH = ORCAKeyword("LibXC(PBE-QIDH)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe`` + ``gga_c_pbe``. Custom mixing."""
    PBE38 = ORCAKeyword("LibXC(PBE38)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_pbe38``."""
    PBE50 = ORCAKeyword("LibXC(PBE50)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_pbe50``."""
    PR2SCAN50 = ORCAKeyword("LibXC(PR2SCAN50)")
    """ORCAKeyword: LibXC functional ``mgga_x_r2scan`` + ``mgga_c_r2scan``. Custom mixing."""
    PR2SCAN69 = ORCAKeyword("LibXC(PR2SCAN69)")
    """ORCAKeyword: LibXC functional ``mgga_x_r2scan`` + ``mgga_c_r2scan``. Custom mixing."""
    PW1PW = ORCAKeyword("LibXC(PW1PW)")
    """ORCAKeyword: LibXC functional ``gga_x_pw91`` + ``gga_c_pw91``. Custom mixing."""
    PW86PBE = ORCAKeyword("LibXC(PW86PBE)")
    """ORCAKeyword: LibXC functional ``gga_x_pw86`` + ``gga_c_pbe``."""
    PW91 = ORCAKeyword("LibXC(PW91)")
    """ORCAKeyword: LibXC functional ``gga_x_pw91`` + ``gga_c_pw91``."""
    PW91_0 = ORCAKeyword("LibXC(PW91_0)")
    """ORCAKeyword: LibXC functional ``gga_x_pw91`` + ``gga_c_pw91``. Custom mixing."""
    PWLDA = ORCAKeyword("LibXC(PWLDA)")
    """ORCAKeyword: LibXC functional ``lda_x`` + ``gga_c_pw``."""
    PW6B95 = ORCAKeyword("LibXC(PW6B95)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_pw6b95``."""
    REVPBE = ORCAKeyword("LibXC(REVPBE)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe`` + ``gga_c_pbe``. κ=1.245."""
    REVPBE0 = ORCAKeyword("LibXC(REVPBE0)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe`` + ``gga_c_pbe``. κ=1.245."""
    REVPBE38 = ORCAKeyword("LibXC(REVPBE38)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe`` + ``gga_c_pbe``. 37.5% HFX, κ=1.245."""
    RPBE = ORCAKeyword("LibXC(RPBE)")
    """ORCAKeyword: LibXC functional ``gga_x_rpbe`` + ``gga_c_pbe``."""
    RPW86PBE = ORCAKeyword("LibXC(RPW86PBE)")
    """ORCAKeyword: LibXC functional ``gga_x_rpw86`` + ``gga_c_pbe``."""
    R2SCAN = ORCAKeyword("LibXC(R2SCAN)")
    """ORCAKeyword: LibXC functional ``mgga_x_r2scan`` + ``mgga_c_r2scan``."""
    RSCAN = ORCAKeyword("LibXC(RSCAN)")
    """ORCAKeyword: LibXC functional ``mgga_x_rscan`` + ``mgga_c_r2scan``."""
    R2SCAN0 = ORCAKeyword("LibXC(R2SCAN0)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_r2scan0``."""
    R2SCAN38 = ORCAKeyword("LibXC(R2SCAN38)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_r2scanh``. 37.5% HFX."""
    R2SCAN50 = ORCAKeyword("LibXC(R2SCAN50)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_r2scan50``."""
    R2SCANH = ORCAKeyword("LibXC(R2SCANH)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_r2scanh``."""
    REVTM = ORCAKeyword("LibXC(REVTM)")
    """ORCAKeyword: LibXC functional ``mgga_x_revtm`` + ``mgga_c_revtm``."""
    SCAN = ORCAKeyword("LibXC(SCAN)")
    """ORCAKeyword: LibXC functional ``mgga_x_scan`` + ``mgga_c_scan``."""
    SCAN0 = ORCAKeyword("LibXC(SCAN0)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_scan0`` + ``mgga_c_scan``."""
    SOS1_R2SCAN_CIDH = ORCAKeyword("LibXC(SOS1-R2SCAN-CIDH)")
    """ORCAKeyword: LibXC functional ``mgga_x_r2scan`` + ``mgga_c_r2scan``. Custom mixing."""
    SOS1_R2SCAN_QIDH = ORCAKeyword("LibXC(SOS1-R2SCAN-QIDH)")
    """ORCAKeyword: LibXC functional ``mgga_x_r2scan`` + ``mgga_c_r2scan``. Custom mixing."""
    SOS1_R2SCAN0_2 = ORCAKeyword("LibXC(SOS1-R2SCAN0-2)")
    """ORCAKeyword: LibXC functional ``mgga_x_r2scan`` + ``mgga_c_r2scan``. Custom mixing."""
    SOS1_R2SCAN0_DH = ORCAKeyword("LibXC(SOS1-R2SCAN0-DH)")
    """ORCAKeyword: LibXC functional ``mgga_x_r2scan`` + ``mgga_c_r2scan``. Custom mixing."""
    TASK_CC = ORCAKeyword("LibXC(TASK-CC)")
    """ORCAKeyword: LibXC functional ``mgga_x_task`` + ``mgga_c_cc``."""
    TASK_CCALDA = ORCAKeyword("LibXC(TASK-CCALDA)")
    """ORCAKeyword: LibXC functional ``mgga_x_task`` + ``mgga_c_ccalda``."""
    TASK_LDA = ORCAKeyword("LibXC(TASK-LDA)")
    """ORCAKeyword: LibXC functional ``mgga_x_task`` + ``lda_c_pw_mod``."""
    TASK_SCAN = ORCAKeyword("LibXC(TASK-SCAN)")
    """ORCAKeyword: LibXC functional ``mgga_x_task`` + ``mgga_c_scan``."""
    TM = ORCAKeyword("LibXC(TM)")
    """ORCAKeyword: LibXC functional ``mgga_x_tm`` + ``mgga_c_tm``."""
    TPSS = ORCAKeyword("LibXC(TPSS)")
    """ORCAKeyword: LibXC functional ``mgga_x_tpss`` + ``mgga_c_tpss``."""
    TPSS0 = ORCAKeyword("LibXC(TPSS0)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_tpss0``."""
    TPSSH = ORCAKeyword("LibXC(TPSSH)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_tpssh``."""
    VWN5 = ORCAKeyword("LibXC(VWN5)")
    """ORCAKeyword: LibXC functional ``lda_x`` + ``gga_c_vwn``."""
    WB97 = ORCAKeyword("LibXC(WB97)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_wb97``."""
    WB97M_V = ORCAKeyword("LibXC(WB97M-V)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_wb97m_v``. Uses VV10."""
    WB97M_D3BJ = ORCAKeyword("LibXC(WB97M-D3BJ)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_wb97m_v``. Uses D3(BJ)."""
    WB97M_D4 = ORCAKeyword("LibXC(WB97M-D4)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_wb97m_v``. Uses D4."""
    WB97M_D4REV = ORCAKeyword("LibXC(WB97M-D4REV)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_wb97m_v``. Uses D4 with revised parameters."""
    WB97X = ORCAKeyword("LibXC(WB97X)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_wb97x``."""
    WB97X_D3 = ORCAKeyword("LibXC(WB97X-D3)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_wb97x_d3``. Uses D3(0)."""
    WB97X_D3BJ = ORCAKeyword("LibXC(WB97X-D3BJ)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_wb97x_v``. Uses D3(BJ)."""
    WB97X_D4 = ORCAKeyword("LibXC(WB97X-D4)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_wb97x_v``. Uses D4."""
    WB97X_D4REV = ORCAKeyword("LibXC(WB97X-D4REV)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_wb97x_v``. Uses D4 with revised parameters."""
    WB97X_V = ORCAKeyword("LibXC(WB97X-V)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_wb97x_v``. Uses VV10."""
    WHPBE0 = ORCAKeyword("LibXC(WHPBE0)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_whpbe0``."""
    XLYP = ORCAKeyword("LibXC(XLYP)")
    """ORCAKeyword: LibXC functional ``gga_xc_xlyp``."""
    B97M_V = ORCAKeyword("LibXC(B97M-V)")
    """ORCAKeyword: LibXC functional ``mgga_xc_b97m_v``. Uses VV10."""
    B97M_D3BJ = ORCAKeyword("LibXC(B97M-D3BJ)")
    """ORCAKeyword: LibXC functional ``mgga_xc_b97m_v``. Uses D3(BJ)."""
    B97M_D4 = ORCAKeyword("LibXC(B97M-D4)")
    """ORCAKeyword: LibXC functional ``mgga_xc_b97m_v``. Uses D4."""
    MTASK_LDA = ORCAKeyword("LibXC(MTASK-LDA)")
    """ORCAKeyword: LibXC functional ``mgga_x_mtask`` + ``lda_c_pw_mod``."""
    MTASK_SCAN = ORCAKeyword("LibXC(MTASK-SCAN)")
    """ORCAKeyword: LibXC functional ``mgga_x_mtask`` + ``mgga_c_scan``."""
    PWPB95 = ORCAKeyword("LibXC(PWPB95)")
    """
    ORCAKeyword: LibXC functional ``gga_x_mpw91`` + ``mgga_c_bc95``. Custom mixing and
    ``ExtParam``'s.
    """
    AM05 = ORCAKeyword("LibXC(AM05)")
    """ORCAKeyword: LibXC functional ``gga_x_am05`` + ``gga_c_am05``."""
    APBE = ORCAKeyword("LibXC(APBE)")
    """ORCAKeyword: LibXC functional ``gga_x_apbe`` + ``gga_c_apbe``."""
    APBE0 = ORCAKeyword("LibXC(APBE0)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_apbe0``."""
    APF = ORCAKeyword("LibXC(APF)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_apf``."""
    B0KCIS = ORCAKeyword("LibXC(B0KCIS)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_b0kcis``."""
    B1WC = ORCAKeyword("LibXC(B1WC)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b1wc``."""
    B3LYP_MCM1 = ORCAKeyword("LibXC(B3LYP-MCM1)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b3lyp_mcm1``."""
    B3LYP_MCM2 = ORCAKeyword("LibXC(B3LYP-MCM2)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b3lyp_mcm2``."""
    B5050LYP = ORCAKeyword("LibXC(B5050LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b5050lyp``."""
    B86B95 = ORCAKeyword("LibXC(B86B95)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_b86b95``."""
    B88B95 = ORCAKeyword("LibXC(B88B95)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_b88b95``."""
    B94HYB = ORCAKeyword("LibXC(B94HYB)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_b94_hyb``."""
    B97_1 = ORCAKeyword("LibXC(B97-1)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b97_1``."""
    B97_1P = ORCAKeyword("LibXC(B97-1P)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b97_1p``."""
    B97_2 = ORCAKeyword("LibXC(B97-2)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b97_2``."""
    B97_3 = ORCAKeyword("LibXC(B97-3)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b97_3``."""
    B97_3C = ORCAKeyword("LibXC(B97-3C)")
    """ORCAKeyword: Invokes the B97-3c method using LibXC."""
    B97_K = ORCAKeyword("LibXC(B97-K)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_b97_k``."""
    B98 = ORCAKeyword("LibXC(B98)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_b98``."""
    BB1K = ORCAKeyword("LibXC(BB1K)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_bb1k``."""
    BR3P86 = ORCAKeyword("LibXC(BR3P86)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_br3p86``."""
    CAMH_B3LYP = ORCAKeyword("LibXC(CAMH-B3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_camh_b3lyp``."""
    CAMH_BLYP = ORCAKeyword("LibXC(CAMH-BLYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_camh_blyp``."""
    CAMY_B3LYP = ORCAKeyword("LibXC(CAMY-B3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_camy_b3lyp``."""
    CAMY_PBEH = ORCAKeyword("LibXC(CAMY-PBEH)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_camy_pbeh``."""
    CAM_O3LYP = ORCAKeyword("LibXC(CAM-O3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_cam_o3lyp``."""
    CAM_PBEH = ORCAKeyword("LibXC(CAM-PBEH)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_cam_pbeh``."""
    CAM_QTP_00 = ORCAKeyword("LibXC(CAM-QTP-00)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_cam_qtp_00``."""
    CAM_QTP_01 = ORCAKeyword("LibXC(CAM-QTP-01)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_cam_qtp_01``."""
    CAM_QTP_02 = ORCAKeyword("LibXC(CAM-QTP-02)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_cam_qtp_02``."""
    CAP0 = ORCAKeyword("LibXC(CAP0)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_cap0``."""
    CC06 = ORCAKeyword("LibXC(CC06)")
    """ORCAKeyword: LibXC functional ``mgga_xc_cc06``."""
    CF22D = ORCAKeyword("LibXC(CF22D)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_cf22d`` + ``mgga_c_cf22d``."""
    CHACHIYO = ORCAKeyword("LibXC(CHACHIYO)")
    """ORCAKeyword: LibXC functional ``gga_x_chachiyo`` + ``gga_c_chachiyo``."""
    COACH = ORCAKeyword("LibXC(COACH)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_coach``."""
    CQTP25 = ORCAKeyword("LibXC(CQTP25)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_cqtp25``."""
    DLB97 = ORCAKeyword("LibXC(DLB97)")
    """ORCAKeyword: LibXC functional ``gga_xc_dlb97``."""
    DLDF = ORCAKeyword("LibXC(DLDF)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_dldf`` + ``mgga_c_dldf``."""
    EDF1 = ORCAKeyword("LibXC(EDF1)")
    """ORCAKeyword: LibXC functional ``gga_xc_edf1``."""
    EDMGGAH = ORCAKeyword("LibXC(EDMGGAH)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_edmggah``."""
    FX175_WPBE = ORCAKeyword("LibXC(FX175-WPBE)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_wpbe_whs``. ω=0.175."""
    GAM = ORCAKeyword("LibXC(GAM)")
    """ORCAKeyword: LibXC functional ``gga_x_gam`` + ``gga_c_gam``."""
    HAPBE = ORCAKeyword("LibXC(HAPBE)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hapbe``."""
    HCTH120 = ORCAKeyword("LibXC(HCTH120)")
    """ORCAKeyword: LibXC functional ``gga_xc_hcth_120``."""
    HCTH147 = ORCAKeyword("LibXC(HCTH147)")
    """ORCAKeyword: LibXC functional ``gga_xc_hcth_147``."""
    HCTH407 = ORCAKeyword("LibXC(HCTH407)")
    """ORCAKeyword: LibXC functional ``gga_xc_hcth_407``."""
    HCTH407P = ORCAKeyword("LibXC(HCTH407P)")
    """ORCAKeyword: LibXC functional ``gga_xc_hcth_407P``."""
    HCTH93 = ORCAKeyword("LibXC(HCTH93)")
    """ORCAKeyword: LibXC functional ``gga_xc_hcth_93``."""
    HCTHP14 = ORCAKeyword("LibXC(HCTHP14)")
    """ORCAKeyword: LibXC functional ``gga_xc_hcth_p14``."""
    HCTHP76 = ORCAKeyword("LibXC(HCTHP76)")
    """ORCAKeyword: LibXC functional ``gga_xc_hcth_p76``."""
    HCTH_A = ORCAKeyword("LibXC(HCTH-A)")
    """ORCAKeyword: LibXC functional ``gga_x_hcth_a`` + ``gga_c_hcth_a``."""
    HFLYP = ORCAKeyword("LibXC(HFLYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hflyp``."""
    HJS_B88 = ORCAKeyword("LibXC(HJS-B88)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hjs_b88``."""
    HJS_B97X = ORCAKeyword("LibXC(HJS-B97X)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hjs_b97x``."""
    HJS_PBE = ORCAKeyword("LibXC(HJS-PBE)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hjs_pbe``."""
    HJS_PBESOL = ORCAKeyword("LibXC(HJS-PBESOL)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hjs_pbe_sol``."""
    HLE16 = ORCAKeyword("LibXC(HLE16)")
    """ORCAKeyword: LibXC functional ``gga_xc_hle16``."""
    HLE17 = ORCAKeyword("LibXC(HLE17)")
    """ORCAKeyword: LibXC functional ``mgga_xc_hle17``."""
    HPBEINT = ORCAKeyword("LibXC(HPBEINT)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hpbeint``."""
    HSE06 = ORCAKeyword("LibXC(HSE06)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_hse06``."""
    KT1 = ORCAKeyword("LibXC(KT1)")
    """ORCAKeyword: LibXC functional ``gga_xc_kt1``."""
    LAK = ORCAKeyword("LibXC(LAK)")
    """ORCAKeyword: LibXC functional ``mgga_x_lak`` + ``mgga_c_lak``."""
    LCY_BLYP = ORCAKeyword("LibXC(LCY-BLYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lcy_blyp``."""
    LCY_PBE = ORCAKeyword("LibXC(LCY-PBE)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lcy_blyp``."""
    LC_BLYPR = ORCAKeyword("LibXC(LC-BLYPR)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_blypr``."""
    LC_BLYP_EA = ORCAKeyword("LibXC(LC-BLYP-EA)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_blyp_ea``."""
    LC_BOP = ORCAKeyword("LibXC(LC-BOP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_bop``."""
    LC_PBEOP = ORCAKeyword("LibXC(LC-PBEOP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_pbeop``."""
    LC_QTP = ORCAKeyword("LibXC(LC-QTP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_qtp``."""
    LC_WPBE = ORCAKeyword("LibXC(LC-WPBE)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_wpbe``."""
    LC_WPBE08_WHS = ORCAKeyword("LibXC(LC-WPBE08-WHS)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_wpbe08_whs``."""
    LC_WPBEH_WHS = ORCAKeyword("LibXC(LC-WPBEH-WHS)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_wpbeh_whs``."""
    LC_WPBESOL_WHS = ORCAKeyword("LibXC(LC-WPBESOL-WHS)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_wpbesol_whs``."""
    LC_WPBE_WHS = ORCAKeyword("LibXC(LC-WPBE-WHS)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lc_wpbe_whs``."""
    LP90 = ORCAKeyword("LibXC(LP90)")
    """ORCAKeyword: LibXC functional ``mgga_xc_lp90``."""
    LRC_WPBE = ORCAKeyword("LibXC(LRC-WPBE)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lrc_wpbe``."""
    LRC_WPBEH = ORCAKeyword("LibXC(LRC-WPBEH)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_lrc_wpbeh``."""
    M06_HF = ORCAKeyword("LibXC(M06-HF)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_m06_hf`` + ``mgga_c_m06_hf``."""
    M08_HX = ORCAKeyword("LibXC(M08-HX)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_m08_hx`` + ``mgga_c_m08_hx``."""
    M08_SO = ORCAKeyword("LibXC(M08-SO)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_m08_hx`` + ``mgga_c_m08_so``."""
    M11 = ORCAKeyword("LibXC(M11)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_m11`` + ``mgga_c_m11``."""
    M11L = ORCAKeyword("LibXC(M11L)")
    """ORCAKeyword: LibXC functional ``mgga_x_m11_l`` + ``mgga_c_m11_l``."""
    MB3LYP_RC04 = ORCAKeyword("LibXC(MB3LYP-RC04)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_mb3lyp_rc04``."""
    MCAM_B3LYP = ORCAKeyword("LibXC(MCAM-B3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_mcam_b3lyp``."""
    MN12L = ORCAKeyword("LibXC(MN12L)")
    """ORCAKeyword: LibXC functional ``mgga_x_mn12_l`` + ``mgga_c_mn12_l``."""
    MN12_SX = ORCAKeyword("LibXC(MN12-SX)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_mn12_sx`` + ``mgga_c_mn12_sx``."""
    MOHLYP = ORCAKeyword("LibXC(MOHLYP)")
    """ORCAKeyword: LibXC functional ``gga_xc_mohlyp``."""
    MOHLYP2 = ORCAKeyword("LibXC(MOHLYP2)")
    """ORCAKeyword: LibXC functional ``gga_xc_mohlyp2``."""
    MPW1B95 = ORCAKeyword("LibXC(MPW1B95)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_mpw1b95``."""
    MPW1K = ORCAKeyword("LibXC(MPW1K)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_mpw1k``."""
    MPW1KCIS = ORCAKeyword("LibXC(MPW1KCIS)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_mpw1kcis``."""
    MPW1PBE = ORCAKeyword("LibXC(MPW1PBE)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_mpw1pbe``."""
    MPW3LYP = ORCAKeyword("LibXC(MPW3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_mpw3lyp``."""
    MPW3PW = ORCAKeyword("LibXC(MPW3PW)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_mpw3pw``."""
    MPWB1K = ORCAKeyword("LibXC(MPWB1K)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_mpwb1k``."""
    MPWKCIS1K = ORCAKeyword("LibXC(MPWKCIS1K)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_mpwkcis1k``."""
    MPWLYP1M = ORCAKeyword("LibXC(MPWLYP1M)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_mplyp1m``."""
    MPWLYP1W = ORCAKeyword("LibXC(MPWLYP1W)")
    """ORCAKeyword: LibXC functional ``gga_xc_mpwlyp1w``."""
    N12 = ORCAKeyword("LibXC(N12)")
    """ORCAKeyword: LibXC functional ``gga_x_n12`` + ``gga_c_n12``."""
    N12_SX = ORCAKeyword("LibXC(N12-SX)")
    """ORCAKeyword: LibXC functional ``hyb_gga_x_n12_sx`` + ``gga_c_n12_sx``."""
    NCAP = ORCAKeyword("LibXC(NCAP)")
    """ORCAKeyword: LibXC functional ``gga_xc_ncap``."""
    OPB3LYP = ORCAKeyword("LibXC(OPB3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_opb3lyp``."""
    PBE0_1_3 = ORCAKeyword("LibXC(PBE0-1/3)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_pbe0_13``."""
    PBE0_2X = ORCAKeyword("LibXC(PBE0-2X)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_pbe0_2x``."""
    PBE1KCIS = ORCAKeyword("LibXC(PBE1KCIS)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_pbe1kcis``."""
    PBE1W = ORCAKeyword("LibXC(PBE1W)")
    """ORCAKeyword: LibXC functional ``gga_xc_pbe1w``."""
    PBEBETA0 = ORCAKeyword("LibXC(PBEBETA0)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_pbeb0``."""
    PBEFE = ORCAKeyword("LibXC(PBEFE)")
    """ORCAKeyword: LibXC functional ``gga_x_pbefe`` + ``gga_c_pbefe``."""
    PBEINT = ORCAKeyword("LibXC(PBEINT)")
    """ORCAKeyword: LibXC functional ``gga_x_pbeint`` + ``gga_c_pbeint``."""
    PBELYP1W = ORCAKeyword("LibXC(PBELYP1W)")
    """ORCAKeyword: LibXC functional ``gga_xc_pbelyp1w``."""
    PBEMOL = ORCAKeyword("LibXC(PBEMOL)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe_mol`` + ``gga_c_pbe_mol``."""
    PBEMOL0 = ORCAKeyword("LibXC(PBEMOL0)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_pbe_mol0``."""
    PBEMOLBETA0 = ORCAKeyword("LibXC(PBEMOLBETA0)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_pbe_molb0``."""
    PBESOL = ORCAKeyword("LibXC(PBESOL)")
    """ORCAKeyword: LibXC functional ``gga_x_pbe_sol`` + ``gga_c_pbe_sol``."""
    PBESOL0 = ORCAKeyword("LibXC(PBESOL0)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_pbe_sol0``."""
    PI_M06_2X = ORCAKeyword("LibXC(PI-M06-2X)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_pi_m06_2x`` + ``mgga_c_pi_m06_2x``."""
    PI_M06_2X_DL = ORCAKeyword("LibXC(PI-M06-2X-DL)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_pi_m06_2x_dl`` + ``mgga_c_pi_m06_2x_dl``."""
    PW86B95 = ORCAKeyword("LibXC(PW86B95)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_pw86b95``."""
    PWB6K = ORCAKeyword("LibXC(PWB6K)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_pwb6k``."""
    Q2D = ORCAKeyword("LibXC(Q2D)")
    """ORCAKeyword: LibXC functional ``gga_x_q2d`` + ``gga_c_q2d``."""
    QTP17 = ORCAKeyword("LibXC(QTP17)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_qtp17``."""
    RCAM_B3LYP = ORCAKeyword("LibXC(RCAM-B3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_rcam_b3lyp``."""
    RELPBE0 = ORCAKeyword("LibXC(RELPBE0)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_relpbe0``."""
    REVB3LYP = ORCAKeyword("LibXC(REVB3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_revb3lyp``."""
    REVM06 = ORCAKeyword("LibXC(REVM06)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_revm06`` + ``mgga_c_revm06``."""
    REVM11 = ORCAKeyword("LibXC(REVM11)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_revm11`` + ``mgga_c_revm11``."""
    REVTPSSH = ORCAKeyword("LibXC(REVTPSSH)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_revtpssh``."""
    RGE2 = ORCAKeyword("LibXC(RGE2)")
    """ORCAKeyword: LibXC functional ``gga_x_rge2`` + ``gga_c_rge2``."""
    SB98_1A = ORCAKeyword("LibXC(SB98-1A)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_sb98_1a``."""
    SB98_1B = ORCAKeyword("LibXC(SB98-1B)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_sb98_1b``."""
    SB98_1C = ORCAKeyword("LibXC(SB98-1C)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_sb98_1C``."""
    SB98_2A = ORCAKeyword("LibXC(SB98-2A)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_sb98_2a``."""
    SB98_2B = ORCAKeyword("LibXC(SB98-2B)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_sb98_2b``."""
    SB98_2C = ORCAKeyword("LibXC(SB98-2C)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_sb98_2c``."""
    SG4 = ORCAKeyword("LibXC(SG4)")
    """ORCAKeyword: LibXC functional ``gga_x_sg4`` + ``gga_c_sg4``."""
    SOGGA11 = ORCAKeyword("LibXC(SOGGA11)")
    """ORCAKeyword: LibXC functional ``gga_x_sogga11`` + ``gga_c_sogga11``."""
    SOGGA11_X = ORCAKeyword("LibXC(SOGGA11-X)")
    """ORCAKeyword: LibXC functional ``hyb_gga_x_sogga11_x`` + ``gga_c_sogga11_x``."""
    SPBE = ORCAKeyword("LibXC(SPBE)")
    """ORCAKeyword: LibXC functional ``gga_x_spbe`` + ``gga_c_spbe``."""
    SSB = ORCAKeyword("LibXC(SSB)")
    """ORCAKeyword: LibXC functional ``gga_x_ssb`` + ``gga_c_spbe``."""
    TH1 = ORCAKeyword("LibXC(TH1)")
    """ORCAKeyword: LibXC functional ``gga_xc_th1``."""
    TH2 = ORCAKeyword("LibXC(TH2)")
    """ORCAKeyword: LibXC functional ``gga_xc_th2``."""
    TH3 = ORCAKeyword("LibXC(TH3)")
    """ORCAKeyword: LibXC functional ``gga_xc_th3``."""
    TH4 = ORCAKeyword("LibXC(TH4)")
    """ORCAKeyword: LibXC functional ``gga_xc_th4``."""
    THFC = ORCAKeyword("LibXC(THFC)")
    """ORCAKeyword: LibXC functional ``gga_xc_th_fc``."""
    THFCFO = ORCAKeyword("LibXC(THFCFO)")
    """ORCAKeyword: LibXC functional ``gga_xc_th_fcfo``."""
    THFCO = ORCAKeyword("LibXC(THFCO)")
    """ORCAKeyword: LibXC functional ``gga_xc_th_fco``."""
    THFL = ORCAKeyword("LibXC(THFL)")
    """ORCAKeyword: LibXC functional ``gga_xc_th_fl``."""
    TPSS1KCIS = ORCAKeyword("LibXC(TPSS1KCIS)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_tpss1kcis``."""
    TPSSLYP1W = ORCAKeyword("LibXC(TPSSLYP1W)")
    """ORCAKeyword: LibXC functional ``mgga_xc_tpsslyp1w``."""
    TUNED_CAM_B3LYP = ORCAKeyword("LibXC(TUNED-CAM-B3LYP)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_tuned_cam_b3lyp``."""
    T_HLE17 = ORCAKeyword("LibXC(T-HLE17)")
    """ORCAKeyword: LibXC functional ``mgga_xc_t_hle17``."""
    WB97X_2 = ORCAKeyword("LibXC(WB97X-2)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_wb97x``. Custom mixing and ``ExtParam``'s."""
    WP04 = ORCAKeyword("LibXC(WP04)")
    """ORCAKeyword: LibXC functional ``hyb_gga_xc_wp04``."""
    WR2SCAN = ORCAKeyword("LibXC(WR2SCAN)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_x_wr2scan`` + ``mgga_c_r2scan``."""
    X1B95 = ORCAKeyword("LibXC(X1B95)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_x1b95``."""
    XB1K = ORCAKeyword("LibXC(XB1K)")
    """ORCAKeyword: LibXC functional ``hyb_mgga_xc_xb1k``."""
    XPBE = ORCAKeyword("LibXC(XPBE)")
    """ORCAKeyword: LibXC functional ``gga_x_xpbe`` + ``gga_c_xpbe``."""
    ZLP = ORCAKeyword("LibXC(ZLP)")
    """ORCAKeyword: LibXC functional ``mgga_xc_zlp``."""
