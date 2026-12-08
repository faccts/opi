from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Task",)


class Task(SimpleKeywordBox):
    """Enum to store all simple keywords of type Task."""

    SP = ORCAKeyword("sp")
    """ORCAKeyword: Perform a single point energy calculation (default)."""
    ENGRAD = ORCAKeyword("engrad")
    """ORCAKeyword: Single point energy and gradient calculation (Alias: ``EnergyGrad``)."""
    OPT = ORCAKeyword("opt")
    """ORCAKeyword: Geometry optimization."""
    FREQ = ORCAKeyword("freq")
    """ORCAKeyword: Perform an analytic frequency calculation (alias: ``AnFreq``)."""
    NUMFREQ = ORCAKeyword("numfreq")
    """ORCAKeyword: Perform a numerical frequency calculation."""
    MD = ORCAKeyword("md")
    """ORCAKeyword: Molecular dynamics simulation."""
    EDA = ORCAKeyword("eda")
    """ORCAKeyword: Energy decomposition analysis."""
    AUTOFRAG = ORCAKeyword("autofrag")
    """ORCAKeyword: Automatic detection of fragments.."""
    CIM = ORCAKeyword("cim")
    """ORCAKeyword: Cluster-in-molecules calculation."""
    SOLVATOR = ORCAKeyword("solvator")
    """ORCAKeyword: Use the solvator for explicit solvation."""
    ENMGRAD = ORCAKeyword("enmgrad")
    """ORCAKeyword: Energy normal mode gradient."""
    CALCESTHESS = ORCAKeyword("calcesthess")
    """ORCAKeyword: Calculate an approximate hessian."""
    MT = ORCAKeyword("mt")
    """ORCAKeyword: mode trajectory."""
    NMSCAN = ORCAKeyword("nmscan")
    """ORCAKeyword: Deprecated! Normal mode scan (Alias: ``NormalModeScan``)."""
    PRINTTHERMOCHEM = ORCAKeyword("printthermochem")
    """ORCAKeyword: Thermochemistry calculation from previously calculated Hessian."""
    PROPERTIESONLY = ORCAKeyword("propertiesonly")
    """ORCAKeyword: Compute properties from previously calculated densities."""
    NUMNAC = ORCAKeyword("numnac")
    """ORCAKeyword: Numerical non-adiabatic coupling."""
    ENERGY = ORCAKeyword("energy")
    """ORCAKeyword: Single point energy calculation (Default. Aliases: ``SinglePoint``, ``SP``)."""
    MTR = ORCAKeyword("mtr")
    """ORCAKeyword: Deprecated! Mode trajectory (Aliases: ``MT``, ``ModeTrajectory``)."""
    NMGRAD = ORCAKeyword("nmgrad")
    """ORCAKeyword: Deprecated! Normal mode gradient (Alias: ``NMGradient``)."""
    NUMGRAD = ORCAKeyword("numgrad")
    """ORCAKeyword: Activates numerical-gradient evaluation."""
    NUMNACME = ORCAKeyword("numnacme")
    """
    ORCAKeyword: Non-adiabatic coupling matrix elements between the ground state and the CIS/TD-DFT
    root IRoot by numerical differentiation, together with the numerical gradient.
    """
    SURFCROSSNUMFREQ = ORCAKeyword("surfcrossnumfreq")
    """ORCAKeyword: Switches on the MECP effective Hessian calculation."""
    VPT2 = ORCAKeyword("vpt2")
    """ORCAKeyword: VPT2 analysis."""
    NEARIR = ORCAKeyword("nearir")
    """ORCAKeyword: VPT2 analysis for nearIR."""
