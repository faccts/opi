from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.geom_wrapper import Internal, Internals
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockIrc",)


class BlockIrc(BlockABC):
    """
    Class to model %irc block in ORCA.

    Controls the intrinsic reaction coordinate (IRC) calculation, which follows the minimum
    energy path from a transition state to its nearest downhill intermediates.
    """

    _name: str = "irc"
    maxiter: int | None = None
    """Maximum number of IRC steps per direction (default ``20``)."""
    direction: Literal["both", "forward", "backward", "down"] | None = None
    """
    Direction of the IRC. Options are ``both`` – Compute ``forward`` and ``backward`` directions
    (default); ``forward`` – Compute the "positive" direction, following the initial eigenmode of
    the Hessian; ``backward`` – Compute the "negative" direction, opposite to the initial eigenmode
    of the Hessian; ``down`` – Proceed in the downhill direction.
    """
    method: Literal["morokuma", "lqa"] | None = None
    """
    Integration algorithm. Options are ``morokuma`` – Use a steepest-descent algorithm; ``lqa`` –
    Use a local-quadratic-approximation algorithm (default).
    """
    inithess: Literal["read", "calc_anfreq", "calc_numfreq"] | None = None
    """
    Initial Hessian. Options are ``read`` – Read the initial Hessian from file; ``calc_anfreq`` –
    Compute the initial Hessian analytically (may conflict with other input options);
    ``calc_numfreq`` – Compute the initial Hessian numerically.
    """
    hessmode: int | None = None
    """Mode of the Hessian used for the initial displacement (default 0)."""
    irc_centraldiff: bool | None = None
    init_displ: Literal["de", "length"] | None = None
    """
    Initial displacement. Options are ``length`` – Use a fixed step size for the initial
    displacement; ``de`` – Estimate the step size from a predicted energy change.
    """
    scale_init_displ: float | None = None
    """Step size for initial displacement from TS (default 0.1 Bohr or Bohr * Dalton^0.5)."""
    de_init_displ: float | None = None
    """
    Target energy difference for initial displacement based on provided Hessian (default ``2`` mEh).
    """
    scale_displ_sd: float | None = None
    """Initial step size for normal IRC steps (default 0.15 Bohr or Bohr * Dalton^0.5)."""
    lqahess: (
        Literal[
            "lqacalc_anfreq",
            "lqacalc_numfreq",
            "lqacalc_ruedenbergupdate",
            "lqacalc_msupdate",
            "lqacalc_psbupdate",
            "lqacalc_bofillupdate",
        ]
        | None
    ) = None
    """
    Hessian treatment after each LQA step. Options are ``lqacalc_anfreq`` – Recompute the Hessian
    analytically; ``lqacalc_numfreq`` – Recompute the Hessian numerically;
    ``lqacalc_ruedenbergupdate`` – Update the Hessian using the Ruedenberg scheme;
    ``lqacalc_msupdate`` – Update the Hessian using the Murtagh-Sargent (SR1) scheme;
    ``lqacalc_psbupdate`` – Update the Hessian using the Powell-Symmetric-Broyden (PSB) scheme;
    ``lqacalc_bofillupdate`` – Update the Hessian using the Bofill scheme (default).
    """
    scale_displ_sd_corr: float | None = None
    """
    Scaling factor for scaling the correction step to the SD step. It is multiplied by the length of
    the final 1st SD step (default: 0.333).
    """
    adapt_scale_displ: bool | None = None
    """Allow automatic adjustment of Scale_Displ_SD (default true)."""
    do_sd_corr: bool | None = None
    """Apply a correction to the 1st SD step on ``Method Morokuma``. (default true)."""
    sd_parabolicfit: bool | None = None
    """
    Do a parabolic fit for finding an optimal SD step length on ``Method Morokuma``. (default true).
    """
    sd_corr_parabolicfit: bool | None = None
    """
    Do a parabolic fit for finding an optimal correction step length on ``Method Morokuma``.
    (default: true).
    """
    interpolate_only: bool | None = None
    """Only allow interpolation for parabolic fit, not extrapolation on ``Method Morokuma``."""
    tstepsize: float | None = None
    """
    Stepsize for the integration of the IRC equation in the pseudo-time t (default gradient-based
    adaptive).
    """
    ntsteps: int | None = None
    """Maximum number of integration steps for the pseudo-time integration (default 10^6)."""
    rout: float | None = None
    """
    Trust radius beyond which LQA prediction is considered unreliable in ``LQA`` (default 0.6).
    """
    rwith: float | None = None
    """
    Trust radius within which LQA prediction is considered really accurate in ``LQA`` (default 0.8).
    """
    alphainc: float | None = None
    """Factor to increase trust radius in ``LQA`` (default 1.30)."""
    alphadec: float | None = None
    """Factor to decrease trust radius in ``LQA`` (default 1.50)."""
    szmax: float | None = None
    """Maximum allowed step size in ``LQA`` (default 0.3 Bohr or Bohr * Dalton^0.5)."""
    bscorrector: bool | None = None
    """
    Enables the Bulirsch-Stoer (BS) corrector step after each accepted ``LQA`` step (default
    ``false``).
    """
    initbscorrector: bool | None = None
    """
    Applies a BS corrector step to the very first displacement from the TS. Requires ``Method LQA``
    and ``BSCorrector true`` (default: ``false``).
    """
    bslqadirthresh: float | None = None
    """Threshold value that triggers BS correction when ``InitBSCorrector true``."""
    bsneuler: int | None = None
    """Number of Euler integration steps performed during the BS corrector step (default 100)."""
    bsrichmaxiter: int | None = None
    """Maximum number of Richardson extrapolation iterations allowed (default 20)."""
    bsrichthresh: float | None = None
    """Convergence threshold for Richardson extrapolation (default 10^-6)."""
    bsupdatehg: bool | None = None
    """If ``true``, the Hessian is updated after completing a BS corrector step."""
    tolmaxg: float | None = None
    """Convergence threshold for maximum gradient component (a.u.)."""
    tolrmsg: float | None = None
    """Convergence threshold for RMS gradient (a.u.)."""
    tolmaxd: float | None = None
    """Convergence threshold for maximum displacement (a.u.)."""
    tolrmsd: float | None = None
    """Convergence threshold for RMS displacement (a.u.)."""
    tole: float | None = None
    """Convergence threshold for energy change (a.u.)."""
    follow_coordtype: Literal["cartesian", "massweighted"] | None = None
    """
    Coordinates in which the IRC is followed. Options are ``cartesian`` – Use Cartesian coordinates
    (default); ``massweighted`` – Use mass-weighted coordinates.
    """
    printlevel: int | None = None
    """Controls verbosity of IRC output."""
    hess_filename: InputFilePath | None = None
    """File containing the input Hessian (must be used with ``InitHess read``)."""
    reportprofile: bool | None = None
    """Store Energy (and its derivatives) vs s in a ``.IRC.out`` file."""
    monitor_internals: Internals | None = None
    """
    Print up to three user-defined internal coordinates – ``{B 0 1}`` – (B)onds; ``{A 0 1 2}`` –
    (A)ngles; ``{D 0 1 2 3}`` – (D)ihedrals; ``{I 0 1 2 3}`` – (I)mpropers.
    """

    @field_validator("hess_filename", mode="before")
    @classmethod
    def path_from_string(cls, path: str | InputFilePath) -> InputFilePath:
        """
        Parameters
        ----------
        path : str | InputFilePath
        """
        if isinstance(path, str):
            return InputFilePath.from_string(path)

        return path

    @field_validator("monitor_internals", mode="before")
    @classmethod
    def internals_str(cls, strings: list[str] | str | Internals | None) -> Internals | None:
        """
        Parameters
        ----------
        strings : list[str] | str | Internals | None
        """
        if strings is None:
            return None
        if isinstance(strings, Internals):
            return strings
        try:
            if isinstance(strings, list):
                internals = [Internal.from_string(s) for s in strings]
            else:
                internals = [Internal.from_string(strings)]
        except Exception as e:
            raise ValueError(f"Failed to parse strings: {e}")

        return Internals(internals=internals)
