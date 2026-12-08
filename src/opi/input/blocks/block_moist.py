from typing import Annotated, Any, Literal

from pydantic import ConfigDict, Field

from opi.input.blocks.base import BlockABC
from opi.input.blocks.util import BLOCK_INDENT, SubBlock, format_option, format_sub_block
from opi.input.simple_keywords import Solvent

__all__ = (
    "BlockMoist",
    "MoistDrop",
    "MoistIswig",
    "MoistLpb",
    "MoistModel",
    "MoistMt",
    "MoistNonlocal",
    "MoistPcm",
    "MoistSlic",
    "MoistSolvent",
)


def _format_moist_value(value: Any) -> str:
    """
    Format a value of the `%moist` block for the ORCA input.

    Parameters
    ----------
    value : Any
        Value of an option.

    Returns
    -------
    str
        `true`/`false` for booleans, the value as text otherwise.
    """
    if isinstance(value, bool):
        return str(value).lower()
    return str(value)


class MoistSubBlock(SubBlock):
    """
    Sub-block of the `%moist` block, written as ``%<name> ... end`` with one option per line.

    ORCA requires the `%` in front of the names of the sub-blocks of `%moist`.
    Fields with value None are omitted.
    """

    model_config = ConfigDict(populate_by_name=True)

    def format_value(self, key: str, value: Any) -> str:
        """
        Format the value of an option of this sub-block.

        Parameters
        ----------
        key : str
            Name of the option as written to the input.
        value : Any
            Value of the option.

        Returns
        -------
        str
            The value as written to the input.
        """
        return _format_moist_value(value)

    def __str__(self) -> str:
        """
        Write the options of this sub-block, one ``<key> <value>`` line per option set, closed by
        ``end``; the `%moist` block writes ``%<name>`` in front.

        Returns
        -------
        str
            The sub-block, relative to column 0.
        """
        options = []
        for field_name, field in type(self).model_fields.items():
            value = getattr(self, field_name)
            if value is not None:
                key = field.alias or field_name
                options.append(f"{key} {self.format_value(key, value)}")
        return format_sub_block(options)


class MoistSolvent(MoistSubBlock):
    """Sub-block ``%solvent ... end`` of the `%moist` block: the solvent."""

    name: Solvent | str | None = None
    """Name or alias of a solvent of the solvent table, or ``conductor``."""
    epsilon: float | None = None
    """Static dielectric constant."""
    refrac: float | None = None
    """Refractive index."""
    temperature: float | None = None
    """Temperature in K (for LPB)."""
    ionic_strength: float | None = None
    """Ionic strength in mol/L of a 1:1 electrolyte (for LPB)."""

    def format_value(self, key: str, value: Any) -> str:
        """
        Format the value of an option, with the solvent name in quotes.

        Parameters
        ----------
        key : str
            Name of the option as written to the input.
        value : Any
            Value of the option.

        Returns
        -------
        str
            The value as written to the input.
        """
        if key == "name":
            return f'"{str(value).lower()}"'
        return super().format_value(key, value)


class MoistDrop(MoistSubBlock):
    """Sub-block ``%drop ... end`` of the `%moist` block: the DROP cavities (svdw, cfc, isodensity)."""

    tolerance: float | None = None
    """Tolerance of the cavity construction."""
    proj_level: Literal[3, 9] | None = None
    """Projection level: ``3`` (default) or ``9`` (difficult cases)."""
    proj_maxiter: int | None = None
    """Iterations of the projection."""
    wleb_prune: Annotated[int, Field(ge=0, le=5)] | None = None
    """Smooth removal of surface points of small weight, from ``0`` (off) to ``5``."""
    all_properties: bool | None = None
    """Compute all optional surface properties."""
    svdw_blend_k: float | None = None
    """SvdW: sharpness of the blend (larger: sharper features)."""
    svdw_blend_1b: float | None = None
    """SvdW: one-body weight."""
    svdw_blend_2b: float | None = None
    """SvdW: two-body weight."""
    svdw_blend_3b: float | None = None
    """SvdW: three-body weight."""
    cfc_a1: float | None = None
    """CFC: atomic-term exponent."""
    cfc_a2: float | None = None
    """CFC: pair-term exponent."""
    cfc_c: float | None = None
    """CFC: pair-term coupling."""
    isodensity_rho: float | None = None
    """Isodensity: isovalue in a.u."""
    isodensity_backend: Literal["moist", "orca"] | None = None
    """Isodensity: density from MOIST (``moist``, default) or from ORCA (``orca``)."""


