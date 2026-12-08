from typing import Any, Literal

from pydantic import BaseModel, field_validator
from pydantic_core.core_schema import ValidationInfo

from opi.input.blocks import BlockABC
from opi.input.blocks.util import BLOCK_INDENT, InputFilePath, NumList, SubBlock

__all__ = ("BlockMethod", "ElementParam", "NewNCore", "MethodPsa", "MethodCasDft")

# > Exchange components of LibXC (LibXC 7.1.2), for `BlockMethod.exchange`
LibXCExchange = Literal[
    "gga_x_2d_b86",
    "gga_x_2d_b86_mgc",
    "gga_x_2d_b88",
    "gga_x_2d_pbe",
    "gga_x_airy",
    "gga_x_ak13",
    "gga_x_am05",
    "gga_x_apbe",
    "gga_x_b86",
    "gga_x_b86_mgc",
    "gga_x_b86_r",
    "gga_x_b88",
    "gga_x_b88_6311g",
    "gga_x_b88m",
    "gga_x_bayesian",
    "gga_x_bcgp",
    "gga_x_beefvdw",
    "gga_x_bgcp",
    "gga_x_bkl1",
    "gga_x_bkl2",
    "gga_x_bpccac",
    "gga_x_c09x",
    "gga_x_cap",
    "gga_x_chachiyo",
    "gga_x_df3_opt1",
    "gga_x_df3_opt2",
    "gga_x_dk87_r1",
    "gga_x_dk87_r2",
    "gga_x_eb88",
    "gga_x_ecmv92",
    "gga_x_ev93",
    "gga_x_fd_lb94",
    "gga_x_fd_revlb94",
    "gga_x_ft97_a",
    "gga_x_ft97_b",
    "gga_x_g96",
    "gga_x_gam",
    "gga_x_gg99",
    "gga_x_hcth_a",
    "gga_x_hjs_b88",
    "gga_x_hjs_b88_v2",
    "gga_x_hjs_b97x",
    "gga_x_hjs_pbe",
    "gga_x_hjs_pbe_sol",
    "gga_x_htbs",
    "gga_x_ityh",
    "gga_x_ityh_optx",
    "gga_x_ityh_pbe",
    "gga_x_kgg99",
    "gga_x_kt1",
    "gga_x_lag",
    "gga_x_lambda_ch_n",
    "gga_x_lambda_lo_n",
    "gga_x_lambda_oc2_n",
    "gga_x_lb",
    "gga_x_lbm",
    "gga_x_lg93",
    "gga_x_llp",
    "gga_x_lspbe",
    "gga_x_lsrpbe",
    "gga_x_lv_rpw86",
    "gga_x_mb88",
    "gga_x_mpbe",
    "gga_x_mpw91",
    "gga_x_n12",
    "gga_x_ncap",
    "gga_x_ncapr",
    "gga_x_ol2",
    "gga_x_optb86b_vdw",
    "gga_x_optb88_vdw",
    "gga_x_optpbe_vdw",
    "gga_x_optx",
    "gga_x_pbe",
    "gga_x_pbe_erf_gws",
    "gga_x_pbe_gaussian",
    "gga_x_pbe_jsjr",
    "gga_x_pbe_mod",
    "gga_x_pbe_mol",
    "gga_x_pbe_r",
    "gga_x_pbe_sol",
    "gga_x_pbe_tca",
    "gga_x_pbea",
    "gga_x_pbefe",
    "gga_x_pbeint",
    "gga_x_pbek1_vdw",
    "gga_x_pbepow",
    "gga_x_pbetrans",
    "gga_x_pw86",
    "gga_x_pw91",
    "gga_x_pw91_mod",
    "gga_x_q1d",
    "gga_x_q2d",
    "gga_x_revssb_d",
    "gga_x_rge2",
    "gga_x_rpbe",
    "gga_x_rpw86",
    "gga_x_s12g",
    "gga_x_sfat",
    "gga_x_sfat_pbe",
    "gga_x_sg4",
    "gga_x_sogga",
    "gga_x_sogga11",
    "gga_x_ssb",
    "gga_x_ssb_d",
    "gga_x_ssb_sw",
    "gga_x_t_pbe1",
    "gga_x_t_pbe2",
    "gga_x_vmt84_ge",
    "gga_x_vmt84_pbe",
    "gga_x_vmt_ge",
    "gga_x_vmt_pbe",
    "gga_x_wc",
    "gga_x_wpbeh",
    "gga_x_xpbe",
    "hyb_gga_x_cam_s12g",
    "hyb_gga_x_cam_s12h",
    "hyb_gga_x_n12_sx",
    "hyb_gga_x_pbe_erf_gws",
    "hyb_gga_x_s12h",
    "hyb_gga_x_sogga11_x",
    "hyb_lda_x_erf",
    "hyb_mgga_x_bmk",
    "hyb_mgga_x_cf22d",
    "hyb_mgga_x_dldf",
    "hyb_mgga_x_js18",
    "hyb_mgga_x_m05",
    "hyb_mgga_x_m05_2x",
    "hyb_mgga_x_m06",
    "hyb_mgga_x_m06_2x",
    "hyb_mgga_x_m06_hf",
    "hyb_mgga_x_m06_sx",
    "hyb_mgga_x_m08_hx",
    "hyb_mgga_x_m08_so",
    "hyb_mgga_x_m11",
    "hyb_mgga_x_mn12_sx",
    "hyb_mgga_x_mn15",
    "hyb_mgga_x_ms2h",
    "hyb_mgga_x_mvsh",
    "hyb_mgga_x_pi_m06_2x",
    "hyb_mgga_x_pi_m06_2x_dl",
    "hyb_mgga_x_pjs18",
    "hyb_mgga_x_revm06",
    "hyb_mgga_x_revm11",
    "hyb_mgga_x_revscan0",
    "hyb_mgga_x_scan0",
    "hyb_mgga_x_tau_hcth",
    "hyb_mgga_x_wr2scan",
    "lda_x",
    "lda_x_1d",
    "lda_x_1d_exponential",
    "lda_x_1d_soft",
    "lda_x_2d",
    "lda_x_erf",
    "lda_x_rae",
    "lda_x_rel",
    "lda_x_sloc",
    "lda_x_t_sloc",
    "lda_x_yukawa",
    "mgga_x_2d_js17",
    "mgga_x_2d_prhg07",
    "mgga_x_2d_prhg07_prp10",
    "mgga_x_b00",
    "mgga_x_bj06",
    "mgga_x_bloc",
    "mgga_x_br89",
    "mgga_x_br89_1",
    "mgga_x_br89_explicit",
    "mgga_x_br89_explicit_1",
    "mgga_x_edmgga",
    "mgga_x_eel",
    "mgga_x_ft98",
    "mgga_x_gdme_0",
    "mgga_x_gdme_kos",
    "mgga_x_gdme_nv",
    "mgga_x_gdme_vt",
    "mgga_x_gp86",
    "mgga_x_gvt4",
    "mgga_x_gx",
    "mgga_x_hlta",
    "mgga_x_jk",
    "mgga_x_ktbm_0",
    "mgga_x_ktbm_1",
    "mgga_x_ktbm_10",
    "mgga_x_ktbm_11",
    "mgga_x_ktbm_12",
    "mgga_x_ktbm_13",
    "mgga_x_ktbm_14",
    "mgga_x_ktbm_15",
    "mgga_x_ktbm_16",
    "mgga_x_ktbm_17",
    "mgga_x_ktbm_18",
    "mgga_x_ktbm_19",
    "mgga_x_ktbm_2",
    "mgga_x_ktbm_20",
    "mgga_x_ktbm_21",
    "mgga_x_ktbm_22",
    "mgga_x_ktbm_23",
    "mgga_x_ktbm_24",
    "mgga_x_ktbm_3",
    "mgga_x_ktbm_4",
    "mgga_x_ktbm_5",
    "mgga_x_ktbm_6",
    "mgga_x_ktbm_7",
    "mgga_x_ktbm_8",
    "mgga_x_ktbm_9",
    "mgga_x_ktbm_gap",
    "mgga_x_lak",
    "mgga_x_lta",
    "mgga_x_m06_l",
    "mgga_x_m11_l",
    "mgga_x_mbeef",
    "mgga_x_mbeefvdw",
    "mgga_x_mbr",
    "mgga_x_mbrxc_bg",
    "mgga_x_mbrxh_bg",
    "mgga_x_mcml",
    "mgga_x_mggac",
    "mgga_x_mk00",
    "mgga_x_mk00b",
    "mgga_x_mn12_l",
    "mgga_x_mn15_l",
    "mgga_x_modtpss",
    "mgga_x_ms0",
    "mgga_x_ms1",
    "mgga_x_ms2",
    "mgga_x_ms2_rev",
    "mgga_x_ms2b",
    "mgga_x_msb86bl",
    "mgga_x_mscan",
    "mgga_x_mspbel",
    "mgga_x_msrpbel",
    "mgga_x_mtask",
    "mgga_x_mvs",
    "mgga_x_pbe_gx",
    "mgga_x_pkzb",
    "mgga_x_r2scan",
    "mgga_x_r2scan01",
    "mgga_x_r2scanl",
    "mgga_x_r4scan",
    "mgga_x_regtm",
    "mgga_x_regtpss",
    "mgga_x_revm06_l",
    "mgga_x_revscan",
    "mgga_x_revscanl",
    "mgga_x_revtm",
    "mgga_x_revtpss",
    "mgga_x_rlda",
    "mgga_x_rmsb86bl",
    "mgga_x_rmspbel",
    "mgga_x_rmsrpbel",
    "mgga_x_rpp09",
    "mgga_x_rppscan",
    "mgga_x_rscan",
    "mgga_x_rtpss",
    "mgga_x_sa_tpss",
    "mgga_x_scan",
    "mgga_x_scanl",
    "mgga_x_sregtm_v1",
    "mgga_x_sregtm_v2",
    "mgga_x_sregtm_v3",
    "mgga_x_task",
    "mgga_x_tau_hcth",
    "mgga_x_tb09",
    "mgga_x_th",
    "mgga_x_tlda",
    "mgga_x_tm",
    "mgga_x_tpss",
    "mgga_x_vcml",
    "mgga_x_vt84",
]

