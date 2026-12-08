from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Scf",)


class ScfThreshold(SimpleKeywordBox):
    SLOPPYSCF = ORCAKeyword("sloppyscf", alias="sloppy")
    """ORCAKeyword: Select compound convergence thresholds."""
    LOOSESCF = ORCAKeyword("loosescf", alias="loose")
    """ORCAKeyword: Select compound convergence thresholds."""
    NORMALSCF = ORCAKeyword("normalscf", alias="normal")
    """ORCAKeyword: Select compound convergence thresholds."""
    STRONGSCF = ORCAKeyword("strongscf", alias="strong")
    """ORCAKeyword: Select compound convergence thresholds."""
    TIGHTSCF = ORCAKeyword("tightscf", alias="tight")
    """ORCAKeyword: Select compound convergence thresholds."""
    VERYTIGHTSCF = ORCAKeyword("verytightscf", alias="verytight")
    """ORCAKeyword: Select compound convergence thresholds."""
    EXTREMESCF = ORCAKeyword("extremescf", alias="extreme")
    """ORCAKeyword: Select compound convergence thresholds."""
    EXTRATIGHTSCF = ORCAKeyword("extratightscf")
    """ORCAKeyword: Select compound convergence thresholds."""
    SCFCONV6 = ORCAKeyword("scfconv6")
    """ORCAKeyword: SCF convergence threshold settings."""
    SCFCONV7 = ORCAKeyword("scfconv7")
    """ORCAKeyword: SCF convergence threshold settings."""
    SCFCONV8 = ORCAKeyword("scfconv8")
    """ORCAKeyword: SCF convergence threshold settings."""
    SCFCONV9 = ORCAKeyword("scfconv9")
    """ORCAKeyword: SCF convergence threshold settings."""
    SCFCONV10 = ORCAKeyword("scfconv10")
    """ORCAKeyword: SCF convergence threshold settings."""
    SCFCONV11 = ORCAKeyword("scfconv11")
    """ORCAKeyword: SCF convergence threshold settings."""
    SCFCONV12 = ORCAKeyword("scfconv12")
    """ORCAKeyword: SCF convergence threshold settings."""


class ScfGuess(SimpleKeywordBox):
    MOREAD = ORCAKeyword("moread")
    """
    ORCAKeyword: Read MOs from a previous calculation (use together with ``%moinp
    "myorbitals.gbw"``).
    """
    EHTANO = ORCAKeyword("ehtano")
    """ORCAKeyword: SCF initial guess."""
    HCORE = ORCAKeyword("hcore")
    """ORCAKeyword: Selects the one-electron matrix guess."""
    PATOM = ORCAKeyword("patom")
    """ORCAKeyword: Selects the polarized atoms guess."""
    PMODEL = ORCAKeyword("pmodel")
    """ORCAKeyword: Selects the model potential guess."""
    PMODELX = ORCAKeyword("pmodelx")
    """ORCAKeyword: SCF initial guess."""
    PMODELXAV = ORCAKeyword("pmodelxav")
    """ORCAKeyword: SCF initial guess."""
    PMODELXPM = ORCAKeyword("pmodelxpm")
    """ORCAKeyword: SCF initial guess."""
    SYMBREAKGUESS = ORCAKeyword("symbreakguess")
    """ORCAKeyword: SCF initial guess."""
    HUECKEL = ORCAKeyword("hueckel")
    """ORCAKeyword: Selects the extended Hückel guess."""
    USEGRAMSCHMIDT = ORCAKeyword("usegramschmidt")
    """ORCAKeyword: SCF initial guess."""


class ScfConvergence(SimpleKeywordBox):
    EASYCONV = ORCAKeyword("easyconv", alias="easy")
    """
    ORCAKeyword: Legacy convenience preset; assumes easy convergence and changes damping/DIIS
    settings.
    """
    NORMALCONV = ORCAKeyword("normalconv", alias="normal")
    """ORCAKeyword: Legacy convenience preset for ordinary convergence-control defaults."""
    SLOWCONV = ORCAKeyword("slowconv", alias="slow")
    """
    ORCAKeyword: Legacy convenience preset for more conservative damping and a longer convergence
    path.
    """
    VERYSLOWCONV = ORCAKeyword("veryslowconv", alias="veryslow")
    """
    ORCAKeyword: Legacy convenience preset with stronger damping and conservative settings for
    difficult cases.
    """


