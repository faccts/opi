from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import NumList

__all__ = ("BlockElprop",)


class BlockElprop(BlockABC):
    """
    Class to model %elprop block in ORCA.

    Requests electric properties such as dipole and quadrupole moments and polarizabilities.
    """

    _name: str = "elprop"
    printlevel: int | None = None
    """Control ``%elprop`` output verbosity (default ``2``)."""
    dipole: bool | None = None
    """Request the electric dipole moment."""
    quadrupole: bool | None = None
    """Request the electric quadrupole moment."""
    polarvelocity: bool | None = None
    """Request the polarizability with respect to velocity perturbations."""
    polardipquad: bool | None = None
    """Request the dipole-quadrupole polarizability."""
    polarquadquad: bool | None = None
    """Request the quadrupole-quadrupole polarizability."""
    kinetic: bool | None = None
    efield: float | None = None
    polar: bool | Literal["analytic", "semianalytic", "numeric"] | None = None
    """
    Request the dipole-dipole polarizability (``true``; ``1`` is equivalent). The former seminumeric
    and fully numeric options are not supported anymore.
    """
    hyperpol: bool | None = None
    """Request the static first dip/dip/dip hyperpolarizability."""
    freq_r: float | None = None
    """Set a purely real frequency for dynamic polarizabilities (default ``0.00``)."""
    freq_i: float | None = None
    """Set a purely imaginary frequency for dynamic polarizabilities (default ``0.00``)."""
    freq_real: float | None = None
    freq_imag: float | None = None
    dipoleatom: bool | None = None
    """Request atomic decomposition of the dipole moment."""
    quadrupoleatom: bool | None = None
    """Request atomic decomposition of the quadrupole moment."""
    polaratom: bool | int | None = None
    """Request atomic decomposition of the dipole-dipole polarizability."""
    solver: Literal["cg", "diis", "pople"] | None = None
    """
    Linear-response solver (alias of ``%method Z_Solver``). Options are ``pople`` – Pople solver
    (default); ``diis`` – DIIS solver; ``cg`` – CG solver.
    """
    maxiter: int | None = None
    """Maximum number of CP-SCF iterations (default ``64``)."""
    maxdiis: int | None = None
    """Maximum DIIS subspace dimension (default ``5``)."""
    tol: float | None = None
    """Convergence threshold for the CP-SCF equations (norm of the residual, default ``1e-3``)."""
    shift: float | None = None
    """Level shift used in the DIIS solver (default ``0.2``)."""
    levelshift: float | None = None
    """Level shift of the CP-SCF solver (alias of ``%method Z_Shift``)."""
    origin: (
        Literal[
            "centerofmass",
            "centerofnuccharge",
            "centerofnuclearcharge",
            "centerofelcharge",
            "centerofspindens",
            "centerofspindensity",
        ]
        | NumList
        | None
    ) = None
    """
    Gauge origin for origin-dependent electric properties. Options are ``centerofmass`` – center of
    mass (default); ``centerofelcharge`` – center of electric charge; ``centerofnuccharge`` – center
    of nuclear charge; ``centerofspindens`` – center of spin density; ``[N]`` – position of atom N
    (starting at 0); ``[x, y, z]`` – explicit position in coordinate input units (Angstrom by
    default).
    """

    @field_validator("origin", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: NumList | str | list[int] | list[float]) -> NumList | str:
        """
        Parameters
        ----------
        inp : NumList | str | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        else:
            return inp
