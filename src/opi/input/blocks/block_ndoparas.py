from enum import IntEnum
from typing import Any, Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import format_option

__all__ = ("BlockNdoparas", "NdoParameter")


class NdoParameter(IntEnum):
    """
    Numbers of the element-specific semiempirical parameters that can be set via
    ``P[<atomic number>,<parameter number>]`` in the `%ndoparas` block.
    """

    # > Core integrals (in eV)
    US = 0
    """s-shell core integral (in eV)."""
    UP = 1
    """p-shell core integral (in eV)."""
    UD = 2
    """d-shell core integral (in eV)."""
    UF = 3
    """f-shell core integral (in eV)."""
    # > Basis set parameters (double-zeta)
    NSH = 4
    """Number of shells for the element."""
    NZS = 5
    """Number of Slater type orbitals for the s shell."""
    ZS1 = 6
    """First exponent of the s shell."""
    ZS2 = 7
    """Second exponent of the s shell."""
    CS1 = 8
    """First contraction coefficient of the s shell."""
    CS2 = 9
    """Second contraction coefficient of the s shell."""
    NZP = 10
    """Number of Slater type orbitals for the p shell."""
    ZP1 = 11
    """First exponent of the p shell."""
    ZP2 = 12
    """Second exponent of the p shell."""
    CP1 = 13
    """First contraction coefficient of the p shell."""
    CP2 = 14
    """Second contraction coefficient of the p shell."""
    NZD = 15
    """Number of Slater type orbitals for the d shell."""
    ZD1 = 16
    """First exponent of the d shell."""
    ZD2 = 17
    """Second exponent of the d shell."""
    CD1 = 18
    """First contraction coefficient of the d shell."""
    CD2 = 19
    """Second contraction coefficient of the d shell."""
    NZF = 20
    """Number of Slater type orbitals for the f shell."""
    ZF1 = 21
    """First exponent of the f shell."""
    ZF2 = 22
    """Second exponent of the f shell."""
    CF1 = 23
    """First contraction coefficient of the f shell."""
    CF2 = 24
    """Second contraction coefficient of the f shell."""
    # > Resonance integral parameters (in eV)
    BS = 25
    """s-shell beta (in eV)."""
    BP = 26
    """p-shell beta (in eV)."""
    BD = 27
    """d-shell beta (in eV)."""
    BF = 28
    """f-shell beta (in eV)."""
    # > Number of electrons in the ground state
    NEL = 29
    """Total number of electrons (integer)."""
    NS = 30
    """Fractional occupation number of the s shell."""
    NP = 31
    """Fractional occupation number of the p shell."""
    ND = 32
    """Fractional occupation number of the d shell."""
    NF = 33
    """Fractional occupation number of the f shell."""
    # > One-center repulsion (gamma) integrals (in eV)
    GSS = 34
    """One-center repulsion integral gamma(ss) (in eV)."""
    GSP = 35
    """One-center repulsion integral gamma(sp) (in eV)."""
    GSD = 36
    """One-center repulsion integral gamma(sd) (in eV)."""
    GSF = 37
    """One-center repulsion integral gamma(sf) (in eV)."""
    GPP = 38
    """One-center repulsion integral gamma(pp) (in eV)."""
    GPD = 39
    """One-center repulsion integral gamma(pd) (in eV)."""
    GPF = 40
    """One-center repulsion integral gamma(pf) (in eV)."""
    GDD = 41
    """One-center repulsion integral gamma(dd) (in eV)."""
    GDF = 42
    """One-center repulsion integral gamma(df) (in eV)."""
    GFF = 43
    """One-center repulsion integral gamma(ff) (in eV)."""
    # > Slater-Condon parameters (in eV)
    F2PP = 44
    """Slater-Condon parameter F2PP (in eV)."""
    F2PD = 45
    """Slater-Condon parameter F2PD (in eV)."""
    F2DD = 46
    """Slater-Condon parameter F2DD (in eV)."""
    F4DD = 47
    """Slater-Condon parameter F4DD (in eV)."""
    G1SP = 48
    """Slater-Condon parameter G1SP (in eV)."""
    G1PD = 49
    """Slater-Condon parameter G1PD (in eV)."""
    G2SD = 50
    """Slater-Condon parameter G2SD (in eV)."""
    G3PD = 51
    """Slater-Condon parameter G3PD (in eV)."""
    R1SPPD = 52
    """Slater-Condon parameter R1SPPD (in eV)."""
    R2SDPP = 53
    """Slater-Condon parameter R2SDPP (in eV)."""
    R2SDDD = 54
    """Slater-Condon parameter R2SDDD (in eV)."""
    # > Nuclear repulsion parameters for Dewar-type models
    NR1 = 55
    """Nuclear repulsion parameter 1 for Dewar-type models."""
    NR2 = 56
    """Nuclear repulsion parameter 2 for Dewar-type models."""
    NR3 = 57
    """Nuclear repulsion parameter 3 for Dewar-type models."""
    NR4 = 58
    """Nuclear repulsion parameter 4 for Dewar-type models."""
    NR5 = 59
    """Nuclear repulsion parameter 5 for Dewar-type models."""
    NR6 = 60
    """Nuclear repulsion parameter 6 for Dewar-type models."""
    NR7 = 61
    """Nuclear repulsion parameter 7 for Dewar-type models."""
    NR8 = 62
    """Nuclear repulsion parameter 8 for Dewar-type models."""
    NR9 = 63
    """Nuclear repulsion parameter 9 for Dewar-type models."""
    NR10 = 64
    """Nuclear repulsion parameter 10 for Dewar-type models."""
    NR11 = 65
    """Nuclear repulsion parameter 11 for Dewar-type models."""
    NR12 = 66
    """Nuclear repulsion parameter 12 for Dewar-type models."""
    NR13 = 67
    """Nuclear repulsion parameter 13 for Dewar-type models."""
    # > Nuclear attraction/repulsion parameter for MNDO/d
    RHO = 68
    """Nuclear attraction/repulsion parameter for MNDO/d."""
    # > Spin-orbit coupling parameters
    SOCP = 69
    """SOC for the p shell."""
    SOCD = 70
    """SOC for the d shell."""
    SOCF = 71
    """SOC for the f shell."""


