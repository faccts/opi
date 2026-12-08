from typing import Literal

from opi.input.blocks import BlockABC

__all__ = ("BlockCasresp",)


class BlockCasresp(BlockABC):
    """
    Class to model %casresp block in ORCA.

    Controls the solver, printing and preconditioner of the CASSCF linear response equations
    that are solved for second-derivative properties at the CASSCF level.
    """

    _name: str = "casresp"

    # > Convergence
    tolr: float | None = None
    """
    Convergence threshold for the residual norm of the linear response equations (default the
    tightest reasonable threshold based on the CASSCF convergence).
    """
    normtype: Literal["euclidean", "maximum", "absmax", "taxicab"] | None = None
    """
    Norm used for the convergence check. Options are ``Euclidean`` – Euclidean norm (default);
    ``Maximum`` or ``AbsMax`` – absolute maximum vector element (infinity norm); ``Taxicab`` –
    taxicab (Manhattan) norm.
    """
    maxiter: int | None = None
    """Maximum number of iterations (default 64)."""
    normalizevecs: bool | None = None
    """Use normalized RHS vectors for the solution of the linear response equations."""
    vectorstorage: Literal["incore", "ram", "disk"] | None = None
    """
    Storage of the RHS and solution vectors. Options are ``InCore`` or ``RAM`` – in memory
    (default); ``Disk`` – on disk.
    """
    # > Printing
    printrhsvec: bool | None = None
    """Print significant contributions to the RHS vector (default ``false``)."""
    printrspvec: bool | None = None
    """Print significant contributions to the response vector (default ``false``)."""
    printwf: Literal["cfg", "csf", "det"] | None = None
    """
    Basis in which the CI part of the RHS/response vector is printed. Options are ``CFG`` –
    configuration basis (default); ``CSF`` – CSF basis; ``DET`` – determinant basis.
    """
    tolprintvec: float | None = None
    """Threshold to print a contribution to the RHS/response vector (default 10^-2)."""
    # > Preconditioner
    precondtype: Literal["full", "diag", "none"] | None = None
    """
    Preconditioner of the residual vector. Options are ``full`` – full preconditioner (default,
    requires aux basis); ``diag`` – diagonal preconditioner (requires aux basis); ``none`` – no
    preconditioning.
    """
    precondmaxred: int | None = None
    """Subspace Hessian dimension for the preconditioner (default 400)."""
    doorbresp: bool | None = None
    """Include orbital response (default ``true``)."""
    # > Solver
    solver: Literal["pople", "diis", "davidson", "bhp", "cg"] | None = None
    """
    Linear equation solver. Options are ``DAVIDSON`` – Davidson-type algorithm (default); ``BHP`` –
    alias of ``DAVIDSON``; ``POPLE`` – Pople algorithm; ``DIIS`` – DIIS extrapolation algorithm;
    ``CG`` – conjugate gradient algorithm.
    """
    maxdiis: int | None = None
    """Maximum DIIS subspace size (for DIIS solver only, default 10)."""
    shift: float | None = None
    """DIIS level shift parameter (for DIIS solver only, default 0.0)."""
    dolocking: bool | None = None
    """
    Lock solutions to perturbations as they meet convergence criteria (for Davidson solver only,
    default: ``true``).
    """
    doolsen: bool | None = None
    """Use Olsen preconditioner (for Davidson solver only, default ``false``)."""
    maxred: int | None = None
    """Maximum size of the reduced space per RHS (for Davidson solver only, default 200)."""