class ScfSolver(SimpleKeywordBox):
    DIIS = ORCAKeyword("diis")
    """ORCAKeyword: Enable LeanSCF AO-DIIS."""
    KDIIS = ORCAKeyword("kdiis")
    """ORCAKeyword: Enable MO-DIIS, i.e. rotation-angle DIIS."""
    SOSCF = ORCAKeyword("soscf")
    """ORCAKeyword: Enable SOSCF availability."""
    TRAH = ORCAKeyword("trah")
    """ORCAKeyword: Run TRAH."""
    ADIIS = ORCAKeyword("adiis")
    """ORCAKeyword: Enable adaptive/new DIIS settings."""
    MODIIS = ORCAKeyword("modiis")
    """ORCAKeyword: Enable MO-DIIS, i.e. rotation-angle DIIS."""
    G3CONV = ORCAKeyword("3conv")
    """ORCAKeyword: SCF solver combination."""
    AODIISTRAH = ORCAKeyword("aodiistrah")
    """ORCAKeyword: SCF solver combination."""
    DIISTRAH = ORCAKeyword("diistrah")
    """ORCAKeyword: SCF solver combination."""
    KDIISTRAH = ORCAKeyword("kdiistrah")
    """ORCAKeyword: SCF solver combination."""
    NODIIS = ORCAKeyword("nodiis")
    """ORCAKeyword: Disable LeanSCF AO-DIIS."""
    AODIIS = ORCAKeyword("aodiis")
    """ORCAKeyword: SCF solver."""
    NOAODIIS = ORCAKeyword("noaodiis")
    """ORCAKeyword: SCF solver."""
    NOKDIIS = ORCAKeyword("nokdiis")
    """ORCAKeyword: Disable MO-DIIS, i.e. rotation-angle DIIS."""
    NOADIIS = ORCAKeyword("noadiis")
    """ORCAKeyword: Restore ordinary DIIS settings."""
    NOMODIIS = ORCAKeyword("nomodiis")
    """ORCAKeyword: Disable MO-DIIS, i.e. rotation-angle DIIS."""
    NOSOSCF = ORCAKeyword("nososcf")
    """ORCAKeyword: Disable SOSCF availability."""
    NOTRAH = ORCAKeyword("notrah")
    """ORCAKeyword: Disable automatic TRAH fallback."""
    NOTRAHRANDOMIZE = ORCAKeyword("notrahrandomize")
    """ORCAKeyword: TRAH settings."""
    SCFLBFGS = ORCAKeyword("scflbfgs")
    """ORCAKeyword: Sets SOSCF quasi-Newton method to L-BFGS."""
    SCFLSR1 = ORCAKeyword("scflsr1")
    """ORCAKeyword: Sets SOSCF quasi-Newton method to L-SR1."""
    SCFLPOWELL = ORCAKeyword("scflpowell")
    """ORCAKeyword: SOSCF settings."""
    SCFLBOFILL = ORCAKeyword("scflbofill")
    """ORCAKeyword: SOSCF settings."""
    LEAN2AH = ORCAKeyword("lean2ah")
    """ORCAKeyword: Start with LeanSCF and hand over directly to the pure SmartSCF AH finalizer."""
    LEANSCFSTART = ORCAKeyword("leanscfstart")
    """
    ORCAKeyword: Start with LeanSCF and hand over to SmartSCF; enables AO-DIIS and MO-DIIS but
    leaves current BFGS/BDIIS and second-order fields unchanged.
    """
    NOSMARTSCF = ORCAKeyword("nosmartscf")
    """ORCAKeyword: Disable SmartSCF."""
    SMARTSCF = ORCAKeyword("smartscf")
    """
    ORCAKeyword: Full-diagonalization opening followed by SmartSCF AO-DIIS; MO-DIIS, BFGS and AH/NR
    are disabled.
    """
    SMARTSCF_AH = ORCAKeyword("smartscf(ah)")
    """ORCAKeyword: Enable SmartSCF AO-DIIS followed by the explicit AH finalizer."""
    SMARTSCF_AODIIS = ORCAKeyword("smartscf(aodiis)")
    """
    ORCAKeyword: Full-diagonalization opening followed by SmartSCF AO-DIIS; MO-DIIS, BFGS and AH/NR
    are disabled.
    """
    SMARTSCF_AODIIS_BFGS = ORCAKeyword("smartscf(aodiis-bfgs)")
    """ORCAKeyword: SmartSCF AO-DIIS followed by BFGS with BDIIS acceleration."""
    SMARTSCF_AO_DIIS_BFGS = ORCAKeyword("smartscf(ao-diis-bfgs)")
    """ORCAKeyword: SmartSCF AO-DIIS followed by BFGS with BDIIS acceleration."""
    SMARTSCF_AUTO = ORCAKeyword("smartscf(auto)")
    """ORCAKeyword: Enable AO-DIIS, MO-DIIS, BFGS/BDIIS and experimental automatic AH fallback."""
    SMARTSCF_BFGS = ORCAKeyword("smartscf(bfgs)")
    """ORCAKeyword: Enable SmartSCF AO-DIIS followed by BFGS with BDIIS step acceleration."""
    SMARTSCF_DIIS = ORCAKeyword("smartscf(diis)")
    """
    ORCAKeyword: Full-diagonalization opening followed by SmartSCF AO-DIIS; MO-DIIS, BFGS and AH/NR
    are disabled.
    """
    SMARTSCF_KDIIS = ORCAKeyword("smartscf(kdiis)")
    """ORCAKeyword: Enable the mixed SmartSCF AO-DIIS and MO-DIIS/KDIIS first-order route."""
    SMARTSCF_KDIIS_BFGS = ORCAKeyword("smartscf(kdiis-bfgs)")
    """
    ORCAKeyword: Use an explicit MO-DIIS/KDIIS opening after the first physical point, followed by
    BFGS/BDIIS; AO-DIIS is disabled.
    """
    SMARTSCF_MODIIS = ORCAKeyword("smartscf(modiis)")
    """ORCAKeyword: Enable the mixed SmartSCF AO-DIIS and MO-DIIS/KDIIS first-order route."""
    SMARTSCF_MODIIS_BFGS = ORCAKeyword("smartscf(modiis-bfgs)")
    """
    ORCAKeyword: Use an explicit MO-DIIS/KDIIS opening after the first physical point, followed by
    BFGS/BDIIS; AO-DIIS is disabled.
    """
    SMARTSCF_MO_DIIS = ORCAKeyword("smartscf(mo-diis)")
    """ORCAKeyword: Enable the mixed SmartSCF AO-DIIS and MO-DIIS/KDIIS first-order route."""
    SMARTSCF_MO_DIIS_BFGS = ORCAKeyword("smartscf(mo-diis-bfgs)")
    """
    ORCAKeyword: Use an explicit MO-DIIS/KDIIS opening after the first physical point, followed by
    BFGS/BDIIS; AO-DIIS is disabled.
    """
    SMARTSCF_NR = ORCAKeyword("smartscf(nr)")
    """
    ORCAKeyword: Enable SmartSCF AO-DIIS and MO-DIIS followed by the explicit Newton-Raphson
    finalizer.
    """


