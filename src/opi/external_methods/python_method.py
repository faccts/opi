"""
Use a Python function as external method for energies, gradients and Hessians in ORCA.

The function runs in the Python process that runs ORCA, so a model stays loaded between the
calculations and needs neither a separate environment nor an importable module. ORCA calls the
small script `opi_ext_client` for every calculation, which hands it to a `PythonMethodServer`
in this process. The server listens on a loopback address only and accepts only requests with
its token, which ORCA inherits through the environment.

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

import ipaddress
import json
import os
import queue
import secrets
import shutil
import sys
import sysconfig
import tempfile
import threading
import traceback
from collections.abc import Callable
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import TracebackType
from typing import TYPE_CHECKING, Any, Self

import numpy as np
import numpy.typing as npt

from opi import ext_client
from opi.ext_client import CLIENT_NAME, token_variable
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
    "PythonMethod",
    "PythonMethodServer",
    "ase_method",
    "find_client_executable",
)

PythonMethod = Callable[[ExtRequest], ExtResult]
"""Function that computes the result of a calculation requested by ORCA."""

_EXTINP_SUFFIX = ".extinp.tmp"
# > Largest request body in bytes. A request holds only the token and a path.
_MAX_REQUEST_SIZE = 64 * 1024
# > Largest difference between the Hessian and its transpose, relative to its largest element
# > (at least 1 Eh/Bohr^2), that is accepted and averaged out.
_HESSIAN_SYMMETRY_TOLERANCE = 1e-3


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
        If the script is not found in the scripts folder of the running Python environment, in
        the scripts folder of user installations (`pip install --user`) or on `$PATH`.
    """
    folders = [
        sysconfig.get_path("scripts"),
        sysconfig.get_path("scripts", sysconfig.get_preferred_scheme("user")),
    ]
    found = next(
        (path for folder in folders if folder and (path := shutil.which(CLIENT_NAME, path=folder))),
        None,
    ) or shutil.which(CLIENT_NAME)
    if not found:
        raise FileNotFoundError(
            f"Could not find '{CLIENT_NAME}', which is installed together with OPI. Reinstall OPI"
            " in the running Python environment."
        )
    return Path(found).resolve()


_CLIENT_FOLDER_PREFIX = "opi_ext_"


def _make_client_folder() -> Path:
    """
    Create a private folder for the client script, named after the process of the server.

    Folders of servers whose process was killed, e.g. by the out-of-memory killer, are removed
    first, as their server could not remove them.
    """
    _remove_stale_client_folders(Path(tempfile.gettempdir()))
    return Path(tempfile.mkdtemp(prefix=f"{_CLIENT_FOLDER_PREFIX}{os.getpid()}_"))


def _remove_stale_client_folders(root: Path, /) -> None:
    """Remove client folders of this user in `root` whose server process does not exist anymore."""
    if os.name != "posix":
        return
    for folder in root.glob(f"{_CLIENT_FOLDER_PREFIX}*_*"):
        pid = folder.name.removeprefix(_CLIENT_FOLDER_PREFIX).partition("_")[0]
        if not pid.isdigit() or int(pid) == os.getpid():
            continue
        try:
            if not folder.is_dir() or folder.stat().st_uid != os.getuid():
                continue
            # > Signal 0 only checks whether the process exists
            os.kill(int(pid), 0)
        except ProcessLookupError:
            shutil.rmtree(folder, ignore_errors=True)
        except OSError:
            continue


def _write_fast_client(folder: Path, /) -> Path | None:
    """
    Write the client as a script that the running Python starts with `-I -S`.

    ORCA starts the client for every calculation. Without the `site` module and without the `opi`
    package, Python starts in about a fifth of the time of the installed console script. The
    flags can only be set in the shebang line, which needs the absolute path of the Python
    interpreter, so the script is written when the server starts.

    Returns
    -------
    Path | None
        Path of the script, or None if the script cannot be used here: not on POSIX, a path with
        whitespace or quotes, a shebang line that is too long, or a folder on a file system that
        does not allow to execute files. The installed console script is used then.
    """
    python = sys.executable
    shebang = f"#!{python} -IS\n"
    # > 127 bytes is the shortest limit of the shebang line among the supported systems
    if os.name != "posix" or not python or len(shebang.encode()) > 127:
        return None
    if any(char in f"{python}{folder}" for char in " \t\n\r\"'"):
        return None
    if os.statvfs(folder).f_flag & os.ST_NOEXEC:
        return None
    script = folder / CLIENT_NAME
    source = Path(ext_client.__file__).read_text(encoding="utf-8")
    script.write_text(shebang + source, encoding="utf-8")
    script.chmod(0o700)
    return script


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
        # > Noise, e.g. from float32 models, is averaged out. A larger asymmetry points to a
        # > wrong ordering of the rows or columns.
        asymmetry = float(np.max(np.abs(hessian - hessian.T)))
        scale = max(1.0, float(np.max(np.abs(hessian))))
        if asymmetry > _HESSIAN_SYMMETRY_TOLERANCE * scale:
            raise ValueError(
                f"The Hessian is not symmetric: the largest difference to its transpose is"
                f" {asymmetry:.3e} Eh/Bohr^2."
            )
        hessian = 0.5 * (hessian + hessian.T)
    return energy, gradient, hessian, pc_gradient