class BlockNdoparas(BlockABC):
    """
    Class to model %ndoparas block in ORCA.

    Changes the built-in parameters of the NDO-based semiempirical methods (CNDO, INDO, NDDO).
    """

    _name: str = "ndoparas"

    p: dict[tuple[int, int], float] | None = None
    """
    Element-specific semiempirical parameters, written as ``P[<atomic number>,<parameter number>]
    <real>``, mapping ``(atomic number, parameter number)`` to the value, e.g. ``{(6, 25): 20.0}``
    sets the s-shell beta of carbon to 20 eV. The parameter numbers are listed in `NdoParameter`
    (e.g. ``{(6, NdoParameter.BS): 20.0}``). Note that in ORCA the resonance integrals are defined
    such that the betas are positive.
    """
    intfa: (
        dict[
            Literal[
                "ss_sigma",
                "sp_sigma",
                "sd_sigma",
                "pp_sigma",
                "pd_sigma",
                "dd_sigma",
                "pp_pi",
                "pd_pi",
                "dd_pi",
                "dd_delta",
            ],
            float,
        ]
        | None
    ) = None
    """
    "Molecular" interaction factors, written as ``IntFA[<type>] <real>``, mapping the interaction
    type to its value, e.g. ``{"pp_pi": 0.585}``.
    """
    fgamma: float | None = None
    """The parameter entering the Coulomb integrals in INDO/S."""

    @field_validator("intfa", mode="before")
    @classmethod
    def lowercase_intfa_keys(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
        """
        if isinstance(inp, dict):
            return {key.lower() if isinstance(key, str) else key: val for key, val in inp.items()}
        return inp

    def format_orca(self) -> str:
        """
        Method to convert instance of BlockABC into a formatted string for the ORCA input file.
        The `p` and `intfa` arrays are written as ``P[Z,n] <value>`` and ``IntFA[<type>] <value>``
        lines.

        Returns
        -------
        str
            Formatted string.
        """
        formatted_string = BlockABC.format_orca(self.model_copy(update={"p": None, "intfa": None}))
        lines = ""
        if self.p:
            lines += "".join(
                format_option(f"p[{int(z)},{int(n)}]", str(value))
                for (z, n), value in self.p.items()
            )
        if self.intfa:
            lines += "".join(
                format_option(f"intfa[{key.upper()}]", str(value))
                for key, value in self.intfa.items()
            )
        return formatted_string.removesuffix("end") + lines + "end"
