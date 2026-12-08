from pydantic import StrictBool

from opi.output.models.base.strict_types import (
    StrictFiniteFloat,
    StrictNonNegativeFloat,
    StrictPositiveFloat,
    StrictPositiveInt,
)
from opi.output.models.json.property.properties.population_analysis import (
    PopulationAnalysisWithAtomicSpin,
)


class MbisPopulationAnalysis(PopulationAnalysisWithAtomicSpin):
    """This class contains the information about the MIBS population analysis

    Attributes
    ----------
    thresh: StrictPositiveFloat | None, default = None
        Threshold for printing orbitals
    niter: StrictPositiveInt | None, default = None
        Number of iterations
    largeprint: StrictBool | None, default = None
        Has "Largeprint" been used
    densa: StrictPositiveFloat | None, default = None
        Integrated alpha density
    densb: StrictPositiveFloat | None, default = None
        Integrated beta density
    atomicspin: list[list[StrictFiniteFloat]] | None, default = None
        Spin populations of the atoms
    npopval: list[list[NonNegativeFloat]] | None, default = None
        Population value of each atom
    sigmaval: list[list[StrictFloat]] | None, default = None
        list of sigma value of the atoms
    atomicdipole: list[list[StrictFiniteFloat]] | None, default = None
        Atomic dipoles (NAtoms x 3)
    atomicquadrupole: list[list[StrictFiniteFloat]] | None, default = None
        Atomic quadrupoles
    atomicoctupole: list[list[StrictFiniteFloat]] | None, default = None
        Atomic octupoles
    thirdradialmoment: list[list[StrictFiniteFloat]] | None, default = None
        Third radial moment of each atom
    """

    thresh: StrictPositiveFloat | None = None
    niter: StrictPositiveInt | None = None
    largeprint: StrictBool | None = None
    densa: StrictPositiveFloat | None = None
    densb: StrictPositiveFloat | None = None
    npopval: list[list[StrictNonNegativeFloat]] | None = None
    sigmaval: list[list[StrictFiniteFloat]] | None = None
    atomicdipole: list[list[StrictFiniteFloat]] | None = None
    atomicquadrupole: list[list[StrictFiniteFloat]] | None = None
    atomicoctupole: list[list[StrictFiniteFloat]] | None = None
    thirdradialmoment: list[list[StrictFiniteFloat]] | None = None
