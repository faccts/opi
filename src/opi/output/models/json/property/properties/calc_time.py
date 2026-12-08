from typing import Any

from pydantic import field_validator

from opi.output.models.base.get_item import GetItem
from opi.output.models.base.strict_types import (
    StrictNonNegativeFloat,
)


class Timings(GetItem):
    """
    Base class for timings, which clamps negative timings to zero.
    """

    @field_validator("*", mode="before")
    @classmethod
    def _clamp_negative_timings(cls, value: Any) -> Any:
        """
        Clamp negative timings to zero.

        ORCA can report slightly negative timings due to timer resolution, which would
        otherwise fail the non-negative validation of the fields.
        """
        if isinstance(value, float) and value < 0:
            return 0.0
        return value


class CalculationTiming(Timings):
    """
    Has the Information about the calculation Timing

    Attributes
    ----------
    gtoint: StrictNonNegativeFloat | None, default = None
        Time of integral generation
    stoint: StrictNonNegativeFloat | None, default = None
        Time spent in STOINT
    scf: StrictNonNegativeFloat | None, default = None
        Time of solving the SCF
    scfgrad: StrictNonNegativeFloat | None, default = None
        Time of gradient calculation
    gstep: StrictNonNegativeFloat | None, default = None
        Time of geometry steps
    plot: StrictNonNegativeFloat | None, default = None
        Time spent in PLOT
    mom: StrictNonNegativeFloat | None, default = None
        Time spent in MOM
    mp2: StrictNonNegativeFloat | None, default = None
        Time spent in MP2
    cpscf: StrictNonNegativeFloat | None, default = None
        Time spent in CPSCF
    loc: StrictNonNegativeFloat | None, default = None
        Time spent in LOC
    cis: StrictNonNegativeFloat | None, default = None
        Time spent in CIS
    mrci: StrictNonNegativeFloat | None, default = None
        Time spent in MRCI
    rel: StrictNonNegativeFloat | None, default = None
        Time spent in REL
    soc: StrictNonNegativeFloat | None, default = None
        Time spent in SOC
    eprnmr: StrictNonNegativeFloat | None, default = None
        Time spent in EPRNMR
    casscf: StrictNonNegativeFloat | None, default = None
        Time spent in CASSCF
    mdci: StrictNonNegativeFloat | None, default = None
        Time spent in the MDCI module
    chelpg: StrictNonNegativeFloat | None, default = None
        Time spent in CHELPG
    rocis: StrictNonNegativeFloat | None, default = None
        Time spent in ROCIS
    mrcc: StrictNonNegativeFloat | None, default = None
        Time spent in MRCC
    fci: StrictNonNegativeFloat | None, default = None
        Time spent in FCI
    md: StrictNonNegativeFloat | None, default = None
        Time spent in MD
    freq: StrictNonNegativeFloat | None, default = None
        Time spent in FREQ
    freq_num: StrictNonNegativeFloat | None, default = None
        Time spent in FREQ_NUM
    compound: StrictNonNegativeFloat | None, default = None
        Time spent in COMPOUND
    cipsi: StrictNonNegativeFloat | None, default = None
        Time spent in CIPSI
    autoci: StrictNonNegativeFloat | None, default = None
        Time spent in AUTOCI
    esd: StrictNonNegativeFloat | None, default = None
        Time spent in ESD
    dlpnocc: StrictNonNegativeFloat | None, default = None
        Time spent in DLPNOCC
    mcrpa: StrictNonNegativeFloat | None, default = None
        Time spent in MCRPA
    neb: StrictNonNegativeFloat | None, default = None
        Time spent in NEB
    confsc: StrictNonNegativeFloat | None, default = None
        Time spent in CONFSC
    anmr: StrictNonNegativeFloat | None, default = None
        Time spent in ANMR
    mm: StrictNonNegativeFloat | None, default = None
        Time spent in MM
    mmgrad: StrictNonNegativeFloat | None, default = None
        Time spent in MMGRAD
    xtb: StrictNonNegativeFloat | None, default = None
        Time spent in XTB
    xtbgrad: StrictNonNegativeFloat | None, default = None
        Time spent in XTBGRAD
    lft: StrictNonNegativeFloat | None, default = None
        Time spent in LFT
    ext: StrictNonNegativeFloat | None, default = None
        Time spent in EXT
    ext_hess: StrictNonNegativeFloat | None, default = None
        Time spent in EXT_HESS
    oniom_s: StrictNonNegativeFloat | None, default = None
        Time spent in ONIOM_S
    oniom_m: StrictNonNegativeFloat | None, default = None
        Time spent in ONIOM_M
    oniom_l: StrictNonNegativeFloat | None, default = None
        Time spent in ONIOM_L
    propint: StrictNonNegativeFloat | None, default = None
        Time to evaluate property integrals
    response: StrictNonNegativeFloat | None, default = None
        Time spent in RESPONSE
    prop: StrictNonNegativeFloat | None, default = None
        Time of property generation
    casresp: StrictNonNegativeFloat | None, default = None
        Time spent in CASRESP
    mp2resp: StrictNonNegativeFloat | None, default = None
        Time spent in MP2RESP
    cosmors: StrictNonNegativeFloat | None, default = None
        Time spent in COSMORS
    autociresp: StrictNonNegativeFloat | None, default = None
        Time spent in AUTOCIRESP
    goat: StrictNonNegativeFloat | None, default = None
        Time spent in GOAT
    cisresp: StrictNonNegativeFloat | None, default = None
        Time spent in CISRESP
    eda: StrictNonNegativeFloat | None, default = None
        Time spent in EDA
    autoas: StrictNonNegativeFloat | None, default = None
        Time spent in AUTOAS
    sum: StrictNonNegativeFloat | None, default = None
        Total time of the calculation
    """

    gtoint: StrictNonNegativeFloat | None = None
    stoint: StrictNonNegativeFloat | None = None
    scf: StrictNonNegativeFloat | None = None
    scfgrad: StrictNonNegativeFloat | None = None
    gstep: StrictNonNegativeFloat | None = None
    plot: StrictNonNegativeFloat | None = None
    mom: StrictNonNegativeFloat | None = None
    mp2: StrictNonNegativeFloat | None = None
    cpscf: StrictNonNegativeFloat | None = None
    loc: StrictNonNegativeFloat | None = None
    cis: StrictNonNegativeFloat | None = None
    mrci: StrictNonNegativeFloat | None = None
    rel: StrictNonNegativeFloat | None = None
    soc: StrictNonNegativeFloat | None = None
    eprnmr: StrictNonNegativeFloat | None = None
    casscf: StrictNonNegativeFloat | None = None
    mdci: StrictNonNegativeFloat | None = None
    chelpg: StrictNonNegativeFloat | None = None
    rocis: StrictNonNegativeFloat | None = None
    mrcc: StrictNonNegativeFloat | None = None
    fci: StrictNonNegativeFloat | None = None
    md: StrictNonNegativeFloat | None = None
    freq: StrictNonNegativeFloat | None = None
    freq_num: StrictNonNegativeFloat | None = None
    compound: StrictNonNegativeFloat | None = None
    cipsi: StrictNonNegativeFloat | None = None
    autoci: StrictNonNegativeFloat | None = None
    esd: StrictNonNegativeFloat | None = None
    dlpnocc: StrictNonNegativeFloat | None = None
    mcrpa: StrictNonNegativeFloat | None = None
    neb: StrictNonNegativeFloat | None = None
    confsc: StrictNonNegativeFloat | None = None
    anmr: StrictNonNegativeFloat | None = None
    mm: StrictNonNegativeFloat | None = None
    mmgrad: StrictNonNegativeFloat | None = None
    xtb: StrictNonNegativeFloat | None = None
    xtbgrad: StrictNonNegativeFloat | None = None
    lft: StrictNonNegativeFloat | None = None
    ext: StrictNonNegativeFloat | None = None
    ext_hess: StrictNonNegativeFloat | None = None
    oniom_s: StrictNonNegativeFloat | None = None
    oniom_m: StrictNonNegativeFloat | None = None
    oniom_l: StrictNonNegativeFloat | None = None
    propint: StrictNonNegativeFloat | None = None
    response: StrictNonNegativeFloat | None = None
    prop: StrictNonNegativeFloat | None = None
    casresp: StrictNonNegativeFloat | None = None
    mp2resp: StrictNonNegativeFloat | None = None
    cosmors: StrictNonNegativeFloat | None = None
    autociresp: StrictNonNegativeFloat | None = None
    goat: StrictNonNegativeFloat | None = None
    cisresp: StrictNonNegativeFloat | None = None
    eda: StrictNonNegativeFloat | None = None
    autoas: StrictNonNegativeFloat | None = None
    sum: StrictNonNegativeFloat | None = None
