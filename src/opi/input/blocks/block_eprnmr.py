import re
from typing import Annotated, Literal

from pydantic import BaseModel, Field, field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import (
    CaseInsensitiveLiteralModel,
    InputFilePath,
    NumList,
    format_sub_block,
)
from opi.models import IntGroup
from opi.utils.element import Element

__all__ = ("NucleiFlag", "Nuclei", "NmrGroup", "NmrEquiv", "SpinSpinPairs", "BlockEprnmr")


class NucleiFlag(BaseModel):
    """
    This class contains all flags for the `nuclei` parameter in `BlockEprnmr`.
    """

    ppp: float | None = None
    """HFC proportionality factor for this nucleus (ge*gN*betaE*betaN)."""
    qqq: float | None = None
    """Quadrupole moment for this nucleus."""
    iii: float | None = None
    """Nuclear spin for this nucleus."""
    ist: int | None = None
    """Isotope."""
    ssgn: float | None = None
    """Nuclear g-factor for spin-spin coupling and spin-rotation constants (overrides ``ist``)."""
    aiso: bool = False
    """Calculate the isotropic (Fermi-contact) part of the HFC."""
    adip: bool = False
    """Calculate the dipolar part of the HFC."""
    aorb: bool = False
    """2nd order contribution to the HFC from SOC."""
    fgrad: bool = False
    """Calculate the electric field gradient."""
    rho: bool = False
    """Calculate the electron density at the nucleus."""
    shift: bool = False
    """NMR shielding tensor (orbital contribution)."""
    srot: bool = False
    """Spin-rotation tensor."""
    ssdso: bool = False
    """Spin-spin coupling constants, diamagnetic spin orbit term."""
    sspso: bool = False
    """Spin-spin coupling constants, paramagnetic spin orbit term."""
    ssfc: bool = False
    """Spin-spin coupling constants, Fermi contact term."""
    sssd: bool = False
    """Spin-spin coupling constants, spin dipole term."""
    ssall: bool = False
    """Spin-spin coupling constants, calculate all above contributions."""

    def __str__(self) -> str:
        flags = []
        for key, value in self.__dict__.items():
            if value is not None:
                if isinstance(value, bool):
                    if value:
                        flags.append(key.lower())
                else:
                    flags.append(f"{key} = {str(value)}")

        return f"{', '.join(flags)}"

    @classmethod
    def from_string(cls, inp: str) -> "NucleiFlag":
        """
        Parameters
        ----------
        inp : str


        Returns
        -------
        NucleiFlag
        """
        instance = cls()
        strings = inp.split(",")
        for s in strings:
            s = s.strip()
            try:
                # flag = FlagEnum(inp)
                # return cls(flag=flag)
                # instance = cls()
                setattr(instance, s, True)
            except ValueError:
                try:
                    key, value = s.split("=")
                    key = key.strip()
                    value = value.strip()
                    typedvalue: int | float
                    if key == "ist":
                        typedvalue = int(value)
                    else:
                        typedvalue = float(value)

                    setattr(instance, key, typedvalue)
                except ValueError:
                    raise ValueError("Invalid string")

        return instance


class Nuclei(CaseInsensitiveLiteralModel):
    """
    Class to model `nuclei` attribute in `BlockEprnmr`

    Attributes
    ----------
    mode: "all" | NumList
        Defines for which atoms properties are calculated
    atom: Element
        Defines for atoms of which type properties are calculated
    flags: `NucleiFlag`
        Defines flags
    """

    mode: Literal["all"] | NumList = "all"
    atom: Element
    flags: NucleiFlag

    def __str__(self) -> str:
        flagstring = "{ " + str(self.flags) + " }"
        return f"= {str(self.mode)} {self.atom} {flagstring}"

    @classmethod
    def from_string(cls, string: str) -> "Nuclei":
        """
        Parameters
        ----------
        string : str
        """
        re_nuclei = re.compile(
            r"""
                (?P<mode> all|\d+(?:,\d+)*)\s+              # Mode: A, B, or D (case insensitive)
                (?P<atom>[\s\S]+?)\s+                       # atom: Member of Element enum
                \{?\s*                                      # Optional opening brace
                (?P<flags>[^}]+)                            # one or more flags, separated by comma  
                }?                                          # Optional closing brace
                """,
            re.VERBOSE,
        )
        res = re_nuclei.match(string.lower())
        if not res:
            raise ValueError("String not valid")

        groups = res.groupdict()
        return cls(**groups)

    @field_validator("atom", mode="before")
    @classmethod
    def get_element(cls, inp: str | Element) -> Element:
        """
        Parameters
        ----------
        inp : str | Element
        """
        if isinstance(inp, str):
            element = Element(inp.capitalize())
            if element is not None:
                return element
            else:
                raise ValueError("Invalid element")
        else:
            return inp

    @field_validator("flags", mode="before")
    @classmethod
    def init_flags(cls, inp: str | NucleiFlag) -> NucleiFlag:
        """
        Parameters
        ----------
        inp : str | list[NucleiFlag]

        Returns
        -------
        NucleiFlag
        """
        if isinstance(inp, str):
            return NucleiFlag.from_string(inp.strip())
        else:
            return inp

    @field_validator("mode", mode="before")
    @classmethod
    def init_mode(cls, inp: str | NumList | list[int] | list[float]) -> str | NumList:
        """
        Parameters
        ----------
        inp : str | NumList | list[int] | list[float]
        """
        if isinstance(inp, str):
            if inp == "all":
                return inp
            else:
                return NumList.from_string(inp)
        elif isinstance(inp, list):
            return NumList(inp)
        else:
            return inp


