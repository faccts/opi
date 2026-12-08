from pydantic import StrictBool

from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import (
    StrictFiniteFloat,
    StrictNonNegativeFloat,
    StrictNonNegativeInt,
    StrictPositiveFloat,
)


class ThermochemistryEnergy(GetItem):
    """
    This class contains information about the thermochemistry and energies calculated in the calculation

    Attributes
    ----------
    temperature: StrictNonNegativeFloat | None, default = None
        The temperature simulated in the calculation
    pressure: StrictNonNegativeFloat | None, default = None
       The pressure simulated in the calculation
    totalmass: StrictPositiveFloat | None, default = None
       The total mass of the molecule(s)
    spindegeneracy: StrictNonNegativeInt | None, default = None
        Degeneracy of the spin
    elenergy: StrictFiniteFloat | None, default = None
        Electron energy
    transenergy: StrictFiniteFloat | None, default = None
        Energy of the transition
    rotenergy: StrictFiniteFloat | None, default = None
        Energy of the rotation
    vibenergy: StrictFiniteFloat | None, default = None
        Energy of the vibration
    freqscalingfactor: StrictPositiveFloat | None, default = None
        Scaling factor of the frequencies
    freq: list[list[StrictFiniteFloat]] | None, default = None
        list of all frequencies
    zpe: StrictNonNegativeFloat | None, default = None
        Zero point energy
    innerenergyu: StrictFiniteFloat | None, default = None
        Inner Energy of the system
    enthalpyh: StrictFiniteFloat | None, default = None
        Enthalpy of the system
    qel: StrictFiniteFloat | None, default = None
        Electronic entropy contribution T*S_el in Eh
    qrot: StrictNonNegativeFloat | None, default = None
        Rotational entropy contribution T*S_rot in Eh
    qvib: StrictNonNegativeFloat | None, default = None
        Vibrational entropy contribution T*S_vib in Eh
    entropys: StrictFiniteFloat | None, default = None
        Total entropy term T*S of the system in Eh
    freeenergyg: StrictFiniteFloat | None, default = None
        Gibbs (free) energy of the system
    islinear: StrictBool | None, default = None
        Is the molecular linear (true), else false
    qtrans: StrictFiniteFloat | None, default = None
        Translational entropy contribution T*S_trans in Eh
    """

    temperature: StrictNonNegativeFloat | None = None
    pressure: StrictNonNegativeFloat | None = None
    totalmass: StrictPositiveFloat | None = None
    spindegeneracy: StrictNonNegativeInt | None = None
    elenergy: StrictFiniteFloat | None = None
    transenergy: StrictFiniteFloat | None = None
    rotenergy: StrictFiniteFloat | None = None
    vibenergy: StrictFiniteFloat | None = None
    numoffreqs: StrictNonNegativeInt | None = None
    freqscalingfactor: StrictPositiveFloat | None = None
    freq: list[list[StrictFiniteFloat]] | None = None
    zpe: StrictNonNegativeFloat | None = None
    innerenergyu: StrictFiniteFloat | None = None
    enthalpyh: StrictFiniteFloat | None = None
    qel: StrictFiniteFloat | None = None
    qrot: StrictNonNegativeFloat | None = None
    qvib: StrictNonNegativeFloat | None = None
    entropys: StrictFiniteFloat | None = None
    freeenergyg: StrictFiniteFloat | None = None
    islinear: StrictBool | None = None
    qtrans: StrictFiniteFloat | None = None