# > Correlation components of LibXC (LibXC 7.1.2), for `BlockMethod.correlation`
LibXCCorrelation = Literal[
    "gga_c_acgga",
    "gga_c_acggap",
    "gga_c_am05",
    "gga_c_apbe",
    "gga_c_bcgp",
    "gga_c_bgcp",
    "gga_c_bkl1",
    "gga_c_bkl2",
    "gga_c_bmk",
    "gga_c_ccdf",
    "gga_c_chachiyo",
    "gga_c_cs1",
    "gga_c_ft97",
    "gga_c_gam",
    "gga_c_gapc",
    "gga_c_gaploc",
    "gga_c_hcth_a",
    "gga_c_hyb_tau_hcth",
    "gga_c_lm",
    "gga_c_lyp",
    "gga_c_lypr",
    "gga_c_mggac",
    "gga_c_n12",
    "gga_c_n12_sx",
    "gga_c_op_b88",
    "gga_c_op_g96",
    "gga_c_op_pbe",
    "gga_c_op_pw91",
    "gga_c_op_xalpha",
    "gga_c_optc",
    "gga_c_p86",
    "gga_c_p86_ft",
    "gga_c_p86vwn",
    "gga_c_p86vwn_ft",
    "gga_c_pbe",
    "gga_c_pbe_erf_gws",
    "gga_c_pbe_gaussian",
    "gga_c_pbe_jrgx",
    "gga_c_pbe_mol",
    "gga_c_pbe_sol",
    "gga_c_pbe_vwn",
    "gga_c_pbefe",
    "gga_c_pbeint",
    "gga_c_pbeloc",
    "gga_c_pw91",
    "gga_c_q2d",
    "gga_c_regtpss",
    "gga_c_revtca",
    "gga_c_rge2",
    "gga_c_scan_e0",
    "gga_c_sg4",
    "gga_c_sogga11",
    "gga_c_sogga11_x",
    "gga_c_spbe",
    "gga_c_tau_hcth",
    "gga_c_tca",
    "gga_c_tm_lyp",
    "gga_c_tm_pbe",
    "gga_c_vpbe",
    "gga_c_w94",
    "gga_c_wi",
    "gga_c_wi0",
    "gga_c_wl",
    "gga_c_xpbe",
    "gga_c_zpbeint",
    "gga_c_zpbesol",
    "gga_c_zvpbeint",
    "gga_c_zvpbeloc",
    "gga_c_zvpbesol",
    "lda_c_1d_csc",
    "lda_c_1d_css",
    "lda_c_1d_loos",
    "lda_c_2d_amgb",
    "lda_c_2d_prm",
    "lda_c_bj89",
    "lda_c_br78",
    "lda_c_chachiyo",
    "lda_c_chachiyo_mod",
    "lda_c_epc17",
    "lda_c_epc17_2",
    "lda_c_epc18_1",
    "lda_c_epc18_2",
    "lda_c_gk72",
    "lda_c_gl",
    "lda_c_gombas",
    "lda_c_hl",
    "lda_c_karasiev",
    "lda_c_karasiev_mod",
    "lda_c_lp96",
    "lda_c_lp96_b",
    "lda_c_mcweeny",
    "lda_c_ml1",
    "lda_c_ml2",
    "lda_c_ob_pw",
    "lda_c_ob_pz",
    "lda_c_ow",
    "lda_c_ow_lyp",
    "lda_c_pk09",
    "lda_c_pmgb06",
    "lda_c_pw",
    "lda_c_pw_erf",
    "lda_c_pw_mod",
    "lda_c_pw_rpa",
    "lda_c_pz",
    "lda_c_pz_mod",
    "lda_c_rc04",
    "lda_c_rpa",
    "lda_c_rpaf",
    "lda_c_rpw92",
    "lda_c_upw92",
    "lda_c_vbh",
    "lda_c_vwn",
    "lda_c_vwn_1",
    "lda_c_vwn_2",
    "lda_c_vwn_3",
    "lda_c_vwn_4",
    "lda_c_vwn_rpa",
    "lda_c_w20",
    "lda_c_wigner",
    "lda_c_xalpha",
    "mgga_c_b88",
    "mgga_c_b94",
    "mgga_c_bc95",
    "mgga_c_cc",
    "mgga_c_ccalda",
    "mgga_c_cf22d",
    "mgga_c_cs",
    "mgga_c_dldf",
    "mgga_c_hltapw",
    "mgga_c_kcis",
    "mgga_c_kcisk",
    "mgga_c_lak",
    "mgga_c_m05",
    "mgga_c_m05_2x",
    "mgga_c_m06",
    "mgga_c_m06_2x",
    "mgga_c_m06_hf",
    "mgga_c_m06_l",
    "mgga_c_m06_sx",
    "mgga_c_m08_hx",
    "mgga_c_m08_so",
    "mgga_c_m11",
    "mgga_c_m11_l",
    "mgga_c_mn12_l",
    "mgga_c_mn12_sx",
    "mgga_c_mn15",
    "mgga_c_mn15_l",
    "mgga_c_mscan",
    "mgga_c_pi_m06_2x",
    "mgga_c_pi_m06_2x_dl",
    "mgga_c_pkzb",
    "mgga_c_r2scan",
    "mgga_c_r2scan01",
    "mgga_c_r2scanl",
    "mgga_c_revm06",
    "mgga_c_revm06_l",
    "mgga_c_revm11",
    "mgga_c_revscan",
    "mgga_c_revscan_vv10",
    "mgga_c_revtm",
    "mgga_c_revtpss",
    "mgga_c_rmggac",
    "mgga_c_rppscan",
    "mgga_c_rregtm",
    "mgga_c_rscan",
    "mgga_c_scan",
    "mgga_c_scan_rvv10",
    "mgga_c_scan_vv10",
    "mgga_c_scanl",
    "mgga_c_scanl_rvv10",
    "mgga_c_scanl_vv10",
    "mgga_c_tm",
    "mgga_c_tpss",
    "mgga_c_tpss_gaussian",
    "mgga_c_tpssloc",
    "mgga_c_vsxc",
]