class MoistMt(MoistSubBlock):
    """
    Sub-block ``%mt ... end`` of the `%moist` block: the marching-tetrahedra cavities (svdw_mt,
    cfc_mt).
    """

    spacing: float | None = None
    """Cell size of the mesh in bohr."""
    target_area: float | None = None
    """Area per surface point in bohr^2."""
    area_tolerance: float | None = None
    """Relative tolerance of the patch areas."""
    gaussian_scale: float | None = None
    """Initial Gaussian width scale."""
    weight_cutoff: float | None = None
    """Smallest kept switch value."""
    svdw_blend_k: float | None = None
    """SvdW: sharpness of the blend (larger: sharper features)."""
    svdw_blend_1b: float | None = None
    """SvdW: one-body weight."""
    svdw_blend_2b: float | None = None
    """SvdW: two-body weight."""
    svdw_blend_3b: float | None = None
    """SvdW: three-body weight."""
    cfc_a1: float | None = None
    """CFC: atomic-term exponent."""
    cfc_a2: float | None = None
    """CFC: pair-term exponent."""
    cfc_c: float | None = None
    """CFC: pair-term coupling."""


class MoistIswig(MoistSubBlock):
    """Sub-block ``%iswig ... end`` of the `%moist` block: the iSwiG cavity."""

    cut_f: float | None = None
    """Smallest kept switching value."""
    cut_a: float | None = None
    """Smallest kept area in bohr^2; replaces `cut_f` if larger than 0."""


class MoistPcm(MoistSubBlock):
    """Sub-block ``%pcm ... end`` of the `%moist` block: the solvers of the continuum models."""

    storage: Literal["dense", "matrix_free"] | None = None
    """Storage of the PCM matrices: ``dense`` (default) or ``matrix_free``."""
    solver: Literal["iterative", "dense"] | None = None
    """Solver: ``iterative`` (GMRES, default) or ``dense``."""
    solver_maxiter: int | None = None
    """Maximum number of solver iterations."""
    solver_restart: int | None = None
    """Krylov dimension before a restart."""
    solver_tol: float | None = None
    """Relative residual of the solver."""
    newton_tol: float | None = None
    """SLIC only: nonlinear residual."""
    newton_maxiter: int | None = None
    """SLIC only: Newton iterations."""


class MoistModel(MoistSubBlock):
    """
    Sub-block of one continuum model of the `%moist` block without settings of its own:
    ``%cpcm``, ``%cosmo``, ``%iefpcm``, ``%ssvpe``, ``%dpcm`` or ``%dpcm_original``.
    """

    epsilon: float | None = None
    """Dielectric constant for this model only."""


class MoistLpb(MoistSubBlock):
    """Sub-block ``%lpb ... end`` of the `%moist` block: the linearized Poisson-Boltzmann model."""

    ionic_strength: float | None = None
    """Ionic strength in mol/L; required unless `kappa` is given."""
    temperature: float | None = None
    """Temperature in K."""
    kappa: float | None = None
    """Inverse Debye length in 1/Angstrom; replaces `ionic_strength`."""
    epsilon: float | None = None
    """Dielectric constant for this model only."""


class MoistSlic(MoistSubBlock):
    """
    Sub-block ``%slic ... end`` of the `%moist` block: the SLIC model,
    h(E_n) = alpha tanh(beta E_n - gamma) + mu.
    """

    alpha: float | None = None
    """Parameter alpha (required)."""
    beta: float | None = None
    """Parameter beta, in inverse atomic units of the field."""
    gamma: float | None = None
    """Parameter gamma."""
    mu: float | None = None
    """Parameter mu, default alpha tanh(gamma)."""
    phi_static: float | None = None
    """Static potential in Eh/e; adds `phi_static` times the solute charge."""
    epsilon: float | None = None
    """Dielectric constant for this model only."""


class MoistNonlocal(MoistSubBlock):
    """Sub-block ``%nonlocal ... end`` of the `%moist` block: the nonlocal electrostatics model."""

    lambda_: float | None = Field(default=None, alias="lambda")
    """Correlation length in Angstrom (required; water: 20-24), written as ``lambda``."""
    eps_inf: float | None = None
    """High-frequency permittivity, default `refrac` squared."""
    eps_solute: float | None = None
    """Permittivity inside the cavity."""
    epsilon: float | None = None
    """Dielectric constant for this model only."""