class Scf(ScfThreshold, ScfConvergence, ScfGuess, ScfSolver):
    """Enum to store all simple keywords of type Scf."""

    AUTOSTART = ORCAKeyword("autostart")
    """
    ORCAKeyword: Try to start from an existing GBW file of the same name as the present one
    (default; only for single-point calculations).
    """
    NOAUTOSTART = ORCAKeyword("noautostart")
    """ORCAKeyword: Do not try to start from an existing GBW file of the same name."""

    CALCGUESSENERGY = ORCAKeyword("calcguessenergy")
    """
    ORCAKeyword: Calculate the energy of the initial guess orbitals (use together with ``NoIter``).
    """
    CONV = ORCAKeyword("conv")
    """ORCAKeyword: Select an integral-conventional calculation."""
    SEMIDIRECT = ORCAKeyword("semidirect")
    """ORCAKeyword: Semidirect SCF."""
    DIRECT = ORCAKeyword("direct")
    """ORCAKeyword: Select an integral-direct calculation."""
    SCFSTAB = ORCAKeyword("scfstab")
    """
    ORCAKeyword: Activates the stability analysis with default settings. Analogous to
    ``SCFStability``.
    """
    NOSCFSTAB = ORCAKeyword("noscfstab")
    """ORCAKeyword: No SCF stability analysis."""
    DELTASCF = ORCAKeyword("deltascf")
    """ORCAKeyword: Enable Delta-SCF/MOM-style occupation control."""
    FRSOSCF = ORCAKeyword("frsoscf")
    """ORCAKeyword: Activates freeze-and-release strategy."""
    GMF = ORCAKeyword("gmf")
    """ORCAKeyword: Activates generalized mode following."""
    SMEAR = ORCAKeyword("smear")
    """ORCAKeyword: Enable electronic-temperature smearing."""
    NOSMEAR = ORCAKeyword("nosmear")
    """ORCAKeyword: Disable electronic-temperature smearing."""
    FRACOCC = ORCAKeyword("fracocc")
    """ORCAKeyword: Enable fractional occupations."""
    SCFCONVFORCED = ORCAKeyword("scfconvforced")
    """ORCAKeyword: Force SCF convergence for subsequent operations."""
    SLOPPYSCFCHECK = ORCAKeyword("sloppyscfcheck")
    """ORCAKeyword: SCF convergence threshold settings."""
    NOSLOPPYSCFCHECK = ORCAKeyword("nosloppyscfcheck")
    """ORCAKeyword: SCF convergence threshold settings."""
    SCFCHECKGRAD = ORCAKeyword("scfcheckgrad")
    """ORCAKeyword: SCF convergence threshold settings."""
    DAMP = ORCAKeyword("damp")
    """ORCAKeyword: Enable damping."""
    NODAMP = ORCAKeyword("nodamp")
    """ORCAKeyword: Disable damping."""
    LSHIFT = ORCAKeyword("lshift")
    """ORCAKeyword: Enable level shifting."""
    NOLSHIFT = ORCAKeyword("nolshift")
    """ORCAKeyword: Disable level shifting."""
    USEINCREMENTAL = ORCAKeyword("useincremental")
    """ORCAKeyword: SCF settings."""
    NOINCREMENTAL = ORCAKeyword("noincremental")
    """ORCAKeyword: SCF settings."""
    NOITER = ORCAKeyword("noiter")
    """
    ORCAKeyword: Sets the number of SCF iterations to 0. This works together with MOREAD and means
    that the program will work with the provided starting orbitals.
    """
    FREEZEANDRELEASE = ORCAKeyword("freezeandrelease")
    """ORCAKeyword: Activates freeze-and-release strategy."""
    LSCFALPHA = ORCAKeyword("lscfalpha")
    """ORCAKeyword: Select alpha orbital intervals for the Local-SCF method."""
    LSCFBETA = ORCAKeyword("lscfbeta")
    """ORCAKeyword: Select beta orbital intervals for the Local-SCF method."""
    SCFSTABILITY = ORCAKeyword("scfstability")
    """ORCAKeyword: Activates the stability analysis with default settings."""
    STAB = ORCAKeyword("stab")
    """
    ORCAKeyword: Activates the stability analysis with default settings. Analogous to
    ``SCFStability``.
    """
    STABILITY = ORCAKeyword("stability")
    """
    ORCAKeyword: Activates the stability analysis with default settings. Analogous to
    ``SCFStability``.
    """
