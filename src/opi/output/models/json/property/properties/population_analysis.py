from pydantic import StrictInt, StrictStr

from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import (
    StrictFiniteFloat,
    StrictMultiplicity,
    StrictNonNegativeInt,
    StrictPositiveInt,
)


class PopulationAnalysis(GetItem):
    """
    Has the Information about the different population analysis

    Attributes
    ----------
    natoms: StrictPositiveInt | None, default = None
        Numbers of atoms
    atno : list[list[StrictPositiveInt]] | None, default = None
        Atom-number according to the position in the periodic table
    method : StrictStr | None, default = None
        Underlying electronic structure method
    level : StrictStr | None, default = None
        Source of density e.g. linearized, un-relaxed, relaxed
    mult: StrictMultiplicity | None, default = None
        Multiplicity of the density, -1 if ORCA did not assign one (e.g. state-averaged densities)
    state : StrictInt | None, default = None
        Electronic state
    irrep : StrictInt | None, default = None
        Irreducible representation of the electronic state
    """

    natoms: StrictPositiveInt | None = None
    atno: list[list[StrictNonNegativeInt]] | None = None
    method: StrictStr | None = None
    level: StrictStr | None = None
    mult: StrictMultiplicity | None = None
    state: StrictInt | None = None
    irrep: StrictInt | None = None


class PopulationAnalysisWithAtomicCharges(PopulationAnalysis):
    """
    Class that extends `PopulationAnalysis` with atomic charges.

    Attributes
    ----------
    atomiccharges: list[list[StrictFiniteFloat]] | None, default = None
        Charges of the atoms according to the population analysis
    """

    atomiccharges: list[list[StrictFiniteFloat]] | None = None


class PopulationAnalysisWithAtomicSpin(PopulationAnalysisWithAtomicCharges):
    """
    Class that extends `PopulationAnalysisWithAtomicCharges` with atomic spin populations.

    Attributes
    ----------
    atomicspin: list[list[StrictFiniteFloat]] | None, default = None
        Spin populations of the atoms according to the population analysis
    """

    atomicspin: list[list[StrictFiniteFloat]] | None = None


class MullikenPopulationAnalysis(PopulationAnalysisWithAtomicSpin):
    """This class contains the information about the Mulliken population analysis
    Attributes
    ----------
    atomiccharges: list[list[StrictFiniteFloat]] | None, default = None
        Charges of the atoms according to the population analysis
    atomicspin: list[list[StrictFiniteFloat]] | None, default = None
        Spin populations of the atoms according to the population analysis
    """

    pass


class LoewdinPopulationAnalysis(PopulationAnalysisWithAtomicSpin):
    """This class contains the information about the Loewdin population analysis

    Attributes
    ----------
    atomiccharges: list[list[StrictFiniteFloat]] | None, default = None
        Charges of the atoms according to the population analysis
    atomicspin: list[list[StrictFiniteFloat]] | None, default = None
        Spin populations of the atoms according to the population analysis
    """

    pass


class ChelpgPopulationAnalysis(PopulationAnalysisWithAtomicCharges):
    """This class contains the information about the CHELPG population analysis

    Attributes
    ----------
    atomiccharges: list[list[StrictFiniteFloat]] | None, default = None
        Charges of the atoms according to the population analysis
    """

    pass
