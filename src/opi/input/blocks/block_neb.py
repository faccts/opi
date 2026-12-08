from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.geom_wrapper import Internal, Internals
from opi.input.blocks.util import InputFilePath

__all__ = ("BlockNeb",)


class BlockNeb(BlockABC):
    """
    Class to model %neb block in ORCA.

    Controls the nudged elastic band (NEB) method, which finds a minimum energy path connecting
    two structures.
    """

    _name: str = "neb"
    nimages: int | None = None
    """
    Number of images without fixed endpoints, for ``Free_End`` total number of images (default
    ``8``).
    """
    interpolation: (
        Literal[
            "linear",
            "idpp",
            "xtb",
            "xtbts",
            "xtb0",
            "xtb0ts",
            "xtb1",
            "xtb1ts",
            "xtb2",
            "xtb2ts",
        ]
        | None
    ) = None
    """
    Method to generate the images based on the reactant, product (and potentially TS guess).
    Options: ``linear``; ``idpp`` (default); ``xtb0ts``/``xtb1ts``/``xtb2ts``: TS on
    GFN0/GFN1/GFN2-xTB level; ``xtb0``/``xtb1``/``xtb2``: entire path on GFN0/GFN1/GFN2-xTB level.
    """
    quatern: Literal["startonly", "always", "no"] | None = None
    """
    Removal of translational and rotational degrees of freedom. Options are ``no``; ``startonly``;
    ``always`` (default).
    """
    tangent: Literal["original", "improved"] | None = None
    """
    The formulation used to estimate the tangent to the path. Options are ``improved`` (default);
    ``original``.
    """
    free_end: bool | None = None
    """Use free-end NEB. In this case the NImages corresponds to the total number of images."""
    free_end_type: Literal["contour", "perp", "full"] | None = None
    """
    Type of optimization of endpoints in free-end NEB. Options are ``contour`` – constrain endpoints
    to a fixed contour with energy ``Free_End_EC``; ``perp`` – allow end points to move according to
    perp. spring force; ``full`` – allow to move according to full force, i.e. relax to energy
    minimum.
    """
    pal_opt: int | None = None
    free_end_ec: float | None = None
    """Energy contour value for image 0, needed for ``Free_End_Type contour``."""
    free_end_ec_end: float | None = None
    """Energy contour value for image N, needed for ``Free_End_Type contour``."""
    free_end_kappa: float | None = None
    """Harmonic restraint term, needed for ``Free_End_Type contour``."""
    springconst: float | None = None
    """
    The spring constant used to scale the spring forces parallel to the path. If energy-weighted
    springs are used, this parameter gives the lower bound value of the spring constant.
    """
    springconst2: float | None = None
    """
    If energy-weighted spring forces are used, this parameter gives the upper bound value of the
    spring constant.
    """
    springtype: Literal["dof", "original", "image", "distance", "ideal", "path"] | None = None
    """
    The type of the spring interaction parallel to the path. Original springs apply spring
    interaction between each degree of freedom of adjacent images, while ``image`` springs apply a
    spring interaction between the images. Options: ``image``/``distance`` (default);
    ``dof``/``original``; ``ideal``.
    """
    energy_weighted: bool | None = None
    """
    Employ energy-weighted springs. When energy-weighted springs are used, the images tend to
    accumulate in higher energy regions of the path.
    """
    perpspring: Literal["no", "cos", "tan", "costan", "dneb"] | None = None
    """
    The type of the spring interaction perpendicular to the path, introduced via a scaling function
    (``cos``, ``tan``, ``costan``) of the spring component perpendicular to the path, or the doubly
    nudged elastic band method (``dneb``) (default ``no``).
    """
    fix_center: bool | None = None
    """
    Specifies whether the centroid of each image should be constrained to the origin of the
    coordinate system or to the center of each image individually.
    """
    remove_extern_force: bool | None = None
    """Removes the net effective NEB force before translation of the path."""
    convtype: Literal["all", "cionly"] | None = None
    """
    Monitor convergence for all images (``all``, default) or only the climbing image
    (``cionly``).
    """
    ci: bool | None = None
    """Do Climbing image NEB."""
    climbingimage: bool | None = None
    tol_scale: float | None = None
    """
    For convergence type 'all' the user can scale the convergence tolerance of the regular images
    relative to the CI values using this multiplicative factor. Only applies to (ZOOM-)NEB-CI and
    (ZOOM-)NEB-TS calculations.
    """
    tol_turn_on_ci: float | None = None
    """
    Thresholds for max. atomic force for switching on CI in (ZOOM-)NEB-CI and (ZOOM-)NEB-TS
    (default ``0.02`` for LBFGS, ``0.2`` for VPO and FIRE).
    """
    tol_maxf_ci: float | None = None
    """
    The convergence tolerance for the maximum component of the atomic force acting on the CI, in
    Eh/Bohr. Only applies to (ZOOM-)NEB-CI/-TS calculations (default ``5.e-4`` for -CI, ``2.e-3``
    for -TS).
    """
    tol_rmsf_ci: float | None = None
    """
    The convergence tolerance for the rms atomic force acting on the CI, in Eh/Bohr. Only applies
    to (ZOOM-)NEB-CI (default ``2.5e-4`` for -CI, ``1.e-3`` for -TS).
    """
    tol_maxfp_i: float | None = None
    """
    The convergence tolerance for the maximum component of the atomic force perpendicular to the
    path, in Eh/Bohr (default: ``1.e-3``).
    """
    tol_rmsfp_i: float | None = None
    """
    The convergence tolerance for the rms atomic force perpendicular to the path, in Eh/Bohr
    (default: ``5.e-4``). Only applies to regular images.
    """
    reparam_type: Literal["linear", "cubic"] | None = None
    """
    The type of interpolation used to redistribute the path every ``Reparam`` iterations. Options
    are ``linear`` (default); ``cubic``.
    """
    reparam: int | None = None
    """
    Number of iterations after which the path should be reparametrized; ``0`` (default) means
    reparametrization is off.
    """
    tol_reparam: float | None = None
    """
    User-defined threshold at which the path should be reparametrized; ``0.0`` (default) means
    reparametrization is off.
    """
    restart_opt_on_reparam: bool | None = None
    opt_method: Literal["vpo", "fire", "lbfgs", "bfgs"] | None = None
    """
    The optimization method used to converge the band on the MEP / saddle point. The L-BFGS is more
    aggressive and efficient, but also more error-prone. VPO is conservative and robust. Options:
    ``lbfgs`` (default); ``vpo``; ``fire``; ``bfgs``.
    """
    local: bool | None = None
    """Use local optimization (default ``false`` for NEB, ``true`` for (ZOOM-)NEB-CI/-TS)."""
    nmax: int | None = None
    maxiter: int | None = None
    """Maximum number of iterations. 500 for LBFGS, 1000 for VPO / FIRE."""
    maxmove: float | None = None
    """Maximum component allowed per step (default ``0.1`` for LBFGS, ``0.2`` for VPO / FIRE)."""
    stepsize: float | None = None
    """
    Multiplicative factor to scale the size of the step in each optimization cycle (default ``1.0``
    for LBFGS, ``0.5`` for VPO / FIRE).
    """
    lbfgs_memory: int | None = None
    lbfgs_mem: int | None = None
    """
    The number of previous steps to be kept in memory and used to construct the approximate Hessian
    matrix.
    """
    lbfgs_dr: float | None = None
    """Size of the finite difference step taken at the initialization of L-BFGS."""
    lbfgs_restart_on_maxmove: bool | None = None
    """Re-initialize L-BFGS for the next step when the 'max-move' limit is reached."""
    lbfgs_reparam_on_restart: bool | None = None
    """Re-parametrize when L-BFGS is re-initialized."""
    lbfgs_precondition: bool | None = None
    """
    If true, then after initialization, the curvature along direction of the force is estimated and
    used to determine the first step.
    """
    fire_initial_damp: float | None = None
    """Initial value for the damping factor."""
    fire_damp_decr: float | None = None
    """Decrease of the damping factor."""
    fire_step_incr: float | None = None
    """Factor to increase the stepsize."""
    fire_step_decr: float | None = None
    """Factor to decrease the stepsize."""
    fire_max_step: float | None = None
    """Maximum step size (default 10 x ``Stepsize``)."""
    fire_retention: int | None = None
    """Retention before starting acceleration."""
    printlevel: int | None = None
    """
    Amount of printout – ``1`` (default) normal printout, ``0`` no printout, higher numbers (≤4) for
    more detailed printout.
    """
    npts_interpol: int | None = None
    """Number of abscissa in cubic polynomial interpolation."""
    prepare_frags: bool | None = None
    """
    Analyze endpoint structures for fragments. If two fragments are detected in an endpoint
    structure, reduce distance to maximum distance given by Max_Frag_Dist.
    """
    max_frag_dist: float | None = None
    """
    Maximum allowed fragment distance. If they are farther apart, reduce the distance to this value
    (Ang.).
    """
    bond_cutoff: float | None = None
    """
    Factor to multiply sum of covalent radii of two atoms by. If the distance is smaller than the
    result, the atoms are considered bonded.
    """
    idpp_nmax: int | None = None
    """Maximum number of cycles allowed in IDPP."""
    idpp_tol_maxf: float | None = None
    """
    Tolerance on the maximum component of the atomic force perpendicular to the path. For S-IDPP,
    this setting is used in the final IDPP optimization after all images have been added to the
    path.
    """
    idpp_ksp: float | None = None
    """Spring constant used to scale the spring force parallel to the path."""
    idpp_alpha: float | None = None
    """Multiplicative factor to scale the size of the step in each opt. cycle."""
    idpp_maxmove: float | None = None
    """Maximum component allowed per step."""
    idpp_quatern: bool | None = None
    """Whether quaternions should be used in the IDPP optimization."""
    idpp_debug: bool | None = None
    """
    Will print out the convergence of IDPP and also the optimization trajectory and the log file for
    the IDPP run.
    """
    idpp_idealweight: bool | None = None
    idpp_dist_interpolation: int | Literal["linear", "bilinear"] | None = None
    """
    Interpolation scheme between the endpoint images to use for the pairwise atom distances to
    obtain the ideal distances. ``bilinear`` identifies bonded atoms in one endpoint structure that
    are not bonded in the other and leads to a smaller change in the bond distance in the bonded
    region than in the non-bonded one. Options: ``linear`` (default); ``bilinear``.
    """
    idpp_bilinear_partition: float | None = None
    """
    Path position at which to join the two linear distance interpolations. The default corresponds
    to the midpoint of the path.
    """
    sidpp: bool | None = None
    """
    Whether the IDPP optimization should use a Cartesian linear interpolation initial guess or
    sequentially add images to the path.
    """
    sidpp_reparam: bool | None = None
    """
    Whether to reparameterize the path once after all images have been added to it (uses
    Reparam_type setting) before the final IDPP optimization of the full path.
    """
    sidpp_tol_maxf: float | None = None
    """
    Tolerance on the maximum component of the atomic force perpendicular to the path acting on the
    images closest to the center of the path. This setting defines when new images are added to the
    path.
    """
    sidpp_energy_weighted_tangent: bool | None = None
    """
    Whether to use an energy weight in the tangent definition of the images closest to the center of
    the path.
    """
    sidpp_even_nim: bool | None = None
    """
    Whether to perform S-IDPP with one image less than requested until all images have been added to
    the path and then add the last image afterwards. This setting increases robustness of the method
    since no image is placed in the center of the path during image addition.
    """
    sidpp_double_nim: bool | None = None
    """
    Whether to perform S-IDPP with twice the amount of images and then remove half of them
    automatically. This setting increases robustness of the method for systems involving very heavy
    rotations of large groups.
    """
    sidpp_ideal_springconst: bool | None = None
    """
    Whether the spring constant between the images closest to the center of the path should be
    scaled according to the ratio of the number of images that have been placed on the path already
    and the requested number of images. This is a more aggressive setting pulling the images closest
    to the center of the path together more.
    """
    sidpp_hypersearch: bool | None = None
    """
    Check connectivity of initial path and perform hypersearch for S-IDPP initial path with minimal
    unnecessary connectivity changes?
    """
    sidpp_hypersearch_strictconnectivity: bool | None = None
    """
    Abort if no initial path with no unnecessary connectivity changes is found? Otherwise, use the
    one with the fewest.
    """
    tol_turn_on_zoom: float | None = None
    """Threshold for max. atomic force for switching on the zoom in ZOOM-NEB(-CI/TS)."""
    zoom_offset: int | None = None
    """If manual selection is chosen, how many images away from CI should be chosen."""
    zoom_auto: bool | None = None
    """Automatically select zoom region."""
    zoom_alpha: float | None = None
    """Determines how much of the barrier zoom-auto should select."""
    zoom_interpolation: Literal["linear", "cubic", "bilinear"] | None = None
    """Interpolation used for the zoom. Options are ``linear`` (default); ``cubic``."""
    zoom_printfulltrj: bool | None = None
    """Print full trajectory including fixed region during Zoom."""
    neb_ts: bool | None = None
    """Do CI NEB and subsequent TS opt."""
    neb_mmfts: bool | None = None
    gp_neb: bool | None = None
    gp_neb_maxuncertainty: float | None = None
    gp_neb_maxcycles: int | None = None
    nsteps_foundintermediate: int | None = None
    """Number of steps the intermediate has to be present."""
    abortif_foundintermediate: bool | None = None
    """If an intermediate is found abort the run."""
    bfgs_internalhess: bool | None = None
    checkscfconv: bool | None = None
    """
    Check SCF convergence – if true (default), the calculation aborts if any of the images does not
    show SCF convergence in four subsequent cycles, or in two subsequent cycles after the gradient
    is converged.
    """
    llt_cos: bool | None = None
    """Enables the cos-type spring force acting perpendicular to the band."""
    ts_inputhess: Literal["appr", "calc-hess"] | None = None
    preopt_endpoints: bool | None = None
    preopt_ends: bool | None = None
    preopt_minima: bool | None = None
    preopt: bool | None = None
    """Do optimization of reactant and product in internal coordinates before NEB starts."""
    neb_ts_image: int | None = None
    """
    Number of the image the TS guess is used for. If not defined (``-1``, default), the image which
    gives lowest RMSD for all image distances is used.
    """
    neb_restart_xyzfile: InputFilePath | None = None
    neb_restart_gbwname: InputFilePath | None = None
    restart_allxyzfile: InputFilePath | None = None
    """
    Restart from the trajectory in this ``.allxyz`` file, which should contain the structures for
    all images (NEB stores it after each iteration).
    """
    restart_gbw_basename: InputFilePath | None = None
    """
    Start NEB on user-prepared wavefunctions for each image. Basename of the wavefunction files,
    ORCA adds the extension ``_imN.gbw``, where N is the image number.
    """
    product: InputFilePath | None = None
    """Product structure (xyz file). Input is mandatory."""
    neb_end_xyzfile: InputFilePath | None = None
    neb_end_pdbfile: InputFilePath | None = None
    product_pdbfile: InputFilePath | None = None
    """Product structure in pdb format. If this is given, xyz does not need to be given."""
    neb_ts_pdbfile: InputFilePath | None = None
    ts_pdbfile: InputFilePath | None = None
    """TS guess structure in pdb format. If this is given, xyz does not need to be given."""
    ts: InputFilePath | None = None
    """
    Provide guess for the TS structure. Images are interpolated between reactant and TS guess and
    between TS guess and product.
    """
    monitor_internals: Internals | None = None
    """
    Up to three internal coordinates for which the values are printed during the NEB run. Possible
    are (B)onds, (A)ngles, (D)ihedrals and (I)mpropers.
    """

    @field_validator("monitor_internals", mode="before")
    @classmethod
    def internals_init(cls, inp: list[str] | str | Internals | None) -> Internals | None:
        """
        Parameters
        ----------
        inp : list[str] | str | Internals | None
        """
        if inp is None:
            return None
        if isinstance(inp, Internals):
            return inp
        else:
            try:
                if isinstance(inp, list):
                    internals = [Internal.from_string(s) for s in inp]
                else:
                    internals = [Internal.from_string(inp)]
            except Exception as e:
                raise ValueError(f"Failed to parse strings: {e}")

            return Internals(internals=internals)

    @field_validator(
        "neb_restart_xyzfile",
        "neb_restart_gbwname",
        "restart_allxyzfile",
        "restart_gbw_basename",
        "product",
        "neb_end_xyzfile",
        "neb_end_pdbfile",
        "product_pdbfile",
        "neb_ts_pdbfile",
        "ts_pdbfile",
        "ts",
        mode="before",
    )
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