class NmrGroup(BaseModel):
    """
    Class to model a singular group of equivalent nuclei for the `nmrspecequiv` attribute in `BlockEprnmr`.

    Attributes
    ----------
    groupnumber: int
        Defines group number
    atoms: `IntGroup`
        Defines atoms that are grouped

    """

    groupnumber: Annotated[int, Field(gt=0)]
    atoms: IntGroup

    def __str__(self) -> str:
        return f"{self.groupnumber} {str(self.atoms)} end"

    @field_validator("atoms", mode="before")
    @classmethod
    def intgroup_init(cls, inp: str | list[int]) -> IntGroup:
        """
        Parameters
        ----------
        inp : str | list[int]
        """
        return IntGroup.init(inp)

    @classmethod
    def from_string(cls, inp: str) -> "NmrGroup":
        """
        Parameters
        ----------
        inp : str
        """
        re_group = re.compile(
            r"""
                        (?P<groupnumber>\d+)\s+              # Mode: A, B, or D (case insensitive)
                        \{\s*                                # Optional opening brace with optional whitespace
                        (?P<atoms>(\d+(?:\s\d+)*))           # atoms: space separated integers 
                        }\s*                                 # Optional closing brace
                        (end)?                               # Optional end
                        """,
            re.VERBOSE,
        )

        match = re_group.match(inp.upper().strip())

        if not match:
            raise ValueError("String not valid")

        groups = match.groupdict()
        return cls(**groups)


class NmrEquiv(BaseModel):
    """
    Class to model `nmrequiv` attribute in `BlockEprnmr`

    Attributes
    ----------
    groups: list[`NmrGroup`]
        List of groups of type NmrGroup that defines all groups of equivalent nuclei.

    """

    groups: list[NmrGroup]

    def __str__(self) -> str:
        return format_sub_block(self.groups)

    @classmethod
    def from_string(cls, inp: str) -> "NmrEquiv":
        """
        Parameters
        ----------
        inp : str
        """
        parts = inp.split(",")
        groups = [NmrGroup.from_string(part) for part in parts]
        return NmrEquiv(groups=groups)


class SpinSpinPairs(BaseModel):
    """
    Class to model the `spinspinelempairs` and `spinspinatompairs` attributes in `BlockEprnmr`,
    written as ``{A B} {C D} ...``.

    Attributes
    ----------
    pairs: list[tuple[str | int, str | int]]
        Pairs of element symbols, atomic numbers or atom indices; ``"*"`` is a wildcard.
    """

    pairs: list[tuple[str | int, str | int]]

    def __str__(self) -> str:
        return " ".join(f"{{{a} {b}}}" for a, b in self.pairs)


