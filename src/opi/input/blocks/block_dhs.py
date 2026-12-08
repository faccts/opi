from typing import Any, Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockDhs",)


class BlockDhs(BlockABC):
    """
    Class to model %dhs block in ORCA.

    Controls the Dewar-Healy-Stewart (DHS) method, a double-ended approach that locates a
    transition state starting from reactant and product geometries.
    """

    _name: str = "dhs"

    # > Basic settings
    product: InputFilePath | None = None
    """Product structure (xyz file). Input is mandatory."""
    printlevel: int | None = None
    """Output verbosity (default ``1`` – normal, up to ``4`` – detailed)."""
    # > Initial geometries
    initialdist: float | None = None
    """If > 0.0, generate an IDPP band and select the initial geometries (default ``-1.0``)."""
    optimizeinitials: bool | None = None
    """Optimize reactant and product before DHS (default ``false``)."""
    usegstep: bool | None = None
    """Use the ORCA Gstep optimizer, else the LQA relaxation (default ``true``)."""
    pivotinitials: bool | None = None
    """
    Keep the reactant-product distance fixed (only if ``UseGstep`` is ``false``, default
    ``false``).
    """
    # > Optimization parameters
    maxiter: int | None = None
    """Maximum number of DHS iterations (< 0 – automatic detection, default ``-1``)."""
    stepsize: float | None = None
    """Step size for reducing the image distance (default ``0.40`` bohr)."""
    finestepsize: float | None = None
    """Step size below ``StepThresh``/``RMSDStepThresh`` (default ``0.05`` bohr)."""
    lqamiters: int | None = None
    """Maximum number of LQA microiterations (default ``10000``)."""
    lqathresh: float | None = None
    """LQA convergence threshold (default ``1.0e-5``)."""
    lqatrust: float | None = None
    """LQA trust radius (default ``0.2``)."""
    lqaszscale: float | None = None
    """LQA step scaling factor (default ``0.01``)."""
    # > Geometry distortion method
    disptype: Literal["idpp", "linear"] | None = None
    """Geometry distortion method. Options are ``IDPP`` (default) and ``Linear``."""
    nidpp: int | None = None
    """Number of IDPP images (default ``100``)."""
    # > LQA Hessian settings
    inhess: Literal["analytical", "hunit", "hlindh", "halmloef", "hschlegel", "hswart"] | None = (
        None
    )
    """
    Initial Hessian. Options are ``Analytical`` (default), ``HUnit``, ``HLindh``, ``HAlmloef``,
    ``HSchlegel`` and ``HSwart``.
    """
    lqahess: (
        Literal[
            "lqacalc_bofillupdate",
            "lqacalc_anfreq",
            "lqacalc_numfreq",
            "lqacalc_ruedenbergupdate",
            "lqacalc_msupdate",
            "lqacalc_pbsupdate",
        ]
        | None
    ) = None
    """
    Hessian update method of the LQA relaxation. Options are ``LQACalc_BofillUpdate`` (default),
    ``LQACalc_ANFreq``, ``LQACalc_NUMFreq``, ``LQACalc_RuedenbergUpdate``, ``LQACalc_MSUpdate``
    and ``LQACalc_PBSUpdate``.
    """
    hessdupdate: bool | None = None
    """Additional Hessian update after the DHS pivoted optimization (default ``true``)."""
    # > TS refinement
    interpolatets: bool | None = None
    """Interpolate the TS between the final DHS geometries (default ``false``)."""
    dwinebcims: int | None = None
    """DWI-NEB-CI interpolation steps (``0`` – IDPP, default ``100``)."""
    dwinebci_maxf: float | None = None
    """Force threshold for DWI-NEB-CI (default ``0.01``)."""
    # > Convergence thresholds
    stepthresh: float | None = None
    """Distance threshold (bohr) to switch to ``FineStepSize`` (default ``0.8``)."""
    rmsdstepthresh: float | None = None
    """RMSD threshold to switch to ``FineStepSize`` (default ``-0.4``)."""
    convthresh: float | None = None
    """Distance convergence tolerance (bohr, default ``2.0e-3``)."""
    rmsdconvthresh: float | None = None
    """RMSD convergence tolerance (default ``-0.4``)."""
    # > Gstep convergence settings
    convergence: Literal["normal", "loose", "tight", "verytight"] | None = None
    """
    Convergence of the Gstep optimizer. Options are ``NORMAL`` (default), ``LOOSE``, ``TIGHT`` and
    ``VERYTIGHT``.
    """
    tole: float | None = None
    """Energy change threshold (a.u., default ``5e-6``)."""
    tolrmsg: float | None = None
    """RMS gradient threshold (a.u., default ``1e-4``)."""
    tolmaxg: float | None = None
    """Max. gradient threshold (a.u., default ``3e-4``)."""
    tolrmsd: float | None = None
    """RMS displacement threshold (a.u., default ``2e-3``)."""
    tolmaxd: float | None = None
    """Max. displacement threshold (a.u., default ``4e-3``)."""

    @field_validator("product", mode="before")
    @classmethod
    def path_from_string(cls, path: Any) -> Any:
        """
        Parameters
        ----------
        path : Any
        """
        if isinstance(path, str):
            return InputFilePath.from_string(path)
        return path