class _HttpServer(ThreadingHTTPServer):
    """HTTP server that knows the `PythonMethodServer` it serves."""

    # > Handler threads are joined when the server is closed, so running calculations finish.
    daemon_threads = False
    block_on_close = True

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
            if not 0 < length <= _MAX_REQUEST_SIZE:
                raise ValueError(f"Invalid request size: {length}")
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
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            # > The client is gone, e.g. because ORCA was stopped. Nobody waits for the reply.
            pass

    def log_message(self, *_args: Any) -> None:
        """Do not log requests."""


class PythonMethodServer:
    """
    Server in this Python process that answers the calculations ORCA requests from an external
    method with a Python function.

    The server runs in a background thread. It is started with `start()` or by entering the object
    as context manager, and it is stopped with `stop()` or when the context is left. It listens on
    a loopback address only and requires a random token. While the server runs, the token is in
    the environment variable `OPI_EXT_TOKEN_<port>` of this process, from which ORCA and the
    client inherit it.

    Errors raised by the function are sent to ORCA, which stops the calculation, and are kept in
    `errors`.
    """

    def __init__(
        self,
        function: PythonMethod,
        /,
        *,
        max_parallel: int | None = None,
        host: str = "127.0.0.1",
        port: int | None = None,
    ) -> None:
        """
        Parameters
        ----------
        function : PythonMethod
            Function that receives an `ExtRequest` and returns an `ExtResult`.
        max_parallel : int | None, default: None
            Largest number of calls of `function` at the same time. ORCA requests calculations in
            parallel, e.g. for GOAT workers, numerical frequencies or NEB images, when it runs on
            several cores. None uses the attribute `max_parallel` of `function` if it has one, e.g.
            the number of calculators given to `ase_method`, and 1 otherwise. Use more than 1 only
            if `function` is thread-safe.
        host : str, default: "127.0.0.1"
            IPv4 loopback address the server binds to.
        port : int | None, default: None
            Port of the server. None picks a free port.
        """
        if max_parallel is None:
            max_parallel = int(getattr(function, "max_parallel", 1))
        if max_parallel < 1:
            raise ValueError(f"'max_parallel' must be positive, got {max_parallel}.")
        try:
            loopback = ipaddress.IPv4Address(host).is_loopback
        except ValueError:
            loopback = False
        if not loopback:
            raise ValueError(
                f"'host' must be an IPv4 loopback address like 127.0.0.1, got {host!r}."
            )
        self.function = function
        self.max_parallel = max_parallel
        self.host = host
        self.requested_port = port
        self.port: int | None = None
        self.token = secrets.token_hex(32)
        self.errors: list[str] = []
        self.ncalls = 0
        self._slots = threading.BoundedSemaphore(max_parallel)
        self._count_lock = threading.Lock()
        self._httpd: _HttpServer | None = None
        self._thread: threading.Thread | None = None
        self._client_folder: Path | None = None
        self._client: Path | None = None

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

        Call it again after the server was restarted: without a fixed `port`, the server listens
        on a new port after every start.

        Returns
        -------
        ExternalMethod
        """
        client = self._client or find_client_executable()
        return ExternalMethod(client, ("--server", self.address))

    def calculate(self, extinp: Path, /) -> None:
        """
        Answer the calculation that ORCA requests in an extinp file.

        Reads the request, calls the function and writes `<basename>.engrad`, and if needed
        `<basename>.hess` and `<basename>.pcgrad`, next to the extinp file. Old result files are
        removed first, so ORCA never reads the result of an earlier calculation, and so is the
        error file of the client from an earlier failed run.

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
        Path(ext_client.error_file(str(extinp))).unlink(missing_ok=True)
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
        # > Leftovers of a server whose thread ended without `stop()`
        self._release()
        self._httpd = _HttpServer((self.host, self.requested_port or 0), self)
        self.port = self._httpd.server_address[1]
        os.environ[token_variable(self.port)] = self.token
        self._client_folder = _make_client_folder()
        self._client = _write_fast_client(self._client_folder)
        self._thread = threading.Thread(
            target=self._httpd.serve_forever, name=f"PythonMethodServer-{self.port}", daemon=True
        )
        self._thread.start()

    def stop(self) -> None:
        """
        Stop the server. Calculations that are running are finished first, so this waits for the
        function to return.
        """
        if self._httpd is None:
            return
        if self.is_running():
            self._httpd.shutdown()
        self._release()

    def _release(self) -> None:
        """
        Close the socket, wait for the threads, remove the token from the environment and the
        client script.
        """
        if self._httpd is not None:
            self._httpd.server_close()
        if self._thread is not None:
            self._thread.join()
        if self.port is not None:
            os.environ.pop(token_variable(self.port), None)
        if self._client_folder is not None:
            shutil.rmtree(self._client_folder, ignore_errors=True)
        self._httpd = None
        self._thread = None
        self.port = None
        self._client_folder = None
        self._client = None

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
def ase_method(*calculators: Any) -> PythonMethod:
    """
    Wrap one or more ASE calculators as method for `PythonMethodServer`.

    An ASE calculator keeps state and is not thread-safe, so it handles one calculation at a time.
    Pass several calculators to run calculations in parallel, e.g. for the workers of GOAT or the
    images of NEB. The server then runs as many calculations at the same time as there are
    calculators, unless its `max_parallel` is given::

        calculators = [mace_mp() for _ in range(4)]
        with PythonMethodServer(ase_method(*calculators)) as server:
            ...

    Every calculation takes a free calculator and waits if none is free.

    How many calculators to pass depends on the job, because ORCA asks for calculations in
    parallel only for some of them, never more than its number of cores:

    - Optimizations, single points and MD ask for one calculation at a time. One calculator
      that uses all cores is fastest.
    - GOAT, NEB and numerical Hessians (`NumFreq`) on n cores ask for up to n calculations at a
      time. n calculators with one thread each are fastest.

    Machine-learned potentials based on PyTorch use all cores by default. The number of threads
    applies to the whole Python process, so set it to the number of cores divided by the number
    of calculators, e.g. `torch.set_num_threads(1)` for four calculators on four cores. Otherwise
    the calculators compete for the cores and are much slower. Every calculator holds its own copy
    of the model, which matters for the memory of a GPU.

    Charge and multiplicity are stored in `atoms.info["charge"]` and `atoms.info["spin"]`, as
    machine-learned potentials like UMA expect them. The calculator is reset before every
    calculation, because ASE reuses a result for the same geometry even if charge or multiplicity
    changed.

    Hessians, e.g. for `Freq` or the initial Hessian of `OptTS`, are taken from
    `calculator.get_hessian(atoms)` in eV/Angstrom^2, as MACE and AIMNet2 provide it. Calculators
    without it need `NumFreq`, for which ORCA computes the Hessian from gradients. Point charges
    are not supported.

    Parameters
    ----------
    *calculators : ase.calculators.calculator.Calculator
        ASE calculators for energies and forces, at least one. Each must be a separate object.

    Returns
    -------
    PythonMethod

    Raises
    ------
    ValueError
        If no calculator is given or the same calculator is given more than once.
    """
    if not calculators:
        raise ValueError("ase_method needs at least one ASE calculator.")
    if len({id(calculator) for calculator in calculators}) != len(calculators):
        raise ValueError(
            "The same ASE calculator was given more than once. Parallel calculations need"
            " separate calculators, e.g. [mace_mp() for _ in range(4)]."
        )
    return _AseMethod(calculators)


