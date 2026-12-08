from typing import Literal

from opi.input.blocks import BlockABC

__all__ = ("BlockVpt2",)


class BlockVpt2(BlockABC):
    """
    Class to model %vpt2 block in ORCA.

    Controls anharmonic analyses and vibrational corrections with second-order vibrational
    perturbation theory (VPT2/GVPT2).
    """

    _name: str = "vpt2"

    vpt2: bool | None = None
    """Do a VPT2 analysis, same as the simple keyword ``!VPT2``."""
    anharmdisp: float | None = None
    """
    Anharmonic displacement factor – step size for the numerical calculation of the force field
    (default 0.05).
    """
    propdisp: float | None = None
    """Step size for the numerical calculation of the property derivatives (default 0.05)."""
    hessiancutoff: float | None = None
    """Cut-off for Hessian matrix elements (default 10^-14)."""
    printlevel: int | None = None
    """VPT2 print level, 4 being maximum (default 0)."""
    minimiseorcaprint: bool | None = None
    """Minimises the remaining ORCA output (default ``false``)."""
    fermithreshold: float | None = None
    """
    Threshold (in cm^-1) for de-perturbing diverging terms in the calculation of anharmonic
    constants for combination bands, overtones and fundamental frequencies (default: 10.0).
    """
    minfreqthreshold: float | None = None
    """Threshold (in cm^-1) for discarding small frequency contributions (default 1.0)."""
    overtonethreshold: float | None = None
    """
    For overtone intensities, a similar, separate threshold (in cm^-1) controls whether diverging
    denominator contributions are de-perturbed (default: 2.0).
    """
    avgprop: Literal["nmr", "atensor", "jcoupling", "jcouplings", "gtensor"] | None = None
    """
    Property for which the zero-point vibrational correction is computed. By default (``0``) no
    property derivatives are evaluated. Options: ``NMR``: NMR chemical shieldings;
    ``JCoupling``/``JCouplings``: spin-spin coupling constants; ``ATensor``: hyperfine A-tensors;
    ``GTensor``: g-tensor.
    """
