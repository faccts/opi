from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)
from opi.input.simple_keywords.task import Task

__all__ = ("Opt",)


class OptThreshold(SimpleKeywordBox):
    CRUDEOPT = ORCAKeyword("crudeopt", alias="crude")
    """ORCAKeyword: Optimization with very crude convergence tolerance."""
    LOOSEOPT = ORCAKeyword("looseopt", alias="loose")
    """ORCAKeyword: Optimization with loose convergence tolerance."""
    NORMALOPT = ORCAKeyword("normalopt", alias="normal")
    """ORCAKeyword: Geometry optimization with thresholds."""
    SLOPPYOPT = ORCAKeyword("sloppyopt", alias="sloppy")
    """ORCAKeyword: Optimization with sloppy convergence tolerance."""
    TIGHTOPT = ORCAKeyword("tightopt", alias="tight")
    """ORCAKeyword: Optimization with tight convergence tolerance."""
    VERYTIGHTOPT = ORCAKeyword("verytightopt", alias="verytight")
    """ORCAKeyword: Optimization with very tight convergence tolerance."""


class Opt(OptThreshold):
    """Enum to store all simple keywords of type Opt."""

    OPT = Task.OPT
    """ORCAKeyword: Geometry optimization (the same keyword as ``Task.OPT``)."""
    INTERPOPT = ORCAKeyword("interpopt")
    """ORCAKeyword: Geometry optimization with thresholds."""
    OPTH = ORCAKeyword("opth")
    """ORCAKeyword: Optimize only hydrogen atoms."""
    COPT = ORCAKeyword("copt")
    """
    ORCAKeyword: Optimization in Cartesian coordinates (can be combined with ``TightOpt``, etc.).
    """
    L_OPT = ORCAKeyword("l-opt")
    """ORCAKeyword: Geometry optimization with the L-BFGS optimizer in Cartesian coordinates."""
    L_OPTH = ORCAKeyword("l-opth")
    """ORCAKeyword: Optimize only hydrogen atoms with the L-BFGS optimizer."""
    OPTTS = ORCAKeyword("optts")
    """ORCAKeyword: optimize transition state."""
    QMMMOPT = ORCAKeyword("qmmmopt")
    """ORCAKeyword: Optimize the geometry with qmmm."""
    QMMMOPT_PDYNAMO = ORCAKeyword("qmmmopt/pdynamo")
    """ORCAKeyword: Optimize the geometry with qmmm."""
    RIGIDBODYOPT = ORCAKeyword("rigidbodyopt")
    """ORCAKeyword: Optimize fragments as rigid bodies."""
    CI_OPT = ORCAKeyword("ci-opt")
    """ORCAKeyword: Activates conical-intersection optimization."""
    MECP_OPT = ORCAKeyword("mecp-opt")
    """ORCAKeyword: MECP optimization."""
    SURFCROSSOPT = ORCAKeyword("surfcrossopt")
    """ORCAKeyword: Switches on the MECP optimization."""