class BlockMoist(BlockABC):
    """
    Class to model the %moist block in ORCA: the MOIST solvation and pressure models.

    The sub-blocks are written as ``%<name> ... end``, as ORCA requires.
    """

    _name: str = "moist"
    # > Cavity
    cavity: Literal["svdw", "isodensity", "cfc", "iswig", "svdw_mt", "cfc_mt"] | None = None
    """Cavity type: ``svdw`` (default), ``isodensity``, ``cfc``, ``iswig``, ``svdw_mt``, ``cfc_mt``."""
    num_leb: int | None = None
    """Lebedev points per atom; default from the integration grid."""
    radiiset: (
        Literal["gauss", "orca_radii", "cpcm_radii", "cosmo_radii", "smd", "bondi", "d3"] | None
    ) = None
    """
    Set of atomic radii: ``gauss`` (default), ``orca_radii``, ``cpcm_radii``, ``cosmo_radii``,
    ``smd``, ``bondi``, ``d3``.
    """
    scale_gauss: float | None = None
    """Scaling of the radii, with `radiiset` ``orca_radii`` only."""
    radius: dict[Annotated[int, Field(gt=0, le=118)], Annotated[float, Field(gt=0.0)]] | None = None
    """Radii of elements in Angstrom by atomic number, written as ``radius[Z] r``."""
    atomradii: dict[Annotated[int, Field(ge=0)], Annotated[float, Field(gt=0.0)]] | None = None
    """Radii of atoms in Angstrom by atom index (counting from 0), written as ``atomradii(i,r)``."""
    # > Continuum models
    pcmtype: (
        Literal[
            "cpcm",
            "cosmo",
            "iefpcm",
            "ssvpe",
            "lpb",
            "slic",
            "nonlocal",
            "dpcm",
            "dpcm_original",
        ]
        | None
    ) = None
    """
    Continuum model: ``cpcm``, ``cosmo``, ``iefpcm``, ``ssvpe``, ``lpb``, ``slic``, ``nonlocal``,
    ``dpcm``, ``dpcm_original``.
    """
    do_cpcm: bool | None = None
    """Switch the CPCM model on or off."""
    do_cosmo: bool | None = None
    """Switch the COSMO model on or off."""
    do_iefpcm: bool | None = None
    """Switch the IEF-PCM model on or off."""
    do_ssvpe: bool | None = None
    """Switch the SS(V)PE model on or off."""
    do_lpb: bool | None = None
    """Switch the LPB model on or off."""
    do_slic: bool | None = None
    """Switch the SLIC model on or off."""
    do_nonlocal: bool | None = None
    """Switch the nonlocal electrostatics model on or off."""
    do_dpcm: bool | None = None
    """Switch the DPCM model on or off."""
    epsilon: float | None = None
    """Dielectric constant; default from the solvent."""
    esp: Literal["exact", "gaussian", "ri"] | None = None
    """Solute potential: ``exact`` (default), ``gaussian``, ``ri``."""
    # > Pressure models
    do_pv: bool | None = None
    """Switch the pressure-volume work model on or off."""
    do_gostshyp: bool | None = None
    """Switch the GOSTSHYP pressure model on or off."""
    pressure: float | None = None
    """Pressure in GPa for the pV and GOSTSHYP models."""
    pv_pressure: float | None = None
    """Pressure in GPa for the pV model only."""
    gostshyp_pressure: float | None = None
    """Pressure in GPa for the GOSTSHYP model only."""
    # > Parallelization and printing
    nthreads: int | None = None
    """Threads of MOIST; default: the cores of the ORCA ranks; ``1`` disables parallelization."""
    debug: bool | None = None
    """Print debug output."""
    print_timing: bool | None = None
    """Print the timings of MOIST."""
    # > Sub-blocks
    solvent: MoistSolvent | None = None
    """The solvent (sub-block ``%solvent``)."""
    drop: MoistDrop | None = None
    """Settings of the DROP cavities (sub-block ``%drop``)."""
    mt: MoistMt | None = None
    """Settings of the marching-tetrahedra cavities (sub-block ``%mt``)."""
    iswig: MoistIswig | None = None
    """Settings of the iSwiG cavity (sub-block ``%iswig``)."""
    pcm: MoistPcm | None = None
    """Solvers of the continuum models (sub-block ``%pcm``)."""
    cpcm: MoistModel | None = None
    """Settings of the CPCM model (sub-block ``%cpcm``)."""
    cosmo: MoistModel | None = None
    """Settings of the COSMO model (sub-block ``%cosmo``)."""
    iefpcm: MoistModel | None = None
    """Settings of the IEF-PCM model (sub-block ``%iefpcm``)."""
    ssvpe: MoistModel | None = None
    """Settings of the SS(V)PE model (sub-block ``%ssvpe``)."""
    dpcm: MoistModel | None = None
    """Settings of the DPCM model (sub-block ``%dpcm``)."""
    dpcm_original: MoistModel | None = None
    """Settings of the original DPCM model (sub-block ``%dpcm_original``)."""
    lpb: MoistLpb | None = None
    """Settings of the LPB model (sub-block ``%lpb``)."""
    slic: MoistSlic | None = None
    """Settings of the SLIC model (sub-block ``%slic``)."""
    nonlocal_: MoistNonlocal | None = Field(default=None, alias="nonlocal")
    """Settings of the nonlocal electrostatics model (sub-block ``%nonlocal``)."""

    model_config = ConfigDict(populate_by_name=True)

    def format_orca(self) -> str:
        """
        Write the `%moist` block for the ORCA input.

        Returns
        -------
        str
            The block, with the sub-blocks written as ``%<name> ... end``.
        """
        s = f"%{self.name}\n"
        for key, value in self._arbitrary.items():
            s += format_option(key, value.lower())
        for field_name, field in type(self).model_fields.items():
            value = getattr(self, field_name)
            if value is None or field_name == "aftercoord":
                continue
            key = field.alias or field_name
            if isinstance(value, MoistSubBlock):
                s += format_option(f"%{key}", str(value))
            elif field_name == "radius":
                s += "".join(format_option(f"radius[{z}]", str(r)) for z, r in value.items())
            elif field_name == "atomradii":
                s += "".join(f"{BLOCK_INDENT}atomradii({i},{r})\n" for i, r in value.items())
            else:
                s += format_option(key, _format_moist_value(value))
        return s + "end"
