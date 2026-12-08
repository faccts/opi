from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Wft",)


class DLPNOcc(SimpleKeywordBox):
    """Enum to store the DLPNO coupled-cluster methods for ground-state energies."""

    DLPNO_CCSD = ORCAKeyword("dlpno-ccsd")
    """
    ORCAKeyword: Domain based local pair natural orbital coupled-cluster method with single and
    double excitations.
    """
    DLPNO_CCSD_T = ORCAKeyword("dlpno-ccsd(t)")
    """ORCAKeyword: DLPNO-CCSD with perturbative triple excitations."""
    DLPNO_CCSD_T1 = ORCAKeyword("dlpno-ccsd(t1)")
    """ORCAKeyword: DLPNO-CCSD with iterative perturbative triple excitations."""
    DLPNO_CCSD_F12 = ORCAKeyword("dlpno-ccsd-f12")
    """
    ORCAKeyword: DLPNO-CCSD with F12 correction employing an efficient form of the C approximation.
    """
    DLPNO_CCSD_F12D = ORCAKeyword("dlpno-ccsd-f12d")
    """ORCAKeyword: DLPNO-CCSD with F12 correction employing the cheaper F12D approximation."""
    DLPNO_CCSD_T_F12 = ORCAKeyword("dlpno-ccsd(t)-f12")
    """
    ORCAKeyword: DLPNO-CCSD(T) with F12 correction employing an efficient form of the C
    approximation.
    """
    DLPNO_CCSD_T_F12D = ORCAKeyword("dlpno-ccsd(t)-f12d")
    """ORCAKeyword: DLPNO-CCSD(T) with F12 correction employing the cheaper F12D approximation."""
    DLPNO_CCSD_T1_F12 = ORCAKeyword("dlpno-ccsd(t1)-f12")
    """
    ORCAKeyword: DLPNO-CCSD(T1) with F12 correction employing an efficient form of the C
    approximation.
    """
    DLPNO_CCSD_T1_F12D = ORCAKeyword("dlpno-ccsd(t1)-f12d")
    """ORCAKeyword: DLPNO-CCSD(T1) with F12 correction employing the cheaper F12D approximation."""
    DLPNO_CCSD_F12_D = ORCAKeyword("dlpno-ccsd-f12/d")
    """ORCAKeyword: DLPNO-CCSD-F12 with approach D (less expensive than the C approximation)."""
    DLPNO_CCSD_T_F12_D = ORCAKeyword("dlpno-ccsd(t)-f12/d")
    """ORCAKeyword: DLPNO-CCSD(T)-F12 with approach D (less expensive than the C approximation)."""
    DLPNO_CCSD_T1_F12_D = ORCAKeyword("dlpno-ccsd(t1)-f12/d")
    """ORCAKeyword: DLPNO-CCSD(T1)-F12 with approach D (less expensive than the C approximation)."""


