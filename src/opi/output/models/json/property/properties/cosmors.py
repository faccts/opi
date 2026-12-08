from pydantic import StrictBool

from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import (
    StrictFiniteFloat,
    StrictPositiveFloat,
)


class CosmoRs(GetItem):
    """
    This class contains the parameters and energies of an openCOSMO-RS calculation

    Attributes
    ----------
    doorbs: StrictBool | None, default = None
        Whether orbitals are used
    aeff: StrictFiniteFloat | None, default = None
        Effective contact area
    lnalpha: StrictFiniteFloat | None, default = None
        Misfit energy parameter (ln alpha)
    lnchb: StrictFiniteFloat | None, default = None
        Hydrogen bond energy parameter (ln c_HB)
    chbt: StrictFiniteFloat | None, default = None
        Temperature dependence parameter of the hydrogen bond energy
    sigmahb: StrictFiniteFloat | None, default = None
        Hydrogen bond threshold for the screening charge density
    rav: StrictFiniteFloat | None, default = None
        Averaging radius of the screening charge density
    fcorr: StrictFiniteFloat | None, default = None
        Correlation factor of the misfit energy
    ravcorr: StrictFiniteFloat | None, default = None
        Averaging radius for the correlation term
    astd: StrictFiniteFloat | None, default = None
        Standard area
    zcoord: StrictFiniteFloat | None, default = None
        Coordination number
    dgeta: StrictFiniteFloat | None, default = None
        Parameter eta of the free energy of solvation
    dgring: StrictFiniteFloat | None, default = None
        Ring correction parameter of the free energy of solvation
    temp: StrictPositiveFloat | None, default = None
        Temperature in K
    energy_vac: StrictFiniteFloat | None, default = None
        Energy of the solute in vacuum in Eh
    energy_cpcmsolute: StrictFiniteFloat | None, default = None
        CPCM energy of the solute in Eh
    energy_cpcmsolvent: StrictFiniteFloat | None, default = None
        CPCM energy of the solvent in Eh
    sigma_profile_printing: StrictBool | None, default = None
        Whether the sigma profiles are printed
    sigmapbinsize: StrictFiniteFloat | None, default = None
        Bin size of the sigma profiles
    sigmaplim: StrictFiniteFloat | None, default = None
        Limit of the sigma profiles
    sigmapmin: StrictFiniteFloat | None, default = None
        Lower bound of the sigma profiles
    sigmapmax: StrictFiniteFloat | None, default = None
        Upper bound of the sigma profiles
    hbthresh: StrictFiniteFloat | None, default = None
        Hydrogen bond threshold of the sigma profiles
    sigma_profile_solute: list[list[StrictFiniteFloat]] | None, default = None
        Sigma profile of the solute
    sigma_profile_solvent: list[list[StrictFiniteFloat]] | None, default = None
        Sigma profile of the solvent
    """

    doorbs: StrictBool | None = None
    aeff: StrictFiniteFloat | None = None
    lnalpha: StrictFiniteFloat | None = None
    lnchb: StrictFiniteFloat | None = None
    chbt: StrictFiniteFloat | None = None
    sigmahb: StrictFiniteFloat | None = None
    rav: StrictFiniteFloat | None = None
    fcorr: StrictFiniteFloat | None = None
    ravcorr: StrictFiniteFloat | None = None
    astd: StrictFiniteFloat | None = None
    zcoord: StrictFiniteFloat | None = None
    dgeta: StrictFiniteFloat | None = None
    dgring: StrictFiniteFloat | None = None
    temp: StrictPositiveFloat | None = None
    energy_vac: StrictFiniteFloat | None = None
    energy_cpcmsolute: StrictFiniteFloat | None = None
    energy_cpcmsolvent: StrictFiniteFloat | None = None
    sigma_profile_printing: StrictBool | None = None
    sigmapbinsize: StrictFiniteFloat | None = None
    sigmaplim: StrictFiniteFloat | None = None
    sigmapmin: StrictFiniteFloat | None = None
    sigmapmax: StrictFiniteFloat | None = None
    hbthresh: StrictFiniteFloat | None = None
    sigma_profile_solute: list[list[StrictFiniteFloat]] | None = None
    sigma_profile_solvent: list[list[StrictFiniteFloat]] | None = None
