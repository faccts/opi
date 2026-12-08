from opi.output.models.base.strict_types import (
    StrictNonNegativeFloat,
    StrictNonNegativeInt,
)
from opi.output.models.json.property.properties.calc_time import Timings


class ScfTimings(Timings):
    """
    This class contains the timings of the individual steps of an SCF calculation

    Attributes
    ----------
    nscfiterations: StrictNonNegativeInt | None, default = None
        Number of SCF iterations
    total: StrictNonNegativeFloat | None, default = None
        Total time of the SCF
    prep: StrictNonNegativeFloat | None, default = None
        Time spent in PREP
    guess: StrictNonNegativeFloat | None, default = None
        Time spent in GUESS
    fock: StrictNonNegativeFloat | None, default = None
        Time spent in FOCK
    dens: StrictNonNegativeFloat | None, default = None
        Time spent in DENS
    diag: StrictNonNegativeFloat | None, default = None
        Time spent in DIAG
    etot: StrictNonNegativeFloat | None, default = None
        Time spent in ETOT
    pop: StrictNonNegativeFloat | None, default = None
        Time spent in POP
    trafo: StrictNonNegativeFloat | None, default = None
        Time spent in TRAFO
    ortho: StrictNonNegativeFloat | None, default = None
        Time spent in ORTHO
    diis: StrictNonNegativeFloat | None, default = None
        Time spent in DIIS
    soscf: StrictNonNegativeFloat | None, default = None
        Time spent in SOSCF
    nr: StrictNonNegativeFloat | None, default = None
        Time spent in NR
    smartscf_diis: StrictNonNegativeFloat | None, default = None
        Time spent in SMARTSCF_DIIS
    smartscf_bfgs: StrictNonNegativeFloat | None, default = None
        Time spent in SMARTSCF_BFGS
    smartscf_orbup: StrictNonNegativeFloat | None, default = None
        Time spent in SMARTSCF_ORBUP
    smartscf_so_guess: StrictNonNegativeFloat | None, default = None
        Time spent in SMARTSCF_SO_GUESS
    smartscf_ah: StrictNonNegativeFloat | None, default = None
        Time spent in SMARTSCF_AH
    smartscf_nr: StrictNonNegativeFloat | None, default = None
        Time spent in SMARTSCF_NR
    smartscf_infrastructure: StrictNonNegativeFloat | None, default = None
        Time spent in SMARTSCF_INFRASTRUCTURE
    j: StrictNonNegativeFloat | None, default = None
        Time spent in J
    x: StrictNonNegativeFloat | None, default = None
        Time spent in X
    xc: StrictNonNegativeFloat | None, default = None
        Time spent in XC
    grid: StrictNonNegativeFloat | None, default = None
        Time spent in GRID
    nonloc_dft: StrictNonNegativeFloat | None, default = None
        Time spent in NONLOC_DFT
    fsymmetr: StrictNonNegativeFloat | None, default = None
        Time spent in FSYMMETR
    psymmetr: StrictNonNegativeFloat | None, default = None
        Time spent in PSYMMETR
    fockstart: StrictNonNegativeFloat | None, default = None
        Time spent in FOCKSTART
    solv: StrictNonNegativeFloat | None, default = None
        Time spent in SOLV
    solv_init: StrictNonNegativeFloat | None, default = None
        Time spent in SOLV_INIT
    solv_final: StrictNonNegativeFloat | None, default = None
        Time spent in SOLV_FINAL
    int_prep: StrictNonNegativeFloat | None, default = None
        Time spent in INT_PREP
    int_prescreen: StrictNonNegativeFloat | None, default = None
        Time spent in INT_PRESCREEN
    int_bf: StrictNonNegativeFloat | None, default = None
        Time spent in INT_BF
    int_dens: StrictNonNegativeFloat | None, default = None
        Time spent in INT_DENS
    int_densio: StrictNonNegativeFloat | None, default = None
        Time spent in INT_DENSIO
    int_func: StrictNonNegativeFloat | None, default = None
        Time spent in INT_FUNC
    int_pot: StrictNonNegativeFloat | None, default = None
        Time spent in INT_POT
    int_potio: StrictNonNegativeFloat | None, default = None
        Time spent in INT_POTIO
    int_sum: StrictNonNegativeFloat | None, default = None
        Time spent in INT_SUM
    int_skala: StrictNonNegativeFloat | None, default = None
        Time spent in INT_SKALA
    splitrij: StrictNonNegativeFloat | None, default = None
        Time spent in SPLITRIJ
    cosx: StrictNonNegativeFloat | None, default = None
        Time spent in COSX
    cosx1c: StrictNonNegativeFloat | None, default = None
        Time spent in COSX1C
    rijk: StrictNonNegativeFloat | None, default = None
        Time spent in RIJK
    stabana: StrictNonNegativeFloat | None, default = None
        Time spent in STABANA
    dfet: StrictNonNegativeFloat | None, default = None
        Time spent in DFET
    adft_guess: StrictNonNegativeFloat | None, default = None
        Time spent in ADFT_GUESS
    adft_jdens: StrictNonNegativeFloat | None, default = None
        Time spent in ADFT_JDENS
    adft_jmat: StrictNonNegativeFloat | None, default = None
        Time spent in ADFT_JMAT
    adft_xdens: StrictNonNegativeFloat | None, default = None
        Time spent in ADFT_XDENS
    adft_xmat: StrictNonNegativeFloat | None, default = None
        Time spent in ADFT_XMAT
    adft_tmat: StrictNonNegativeFloat | None, default = None
        Time spent in ADFT_TMAT
    adft_eqnsolv: StrictNonNegativeFloat | None, default = None
        Time spent in ADFT_EQNSOLV
    ecrism: StrictNonNegativeFloat | None, default = None
        Time spent in ECRISM
    ecrism_qesp: StrictNonNegativeFloat | None, default = None
        Time spent in ECRISM_QESP
    ecrism_tool: StrictNonNegativeFloat | None, default = None
        Time spent in ECRISM_TOOL
    ecrism_fock: StrictNonNegativeFloat | None, default = None
        Time spent in ECRISM_FOCK
    frozcore: StrictNonNegativeFloat | None, default = None
        Time spent in FROZCORE
    """

    nscfiterations: StrictNonNegativeInt | None = None
    total: StrictNonNegativeFloat | None = None
    prep: StrictNonNegativeFloat | None = None
    guess: StrictNonNegativeFloat | None = None
    fock: StrictNonNegativeFloat | None = None
    dens: StrictNonNegativeFloat | None = None
    diag: StrictNonNegativeFloat | None = None
    etot: StrictNonNegativeFloat | None = None
    pop: StrictNonNegativeFloat | None = None
    trafo: StrictNonNegativeFloat | None = None
    ortho: StrictNonNegativeFloat | None = None
    diis: StrictNonNegativeFloat | None = None
    soscf: StrictNonNegativeFloat | None = None
    nr: StrictNonNegativeFloat | None = None
    smartscf_diis: StrictNonNegativeFloat | None = None
    smartscf_bfgs: StrictNonNegativeFloat | None = None
    smartscf_orbup: StrictNonNegativeFloat | None = None
    smartscf_so_guess: StrictNonNegativeFloat | None = None
    smartscf_ah: StrictNonNegativeFloat | None = None
    smartscf_nr: StrictNonNegativeFloat | None = None
    smartscf_infrastructure: StrictNonNegativeFloat | None = None
    j: StrictNonNegativeFloat | None = None
    x: StrictNonNegativeFloat | None = None
    xc: StrictNonNegativeFloat | None = None
    grid: StrictNonNegativeFloat | None = None
    nonloc_dft: StrictNonNegativeFloat | None = None
    fsymmetr: StrictNonNegativeFloat | None = None
    psymmetr: StrictNonNegativeFloat | None = None
    fockstart: StrictNonNegativeFloat | None = None
    solv: StrictNonNegativeFloat | None = None
    solv_init: StrictNonNegativeFloat | None = None
    solv_final: StrictNonNegativeFloat | None = None
    int_prep: StrictNonNegativeFloat | None = None
    int_prescreen: StrictNonNegativeFloat | None = None
    int_bf: StrictNonNegativeFloat | None = None
    int_dens: StrictNonNegativeFloat | None = None
    int_densio: StrictNonNegativeFloat | None = None
    int_func: StrictNonNegativeFloat | None = None
    int_pot: StrictNonNegativeFloat | None = None
    int_potio: StrictNonNegativeFloat | None = None
    int_sum: StrictNonNegativeFloat | None = None
    int_skala: StrictNonNegativeFloat | None = None
    splitrij: StrictNonNegativeFloat | None = None
    cosx: StrictNonNegativeFloat | None = None
    cosx1c: StrictNonNegativeFloat | None = None
    rijk: StrictNonNegativeFloat | None = None
    stabana: StrictNonNegativeFloat | None = None
    dfet: StrictNonNegativeFloat | None = None
    adft_guess: StrictNonNegativeFloat | None = None
    adft_jdens: StrictNonNegativeFloat | None = None
    adft_jmat: StrictNonNegativeFloat | None = None
    adft_xdens: StrictNonNegativeFloat | None = None
    adft_xmat: StrictNonNegativeFloat | None = None
    adft_tmat: StrictNonNegativeFloat | None = None
    adft_eqnsolv: StrictNonNegativeFloat | None = None
    ecrism: StrictNonNegativeFloat | None = None
    ecrism_qesp: StrictNonNegativeFloat | None = None
    ecrism_tool: StrictNonNegativeFloat | None = None
    ecrism_fock: StrictNonNegativeFloat | None = None
    frozcore: StrictNonNegativeFloat | None = None