class _AseMethod:
    """
    Method of `ase_method`: a pool of ASE calculators, of which every calculation takes a free one.

    Attributes
    ----------
    max_parallel : int
        Number of calculators, which `PythonMethodServer` uses as its default `max_parallel`.
    """

    def __init__(self, calculators: tuple[Any, ...], /) -> None:
        self.max_parallel = len(calculators)
        self._free: queue.SimpleQueue[Any] = queue.SimpleQueue()
        for calculator in calculators:
            self._free.put(calculator)

    def __call__(self, request: ExtRequest) -> ExtResult:
        if request.point_charges is not None:
            raise ValueError("ase_method does not support point charges.")
        calculator = self._free.get()
        try:
            return _ase_calculate(calculator, request)
        finally:
            self._free.put(calculator)


def _ase_calculate(calculator: Any, request: ExtRequest, /) -> ExtResult:
    """Energy and, if requested, gradient of `request` with an ASE calculator."""
    calculator.reset()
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
    hessian = _ase_hessian(calculator, atoms) if request.hessian else None
    return ExtResult(energy=energy, gradient=gradient, hessian=hessian)


def _ase_hessian(calculator: Any, atoms: AseAtoms, /) -> npt.NDArray[np.float64]:
    """Cartesian Hessian in Eh/Bohr^2 from `get_hessian()` of an ASE calculator."""
    get_hessian = getattr(calculator, "get_hessian", None)
    if not callable(get_hessian):
        raise ValueError(
            f"The ASE calculator {type(calculator).__name__} has no get_hessian(), so ase_method"
            " cannot return the Hessian ORCA requested. Use NumFreq instead of Freq, and %geom"
            " calc_hess false for OptTS, so that ORCA computes the Hessian from gradients."
        )
    hessian = np.asarray(get_hessian(atoms), dtype=np.float64)
    ndim = 3 * len(atoms)
    # > MACE returns shape (3N, N, 3), AIMNet2 (3N, 3N), both ordered atom 1 x, y, z, atom 2 ...
    if hessian.size != ndim * ndim:
        raise ValueError(
            f"get_hessian() of the ASE calculator {type(calculator).__name__} returned shape"
            f" {hessian.shape}, expected {ndim * ndim} values for {len(atoms)} atoms."
        )
    # > eV/Angstrom^2 to Eh/Bohr^2
    return hessian.reshape(ndim, ndim) * AU_TO_ANGST**2 / AU_TO_EV
