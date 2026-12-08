from opi.output.models.base.strict_types import StrictNonNegativeFloat
from opi.output.models.json.property.properties.population_analysis import (
    PopulationAnalysisWithAtomicSpin,
)


class HirshfeldPopulationAnalysis(PopulationAnalysisWithAtomicSpin):
    """
    Has the Information about the Hirshfeld population analysis

    Attributes
    ----------
    densa: StrictNonNegativeFiniteFloat | None, default = None
        Density of alpha electrons
    densb: StrictNonNegativeFiniteFloat | None, default = None
        Density of beta electrons
    atomicspin: list[list[StrictFiniteFloat]] | None, default = None
        Spin populations of the atoms
    """

    densa: StrictNonNegativeFloat | None = None
    densb: StrictNonNegativeFloat | None = None
