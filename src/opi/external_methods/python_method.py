"""
Use a Python function as external method for energies, gradients and Hessians in ORCA.

The function runs in the Python process that runs ORCA, so a model stays loaded between the
calculations and needs neither a separate environment nor an importable module. ORCA calls the
small script `opi_ext_client` for every calculation, which hands it to a `PythonMethodServer`
in this process.

Example
-------
::

    def harmonic(request: ExtRequest) -> ExtResult:
        displacement = request.coordinates - reference
        return ExtResult(
            energy=0.5 * k * np.sum(displacement**2),
            gradient=k * displacement,
        )

    with PythonMethodServer(harmonic) as server:
        server.method().add_to(calc.input)
        calc.write_and_run()

An ASE calculator is used with `PythonMethodServer(ase_method(calculator))`.
"""

from __future__ import annotations

import argparse
import json
import secrets
import shutil
import sys
import sysconfig
import threading
import traceback
import urllib.error
import urllib.request
from collections.abc import Callable, Sequence
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import TracebackType
from typing import TYPE_CHECKING, Any, Self

import numpy as np

from opi.external_methods.interface import (
    ExtRequest,
    ExtResult,
    read_ext_request,
    write_engrad,
    write_hessian,
    write_point_charge_gradient,
)
from opi.external_methods.method import ExternalMethod
from opi.utils.ase import requires_ase
from opi.utils.units import AU_TO_ANGST, AU_TO_EV

if TYPE_CHECKING:
    from ase import Atoms as AseAtoms  # noqa: F401

__all__ = (
    "CLIENT_NAME",
    "PythonMethod",
    "PythonMethodServer",
    "ase_method",
    "client_main",
    "find_client_executable",
)

CLIENT_NAME = "opi_ext_client"
"""Name of the script that ORCA calls to reach a `PythonMethodServer`."""

PythonMethod = Callable[[ExtRequest], ExtResult]
"""Function that computes the result of a calculation requested by ORCA."""

_EXTINP_SUFFIX = ".extinp.tmp"


def find_client_executable() -> Path:
    """
    Find the script `opi_ext_client` that is installed together with OPI.

    Returns
    -------
    Path
        Absolute path of the script.

    Raises
    ------
    FileNotFoundError
        If the script is not found in the scripts folder of the running Python environment or
        on `$PATH`.
    """
    scripts = sysconfig.get_path("scripts")
    found = (scripts and shutil.which(CLIENT_NAME, path=scripts)) or shutil.which(CLIENT_NAME)
    if not found:
        raise FileNotFoundError(
            f"Could not find '{CLIENT_NAME}', which is installed together with OPI. Reinstall OPI"
            " in the running Python environment."
        )
    return Path(found).resolve()


def _check_result(request: ExtRequest, result: ExtResult) -> tuple[float, Any, Any, Any]:
    """Check the result of the function against the request and return it as numpy arrays."""
    if not isinstance(result, ExtResult):
        raise TypeError(f"The method must return an ExtResult, got {type(result).__name__}.")
    energy = float(result.energy)
    if not np.isfinite(energy):
        raise ValueError(f"The energy is not finite: {energy}.")
    ndim = 3 * request.natoms

    gradient = None
    if request.gradient:
        if result.gradient is None:
            raise ValueError("ORCA requested the gradient, but the method returned none.")
        gradient = np.asarray(result.gradient, dtype=np.float64)
        if gradient.size != ndim or gradient.shape not in ((request.natoms, 3), (ndim,)):
            raise ValueError(
                f"The gradient must have shape ({request.natoms}, 3) or ({ndim},), got"
                f" {gradient.shape}."
            )
        if not np.all(np.isfinite(gradient)):
            raise ValueError("The gradient is not finite.")

    pc_gradient = None
    if request.gradient and request.point_charges is not None:
        if result.point_charge_gradient is None:
            raise ValueError(
                "ORCA passed point charges and requested the gradient, but the method returned no"
                " gradient for the point charges."
            )
        pc_gradient = np.asarray(result.point_charge_gradient, dtype=np.float64)
        expected = (len(request.point_charges), 3)
        if pc_gradient.shape != expected:
            raise ValueError(
                f"The point charge gradient must have shape {expected}, got {pc_gradient.shape}."
            )
        if not np.all(np.isfinite(pc_gradient)):
            raise ValueError("The point charge gradient is not finite.")

    hessian = None
    if request.hessian:
        if result.hessian is None:
            raise ValueError("ORCA requested the Hessian, but the method returned none.")
        hessian = np.asarray(result.hessian, dtype=np.float64)
        if hessian.shape != (ndim, ndim):
            raise ValueError(f"The Hessian must have shape ({ndim}, {ndim}), got {hessian.shape}.")
        if not np.all(np.isfinite(hessian)):
            raise ValueError("The Hessian is not finite.")
    return energy, gradient, hessian, pc_gradient


