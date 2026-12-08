from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)
from opi.input.simple_keywords.solvent import Solvent

__all__ = ("Moist",)


class MoistSolvent(ORCAKeyword):
    def __init__(self) -> None:
        super().__init__("solvent")

    def __call__(self, solvent: Solvent, /) -> ORCAKeyword:
        if not isinstance(solvent, Solvent | str):
            raise TypeError(f"Solvent '{solvent}' is not of valid type!")
        return ORCAKeyword(f"{self.keyword}({solvent})")


class Moist(SimpleKeywordBox):
    """Enum to store the simple keywords of the MOIST solvation and cavity module."""

    CFC_DROP = ORCAKeyword("cfc-drop")
    """ORCAKeyword: DROP cavity with the CFC (continuous fragment-based cavity) surface."""
    CFC_MT = ORCAKeyword("cfc-mt")
    """ORCAKeyword: CFC cavity discretized with marching tetrahedra."""
    FASTMOIST = ORCAKeyword("fastmoist")
    """ORCAKeyword: MOIST with a smaller surface grid and stronger pruning (86 points per atom)."""
    GSOLV = ORCAKeyword("gsolv")
    """ORCAKeyword: Calculate the solvation free energy from a gas-phase and a solvated run."""
    ISODENSITY = ORCAKeyword("isodensity")
    """ORCAKeyword: DROP cavity on an isosurface of the electron density."""
    ISWIG = ORCAKeyword("iswig")
    """ORCAKeyword: iSwiG cavity (switching Gaussian surface)."""
    MOIST = ORCAKeyword("moist")
    """ORCAKeyword: Use the MOIST module for the solvation model, with its default settings."""
    MOISTGRID0 = ORCAKeyword("moistgrid0")
    """ORCAKeyword: Surface grid of 86 Lebedev points per atom, only if MOIST is on."""
    MOISTGRID1 = ORCAKeyword("moistgrid1")
    """ORCAKeyword: Surface grid of 110 Lebedev points per atom, only if MOIST is on."""
    MOISTGRID2 = ORCAKeyword("moistgrid2")
    """ORCAKeyword: Surface grid of 170 Lebedev points per atom (default), only if MOIST is on."""
    MOISTGRID3 = ORCAKeyword("moistgrid3")
    """ORCAKeyword: Surface grid of 302 Lebedev points per atom, only if MOIST is on."""
    MOISTGRIDREF = ORCAKeyword("moistgridref")
    """ORCAKeyword: Surface grid of 590 Lebedev points per atom, only if MOIST is on."""
    NOMOIST = ORCAKeyword("nomoist")
    """ORCAKeyword: Do not use the MOIST module."""
    SOLVENT = MoistSolvent()
    """ORCAKeyword: Solvent for the MOIST models, e.g. `SOLVENT(Water)`."""
    SVDW = ORCAKeyword("svdw")
    """ORCAKeyword: Smoothed van der Waals (SvdW) cavity."""
    SVDW_DROP = ORCAKeyword("svdw-drop")
    """ORCAKeyword: DROP cavity with the smoothed van der Waals (SvdW) surface."""
    SVDW_MT = ORCAKeyword("svdw-mt")
    """ORCAKeyword: SvdW cavity discretized with marching tetrahedra."""
    VERYFASTMOIST = ORCAKeyword("veryfastmoist")
    """ORCAKeyword: MOIST with an even smaller surface grid (50 points per atom) and `WLeb_Prune 5`."""
