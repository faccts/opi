from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Miscellaneous",)


class Miscellaneous(SimpleKeywordBox):
    """Enum to store all simple keywords of type Miscellaneous."""

    ANGS = ORCAKeyword("angs")
    """ORCAKeyword: Cartesian coordinates in the input are given in Ångström (default)."""
    BOHRS = ORCAKeyword("bohrs")
    """ORCAKeyword: Cartesian coordinates in the input are given in Bohr."""
    CHEAPINTS = ORCAKeyword("cheapints")
    """ORCAKeyword: Use the cheap-integral feature in direct SCF calculations."""
    KEEPDENSITY = ORCAKeyword("keepdensity")
    """ORCAKeyword: Miscellaneous."""
    KEEPFOCK = ORCAKeyword("keepfock")
    """ORCAKeyword: Miscellaneous."""
    KEEPINTS = ORCAKeyword("keepints")
    """
    ORCAKeyword: Do not delete the integrals from disk after a calculation in conventional mode.
    """
    KEEPRESPDENSITY = ORCAKeyword("keeprespdensity")
    """ORCAKeyword: Miscellaneous."""
    KEEPTRANSDENSITY = ORCAKeyword("keeptransdensity")
    """ORCAKeyword: Keep the transition-density matrices on disk."""
    LIBINT = ORCAKeyword("libint")
    """ORCAKeyword: Libint for Integral generation."""
    MASS2016 = ORCAKeyword("mass2016")
    """
    ORCAKeyword: Use the latest (2016) atomic masses of the most abundant or most stable isotopes
    instead of atomic weights.
    """
    NOCHEAPINTS = ORCAKeyword("nocheapints")
    """ORCAKeyword: Turn off the cheap-integral feature in direct SCF calculations."""
    NOKEEPDENSITY = ORCAKeyword("nokeepdensity")
    """ORCAKeyword: Miscellaneous."""
    NOKEEPFOCK = ORCAKeyword("nokeepfock")
    """ORCAKeyword: Miscellaneous."""
    NOKEEPINTS = ORCAKeyword("nokeepints")
    """ORCAKeyword: Do not keep the integrals on disk (counterpart of ``KeepInts``)."""
    NOLIBINT = ORCAKeyword("nolibint")
    """ORCAKeyword: Do not use Libint for integral generation (counterpart of ``Libint``)."""
    NOREADINTS = ORCAKeyword("noreadints")
    """ORCAKeyword: Do not read the integrals from disk (counterpart of ``ReadInts``)."""
    NOSHARK = ORCAKeyword("noshark")
    """ORCAKeyword: Do not use SHARK for integral generation (counterpart of ``Shark``)."""
    NOSYM = ORCAKeyword("nosym")
    """ORCAKeyword: Symmetry keywords."""
    NOSYMMETRY = ORCAKeyword("nosymmetry")
    """ORCAKeyword: Symmetry keywords."""
    NOUSESHARK = ORCAKeyword("nouseshark")
    """ORCAKeyword: Deactivates SHARK."""
    NOUSESYM = ORCAKeyword("nousesym")
    """ORCAKeyword: Symmetry keywords."""
    NOUSESYMMETRY = ORCAKeyword("nousesymmetry")
    """ORCAKeyword: Symmetry keywords."""
    NOXCFUN = ORCAKeyword("noxcfun")
    """ORCAKeyword: do not use Xcfun library."""
    PREFERC2V = ORCAKeyword("preferc2v")
    """ORCAKeyword: Symmetry keywords."""
    PREFERD2 = ORCAKeyword("preferd2")
    """ORCAKeyword: Symmetry keywords."""
    READINTS = ORCAKeyword("readints")
    """
    ORCAKeyword: Read the existing integrals from a previous calculation in conventional mode (use
    together with ``%scf IntName "PreviousBaseName" end``).
    """
    RESCUE = ORCAKeyword("rescue")
    """ORCAKeyword: Try to rescue a calculation from an old orca version."""
    SCALEPC = ORCAKeyword("scalepc")
    """ORCAKeyword: Scale Pointcharges."""
    SHARK = ORCAKeyword("shark")
    """ORCAKeyword: Shark for integral generation."""
    USEC2V = ORCAKeyword("usec2v")
    """ORCAKeyword: Symmetry keywords."""
    USED2 = ORCAKeyword("used2")
    """ORCAKeyword: Symmetry keywords."""
    USESHARK = ORCAKeyword("useshark")
    """ORCAKeyword: Activates SHARK (default)."""
    USESYM = ORCAKeyword("usesym")
    """ORCAKeyword: Symmetry keywords."""
    USESYMMETRY = ORCAKeyword("usesymmetry")
    """ORCAKeyword: Symmetry keywords."""
    XCFUN = ORCAKeyword("xcfun")
    """ORCAKeyword: Use Xcfun library."""
    PAF = ORCAKeyword("paf")
    """ORCAKeyword: Bring molecule into its principle axis orientation."""
    ALLOWRHF = ORCAKeyword("allowrhf")
    """ORCAKeyword: Allow RHF/RKS calculations for open-shell systems."""
    NOALLOWRHF = ORCAKeyword("noallowrhf")
    """
    ORCAKeyword: Do not allow RHF/RKS calculations for open-shell systems (counterpart of
    ``AllowRHF``).
    """
    DOEQ = ORCAKeyword("doeq")
    """ORCAKeyword: Do Eq for nuclear charges."""
    NOEQ = ORCAKeyword("noeq")
    """ORCAKeyword: Do not Eq for nuclear charges."""
    BPOP = ORCAKeyword("bpop")
    """ORCAKeyword: Use Boltzmann weighting in multiple xyz job."""
    CDOUBLE = ORCAKeyword("cdouble")
    """ORCAKeyword: Use double storage in the matrix containers with data compression."""
    CFLOAT = ORCAKeyword("cfloat")
    """ORCAKeyword: Use float storage in the matrix containers with data compression."""
    DOUBLE = ORCAKeyword("double")
    """ORCAKeyword: Set storage format for numbers to double precision (default)."""
    FLOAT = ORCAKeyword("float")
    """
    ORCAKeyword: Set storage format for numbers to single precision (SCF, RI-MP2, CIS, CIS(D),
    MDCI).
    """
    UCDOUBLE = ORCAKeyword("ucdouble")
    """ORCAKeyword: Use double storage in the matrix containers without data compression."""
    UCFLOAT = ORCAKeyword("ucfloat")
    """ORCAKeyword: Use float storage in the matrix containers without data compression."""