class _HttpServer(ThreadingHTTPServer):
    """HTTP server that knows the `PythonMethodServer` it serves."""

    daemon_threads = True

    def __init__(self, address: tuple[str, int], owner: PythonMethodServer) -> None:
        super().__init__(address, _Handler)
        self.owner = owner


class _Handler(BaseHTTPRequestHandler):
    """Endpoints `GET /healthz` and `POST /calculate`."""

    server: _HttpServer

    def do_GET(self) -> None:
        if self.path == "/healthz":
            self._reply(HTTPStatus.OK, {"status": "ok"})
        else:
            self._reply(HTTPStatus.NOT_FOUND, {"status": "error", "error": "Unknown endpoint."})

    def do_POST(self) -> None:
        if self.path != "/calculate":
            self._reply(HTTPStatus.NOT_FOUND, {"status": "error", "error": "Unknown endpoint."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length))
            token = str(body["token"])
            extinp = Path(body["extinp"])
        except (ValueError, KeyError, TypeError):
            self._reply(HTTPStatus.BAD_REQUEST, {"status": "error", "error": "Invalid request."})
            return
        owner = self.server.owner
        if not secrets.compare_digest(token.encode(), owner.token.encode()):
            self._reply(HTTPStatus.FORBIDDEN, {"status": "error", "error": "Invalid token."})
            return
        try:
            owner.calculate(extinp)
        except Exception:
            error = traceback.format_exc()
            owner.errors.append(error)
            self._reply(HTTPStatus.INTERNAL_SERVER_ERROR, {"status": "error", "error": error})
            return
        self._reply(HTTPStatus.OK, {"status": "ok"})

    def _reply(self, status: HTTPStatus, content: dict[str, str]) -> None:
        data = json.dumps(content).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *_args: Any) -> None:
        """Do not log requests."""


class PythonMethodServer:
    """
    Server in this Python process that answers the calculations ORCA requests from an external
    method with a Python function.

    The server runs in a background thread. It is started with `start()` or by entering the object
    as context manager, and it is stopped with `stop()` or when the context is left. It listens on
    localhost only and requires a random token, which `method()` passes to ORCA.

    Errors raised by the function are sent to ORCA, which stops the calculation, and are kept in
    `errors`.
    """

    def __init__(
        self,
        function: PythonMethod,
        /,
        *,
        max_parallel: int = 1,
        host: str = "127.0.0.1",
        port: int | None = None,
    ) -> None:
        """
        Parameters
        ----------
        function : PythonMethod
            Function that receives an `ExtRequest` and returns an `ExtResult`.
        max_parallel : int, default: 1
            Largest number of calls of `function` at the same time. ORCA requests calculations in
            parallel, e.g. for numerical frequencies or NEB images, when it runs on several cores.
            Keep 1 unless `function` is thread-safe.
        host : str, default: "127.0.0.1"
            Address the server binds to.
        port : int | None, default: None
            Port of the server. None picks a free port.
        """
        if max_parallel < 1:
            raise ValueError(f"'max_parallel' must be positive, got {max_parallel}.")
        self.function = function
        self.max_parallel = max_parallel
        self.host = host
        self.requested_port = port
        self.port: int | None = None
        # > Hex, so that the token never starts with "-" and is not mistaken for an option
        self.token = secrets.token_hex(32)
        self.errors: list[str] = []
        self.ncalls = 0
        self._slots = threading.BoundedSemaphore(max_parallel)
        self._count_lock = threading.Lock()
        self._httpd: _HttpServer | None = None
        self._thread: threading.Thread | None = None

    @property
    def address(self) -> str:
        """Address of the server as `host:port`."""
        if self.port is None:
            raise RuntimeError("The server has not been started yet.")
        return f"{self.host}:{self.port}"

    def is_running(self) -> bool:
        """Whether the server is running."""
        return self._thread is not None and self._thread.is_alive()

    def method(self) -> ExternalMethod:
        """
        External method that sends the ORCA calculations to this server.

        Returns
        -------
        ExternalMethod
        """
        return ExternalMethod(
            find_client_executable(), ("--server", self.address, "--token", self.token)
        )

    def calculate(self, extinp: Path, /) -> None:
        """
        Answer the calculation that ORCA requests in an extinp file.

        Reads the request, calls the function and writes `<basename>.engrad`, and if needed
        `<basename>.hess` and `<basename>.pcgrad`, next to the extinp file. Old result files are
        removed first, so ORCA never reads the result of an earlier calculation.

        Parameters
        ----------
        extinp : Path
            Absolute path of the extinp file written by ORCA, `<basename>.extinp.tmp`.
        """
        if not extinp.is_absolute() or not extinp.name.endswith(_EXTINP_SUFFIX):
            raise ValueError(f"Expected the absolute path of a '*{_EXTINP_SUFFIX}' file: {extinp}")
        request = read_ext_request(extinp)
        engrad, hess, pcgrad = (
            extinp.parent / f"{request.basename}.{suffix}"
            for suffix in ("engrad", "hess", "pcgrad")
        )
        engrad.unlink(missing_ok=True)
        if request.hessian:
            hess.unlink(missing_ok=True)
        if request.point_charges is not None:
            pcgrad.unlink(missing_ok=True)

        with self._slots:
            with self._count_lock:
                self.ncalls += 1
            result = self.function(request)
        energy, gradient, hessian, pc_gradient = _check_result(request, result)

        if hessian is not None:
            write_hessian(hess, hessian)
        if pc_gradient is not None:
            write_point_charge_gradient(pcgrad, pc_gradient)
        write_engrad(engrad, request.natoms, energy, gradient)

    def start(self) -> None:
        """
        Start the server in a background thread.

        Raises
        ------
        RuntimeError
            If the server is already running.
        """
        if self.is_running():
            raise RuntimeError(f"The server is already running at {self.address}.")
        self._httpd = _HttpServer((self.host, self.requested_port or 0), self)
        self.port = self._httpd.server_address[1]
        self._thread = threading.Thread(
            target=self._httpd.serve_forever, name=f"PythonMethodServer-{self.port}", daemon=True
        )
        self._thread.start()

    def stop(self) -> None:
        """Stop the server. Calculations that are running are finished first."""
        if self._httpd is None:
            return
        self._httpd.shutdown()
        self._httpd.server_close()
        if self._thread is not None:
            self._thread.join()
        self._httpd = None
        self._thread = None
        self.port = None

    def __enter__(self) -> Self:
        self.start()
        return self

    def __exit__(
        self,
        _exc_type: type[BaseException] | None,
        _exc_value: BaseException | None,
        _traceback: TracebackType | None,
    ) -> None:
        self.stop()


