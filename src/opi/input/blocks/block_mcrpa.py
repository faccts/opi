from typing import Literal

from pydantic import field_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import NumList

__all__ = ("BlockMcrpa",)


class BlockMcrpa(BlockABC):
    """
    Class to model %mcrpa block in ORCA.

    Controls excited state calculations with MCRPA, i.e. CASSCF linear response theory on top of
    a converged CASSCF calculation.
    """

    _name: str = "mcrpa"

    # > General
    nroots: int | None = None
    """The number of desired roots (default 0)."""
    tolr: float | None = None
    """Convergence threshold for the residual norm (default 10^-5)."""
    printwf: Literal["cfg", "csf", "det"] | None = None
    """
    Basis in which the CI part is printed. Options are ``CFG`` – configuration basis (default);
    ``CSF`` – CSF basis; ``DET`` – determinant basis.
    """
    tolprint: float | None = None
    """Threshold for printing elements of the excitation vector (default 10^-2)."""
    maxred: int | None = None
    """Maximum size of the reduced space for all vectors in total (default 200)."""
    maxiter: int | None = None
    """Maximum number of (Davidson) iterations (default 100)."""
    tda: bool | None = None
    """Switch off full TD-CASSCF (Tamm-Dancoff approximation, default ``false``)."""
    # > Analysis
    donto: bool | None = None
    """Generate Natural Transition Orbitals for all converged roots (default ``false``)."""
    ntothresh: float | None = None
    """Threshold for printing NTO occupation numbers (default 10^-3)."""
    # > Core excitations
    docvs: bool | None = None
    """Toggle core valence separation (CVS) for XAS (default ``false``)."""
    orbwin: NumList | None = None
    """
    First and last inactive and virtual MO, respectively (``i0,i1,a0,a1``); ``-1`` means no
    restriction.
    """
    # > Preconditioner
    precond: Literal["full", "diag"] | None = None
    """
    Preconditioner. Options are ``full`` – P-space preconditioner using parts of the exact Hessian
    matrix (default, recommended); ``diag`` – diagonal preconditioner using approximate diagonal
    Hessian elements.
    """
    preconmaxred: int | None = None
    """Dimension of the exact Hessian (P space) for preconditioning (default 400)."""
    doorbresp: bool | None = None
    """Include orbital response; ``false`` gives the CAS-CI method (default ``true``)."""
    # > Transition moments
    docd: bool | None = None
    """Circular dichroism calculation (default ``true``)."""
    dodipolelength: bool | None = None
    """Electric moments in a length formulation (default ``true``)."""
    dodipolevelocity: bool | None = None
    """Electric moments in a velocity formulation (default ``true``)."""
    dofullsemiclassical: bool | None = None
    """Request the calculation of complete semiclassical multipolar moments (default ``false``)."""
    decomposefosc: bool | None = None
    """
    Request the decomposition of the oscillator strengths in a multipolar expansion (default
    ``false``).
    """

    @field_validator("orbwin", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: NumList | list[int]) -> NumList:
        """
        Parameters
        ----------
        inp : NumList | list[int]
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp
