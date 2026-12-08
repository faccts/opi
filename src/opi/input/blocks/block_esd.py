from pathlib import Path
from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath, NumList

__all__ = ("BlockEsd",)


class BlockEsd(BlockABC):
    """
    Class to model %esd block in ORCA.

    Controls the excited state dynamics (ESD) module, which computes absorption spectra,
    fluorescence and phosphorescence rates and spectra, and resonant Raman spectra.
    """

    _name: str = "esd"

    # > Type of calculation
    esdflag: (
        Literal[
            "abs",
            "ecd",
            "fluor",
            "cpf",
            "cpfluor",
            "phosp",
            "cpp",
            "cpphosp",
            "mcd",
            "rr",
            "isc",
            "ic",
        ]
        | None
    ) = None
    """
    Which calculation to make. Options are ``ABS`` – absorption (default); ``ECD`` – electronic
    circular dichroism; ``FLUOR`` – fluorescence; ``CPF``/``CPFLUOR`` – circularly polarized
    fluorescence; ``PHOSP`` – phosphorescence; ``CPP``/``CPPHOSP`` – circularly polarized
    phosphorescence; ``MCD`` – magnetic circular dichroism (only available with TDDFT); ``RR`` –
    resonant Raman; ``ISC`` – intersystem crossing rates; ``IC`` – internal conversion rates.
    """
    # > Hessians
    gshessian: InputFilePath | None = None
    """The ground state Hessian file."""
    eshessian: InputFilePath | None = None
    """The excited state Hessian file."""
    tshessian: InputFilePath | None = None
    """The triplet state Hessian file."""
    iscishessian: InputFilePath | None = None
    """Hessian file of the initial state of an intersystem crossing (ISC) rate calculation."""
    iscfshessian: InputFilePath | None = None
    """
    Hessian file of the final state of an intersystem crossing (ISC) rate calculation. The
    geometry in the input file should correspond to that of this final state.
    """
    # > Excited state PES
    hessflag: Literal["ahas", "vh", "vg", "vgfc", "hhbs", "hhas", "ufbs", "ufas"] | None = None
    """
    How to obtain the excited state PES. Options are ``AHAS`` – adiabatic Hessian after step; ``VH``
    – vertical Hessian; ``VG`` – vertical gradient (default); ``VGFC`` – VG + ``APPROXADEN TRUE``;
    ``HHBS``/``HHAS`` – hybrid Hessian before/after step; ``UFBS``/``UFAS`` – updated frequencies
    before/after step.
    """
    states: int | NumList | None = None
    """IROOTs to compute; for resonant Raman the final spectrum is the sum over all states."""
    modelist: NumList | None = None
    """Only include the listed vibrational modes in the ESD calculation."""
    singlemode: NumList | None = None
    """Run one ESD calculation per listed vibrational mode, each considering only that mode."""
    # > Herzberg-Teller effect and derivatives
    doht: bool | None = None
    """Include the Herzberg-Teller effect (default ``false``)."""
    fastder: bool | None = None
    """
    Use the fast derivatives algorithm – the minus displacement is only done if the plus
    displacement changes the transition dipole enough (default ``true``).
    """
    delq: float | None = None
    """Dimensionless displacement for the numerical derivatives (default 0.01)."""
    stda: bool | None = None
    """Use sTDA during the derivatives (default ``false``)."""
    centraldiff: bool | None = None
    """Use central differences for the derivatives (default ``true``)."""
    convder: bool | None = None
    """
    Convert the transition dipole derivatives between initial and final state using the
    Duschinsky relation (approximation, default: ``false``).
    """
    approxaden: bool | None = None
    """
    Compute the adiabatic energy difference (DELE) by extrapolating info from the Hessians,
    avoiding a second single point at the excited state geometry (default: ``false``).
    """
    # > Duschinsky rotation
    usej: bool | None = None
    """Consider Duschinsky rotations (default ``false``)."""
    useb: bool | None = None
    """Rotate the initial state to satisfy Eckart's conditions (default ``true``)."""
    samefreq: bool | None = None
    """
    Use the DO method and J=1, assuming equal Hessians for initial and final states (fastest
    algorithm).
    """
    # > Custom input quantities
    dele: float | None = None
    """
    Custom adiabatic energy difference in cm^-1 (energy of each state at its own geometry). Must be
    given for phosphorescence and ISC rates.
    """
    tdip: NumList | None = None
    """
    Custom transition electric dipole as ``x,y,z`` or, if complex,
    ``x.re,x.im,y.re,y.im,z.re,z.im``.
    """
    tmdip: NumList | None = None
    """
    Custom transition magnetic dipole as ``x,y,z`` or, if complex,
    ``x.re,x.im,y.re,y.im,z.re,z.im``.
    """
    socme: NumList | None = None
    """Custom spin-orbit coupling matrix element as ``Re,Im``, in atomic units."""
    lasere: float | NumList | None = None
    """
    The laser energy (cm^-1) for resonant Raman; defaults to the 0-0 energy difference. More than
    one energy can be given, each spectrum is saved to a different file.
    """
    # > MCD
    b: float | None = None
    """Magnetic field in Gauss for MCD."""
    lebedevintegrationpoints: int | None = None
    """Lebedev grid for the MCD molecular orientational average."""
    # > Geometry step
    geomstep: Literal["aughess", "qn"] | None = None
    """
    Geometry step. Options are ``AUGHESS`` – augmented Hessian (default); ``QN`` – quasi-Newton.
    """
    stepscaling: float | None = None
    """A number for scaling the steps."""
    stepconstr: NumList | None = None
    """A list of atoms that will not be moved."""
    coordsys: Literal["cart", "cartesian", "int", "internal", "wint", "fcwl", "fcws"] | None = None
    """
    Coordinate system for the normal modes. Options are ``CART``/``CARTESIAN`` – Cartesian;
    ``INT``/``INTERNAL`` – Baker delocalized internals (default); ``WINT`` – weighted internals
    following Swart and Bickelhaupt; ``FCWL`` – force constant weighted following Lindh; ``FCWS`` –
    force constant weighted using Swart's model Hessian.
    """
    # > Frequencies
    tcutfreq: float | None = None
    """Cutoff for frequencies in cm^-1 – all frequencies below it are removed."""
    ifreqflag: Literal["positive", "leave", "remove"] | None = None
    """
    What to do with negative frequencies. Options are ``POSITIVE`` – turn them positive (default);
    ``LEAVE`` – leave them negative; ``REMOVE`` – remove them (and the corresponding ones from the
    GS).
    """
    uf_dele: float | None = None
    """Expected energy difference (Eh) for the updated frequencies step (default 10^-4)."""
    uffreqerr: float | None = None
    """
    Tolerated relative energy error for the updated frequencies method, above which the frequency
    is recomputed (default: 0.2).
    """
    # > Spectrum options
    temp: float | None = None
    """Temperature to consider in Kelvin (default 298.15)."""
    unit: Literal["wn", "cm-1", "nm", "ev"] | None = None
    """
    Output units (input is always in cm^-1). Options are ``WN``/``CM-1`` – wavenumbers; ``NM`` –
    nanometers; ``EV`` – electron volts.
    """
    scaling: float | None = None
    """Scaling factor for the frequencies read from the Hessian files (default 1.0)."""
    tdipscaling: float | None = None
    """Scaling factor for the transition dipole (default 1.0)."""
    lines: Literal["delta", "lorentz", "gauss", "voigt"] | None = None
    """
    The lineshape function. Options are ``DELTA``; ``LORENTZ`` (default); ``GAUSS``; ``VOIGT``
    (default for resonant Raman).
    """
    linew: float | None = None
    """Homogeneous (Lorentzian) line width in cm^-1 (default 50); FWHM = 2 × LINEW."""
    inlinew: float | None = None
    """Inhomogeneous (Gaussian) line width in cm^-1 (default 250); FWHM = 2.355 × INLINEW."""
    # > Resonant Raman
    rrslinew: float | None = None
    """Line width of the resonant Raman spectrum in cm^-1 (default 10)."""
    rorder: int | None = None
    """The Raman order for resonant Raman (default 2)."""
    rrintens: bool | None = None
    """Calculate the Raman intensities instead of the scattering factors."""
    rrtcutder: float | None = None
    """Cutoff for derivatives, as ratio with respect to the transition dipole moment (default 0)."""
    rrtcutj: float | None = None
    """Cutoff for J matrix elements (default 0)."""
    # > Run control
    writehess: bool | None = None
    """Make the excited state PES and stop, skipping the correlation function."""
    maxtime: float | None = None
    """Maximum time (atomic units) for the Fourier transform."""
    npoints: int | None = None
    """Total number of points of the Fourier transform grid."""
    specrange: NumList | None = None
    """Spectral range in cm^-1, e.g. ``10000,50000``."""
    specres: float | None = None
    """Spectral resolution in cm^-1."""
    printvib: bool | None = None
    """Save a .xyz file per vibrational mode (requires ``DOHT TRUE``)."""
    printlevel: int | Literal["high"] | None = None
    """If set to 1 (or 2, 3, ...) or ``HIGH``, prints additional details of the calculation."""

    @field_validator(
        "states",
        "modelist",
        "singlemode",
        "tdip",
        "tmdip",
        "socme",
        "lasere",
        "stepconstr",
        "specrange",
        mode="before",
    )
    @classmethod
    def numlist_from_list(cls, inp: float | NumList | list[int] | list[float]) -> float | NumList:
        """
        Parameters
        ----------
        inp : float | NumList | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp

    @field_validator(
        "gshessian", "eshessian", "tshessian", "iscishessian", "iscfshessian", mode="before"
    )
    @classmethod
    def path_from_string(cls, path: str | Path | InputFilePath) -> InputFilePath:
        """
        Parameters
        ----------
        path : str | Path | InputFilePath
        """
        if isinstance(path, str | Path):
            return InputFilePath(file=Path(path))
        return path