@requires_ase
def ase_method(calculator: Any, /) -> PythonMethod:
    """
    Wrap an ASE calculator as method for `PythonMethodServer`.

    Charge and multiplicity are stored in `atoms.info["charge"]` and `atoms.info["spin"]`, as
    machine-learned potentials like UMA expect them. Point charges and Hessians are not
    supported.

    Parameters
    ----------
    calculator : ase.calculators.calculator.Calculator
        ASE calculator for energies and forces.

    Returns
    -------
    PythonMethod
    """

    def method(request: ExtRequest) -> ExtResult:
        if request.point_charges is not None:
            raise ValueError("ase_method does not support point charges.")
        if request.hessian:
            raise ValueError("ase_method does not support Hessians.")
        atoms = AseAtoms(
            symbols=list(request.elements),
            positions=request.coordinates * AU_TO_ANGST,
            calculator=calculator,
        )
        atoms.info["charge"] = request.charge
        atoms.info["spin"] = request.multiplicity
        energy = float(np.asarray(atoms.get_potential_energy())) / AU_TO_EV
        gradient = None
        if request.gradient:
            # > Forces in eV/Angstrom to the gradient in Eh/Bohr
            gradient = -np.asarray(atoms.get_forces()) * AU_TO_ANGST / AU_TO_EV
        return ExtResult(energy=energy, gradient=gradient)

    return method


def client_main(argv: Sequence[str] | None = None) -> int:
    """
    Entry point of `opi_ext_client`: send a calculation requested by ORCA to a
    `PythonMethodServer`.

    ORCA calls it as `opi_ext_client <basename>.extinp.tmp --server host:port --token TOKEN`.

    Parameters
    ----------
    argv : Sequence[str] | None, default: None
        Command line arguments. None uses `sys.argv`.

    Returns
    -------
    int
        0 if the server wrote the result, 1 otherwise.
    """
    parser = argparse.ArgumentParser(
        prog=CLIENT_NAME, description="Send an ORCA ExtOpt calculation to a PythonMethodServer."
    )
    parser.add_argument("extinp", type=Path, help="extinp file written by ORCA")
    parser.add_argument("--server", required=True, help="address of the server as host:port")
    parser.add_argument("--token", required=True, help="token of the server")
    parser.add_argument("--timeout", type=float, default=None, help="seconds to wait at most")
    args = parser.parse_args(argv)

    payload = json.dumps({"token": args.token, "extinp": str(args.extinp.resolve())}).encode()
    request = urllib.request.Request(
        f"http://{args.server}/calculate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    # > No proxy: the server runs on this machine.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(request, timeout=args.timeout) as response:
            response.read()
    except urllib.error.HTTPError as err:
        detail = err.read().decode(errors="replace")
        try:
            detail = json.loads(detail)["error"]
        except (ValueError, KeyError, TypeError):
            pass
        print(f"{CLIENT_NAME}: the calculation failed:\n{detail}", file=sys.stderr)
        return 1
    except (urllib.error.URLError, OSError) as err:
        print(f"{CLIENT_NAME}: could not reach the server at {args.server}: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(client_main())
