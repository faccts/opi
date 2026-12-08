from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("OutputControl",)


class OutputControl(SimpleKeywordBox):
    """Enum to store all simple keywords of type OutputControl."""

    MINIPRINT = ORCAKeyword("miniprint")
    """ORCAKeyword: Activates print level mini."""
    SMALLPRINT = ORCAKeyword("smallprint")
    """ORCAKeyword: Activates print level small (default)."""
    NORMALPRINT = ORCAKeyword("normalprint")
    """ORCAKeyword: Activates print level normal."""
    LARGEPRINT = ORCAKeyword("largeprint")
    """ORCAKeyword: Activates print level large."""
    SCFSOLVERTIME = ORCAKeyword("scfsolvertime")
    """ORCAKeyword: OutputControl."""
    PRINTGAP = ORCAKeyword("printgap")
    """ORCAKeyword: Print the HOMO/LUMO gap in each SCF iteration."""
    PRINTMOS = ORCAKeyword("printmos")
    """ORCAKeyword: Print MO coefficients."""
    PRINTBASIS = ORCAKeyword("printbasis")
    """ORCAKeyword: Print the basis set in input format."""
    GRIDPRINT = ORCAKeyword("gridprint")
    """ORCAKeyword: Print grid information."""
    WRITEONLYINITIALPROPFILE = ORCAKeyword("writeonlyinitialpropfile")
    """ORCAKeyword: Only write property file for first geometry."""
    NOMOPRINT = ORCAKeyword("nomoprint")
    """ORCAKeyword: Suppress printing of the molecular orbitals."""
    NOPROPFILE = ORCAKeyword("nopropfile")
    """ORCAKeyword: Do not write to the property file."""
    NOPRINTMOS = ORCAKeyword("noprintmos")
    """ORCAKeyword: Suppress printing of MO coefficients."""
    POPDISP = ORCAKeyword("popdisp")
    """ORCAKeyword: Pairwise dispersion correction analysis."""
    PDBFILE = ORCAKeyword("pdbfile")
    """ORCAKeyword: Produce a PDB file."""
    XYZFILE = ORCAKeyword("xyzfile")
    """ORCAKeyword: Produce an XYZ coordinate file."""