class ExternalParam(BaseModel):
    """
    Class to model `extparamx', `extparamx` and `extparamxc` attributes in `BlockMethod`.

    Attributes
    -----------
    field_name: str
        Field name.

    parameters: dict[str, float]
        Dictionary of parameter values.

    """

    field_name: str | None = None
    parameters: dict[str, float]

    @classmethod
    def from_string(cls, field_name: str | None, strings: str | list[str]) -> "ExternalParam":
        """Create a `ExternalParam` instance from a string or list of strings such as:
        '_bt 0.00444' or ['_bt 0.00444', '_alpha 19.823391']"""
        params = {}
        if isinstance(strings, str):
            strings = [strings]
        for string in strings:
            # split string into parameter name and value
            paramname, value = string.rsplit(" ", maxsplit=1)
            params[paramname.strip()] = float(value.strip())

        return ExternalParam(field_name=field_name, parameters=params)

    def __str__(self) -> str:
        lines = []

        for i, (key, value) in enumerate(self.parameters.items()):
            if i == 0:
                # when formatting block input for orca, the first line will already include field name
                lines.append(f'"{key}" {value}')
            else:
                # lines after first line need to add the field name
                lines.append(f'{self.field_name} "{key}" {value}')

        return "\n".join(lines)


class ElementParam(BaseModel):
    """
    Class to model element-indexed array options of `BlockMethod` such as ``ADFTXAlpha``, written
    as ``<field_name> [<atomic number>] <value>``, one line per element.

    Attributes
    -----------
    field_name: str
        Field name.

    values: dict[int, float]
        Dictionary mapping atomic numbers to values.
    """

    field_name: str | None = None
    values: dict[int, float]

    def __str__(self) -> str:
        lines = []
        for i, (element, value) in enumerate(self.values.items()):
            if i == 0:
                # > the first line already includes the field name
                lines.append(f"[{element}] {value}")
            else:
                # > the following lines get the block indentation from `format_option()`
                lines.append(f"{self.field_name} [{element}] {value}")
        return "\n".join(lines)


class NewNCore(BaseModel):
    """
    Class to model the ``NewNCore`` option of `BlockMethod`, written as
    ``NewNCore <element> <n> end``, one line per element.

    Attributes
    -----------
    ncore: dict[str, int]
        Dictionary mapping element symbols to their number of frozen core electrons.
    """

    ncore: dict[str, int]

    def __str__(self) -> str:
        lines = []
        for i, (element, n) in enumerate(self.ncore.items()):
            if i == 0:
                # > the first line already includes the field name
                lines.append(f"{element} {n} end")
            else:
                lines.append(f"newncore {element} {n} end")
        return "\n".join(lines)


