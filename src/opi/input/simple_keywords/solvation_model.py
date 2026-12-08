from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)
from opi.input.simple_keywords.solvent import Solvent

__all__ = ("SolvationModel",)


class SolvationModelAndSolvent(ORCAKeyword):
    def __init__(self, model: str) -> None:
        super().__init__(model)

    def __call__(self, solvent: Solvent, /) -> ORCAKeyword:
        if not isinstance(solvent, Solvent | str):
            raise TypeError(f"Solvent '{solvent}' is not of valid type!")
        return ORCAKeyword(f"{self.keyword}({solvent})")


class SolvationModel(SimpleKeywordBox):
    """SolvationModel enum to store all valid Solvation Models for ORCA calculations"""

    ALPB = SolvationModelAndSolvent("ALPB")
    """
    ORCAKeyword: ALPB implicit solvation, only available for xTB methods, GFN-FF and SURFF, e.g.
    ``ALPB(Water)``.
    """
    COSMO = SolvationModelAndSolvent("COSMO")
    """
    ORCAKeyword: COSMO model through MOIST, only if MOIST is on (e.g. with a MOIST cavity), e.g.
    ``COSMO(Water)``.
    """
    COSMORS = SolvationModelAndSolvent("COSMORS")
    """ORCAKeyword: openCOSMO-RS solvation free energy, e.g. ``COSMORS(Water)``."""
    CPCM = SolvationModelAndSolvent("CPCM")
    """ORCAKeyword: Conductor-like polarizable continuum model (C-PCM), e.g. ``CPCM(Water)``."""
    CPCMC = SolvationModelAndSolvent("CPCMC")
    """ORCAKeyword: C-PCM with the COSMO epsilon function, e.g. ``CPCMC(Water)``."""
    DPCM = SolvationModelAndSolvent("DPCM")
    """ORCAKeyword: Dielectric PCM (DPCM) through MOIST, e.g. ``DPCM(Water)``."""
    DPCM_ORIGINAL = SolvationModelAndSolvent("DPCM-ORIGINAL")
    """ORCAKeyword: Original, non-symmetrized DPCM through MOIST, e.g. ``DPCM-ORIGINAL(Water)``."""
    IEFPCM = SolvationModelAndSolvent("IEFPCM")
    """
    ORCAKeyword: Integral equation formalism PCM (IEF-PCM) through MOIST, e.g. ``IEFPCM(Water)``.
    """
    LPB = SolvationModelAndSolvent("LPB")
    """
    ORCAKeyword: Linearized Poisson-Boltzmann model for ionic solutions through MOIST, e.g.
    ``LPB(Water)``.
    """
    NONLOCAL = SolvationModelAndSolvent("NONLOCAL")
    """ORCAKeyword: Nonlocal electrostatics model through MOIST, e.g. ``NONLOCAL(Water)``."""
    SLIC = SolvationModelAndSolvent("SLIC")
    """
    ORCAKeyword: Solvation layer interface condition model (SLIC) through MOIST, e.g.
    ``SLIC(Water)``.
    """
    SMD = SolvationModelAndSolvent("SMD")
    """ORCAKeyword: SMD solvation model on top of C-PCM, e.g. ``SMD(Water)``."""
    SSVPE = SolvationModelAndSolvent("SSVPE")
    """
    ORCAKeyword: Surface and simulation of volume polarization for electrostatics, SS(V)PE, through
    MOIST, e.g. ``SSVPE(Water)``.
    """
