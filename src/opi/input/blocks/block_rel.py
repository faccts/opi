from typing import Any, Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import NumList

__all__ = ("BlockRel",)


class BlockRel(BlockABC):
    """
    Class to model %rel block in ORCA.

    Controls the relativistic treatment, including scalar relativistic Hamiltonians and
    spin-orbit coupling operators.
    """

    _name: str = "rel"
    method: Literal["dkh", "zora", "iora", "ioramm", "x2c"] | None = None
    """
    Scalar relativistic Hamiltonian. Options are ``dkh`` – DKH; ``zora`` – ZORA; ``iora`` – IORA;
    ``ioramm`` – IORA with van Wuellens modified metric; ``x2c`` – X2C.
    """
    fpfwtrafo: bool | None = None
    """
    Kind of Foldy-Wouthuysen transformation used for EPR with DKH. ``true`` – fpFW; ``false`` –
    fπFW.
    """
    finitenuc: bool | None = None
    """Whether to use the finite nucleus model for DKH or X2C (default ``false``)."""
    modeldens: Literal["rhohf", "rhodkh", "rhozora"] | None = None
    """
    Defines the type of fitted atomic density that enters the Coulomb potential part of the model
    potential (has no effect when using DKH). Options: ``rhodkh``: Use DKH4 model densities
    (default); ``rhozora``: Use ZORA model densities; ``rhohf``: Use Hartree-Fock model densities.
    """
    mode: int | None = None
    order: int | None = None
    """Set order of DKH Hamiltonian (1 or 2, default ``2``)."""
    modelpot: NumList | Literal["ven", "vc", "vxa", "vlda", "vpc"] | None = None
    """
    Flags ``<VeN>, <VC>, <VXa>, <VLDA>, <VPC>`` for the model potential (1 – included, 0 – not
    included; default ``1,1,1,1,0``). ``<VeN>`` – nuclear attraction; ``<VC>`` – Coulomb (ZORA/IORA
    only); ``<VXa>`` – Xalpha (ZORA/IORA only); ``<VLDA>`` – VWN-5 correlation (ZORA/IORA only);
    ``<VPC>`` – point charges (X2C only).
    """
    picturechange: int | None = None
    """
    Picture change for properties (determined automatically by default). Options are ``0`` – No
    picture change; ``1`` – Include picture change for properties; ``2`` – For DKH use second-order
    DKH transformation, for X2C include the response of the unitary decoupling transformation.
    """
    socopt: int | None = None
    onecenter: bool | None = None
    """
    If true, use the one-center approximation. Results in an approximate treatment of relativistic
    effects but enables geometry optimizations with all methods and potentials. In addition one gets
    no gauge noninvariance errors in ZORA or IORA.
    """
    xalpha: float | None = None
    """Value for the Xalpha potential (default ``0.7``). Has effect only if VXa is included."""
    dkh1cautoaux: bool | None = None
    lightatomthresh: int | None = None
    """
    Highest atomic number treated as non-relativistic in the DLU approximation (default ``0``).
    """
    dlu: bool | None = None
    """If true, use the DLU approximation for X2C (mutually exclusive with ``OneCenter``)."""
    storagelevel: int | None = None
    """
    X2C intermediate storage level. Options are ``0`` – do not store anything (not always
    available); ``1`` – Store integral derivatives; ``2`` – ``1`` + derivatives of R and X (default,
    minimum for DLU); ``3`` – ``2`` + derivatives of L; ``4`` – ``3`` + derivatives of S̃; ``5`` –
    ``4`` + derivatives of D and M.
    """
    socenergy: bool | None = None
    scalezora: bool | None = None
    """Whether to scale the orbital energies (single points only)."""
    printlevel: int | None = None
    """
    How much relativistics-related output to print (0-4, default ``1``). Alias for ``%output
    Print[P_Rel]``.
    """
    c: float | None = None
    """
    Specify speed of light used (in a.u., default ``137.0359895``). Synonyms – ``VELIT``,
    ``Velocity``.
    """
    eps: float | None = None
    soctype: int | None = None
    """
    Spin-orbit coupling operator. Options are ``0`` – none; ``1`` – effective nuclear charge; ``2``
    – deprecated; ``3`` – mean-field/effective potential (default); ``4`` – deprecated.
    """
    socmaxcenter: (
        int
        | Literal["somf(1x)", "ri-somf(1x)", "veff-soc", "veff(-2x)-soc", "amfi", "amfi-a"]
        | None
    ) = None
    """
    Max. number of centers to include in the SOC integrals (not fully consistently implemented yet;
    better leave equal to ``4``).
    """
    socprintlevel: int | None = None
    socoff: int | NumList | None = None
    """
    Atoms for which the SOC contributions are neglected, e.g. ``0,5``. This makes sense if the SOC
    operator has only one-center contributions (e.g. effective nuclear charge).
    """
    socflags: NumList | None = None
    """
    Four flags for the construction of the SOC potential (operative only for ``SOCType 3``, default
    ``1,4,3,0``, or ``1,3,3,0`` if RI is applied and AuxJ is available, e.g. with ``!RIJCOSX`` or
    ``!RIJONX``). Flag 1 (1-electron terms): ``0``: not included; ``1``:
    included. Flag 2 (Coulomb terms): ``0``: not included; ``1``: fully numeric; ``2``:
    seminumeric; ``3``: RI approximation; ``4``: exact. Flag 3 (exchange terms): ``0``: not
    included; ``1``: local X-alpha exchange (parameter set via ``Xalpha``); ``2``: same as 1 but
    with sign reversed; ``3``: one-center exact integrals including the spin-other orbit
    interaction; ``4``: all exchange terms full analytic (expensive). Flag 4 (DFT local
    correlation): ``0``: not included; ``1``: included (VWN5).
    """
    zeff: NumList | None = None

    @field_validator("socflags", "zeff", "modelpot", "socoff", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: Any) -> Any:
        """
        Parameters
        ----------
        inp : Any
            Lists are converted to `NumList`, everything else is passed on.
        """
        if isinstance(inp, list):
            return NumList(inp)
        else:
            return inp