class Wft(DLPNOcc):
    """Enum to store all simple keywords of type Wft."""

    MP2 = ORCAKeyword("mp2")
    """ORCAKeyword: Canonical MP2."""
    RIMP2 = ORCAKeyword("rimp2")
    """ORCAKeyword: WFT Methods."""
    OO_RI_MP2 = ORCAKeyword("oo-ri-mp2")
    """ORCAKeyword: Orbital-optimized RI-MP2 (Aliases: ``OO-RIMP2``, ``OO-MP2RI``)."""
    SCS_MP2 = ORCAKeyword("scs-mp2")
    """ORCAKeyword: Spin-component-scaled canonical MP2."""
    SOS_MP2 = ORCAKeyword("sos-mp2")
    """ORCAKeyword: WFT Methods."""
    DLPNO_MP2 = ORCAKeyword("dlpno-mp2")
    """ORCAKeyword: DLPNO-MP2."""
    DLPNO_SCS_MP2 = ORCAKeyword("dlpno-scs-mp2")
    """ORCAKeyword: Spin-component-scaled DLPNO-MP2 (Alias: ``SCS-DLPNO-MP2``)."""
    DLPNO_SOS_MP2 = ORCAKeyword("dlpno-sos-mp2")
    """ORCAKeyword: Spin-opposite-scaled DLPNO-MP2 (Alias: ``SOS-DLPNO-MP2``)."""
    DLPNO_MP2_F12 = ORCAKeyword("dlpno-mp2-f12")
    """ORCAKeyword: WFT Methods."""
    DLPNO_MP2_F12D = ORCAKeyword("dlpno-mp2-f12d")
    """ORCAKeyword: WFT Methods."""
    MP3 = ORCAKeyword("mp3")
    """ORCAKeyword: MP3 energies."""
    SCS_MP3 = ORCAKeyword("scs-mp3")
    """ORCAKeyword: Grimme's refined version of MP3."""
    CCSD = ORCAKeyword("ccsd")
    """ORCAKeyword: Coupled-cluster singles and doubles."""
    CCSD_F12 = ORCAKeyword("ccsd-f12")
    """ORCAKeyword: CCSD with F12 correction."""

    CCSD_T = ORCAKeyword("ccsd(t)")
    """ORCAKeyword: CCSD with perturbative triples correction."""
    CCSD_T_F12 = ORCAKeyword("ccsd(t)-f12")
    """ORCAKeyword: CCSD(T) with F12 correction."""
    CISD = ORCAKeyword("cisd")
    """ORCAKeyword: WFT Methods."""
    CISD_T = ORCAKeyword("cisd(t)")
    """ORCAKeyword: WFT Methods."""
    CC2 = ORCAKeyword("cc2")
    """ORCAKeyword: WFT Methods."""
    ADC2 = ORCAKeyword("adc2")
    """ORCAKeyword: WFT Methods."""
    EOM_CCSD = ORCAKeyword("eom-ccsd")
    """ORCAKeyword: Excitation-energy EOM-CCSD, same as ``EE-EOM-CCSD``."""
    DLPNO_CISD = ORCAKeyword("dlpno-cisd")
    """ORCAKeyword: WFT Methods."""
    STEOM_CCSD = ORCAKeyword("steom-ccsd")
    """ORCAKeyword: WFT Methods."""
    DLPNO_STEOM_CCSD = ORCAKeyword("dlpno-steom-ccsd")
    """ORCAKeyword: WFT Methods."""
    CASPT2 = ORCAKeyword("caspt2")
    """ORCAKeyword: FIC-CASPT2."""
    CASPT2K = ORCAKeyword("caspt2k")
    """ORCAKeyword: WFT Methods."""
    NEVPT2 = ORCAKeyword("nevpt2")
    """ORCAKeyword: SC NEVPT2."""
    SC_NEVPT2 = ORCAKeyword("sc-nevpt2")
    """ORCAKeyword: Strongly-contracted NEVPT2, same as ``NEVPT2``."""
    DLPNO_NEVPT2 = ORCAKeyword("dlpno-nevpt2")
    """ORCAKeyword: FIC-NEVPT2 in the framework of DLPNO."""
    CSF_ROPT2 = ORCAKeyword("csf-ropt2")
    """ORCAKeyword: CSF-ROPT2 (RI is used by default)."""
    CCSD_F12D_RI = ORCAKeyword("ccsd-f12d/ri")
    """ORCAKeyword: CCSD with RI-F12 correction employing the D approximation (less expensive)."""
    CCSD_F12_RI = ORCAKeyword("ccsd-f12/ri")
    """ORCAKeyword: CCSD with RI-F12 correction."""
    CCSD_T_F12D_RI = ORCAKeyword("ccsd(t)-f12d/ri")
    """
    ORCAKeyword: CCSD(T) with RI-F12 correction employing the D approximation (less expensive).
    """
    CCSD_T_F12_RI = ORCAKeyword("ccsd(t)-f12/ri")
    """ORCAKeyword: CCSD(T) with RI-F12 correction."""
    CEPA_1 = ORCAKeyword("cepa/1")
    """ORCAKeyword: Coupled-electron-pair approximation."""
    DCD_CAS_2 = ORCAKeyword("dcd-cas(2)")
    """ORCAKeyword: 2nd order Dynamic Correlation Dressed CAS."""
    DLPNO_HFC1 = ORCAKeyword("dlpno-hfc1")
    """
    ORCAKeyword: Tightened truncation setting for DLPNO-CCSD hyperfine coupling constants
    calculation.
    """
    DLPNO_HFC2 = ORCAKeyword("dlpno-hfc2")
    """ORCAKeyword: Tighter truncation setting than for ``DLPNO-HFC1``."""
    DMRG = ORCAKeyword("dmrg")
    """ORCAKeyword: Sets DMRG as ``CIStep`` in CASSCF."""
    EA_EOM_CCSD = ORCAKeyword("ea-eom-ccsd")
    """ORCAKeyword: EA version."""
    EE_EOM_CCSD = ORCAKeyword("ee-eom-ccsd")
    """ORCAKeyword: EOM-CC for electronically excited states."""
    F12_DLPNO_MP2 = ORCAKeyword("f12-dlpno-mp2")
    """ORCAKeyword: DLPNO-MP2 with F12 correction (Alias: ``DLPNO-MP2-F12``)."""
    F12_D_DLPNO_MP2 = ORCAKeyword("f12/d-dlpno-mp2")
    """
    ORCAKeyword: DLPNO-MP2 with F12 correction employing the lower-cost D approximation (Aliases:
    ``DLPNO-MP2-F12/D``, ``F12D-DLPNO-MP2``, ``DLPNO-MP2-F12D`` ).
    """
    F12_D_RI_MP2 = ORCAKeyword("f12/d-ri-mp2")
    """
    ORCAKeyword: RI-MP2 with F12 correction employing the lower-cost D approximation (Aliases:
    ``MP2-F12/D-RI``, ``RI-MP2-F12/D``, ``F12D-RI-MP2``, ``MP2-F12D-RI``, ``RI-MP2-F12D`` ).
    """
    F12_MP2 = ORCAKeyword("f12-mp2")
    """ORCAKeyword: MP2 with F12 correction (Alias: ``MP2-F12``)."""
    F12_RI_MP2 = ORCAKeyword("f12-ri-mp2")
    """ORCAKeyword: RI-MP2 with F12 correction (Aliases: ``MP2-F12-RI``, ``RI-MP2-F12``)."""
    FIC_ACPF = ORCAKeyword("fic-acpf")
    """ORCAKeyword: ACPF version of FIC-MRCI."""
    FIC_AQCC = ORCAKeyword("fic-aqcc")
    """ORCAKeyword: AQCC version of FIC-MRCI."""
    FIC_CEPA_0 = ORCAKeyword("fic-cepa(0)")
    """ORCAKeyword: CEPA(0) version of FIC-MRCI."""
    FIC_DDCI3 = ORCAKeyword("fic-ddci3")
    """ORCAKeyword: FIC-MRCI without the IJAB excitation."""
    FIC_MRCC = ORCAKeyword("fic-mrcc")
    """ORCAKeyword: Fully internally contracted multireference coupled cluster (FIC-MRCC)."""
    FIC_MRCI = ORCAKeyword("fic-mrci")
    """ORCAKeyword: Fully internally contracted MRCI (singles, doubles)."""
    FIC_NEVPT2 = ORCAKeyword("fic-nevpt2")
    """ORCAKeyword: FIC-NEVPT2 aka PC-NEVPT2."""
    FIC_NEVPT3 = ORCAKeyword("fic-nevpt3")
    """ORCAKeyword: Fully internally contracted NEVPT3, via AUTOCI."""
    FIC_NEVPT4_SD = ORCAKeyword("fic-nevpt4(sd)")
    """ORCAKeyword: Fully internally contracted NEVPT4(SD), via AUTOCI."""
    IH_FSMR_CCSD = ORCAKeyword("ih-fsmr-ccsd")
    """ORCAKeyword: Request an IH-FSMR-CCSD excited-state calculation."""
    IP_EOM_CCSD = ORCAKeyword("ip-eom-ccsd")
    """ORCAKeyword: IP version."""
    MRACPF = ORCAKeyword("mracpf")
    """ORCAKeyword: Average coupled-pair functional."""
    MRAQCC = ORCAKeyword("mraqcc")
    """ORCAKeyword: Average quadratic coupled-cluster."""
    MRCI = ORCAKeyword("mrci")
    """
    ORCAKeyword: Initiates a multireference configuration interaction calculation with single and
    double excitations.
    """
    MRCIPLUSQ = ORCAKeyword("mrci+q")
    """ORCAKeyword: Same with multireference Davidson correction for unlinked quadruples."""
    MRDDCI1 = ORCAKeyword("mrddci1")
    """ORCAKeyword: Difference dedicated CI with one degree of freedom."""
    MRDDCI2 = ORCAKeyword("mrddci2")
    """ORCAKeyword: Same with two degrees of freedom."""
    MRDDCI3 = ORCAKeyword("mrddci3")
    """ORCAKeyword: Same with three degrees of freedom."""
    NCEPA_1 = ORCAKeyword("ncepa/1")
    """ORCAKeyword: The CEPA analogue of NCPF/1."""
    NCPF_1 = ORCAKeyword("ncpf/1")
    """ORCAKeyword: A "new" modified coupled-pair functional."""
    OO_RI_SCS_MP2 = ORCAKeyword("oo-ri-scs-mp2")
    """
    ORCAKeyword: Orbital-optimized spin-component-scaled RI-MP2 (Aliases: ``OO-SCS-RI-MP2``,
    ``OO-SCS-RIMP2``).
    """
    OO_RI_SOS_MP2 = ORCAKeyword("oo-ri-sos-mp2")
    """
    ORCAKeyword: Orbital-optimized spin-opposite-scaled RI-MP2 (Aliases: ``OO-SOS-RI-MP2``,
    ``OO-SOS-RIMP2``).
    """
    QCISD = ORCAKeyword("qcisd")
    """ORCAKeyword: Quadratic Configuration interaction."""
    QCISD_F12 = ORCAKeyword("qcisd-f12")
    """ORCAKeyword: QCISD with F12 correction."""
    QCISD_F12_RI = ORCAKeyword("qcisd-f12/ri")
    """ORCAKeyword: QCISD with RI-F12 correction."""
    QCISD_T = ORCAKeyword("qcisd(t)")
    """ORCAKeyword: Same with perturbative triples correction."""
    QCISD_T_F12 = ORCAKeyword("qcisd(t)-f12")
    """ORCAKeyword: QCISD(T) with F12 correction."""
    QCISD_T_F12_RI = ORCAKeyword("qcisd(t)-f12/ri")
    """ORCAKeyword: QCISD(T) with RI-F12 correction."""
    RIC_MRCCSD = ORCAKeyword("ric-mrccsd")
    """ORCAKeyword: Renormalized internally contracted multireference CCSD (RIC-MRCCSD)."""
    RI_CASPT2 = ORCAKeyword("ri-caspt2")
    """ORCAKeyword: FIC-CASPT2 with the RI approximation."""
    RI_CEPA_1_F12 = ORCAKeyword("ri-cepa/1-f12")
    """ORCAKeyword: RI-CEPA with F12 correction."""
    RI_DCD_CAS_2 = ORCAKeyword("ri-dcd-cas(2)")
    """ORCAKeyword: 2nd order Dynamic Correlation Dressed CAS with RI approximation."""
    RI_MP2 = ORCAKeyword("ri-mp2")
    """ORCAKeyword: RI-MP2 (Aliases: ``RIMP2``, ``MP2RI``)."""
    RI_NEVPT2 = ORCAKeyword("ri-nevpt2")
    """ORCAKeyword: SC-NEVPT2 with the RI approximation."""
    RI_SCS_MP2 = ORCAKeyword("ri-scs-mp2")
    """ORCAKeyword: Spin-component-scaled RI-MP2 (Aliases: ``SCS-RI-MP2``, ``SCS-RIMP2``)."""
    RI_SOS_MP2 = ORCAKeyword("ri-sos-mp2")
    """ORCAKeyword: Spin-opposite-scaled RI-MP2 (Aliases: ``SOS-RI-MP2``, ``SOS-RIMP2``)."""
    RPAC = ORCAKeyword("rpac")
    """ORCAKeyword: Activate the random phase approximation correlation energy."""
    SORCI = ORCAKeyword("sorci")
    """ORCAKeyword: Spectroscopy oriented CI."""
    AUTOCI_CID = ORCAKeyword("autoci-cid")
    """ORCAKeyword: CID via the AUTOCI module."""
    AUTOCI_CISD = ORCAKeyword("autoci-cisd")
    """ORCAKeyword: CISD via the AUTOCI module."""
    AUTOCI_CISDT = ORCAKeyword("autoci-cisdt")
    """ORCAKeyword: CISDT via the AUTOCI module."""
    AUTOCI_CCD = ORCAKeyword("autoci-ccd")
    """ORCAKeyword: CCD via the AUTOCI module."""
    AUTOCI_CCSD = ORCAKeyword("autoci-ccsd")
    """ORCAKeyword: CCSD via the AUTOCI module."""
    AUTOCI_CCSD_BRACKET_T = ORCAKeyword("autoci-ccsd[t]")
    """ORCAKeyword: CCSD[T] via the AUTOCI module."""
    AUTOCI_CCSD_T = ORCAKeyword("autoci-ccsd(t)")
    """ORCAKeyword: CCSD(T) via the AUTOCI module."""
    AUTOCI_CCSDT = ORCAKeyword("autoci-ccsdt")
    """ORCAKeyword: CCSDT via the AUTOCI module."""
    AUTOCI_CCSDTQ = ORCAKeyword("autoci-ccsdtq")
    """ORCAKeyword: CCSDTQ via the AUTOCI module."""
    AUTOCI_EOM_CCSD = ORCAKeyword("autoci-eom-ccsd")
    """ORCAKeyword: EOM-CCSD excited states via the AUTOCI module."""
    AUTOCI_CCSDT_1 = ORCAKeyword("autoci-ccsdt-1")
    """ORCAKeyword: CCSDT-1 via the AUTOCI module."""
    AUTOCI_CCSDT_2 = ORCAKeyword("autoci-ccsdt-2")
    """ORCAKeyword: CCSDT-2 via the AUTOCI module."""
    AUTOCI_CCSDT_3 = ORCAKeyword("autoci-ccsdt-3")
    """ORCAKeyword: CCSDT-3 via the AUTOCI module."""
    AUTOCI_CCSDT_4 = ORCAKeyword("autoci-ccsdt-4")
    """ORCAKeyword: CCSDT-4 via the AUTOCI module."""
    AUTOCI_CEPA_0 = ORCAKeyword("autoci-cepa(0)")
    """ORCAKeyword: CEPA(0) via the AUTOCI module."""
    AUTOCI_CC2 = ORCAKeyword("autoci-cc2")
    """ORCAKeyword: CC2 via the AUTOCI module."""
    AUTOCI_CC3 = ORCAKeyword("autoci-cc3")
    """ORCAKeyword: CC3 via the AUTOCI module."""
    AUTOCI_QCISD = ORCAKeyword("autoci-qcisd")
    """ORCAKeyword: QCISD via the AUTOCI module."""
    AUTOCI_MP2 = ORCAKeyword("autoci-mp2")
    """ORCAKeyword: MP2 via the AUTOCI module."""
    AUTOCI_MP3 = ORCAKeyword("autoci-mp3")
    """ORCAKeyword: MP3 via the AUTOCI module."""
    AUTOCI_MP4 = ORCAKeyword("autoci-mp4")
    """ORCAKeyword: MP4 via the AUTOCI module."""
    AUTOCI_MP4_SDQ = ORCAKeyword("autoci-mp4(sdq)")
    """ORCAKeyword: MP4(SDQ) via the AUTOCI module."""
    AUTOCI_MP5 = ORCAKeyword("autoci-mp5")
    """ORCAKeyword: MP5 via the AUTOCI module."""
    STEOM_DLPNO_CCSD = ORCAKeyword("steom-dlpno-ccsd")
    """ORCAKeyword: DLPNO-based STEOM-CCSD for excitation energies (closed shell only)."""
    IP_EOM_DLPNO_CCSD = ORCAKeyword("ip-eom-dlpno-ccsd")
    """ORCAKeyword: DLPNO-based IP-EOM-CCSD for ionization potentials."""
    EA_EOM_DLPNO_CCSD = ORCAKeyword("ea-eom-dlpno-ccsd")
    """ORCAKeyword: DLPNO-based EA-EOM-CCSD for electron affinities."""
    BT_PNO_EOM_CCSD = ORCAKeyword("bt-pno-eom-ccsd")
    """ORCAKeyword: Back-transformed PNO-based EOM-CCSD for excitation energies."""
    BT_PNO_IP_EOM_CCSD = ORCAKeyword("bt-pno-ip-eom-ccsd")
    """ORCAKeyword: Back-transformed PNO-based IP-EOM-CCSD for ionization potentials."""
    BT_PNO_EA_EOM_CCSD = ORCAKeyword("bt-pno-ea-eom-ccsd")
    """ORCAKeyword: Back-transformed PNO-based EA-EOM-CCSD for electron affinities."""
    BT_PNO_STEOM_CCSD = ORCAKeyword("bt-pno-steom-ccsd")
    """ORCAKeyword: Back-transformed PNO-based STEOM-CCSD for excitation energies."""