class BlockEprnmr(BlockABC):
    """
    Class to model %eprnmr block in ORCA.

    Controls the calculation of EPR and NMR parameters, such as g-tensors, hyperfine couplings,
    zero-field splittings and NMR shieldings.
    """

    _name: str = "eprnmr"
    aftercoord: bool = True
    gtensor: int | None = None
    """Calculate the g-tensor (using CP-KS theory)."""
    gtensor_dso_zeff: bool | None = None
    gtensor_1el2el: int | None = None
    """Print the 1- and 2-electron contributions to the g-tensor."""
    hfcgaugecorrection_zeff: bool | None = None
    """Use effective nuclear charges for the gauge correction."""
    hfcgaugecorrection_angulargrid: int | None = None
    """< 0 means to use the DFT grid setting."""
    hfcgaugecorrection_prunegrid: int | None = None
    """< 0 means to use the DFT grid setting."""
    hfcgaugecorrection_intacc: float | None = None
    """< 0 means to use the DFT grid setting."""
    hfcgaugecorrection_bfcutoff: float | None = None
    """< 0 means to use the DFT grid setting."""
    hfcgaugecorrection_wcutoff: float | None = None
    """< 0 means to use the DFT grid setting."""
    hfcgaugecorrection_numeric: bool | None = None
    """Calculate DSO integrals numerically (faster)."""
    avoids0resp: bool | None = None
    """
    Avoid the S(0) response for the spin-orbit (``aorb``) contribution to the HFC and use the
    conventional approach instead (default ``false``).
    """
    nmrshielding: int | None = None
    """
    Calculate the NMR shielding tensor. Options are ``1`` – for chosen nuclei (specified with the
    ``Nuclei`` keyword); ``2`` – for all nuclei (equivalent to the ``NMR`` simple input keyword).
    """
    dtensor: Literal["ss", "so", "soc", "ssandso"] | None = None
    """
    Calculate the D-tensor. Options are ``ss`` – spin-spin part; ``so`` – spin-orbit part;
    ``ssandso`` – both parts.
    """
    dsoc: Literal["qro", "pk", "cp", "pcp", "cvw"] | None = None
    """
    Method for the SOC part of the D-tensor. Options are ``qro`` – quasi-restricted method, must be
    combined with ``!UNO``; ``pk`` – Pederson-Khanna method (``qro`` and ``pk`` are only valid for
    pure functionals, no HF exchange); ``cp`` – coupled-perturbed method (default); ``cvw`` – van
    Wüllen method.
    """
    dss: Literal["direct", "uno", "quintet"] | None = None
    """
    Spin density for the spin-spin part of the D-tensor. Options are ``direct`` – directly use the
    canonical orbitals for the spin density; ``uno`` – use spin density from UNOs; ``quintet`` –
    contract the correlated quintet density of AUTOCI (``%autoci QuintetDensity relaxed``) with the
    spin-spin integrals.
    """
    printlevel: int | None = None
    """Amount of output (default 2)."""
    solver: Literal["cg", "diis", "pople"] | None = None
    """
    Solver for the CP-SCF equations. Options are ``pople`` – Pople solver (default); ``cg`` –
    conjugate gradient; ``diis`` – DIIS type solver.
    """
    tol: float | None = None
    """Convergence tolerance (default ``1e-3``)."""
    maxiter: int | None = None
    """Maximum number of iterations (default ``64``)."""
    maxdiis: int | None = None
    """Max. number of DIIS vectors (only DIIS, default ``10``)."""
    levelshift: float | None = None
    """Level shift for DIIS (ignored otherwise, default ``0.05``)."""
    giao_1el: Literal["giao_1el_numeric", "giao_1el_analytic"] | None = None
    """
    Treatment of 1-electron integrals in the RHS of the CP-SCF equations. Options are
    ``giao_1el_analytic`` – analytical (default); ``giao_1el_numeric`` – numerical, for testing
    only.
    """
    giao_2el: (
        Literal[
            "giao_2el_same_as_scf",
            "giao_2el_analytic",
            "giao_2el_rijk",
            "giao_2el_rijcosx",
            "giao_2el_rijonx",
            "giao_2el_cosjx",
            "giao_2el_cosjonx",
            "giao_2el_exactjcosx",
            "giao_2el_exactjrik",
        ]
        | None
    ) = None
    """
    Treatment of 2-electron integrals in the RHS of the CP-SCF equations (default same as used for
    the SCF). Options are ``giao_2el_rijk`` – RIJK approximation; ``giao_2el_same_as_scf`` – Use
    same scheme as in SCF; ``giao_2el_analytic`` – Fully analytical; ``giao_2el_rijonx`` – RIJ
    approximation with analytical K; ``giao_2el_cosjonx`` – COSJ approximation with analytical K;
    ``giao_2el_rijcosx`` – RIJ approximation with COSX approximation; ``giao_2el_cosjx`` – COSJ
    approximation with COSX approximation; ``giao_2el_exactjcosx`` – Exact J with COSX
    approximation; ``giao_2el_exactjrik`` – Exact J with RIK approximation.
    """
    do_giao_soc2el: bool | None = None
    """
    Whether to include the 2-electron contribution to the GIAO term from the SOMF operator (usually
    small but expensive, disabled by default).
    """
    spinspinrthresh: float | None = None
    """
    Distance threshold in Angstrom restricting the spin-spin couplings to be computed (default
    ``5.0``).
    """
    spinspinelempairs: SpinSpinPairs | None = None
    """
    Restrict the spin-spin couplings to certain element pairs (if they are added to the ``Nuclei``
    list and are within ``SpinSpinRThresh``). Pairs of element symbols or atomic numbers, ``"*"``
    is a wildcard, e.g. ``[("C", "C"), ("H", "*"), (6, 7)]`` (default ``{* *}``, i.e. all).
    """
    spinspinatompairs: SpinSpinPairs | None = None
    """
    Restrict the spin-spin couplings to certain atom pairs (if they are added to the ``Nuclei``
    list and are within ``SpinSpinRThresh``). Pairs of atom indices (starting at 0), ``"*"`` is a
    wildcard, e.g. ``[(1, 0), (5, "*")]`` (default ``{* *}``, i.e. all).
    """
    printreducedcoupling: bool | None = None
    """Whether to print reduced spin-spin coupling constants (default ``false``)."""
    printeuler: bool | None = None
    """Whether to calculate Euler angles via ``orca_euler``."""
    nmrspectrum: bool | None = None
    nmrref: float | None = None
    nmrspecfreq: float | None = None
    nmrcoal: float | None = None
    tau: Literal[0, "ms", "gi", "dobson"] | None = None
    """
    Treatment of tau in meta-GGA DFT. Options are ``0`` – gauge-variant; ``gi`` – ad-hoc
    gauge-invariant; ``ms`` – field-dependent, gauge-invariant version of Maximoff and Scuseria;
    ``dobson`` – current density-dependent, gauge-invariant version of Dobson (default).
    """
    dospinadmixture: bool | None = None
    nuclei: Nuclei | None = None
    """
    Nuclei for which nuclear properties are calculated (``Nuclei = all <type> { flags }``, atom
    numbering starts at 1) and the flags/parameters to use, e.g. ``"all N { aiso, adip }"``.
    """
    ewin: NumList | None = None
    zeff: NumList | None = None
    ori: (
        NumList
        | Literal[
            "giao",
            "centerofelcharge",
            "centerofnuccharge",
            "centerofspindens",
            "centerofmass",
        ]
        | None
    ) = None
    """
    Gauge origin. Options are ``giao`` – use the GIAO formalism (default); ``centerofelcharge`` –
    center of electronic charge; ``centerofnuccharge`` – center of nuclear charge;
    ``centerofspindens`` – center of spin density; ``centerofmass`` – center of mass; ``[N]`` – atom
    ``N``; ``[x, y, z]`` – explicit position (in coordinate input units, default Angstrom).
    """
    origin: (
        NumList
        | Literal[
            "centerofmass",
            "centerofnuccharge",
            "centerofnuclearcharge",
            "centerofelcharge",
            "centerofspindens",
            "centerofspindensity",
            "giao",
        ]
        | None
    ) = None
    locorbgbw: InputFilePath | None = None
    """
    GBW file with orthonormal MOs in the same basis (e.g. localized orbitals) over which the NMR
    shieldings are decomposed.
    """
    nmrshieldingfile: InputFilePath | None = None
    nmrcouplingfile: InputFilePath | None = None
    nmrspecequiv: NmrEquiv | None = None

    @field_validator("nuclei", mode="before")
    @classmethod
    def nuclei_fromstring(cls, inp: Nuclei | str) -> Nuclei:
        """
        Parameters
        ----------
        inp : Nuclei | str
        """
        if isinstance(inp, str):
            return Nuclei.from_string(inp)
        else:
            return inp

    @field_validator("spinspinelempairs", "spinspinatompairs", mode="before")
    @classmethod
    def pairs_from_list(
        cls, inp: SpinSpinPairs | list[tuple[str | int, str | int]]
    ) -> SpinSpinPairs:
        """
        Parameters
        ----------
        inp : SpinSpinPairs | list[tuple[str | int, str | int]]
        """
        if isinstance(inp, list):
            return SpinSpinPairs(pairs=inp)
        else:
            return inp

    @field_validator("ori", "origin", "ewin", "zeff", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: NumList | str | list[int] | list[float]) -> NumList | str:
        """
        Parameters
        ----------
        inp : NumList | str | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        else:
            return inp

    @field_validator("locorbgbw", "nmrshieldingfile", "nmrcouplingfile", mode="before")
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

    @field_validator("nmrspecequiv", mode="before")
    @classmethod
    def nmrequiv_fromstring(cls, inp: str | NmrEquiv) -> NmrEquiv:
        """
        Parameters
        ----------
        inp : str | NmrEquiv
        """
        if isinstance(inp, str):
            return NmrEquiv.from_string(inp)
        else:
            return inp
