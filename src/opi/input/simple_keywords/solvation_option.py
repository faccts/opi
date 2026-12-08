from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("SolvationOption",)


class SolvationOption(SimpleKeywordBox):
    """
    Options that modify an implicit solvation model from ``SolvationModel``, e.g.
    ``SolvationModel.SMD(Solvent.WATER)`` together with ``SolvationOption.SMD18``.
    """

    DRACO = ORCAKeyword("draco")
    """
    ORCAKeyword: Dynamic, charge-dependent scaling of the solvation radii (DRACO), e.g. together with
    ``CPCM(solvent)`` or ``SMD(solvent)``.
    """
    ECRISM = ORCAKeyword("ecrism")
    """ORCAKeyword: Use the EC-RISM solvation model."""
    SMD18 = ORCAKeyword("smd18")
    """
    ORCAKeyword: Refined SMD18 model with different radii for bromine and iodine, together with
    ``SMD(solvent)``.
    """