class MethodPsa(SubBlock):
    """Sub-block ``psa ... end`` of the `%method` block (polar surface area calculation)."""

    dopsa: bool | None = None
    """Activate the PSA calculation."""
    elements: int | NumList | None = None
    """Additional elements (atomic numbers) to be treated as polar atoms."""
    atoms: int | NumList | None = None
    """Additional individual atoms to be treated as polar atoms (indices starting from 0)."""
    printnonpsa: bool | None = None
    """Calculate the non-polar surface area (default ``false``)."""

    @field_validator("elements", "atoms", mode="before")
    @classmethod
    def list_to_numlist(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp


class MethodCasDft(SubBlock):
    """Sub-block ``casdft ... end`` of the `%method` block (CASDFT options)."""

    complextranslation: bool | None = None
    """
    Complex translation of the functional; has to be switched off for translated sr functionals.
    """
    orthogonalci: bool | None = None
    """Use the CI-DFT variant (e.g. CI-sr-ctPBE) of the srDFT functional."""


class BlockMethod(BlockABC):
    """
    Class to model %method block in ORCA.

    Holds basic calculation settings, such as the run type and parameters of the density
    functional.
    """

    _name: str = "Method"

    # > Run type and method class
    runtyp: (
        Literal[
            "energy",
            "singlepoint",
            "sp",
            "gradient",
            "opt",
            "geom",
            "geometry",
            "geometryopt",
            "scan",
            "trajectory",
            "cim",
        ]
        | None
    ) = None
    """
    Run type. Options are ``Energy`` – Single point energy calculation (default, aliases –
    ``SinglePoint``, ``SP``); ``Gradient`` – Single point energy and gradient calculation; ``Opt`` –
    Geometry optimization (aliases – ``Geom``, ``Geometry``, ``GeometryOpt``); ``Scan`` – Unrelaxed
    geometry parameter scan (alias – ``Trajectory``); ``CIM`` – Cluster-in-molecules calculation.
    """
    method: (
        Literal[
            "hf",
            "hfgto",
            "dft",
            "dfgto",
            "am1",
            "pm3",
            "mndo",
            "cndo_1",
            "cndo_2",
            "cndo_s",
            "indo_1",
            "indo_2",
            "indo_s",
            "zindo_1",
            "zindo_2",
            "zindo_s",
            "znddo_1",
            "znddo_2",
            "cndo",
            "indo",
            "nddo",
        ]
        | None
    ) = None
    """
    Method class. Options are ``HF`` – Hartree-Fock (default, equivalent to ``HFGTO``); ``DFT`` –
    Density functional theory (equivalent to ``DFGTO``); ``AM1``, ``PM3``, ``MNDO``, ``CNDO_1``,
    ``CNDO_2``, ``CNDO_S``, ``INDO_1``, ``INDO_2``, ``INDO_S``, ``ZINDO_1``, ``ZINDO_2``,
    ``ZINDO_S``, ``ZNDDO_1``, ``ZNDDO_2`` – Activates the respective NDO-based method; ``CNDO``,
    ``INDO``, ``NDDO`` – Activates CNDO, INDO or NDDO, requires ``Version`` to be set.
    """
    version: (
        Literal[
            "cndo_1",
            "cndo_2",
            "cndo_s",
            "indo_1",
            "indo_2",
            "indo_s",
            "zindo_1",
            "zindo_2",
            "zindo_s",
            "znddo_1",
            "znddo_2",
            "mndo",
            "am1",
            "pm3",
        ]
        | None
    ) = None
    """
    Parameter set for ``Method CNDO`` (``CNDO_1``, ``CNDO_2``, ``CNDO_S``), ``Method INDO``
    (``INDO_1``, ``INDO_2``, ``INDO_S``, ``ZINDO_1``, ``ZINDO_2``, ``ZINDO_S``) or ``Method NDDO``
    (``ZNDDO_1``, ``ZNDDO_2``, ``MNDO``, ``AM1``, ``PM3``).
    """
    allowrhf: bool | None = None
    """Allow open-shell systems to be run with RHF/RKS ("half-electron" type wavefunction)."""

    # > DFT functional
    functional: str | None = None
    """
    Name of the density functional (e.g. ``PBE``, ``B3LYP``, ``Skala``) or of a LibXC
    exchange-correlation functional (e.g. ``hyb_gga_xc_b3lyp``). Chooses predefined values for
    ``Exchange``, ``Correlation``, ``LDAOpt`` and ``ACM``, so it has to be given before them.
    """
    exchange: (
        Literal[
            "x_nox",
            "x_slater",
            "x_becke",
            "x_b88",
            "x_pw91",
            "x_pw",
            "x_pbe",
            "x_rpbe",
            "x_g96",
            "x_lb94",
            "x_optx",
            "x_optx3",
            "x_x",
            "x_m06l",
            "x_m06",
            "x_m062x",
            "x_tpss",
            "x_revtpss",
            "x_mpw",
            "x_rpw86",
            "x_pw86",
            "x_pw6",
            "x_b97becke",
            "x_b97d",
            "x_wb97",
            "x_wb97x",
            "x_wb97xd3",
            "x_wb97x2tqz",
            "x_b973c",
            "x_scan",
            "x_rscan",
            "x_r2scan",
            "x_wr2scan",
            "x_wb88",
            "x_lrcpbe",
            "x_srlda",
            "x_srpbe",
            "x_ctlda",
            "x_ctpbe",
        ]
        | LibXCExchange
        | None
    ) = None
    """
    Exchange functional. Options are ``X_NOX`` – No exchange; ``X_SLATER`` – Slater's local
    exchange; ``X_BECKE``/``X_B88`` – Becke's '88 exchange; ``X_PW91``/``X_PW`` – Perdew-Wang (PW)
    '91 gradient exchange; ``X_PBE`` – Perdew-Burke-Ernzerhof (PBE) exchange; ``X_RPBE`` – Revised
    PBE exchange; ``X_G96`` – Gill '96 gradient exchange; ``X_LB94`` – van Leeuwen-Baerends LB94
    exchange potential; ``X_OPTX`` – Handy-Cohen optimized exchange; ``X_OPTX3`` – OPTX3 exchange;
    ``X_X`` – Xu-Goddard exchange; ``X_M06L``, ``X_M06``, ``X_M062X`` – Exchange component of the
    M06-L, M06 and M06-2X functionals; ``X_TPSS`` – TPSS meta-GGA exchange; ``X_REVTPSS`` – Revised
    TPSS meta-GGA exchange; ``X_MPW`` – Adamo-Barone modification of PW exchange; ``X_RPW86`` –
    Revised PW86 exchange; ``X_PW86`` – Perdew-Wang '86 exchange; ``X_PW6`` – PW6 exchange;
    ``X_B97BECKE`` – Becke's original exchange for the B97 hybrid; ``X_B97D`` – Grimme's modified
    exchange for the B97-D GGA; ``X_WB97``, ``X_WB97X``, ``X_WB97XD3``, ``X_WB97X2TQZ`` – Exchange
    component of the ωB97, ωB97X, ωB97X-D3 and ωB97X-2(TQZ) functionals; ``X_B973C`` – Exchange
    component of the B97-3c method; ``X_SCAN``, ``X_RSCAN``, ``X_R2SCAN`` – Exchange component of
    the SCAN, rSCAN and r²SCAN meta-GGAs; ``X_WR2SCAN`` – Range-separated r²SCAN exchange;
    ``X_WB88`` – Short-range Becke '88 exchange for range-separated functionals; ``X_LRCPBE`` –
    Long-range corrected PBE exchange; ``X_SRLDA`` – Short-range LDA exchange; ``X_SRPBE`` –
    Short-range PBE exchange; ``X_CTLDA`` – CT-LDA exchange; ``X_CTPBE`` – CT-PBE exchange. LibXC
    exchange functionals are given by their LibXC name (e.g. ``gga_x_pbe``, see ``LibXCExchange``).
    """
    correlation: (
        Literal[
            "c_noc",
            "c_pwlda",
            "c_vwn5",
            "c_vwna",
            "c_vwn3",
            "c_vwnb",
            "c_pz81",
            "c_p86",
            "c_pw91",
            "c_p",
            "c_lyp",
            "c_pbe",
            "c_op",
            "c_m06l",
            "c_m06",
            "c_m062x",
            "c_tpss",
            "c_revtpss",
            "c_b95",
            "c_b97becke",
            "c_b97d",
            "c_wb97",
            "c_wb97x",
            "c_wb97xd3",
            "c_wb97x2tqz",
            "c_b973c",
            "c_scan",
            "c_rscan",
            "c_r2scan",
            "c_srlda",
            "c_srpbe",
            "c_ctlda",
            "c_ctpbe",
        ]
        | LibXCCorrelation
        | None
    ) = None
    """
    Correlation functional. Options are ``C_NOC`` – No correlation; ``C_PWLDA`` – PW-LDA
    correlation; ``C_VWN5``/``C_VWNA`` – VWN-V correlation; ``C_VWN3``/``C_VWNB`` – VWN-III
    correlation; ``C_PZ81`` – Perdew-Zunger correlation; ``C_P86``/``C_P`` – Perdew '86 correlation;
    ``C_PW91`` – Perdew-Wang '91 correlation; ``C_LYP`` – Lee-Yang-Parr correlation; ``C_PBE`` – PBE
    correlation; ``C_OP`` – OP correlation; ``C_M06L``, ``C_M06``, ``C_M062X`` – Correlation
    component of the M06-L, M06 and M06-2X functionals; ``C_TPSS`` – TPSS meta-GGA correlation;
    ``C_REVTPSS`` – Revised TPSS meta-GGA correlation; ``C_B95`` – Becke '95 correlation;
    ``C_B97BECKE`` – Becke's original correlation for the B97 hybrid; ``C_B97D`` – Grimme's modified
    correlation for the B97-D GGA; ``C_WB97``, ``C_WB97X``, ``C_WB97XD3``, ``C_WB97X2TQZ`` –
    Correlation component of the ωB97, ωB97X, ωB97X-D3 and ωB97X-2(TQZ) functionals; ``C_B973C`` –
    Correlation component of the B97-3c method; ``C_SCAN``, ``C_RSCAN``, ``C_R2SCAN`` – Correlation
    component of the SCAN, rSCAN and r²SCAN meta-GGAs; ``C_SRLDA`` – Short-range LDA correlation;
    ``C_SRPBE`` – Short-range PBE correlation; ``C_CTLDA`` – CT-LDA correlation; ``C_CTPBE`` –
    CT-PBE correlation. LibXC correlation functionals are given by their LibXC name (e.g.
    ``gga_c_pbe``, see ``LibXCCorrelation``).
    """
    ldaopt: Literal["c_noc", "c_pwlda", "c_vwn5", "c_vwn3"] | None = None
    """
    Local (LDA) part of the correlation functional. Options are ``C_NOC`` – No correlation;
    ``C_PWLDA`` – PW-LDA; ``C_VWN5`` – VWN-V (consistent with TURBOMOLE); ``C_VWN3`` – VWN-III
    (consistent with Gaussian).
    """
    xalpha: float | None = None
    """Modifies Slater's α parameter (default 2/3)."""
    xbeta: float | None = None
    """Modifies Becke's β parameter (default 0.0042)."""
    xkappa: float | None = None
    """Modifies the PBE exchange κ parameter (default 0.804)."""
    xmuepbe: float | None = None
    """Modifies the PBE exchange μ parameter (default 0.21952)."""
    cbetapbe: float | None = None
    """Modifies the PBE correlation β parameter (default 0.066725)."""
    # > Hybrid functionals
    acm: NumList | None = None
    """Defines the ACM-A, ACM-B, and ACM-C parameters, e.g. ``0.25, 1.00, 1.00``."""
    acm_a: float | None = None
    """Defines the ACM-A parameter (fraction of Hartree-Fock exchange)."""
    acm_b: float | None = None
    """Defines the ACM-B parameter (fraction of GGA exchange)."""
    acm_c: float | None = None
    """Defines the ACM-C parameter (fraction of GGA correlation)."""
    rangesepexx: bool | None = None
    """Activates range-separated exchange."""
    rangesepmu: float | None = None
    """Controls the range-separation parameter, should be >0."""
    rangesepscal: float | None = None
    """Controls the fraction of variable Hartree-Fock exchange."""
    scalhfx: float | None = None
    """Controls the fraction of Hartree-Fock exchange, equiv. to ``ACM_A``."""
    scaldfx: float | None = None
    """Controls the fraction of GGA exchange, equiv. to ``ACM_B``."""
    scalggac: float | None = None
    """Controls the fraction of GGA correlation, equiv. to ``ACM_C``."""
    scalldac: float | None = None
    """Controls the fraction of LDA correlation, must be equal to ``ScalGGAC``/``ACM_C``."""
    # > Double hybrids and RPA
    domp2: bool | None = None
    """Activates the MP2 correlation part (double-hybrid functionals)."""
    scalmp2c: float | None = None
    """Controls the fraction of MP2 correlation."""
    dftrpac: bool | Literal["rpa_default", "rpa_sigma"] | None = None
    """
    Activate RI-RPA correlation. Options are ``true``/``RPA_Default`` – regular RI-RPA;
    ``RPA_Sigma`` – RI-RPA with sigma-functional correction.
    """
    rpacnpoints: int | None = None
    """
    Number of numerical integration points for the RI-RPA frequency quadrature (default ``15``
    (Minimax) for regular RI-RPA, ``50`` (Gauss-Legendre) for RI-RPA+sigma). Beyond 30 points the
    Gauss-Legendre quadrature takes over.
    """
    density: Literal[0, 1, 2] | None = None
    """
    Density to be produced by RI-RPA. Options are ``0`` – SCF density (default for energy
    calculations); ``1`` – SCF + unrelaxed; ``2`` – total RI-RPA densities.
    """
    sigma_dataset: (
        Literal[
            "PBE_S1",
            "PBE_S2",
            "PBE_W1",
            "PBE_P1",
            "PBE0_S1",
            "PBE0_S2",
            "PBE0_W1",
            "PBE0_W2",
            "PBE0_W3",
            "TPSS_W1",
            "B3LYP_W1",
        ]
        | None
    ) = None
    """
    Parameter dataset of the sigma-functional correction (``DFTRPAC RPA_Sigma``). Options are
    ``PBE_S1`` (default for PBE), ``PBE_S2``, ``PBE_W1``, ``PBE_P1``, ``PBE0_S1`` (default for
    PBE0), ``PBE0_S2``, ``PBE0_W1``, ``PBE0_W2``, ``PBE0_W3``, ``TPSS_W1`` (default for TPSS) and
    ``B3LYP_W1`` (default for B3LYP). Written in quotes.
    """
    # > LibXC
    libxcdensitythreshold: float | None = None
    """Density threshold below which LibXC skips the evaluation of the functional."""
    libxczetathreshold: float | None = None
    """Minimum value of ζ used by LibXC (LibXC default 2e-16)."""
    libxctauthreshold: float | None = None
    """Minimum value of τ used by LibXC (LibXC default 1e-20)."""
    extparamx: ExternalParam | None = None
    """Modifies an external parameter of the LibXC exchange functional, e.g. ``"_bt" 0.00444``."""
    extparamc: ExternalParam | None = None
    """Modifies an external parameter of the LibXC correlation functional."""
    extparamxc: ExternalParam | None = None
    """Modifies an external parameter of the LibXC exchange-correlation functional."""
    # > Skala
    skalacheckpoint: InputFilePath | None = None
    """Path to the ``skala.fun`` checkpoint file of the Skala functional."""
    nthreads_skala: int | None = None
    """Number of threads per process for the evaluation of the Skala functional (default 1)."""

    # > Options DFT-D
    dftdopt: int | None = None
    """
    Dispersion correction. Options are ``1`` – Original D correction (deprecated); ``2`` – D2
    correction (deprecated); ``3`` – D3ZERO correction; ``4`` – D3BJ correction; ``5`` – D4
    correction.
    """
    d3s6: float | None = None
    """Controls s_6 parameter for D3."""
    d3a1: float | None = None
    """Controls a_1 parameter for D3."""
    d3s8: float | None = None
    """Controls s_8 parameter for D3."""
    d3a2: float | None = None
    """Controls a_2 parameter for D3."""
    d3rs6: float | None = None
    """Controls rs_6 parameter for zero damping."""
    d3alpha6: float | None = None
    """Controls α_6 parameter for zero damping."""
    d4s6: float | None = None
    """Controls s_6 parameter for D4."""
    d4s8: float | None = None
    """Controls s_8 parameter for D4."""
    d4a1: float | None = None
    """Controls a_1 parameter for D4."""
    d4a2: float | None = None
    """Controls a_2 parameter for D4."""
    d4s9: float | None = None
    """Controls s_9 parameter of ABC term for D4."""
    dftdscalec6: float | None = None
    """Defines the C6 scaling coefficient."""
    # > Options NL
    nlb: float | None = None
    """Controls b parameter for NL."""
    nlc: float | None = None
    """Controls C parameter for NL."""
    nlscal: float | None = None
    """Controls the global scaling parameter for NL."""
    # > Options gCP
    dogcp: bool | None = None
    """Activate/deactivate the gCP correction."""
    gcpmethod: (
        Literal[
            "hf/minis",
            "hf/sv",
            "hf/631gd",
            "hf/svp",
            "hf/tz",
            "dft/minis",
            "dft/sv",
            "dft/631gd",
            "dft/lanl",
            "dft/sv(p)",
            "dft/svp",
            "dft/tz",
            "file",
        ]
        | None
    ) = None
    """
    Define the gCP level string, e.g. ``dft/svp``. Options are ``hf/minis``, ``hf/sv``,
    ``hf/631gd``, ``hf/svp``, ``hf/tz`` – Parameterization for HF with MINIS, SV, 6-31G(d), def2-SVP
    or def2-TZVP basis set; ``dft/minis``, ``dft/sv``, ``dft/631gd``, ``dft/sv(p)``, ``dft/svp``,
    ``dft/tz`` – Parameterization for DFT with MINIS, SV, 6-31G(d), def2-SV(P), def2-SVP or
    def2-TZVP basis set; ``dft/lanl`` – Parameterization for DFT with mixed 6-31G(d) + LANL2DZ
    (Sc-Zn) basis set; ``file`` – Read parameters from external parameter file ``$HOME/.gcppar``.
    """
    gcp_d3minis: bool | None = None
    """Use special DFT-D3 refit for HF/MINIS (default ``true``). Written as ``GCP.D3MINIS``."""

    # > XC grids
    angulargrid: int | None = None
    """
    XC angular grid. Options are ``0`` – Simple Gauss-Legendre angular grid; ``1`` - ``7`` – Angular
    grid scheme 1 - 7 (Lebedev50, Lebedev110, Lebedev194, Lebedev302, Lebedev434, Lebedev590,
    Lebedev770).
    """
    intacc: float | None = None
    """Controls the number of radial points."""
    # > COSX grids
    angulargridx: NumList | None = None
    """
    Define the COSX angular-grid schemes, e.g. ``1,1,2,4,5``. First three are used in SCF, fourth
    in MP2 gradient and fifth for MP2 2nd derivatives.
    """
    intaccx: NumList | None = None
    """
    Define the COSX IntAcc values, e.g. ``3.56,-1,4.5``. With ``-1``, the default value is used.
    """
    gridx: NumList | None = None
    """Controls the COSX angular grids (``Ang1, Ang2, Ang3``) of the exchange grids."""
    usefinalgridx: bool | None = None
    """
    Use the largest COSX grid for the final energy and the gradient (not recommended to change).
    """
    # > General grid options
    nthetamax: float | None = None
    """Multiplier for n_r when ``AngularGrid = 0``."""
    gridpruning: Literal["adaptive", "oldpruning", "unpruned"] | None = None
    """
    Grid pruning. Options are ``Adaptive`` – Adaptive grid pruning (default); ``OldPruning`` – Old
    grid pruning scheme; ``Unpruned`` – Deactivate grid pruning.
    """
    hgridreduced: bool | None = None
    """Reduce grids for H and He by one unit (default ``true``, recommended)."""
    bfcut: float | None = None
    """Basis-function cutoff. Adjusted according to convergence tolerances."""
    weightcut: float | None = None
    """Grid-weight cutoff (default 1e-14)."""
    specialgridatoms: NumList | None = None
    """
    Define which atoms get special radial-grid settings. Maximum of 64 assignments allowed. For
    ``in = 0``, no changes are made. For ``in > 0``, the grid will be changed for all atoms with
    atomic number equal to ``in`` to ``IntAcc = an``. For ``in < 0``, only the specific n'th atom
    will have its ``IntAcc`` value changed to ``an``.
    """
    specialgridintacc: NumList | None = None
    """Define the corresponding special IntAcc values (``a1, a2, ..., an``)."""
    # > Non-local grids
    vdwangulargrid: int | None = None
    """Angular-grid scheme for non-local functionals."""
    vdwintacc: float | None = None
    """Radial-grid accuracy for non-local functionals."""
    vdwgridpruning: Literal["adaptive", "unpruned"] | None = None
    """Grid pruning for the non-local grid – ``Adaptive`` (default) or ``Unpruned``."""
    vdwdisttcut: float | None = None
    """Cutoff distance between non-local grid points in Å (default 10)."""

    # > RI and COSX
    ri: Literal["on", "off"] | None = None
    """Activates/deactivates RI (default Split-RI-J)."""
    usesfitting: bool | None = None
    """Activates SFitting (default ``true``)."""
    sfitinverttype: Literal["cholesky", "cholesky_q", "diag", "diag_q"] | None = None
    """
    Inversion of the SFitting matrix. Options are ``Cholesky`` – Cholesky inversion (default);
    ``Cholesky_Q`` – Cholesky + full Q matrix; ``Diag`` – Inversion via diagonalization; ``Diag_Q``
    – Diagonalization + full Q matrix.
    """
    sinvthresh: float | None = None
    """Inversion threshold for Diag and Diag_Q (default 1e-8)."""
    useqgradfit: bool | None = None
    """Activates SCF fitting matrix for gradient calculations (default ``true``)."""
    cosx_partialcontraction: bool | None = None
    """Activates intermediate basis for generally contracted shells (default ``true``)."""
    cosx_intsymmetry: Literal["full", "standard"] | None = None
    """
    COSX integral symmetry. Options are ``Full`` – Use fully symmetrized integrals; ``Standard`` –
    Use original COSX algorithm.
    """
    cosxgradtype: Literal["grad_n"] | None = None
    """``grad_n`` reverts to the older approximate COSX gradient (not recommended)."""
    rijksinglesfock: int | None = None
    """
    Use RIJK for the singles Fock term in coupled-cluster calculations (``0`` – false, ``1`` –
    true).
    """
    rcsinglesfock: int | None = None
    """
    Use RIJCOSX for the singles Fock term in coupled-cluster calculations (``0`` – false, ``1`` –
    true).
    """

    # > CP-SCF
    z_solver: Literal["pople", "diis", "cg", "bhp"] | None = None
    """
    CP-SCF solver. Options are ``Pople`` – Pople algorithm (default); ``DIIS`` – DIIS algorithm;
    ``CG`` – Conjugate gradient algorithm; ``BHP`` – Davidson-type algorithm.
    """
    z_tol: float | None = None
    """
    Convergence tolerance for the residual norm (default ``1e-5`` for VeryTightOpt, varying from
    ``3e-3`` to ``3e-6`` from LooseSCF to ExtremeSCF).
    """
    z_normtype: Literal["euclidean", "maximum", "absmax", "taxicab"] | None = None
    """
    Norm used for the convergence check. Options are ``Euclidean`` – Euclidean norm (default);
    ``Maximum`` or ``AbsMax`` – absolute maximum vector element (infinity norm); ``Taxicab`` –
    taxicab (Manhattan) norm.
    """
    z_maxiter: int | None = None
    """Maximum number of iterations (default 128)."""
    z_normalizevecs: bool | None = None
    """Use normalized RHS vectors for the solution of the linear response equations."""
    z_maxdiis: int | None = None
    """Maximum number of DIIS vectors (default 12)."""
    z_shift: float | None = None
    """Level shift for DIIS (default 0.3)."""
    z_gridxc: int | None = None
    """XC angular grid used for the LHS of the CP-SCF equations."""
    z_intaccxc: float | None = None
    """XC radial grid accuracy used for the LHS of the CP-SCF equations."""
    z_gridx: int | None = None
    """COSX angular grid used for the LHS of the CP-SCF equations."""
    z_intaccx: float | None = None
    """COSX radial grid accuracy used for the LHS of the CP-SCF equations."""
    z_gridx_rhs: int | None = None
    """
    Selects which of the SCF COSX grids is used on the RHS of the MP2 Z-vector equations – ``1`` –
    small, ``2`` – medium (default), ``3`` – large SCF grid.
    """
    z_cosx_alg: int | None = None
    """
    COSX algorithm for the CP-SCF. Options are ``0`` – Choose the best algorithm automatically
    (default); ``1`` – Better prescreening, more efficient for few densities; ``2`` – Uses more
    memory, more efficient for many densities.
    """

    # > Frozen core
    frozencore: Literal["fc_electrons", "fc_ewin", "fc_none"] | int | None = None
    """
    Frozen core treatment. Options are ``FC_ELECTRONS`` – Freeze all core electrons; ``FC_EWIN`` –
    Freeze selected core electrons using an energy window (e.g. for MP2 – ``%mp2 EWin EMin,EMax``);
    ``FC_NONE`` – Disable the frozen core approximation; ``-n`` – Freeze a total of ``n`` electrons.
    """
    newncore: NewNCore | None = None
    """
    Set the number of frozen core electrons for specific elements, e.g. ``{"Bi": 68}`` (written as
    ``NewNCore Bi 68 end``).
    """
    checkfrozencore: bool | None = None
    """
    Check whether frozen core orbitals are ordered correctly (default ``true`` only for
    post-(CAS)SCF calculations).
    """
    correctfrozencore: bool | None = None
    """Rotate valence orbitals out of the core region if necessary."""

    # > Population analysis
    loewdin_bondorderthresh: float | None = None
    """Sets printing threshold for Löwdin bond orders (default = 0.05)."""
    mayer_bondorderthresh: float | None = None
    """Sets printing threshold for Mayer bond orders (default = 0.1)."""
    mbis_chargethresh: float | None = None
    """Sets convergence threshold for MBIS charges (default = 10^-6)."""
    mbis_largeprint: bool | None = None
    """Activate printing of MBIS quantities (default = ``false``)."""
    mbis_origin_mult: (
        Literal[
            "centerofcoords",
            "centerofmass",
            "centerofnuccharge",
            "centerxyz",
            "centerofeachatom",
        ]
        | None
    ) = None
    """
    Sets the origin for the MBIS atomic multipole moments. Options are ``CenterOfCoords`` – Center
    of the coordinate system (0,0,0); ``CenterOfMass`` – Center of mass; ``CenterOfNucCharge`` –
    Center of nuclear charge; ``CenterXYZ`` – Arbitrary position, set coordinates with
    ``MBIS_ORIMULT_XYZ``; ``CenterOfEachAtom`` – Center of each atom (default).
    """
    mbis_orimult_xyz: NumList | None = None
    """Set the coordinates ``x,y,z`` of the MBIS origin, otherwise 0,0,0 (unit – Å)."""
    psa: MethodPsa | None = None
    """Polar surface area calculation (``psa ... end`` sub-block)."""

    # > CASDFT
    casdft: MethodCasDft | None = None
    """CASDFT options (``casdft ... end`` sub-block)."""

    # > Fast multipole method for electrostatic embedding
    dofmmqmmm: bool | None = None
    """Activates or deactivates the use of the FMM for electrostatic embedding calculations."""
    usefmmqmmm: bool | None = None
    """
    Alternate switch to activate or deactivate the use of the FMM for electrostatic embedding
    calculations.
    """
    fmmqmmm_dovfmm: bool | None = None
    """
    Activates the Very Fast Multipole Method (VFMM) (default ``true``). It should usually be turned
    off for ``MAM < 15``.
    """
    fmmqmmm_mam: int | None = None
    """
    Maximum angular momentum used in the multipole expansion. Available values are 1-25; the
    recommended/default value is ``20``.
    """
    fmmqmmm_levels: int | None = None
    """
    Number of octree levels. A value of ``0`` means that the number of levels will be determined
    automatically from the box dimension.
    """
    fmmqmmm_boxdiminp: float | None = None
    """
    Upper boundary used to determine the box dimension at the deepest level, in Bohr. A value
    around ``9.0`` is recommended.
    """
    fmmqmmm_doboxdimopt: bool | None = None
    """Optimizes the box dimension while keeping the same value of L_max (default ``true``)."""
    fmmqmmm_printing: int | None = None
    """
    Printing level. Options are ``1`` – Removes the ``FMM PARAMETERS`` printing from the output;
    ``2`` – Default printing level, prints the ``FMM PARAMETERS`` block in the output.
    """

    # > Analytic DFT (ADFT)
    adftnrtol: float | None = None
    """Convergence tolerance for the Newton-Raphson equation solution (default 1e-9)."""
    adftnrmaxiter: int | None = None
    """Maximum number of Newton-Raphson iterations (default 15)."""
    adftlmaxauxj: int | None = None
    """Maximum angular momentum allowed in the AUXJ basis (default 3)."""
    adftlmaxauxx: int | None = None
    """Maximum angular momentum allowed in the AUXX basis (default 2)."""
    adftxalpha: ElementParam | None = None
    """
    Element-specific α values, e.g. ``{36: 0.71337}`` (written as ``ADFTXAlpha [36] 0.71337``).
    """

    # > Native xTB
    writextbparam: bool | None = None
    """Write semiempirical parameters to an xtb.json file."""
    writextbparamdry: bool | None = None
    """Write semiempirical parameters to an xtb.json file and abort."""
    readxtbparam: bool | None = None
    """Read semiempirical parameters from an xtb.json file."""
    xtbparamfile: InputFilePath | None = None
    """Specify the xtb.json filename (default ``basename.xtb.json``)."""

    # > Surface scans
    switchtososcf: bool | None = None
    """Switches the converger to SOSCF after the first point of a scan (default ``false``)."""
    reduceprint: bool | None = None
    """Reduce printout after the first point of a scan or trajectory (default ``true``)."""
    scanguess: Literal["oneelec", "hueckel", "patom", "pmodel", "moread"] | None = None
    """
    Initial guess for the points after the first point of a scan. Options are ``OneElec`` – The
    one-electron matrix; ``Hueckel`` – The extended Hückel guess; ``PAtom`` – The PAtom guess;
    ``PModel`` – The PModel guess; ``MORead`` – MOs of the previous point (default).
    """

    # > Miscellaneous
    doeq: bool | None = None
    """Add the interaction of the point charges from an external file to the nuclear energy."""
    f12cabssingles_maxiter: int | None = None
    """Maximum number of iterations in the F12 CABS singles iterations (default 100)."""
    storecisgrad: bool | None = None
    """Save the CIS/TD-DFT gradients of all requested states in a text file."""

    # > Options for Extopt
    ProgExt: InputFilePath | None = None
    """Full path to the wrapper script of the external program (``!ExtOpt``)."""
    Ext_Params: str | None = None
    """Additional command line arguments passed to the external program, as a single string."""

    @field_validator("ProgExt", "skalacheckpoint", "xtbparamfile", mode="before")
    @classmethod
    def path_from_string(cls, path: str | InputFilePath) -> InputFilePath:
        """
        Parameters
        ----------
        path : str | InputFilePath
        """
        if isinstance(path, str):
            return InputFilePath.from_string(path)
        else:
            return path

    @field_validator("extparamx", "extparamc", "extparamxc", mode="before")
    @classmethod
    def init_ext_param(
        cls,
        inp: str | list[str] | dict[str, float] | ExternalParam | None,
        info: ValidationInfo,
    ) -> ExternalParam | None:
        """
        Allows user to input dict or list of strings for external parameter attributes, the initialization of `ExternalParam` is done internally.
        Also sets field name which is required for formatting of external parameters attributes.

        Parameters
        ----------
        inp: list[str]| dict[str, float]| ExternalParam

        info: ValidationInfo

        Returns
        -------
        ExternalParam
            ExternalParam instance
        """
        if inp is None:
            return None
        field_name = info.field_name
        if isinstance(inp, ExternalParam):
            if inp.field_name is None:
                inp.field_name = field_name
            return inp
        elif isinstance(inp, dict):
            return ExternalParam(field_name=field_name, parameters=inp)
        else:
            return ExternalParam.from_string(field_name, inp)

    @field_validator("adftxalpha", mode="before")
    @classmethod
    def init_element_param(cls, inp: Any, info: ValidationInfo) -> Any:
        """
        Allows the user to give a dict ``{atomic number: value}`` for element-indexed options and
        sets the field name required for formatting.

        Parameters
        ----------
        inp: Any
        info: ValidationInfo
        """
        if isinstance(inp, dict):
            return ElementParam(field_name=info.field_name, values=inp)
        if isinstance(inp, ElementParam) and inp.field_name is None:
            inp.field_name = info.field_name
        return inp

    @field_validator("newncore", mode="before")
    @classmethod
    def init_newncore(cls, inp: Any) -> Any:
        """
        Allows the user to give a dict ``{element: number of core electrons}``.

        Parameters
        ----------
        inp: Any
        """
        if isinstance(inp, dict):
            return NewNCore(ncore=inp)
        return inp

    @field_validator(
        "acm",
        "angulargridx",
        "intaccx",
        "gridx",
        "specialgridatoms",
        "specialgridintacc",
        "mbis_orimult_xyz",
        mode="before",
    )
    @classmethod
    def list_to_numlist(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp

    @field_validator("sigma_dataset", mode="before")
    @classmethod
    def string_toupper(cls, inp: Any) -> Any:
        """
        If input is a string, convert it to uppercase. This allows for case-insensitive validation.

        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, str):
            return inp.strip().strip('"').upper()
        return inp

    def format_orca(self) -> str:
        """
        Format the block for the ORCA input; ``gcp_d3minis`` is written as ``GCP.D3MINIS`` and the
        name of the ``sigma_dataset`` is put in quotes.
        """
        formatted = (
            super()
            .format_orca()
            .replace(f"{BLOCK_INDENT}gcp_d3minis ", f"{BLOCK_INDENT}gcp.d3minis ")
        )
        if self.sigma_dataset is not None:
            formatted = formatted.replace(
                f"{BLOCK_INDENT}sigma_dataset {self.sigma_dataset}\n",
                f'{BLOCK_INDENT}sigma_dataset "{self.sigma_dataset}"\n',
            )
        return formatted
