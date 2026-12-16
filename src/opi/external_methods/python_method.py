"""
Use a Python function as external method for energies, gradients and Hessians in ORCA.

The function runs in the Python process that runs ORCA, so a model stays loaded between the
calculations and needs neither a separate environment nor an importable module. ORCA calls the
small script `opi_ext_client` for every calculation, which hands it to a `PythonMethodServer`
in this process. The server listens on a loopback address only and accepts only requests with
its token, which ORCA inherits through the environment.

Example
-------
Run the ORCA job `calc` with a hand-written harmonic potential as external method. It pulls every
atom towards its position in `reference` (Bohr) with the force constant `k` (Eh/Bohr^2)::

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
from opi.ext_client import CLIENT_NAME, EXTINP_SUFFIX, token_variable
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
    from ase.calculators.calculator import BaseCalculator

__all__ = (
    "PythonMethod",
    "PythonMethodServer",
    "ase_method",
    "find_client_executable",
)

PythonMethod = Callable[[ExtRequest], ExtResult]
"""
Function that computes the result of a calculation requested by ORCA. Both use atomic units:
coordinates in Bohr, energy in Eh, gradient in Eh/Bohr and Hessian in Eh/Bohr^2.
"""

_FloatArray = npt.NDArray[np.float64]

# > The server binds to the IPv4 loopback address only, so no other machine can reach it.
_HOST = "127.0.0.1"
# > Prefix of the private folder in the temporary folder that holds the fast client script.
_CLIENT_FOLDER_PREFIX = "opi_ext_"
# > Largest request body in bytes. A request holds only the token and a path.
_MAX_REQUEST_SIZE = 64 * 1024
# > Longest wait in seconds for the rest of a request, and for sending the reply. Other users on
# > the machine can connect to loopback, and a connection that never sends its body would otherwise
# > block `stop()` forever. The calculation itself has no time limit.
_SOCKET_TIMEOUT = 30.0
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
    for folder in folders:
        if folder and (found := shutil.which(CLIENT_NAME, path=folder)):
            return Path(found).resolve()
    if found := shutil.which(CLIENT_NAME):
        return Path(found).resolve()
    raise FileNotFoundError(
        f"Could not find '{CLIENT_NAME}', which is installed together with OPI. Reinstall OPI"
        " in the running Python environment."
    )


def _make_client_folder() -> Path:
    """
    Create a private folder for the client script.

    The server removes it when it stops. The folder of a killed server, a few kilobytes, stays
    behind in the temporary folder, which the operating system cleans up.
    """
    return Path(tempfile.mkdtemp(prefix=f"{_CLIENT_FOLDER_PREFIX}{os.getpid()}_"))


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
    # > The flag exists only on some systems, e.g. Linux but not macOS
    if os.statvfs(folder).f_flag & getattr(os, "ST_NOEXEC", 0):
        return None
    script = folder / CLIENT_NAME
    source = Path(ext_client.__file__).read_text(encoding="utf-8")
    script.write_text(shebang + source, encoding="utf-8")
    script.chmod(0o700)
    return script


def _check_result(request: ExtRequest, result: ExtResult) -> ExtResult:
    """
    Check the result of the function against the request.

    Returns
    -------
    ExtResult
        The result with numpy arrays of float64. The gradient keeps its shape, (natoms, 3) or
        (3 * natoms,), and the Hessian is symmetrized. Values that ORCA did not request are None.
    """
    if not isinstance(result, ExtResult):
        raise TypeError(f"The method must return an ExtResult, got {type(result).__name__}.")
    energy = float(result.energy)
    if not np.isfinite(energy):
        raise ValueError(f"The energy is not finite: {energy}.")
    natoms = request.natoms
    ndim = 3 * natoms

    gradient: _FloatArray | None = None
    pc_gradient: _FloatArray | None = None
    if request.gradient:
        if result.gradient is None:
            raise ValueError("ORCA requested the gradient, but the method returned none.")
        gradient = _finite_array(result.gradient, "gradient", (natoms, 3), (ndim,))
        if request.point_charges is not None:
            if result.point_charge_gradient is None:
                raise ValueError(
                    "ORCA passed point charges and requested the gradient, but the method"
                    " returned no gradient for the point charges."
                )
            pc_gradient = _finite_array(
                result.point_charge_gradient,
                "point charge gradient",
                (len(request.point_charges), 3),
            )

    hessian: _FloatArray | None = None
    if request.hessian:
        if result.hessian is None:
            raise ValueError("ORCA requested the Hessian, but the method returned none.")
        hessian = _symmetrized(_finite_array(result.hessian, "Hessian", (ndim, ndim)))

    return ExtResult(
        energy=energy, gradient=gradient, hessian=hessian, point_charge_gradient=pc_gradient
    )


def _finite_array(value: npt.ArrayLike, name: str, *shapes: tuple[int, ...]) -> _FloatArray:
    """Convert `value` to an array of float64 and check that it is finite and of one of `shapes`."""
    array = np.asarray(value, dtype=np.float64)
    if array.shape not in shapes:
        expected = " or ".join(str(shape) for shape in shapes)
        raise ValueError(f"The {name} must have shape {expected}, got {array.shape}.")
    if not np.all(np.isfinite(array)):
        raise ValueError(f"The {name} is not finite.")
    return array


def _symmetrized(hessian: _FloatArray, /) -> _FloatArray:
    """
    Average a Hessian with its transpose.

    Noise, e.g. from float32 models, is averaged out. A larger asymmetry points to a wrong ordering
    of the rows or columns and raises a ValueError.
    """
    asymmetry = float(np.max(np.abs(hessian - hessian.T)))
    scale = max(1.0, float(np.max(np.abs(hessian))))
    if asymmetry > _HESSIAN_SYMMETRY_TOLERANCE * scale:
        raise ValueError(
            f"The Hessian is not symmetric: the largest difference to its transpose is"
            f" {asymmetry:.3e} Eh/Bohr^2."
        )
    return 0.5 * (hessian + hessian.T)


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
    timeout = _SOCKET_TIMEOUT

    def do_GET(self) -> None:
        if self.path == "/healthz":
            self._reply(HTTPStatus.OK, {"status": "ok"})
        else:
            self._reply_error(HTTPStatus.NOT_FOUND, "Unknown endpoint.")

    def do_POST(self) -> None:
        if self.path != "/calculate":
            self._reply_error(HTTPStatus.NOT_FOUND, "Unknown endpoint.")
            return
        request = self._read_request()
        if request is None:
            return
        token, extinp = request
        owner = self.server.owner
        # > The token is ASCII. Comparing bytes of other strings could fail to encode them.
        if not token.isascii() or not secrets.compare_digest(token.encode(), owner.token.encode()):
            self._reply_error(HTTPStatus.FORBIDDEN, "Invalid token.")
            return
        try:
            owner.calculate(extinp)
        except Exception as exc:
            error = traceback.format_exc()
            owner.errors.append(error)
            # > Type and first line of the message, also for messages with several lines
            summary = traceback.format_exception_only(exc)[0].splitlines()[0].strip()
            self._reply_error(HTTPStatus.INTERNAL_SERVER_ERROR, error, summary=summary)
            return
        self._reply(HTTPStatus.OK, {"status": "ok"})

    def _read_request(self) -> tuple[str, Path] | None:
        """
        Read the token and the path of the extinp file from the body of the request.

        Returns
        -------
        tuple[str, Path] | None
            Token and path, or None if the request is invalid, which is answered here, or if the
            client is gone.
        """
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= _MAX_REQUEST_SIZE:
                raise ValueError(f"Invalid request size: {length}")
            data = self.rfile.read(length)
        except OSError:
            # > The body did not arrive in time or the client is gone: close without a reply
            return None
        except ValueError:
            self._reply_error(HTTPStatus.BAD_REQUEST, "Invalid request.")
            return None
        try:
            body = json.loads(data)
            token, extinp = body["token"], body["extinp"]
            if not isinstance(token, str) or not isinstance(extinp, str):
                raise TypeError("token and extinp must be strings")
        except Exception:
            # > Any request that is not as expected, also deeply nested JSON (RecursionError)
            self._reply_error(HTTPStatus.BAD_REQUEST, "Invalid request.")
            return None
        return token, Path(extinp)

    def _reply_error(self, status: HTTPStatus, error: str, **extra: str) -> None:
        """Reply with an error, e.g. a traceback, and further fields such as a summary."""
        self._reply(status, {"status": "error", "error": error, **extra})

    def _reply(self, status: HTTPStatus, content: dict[str, str]) -> None:
        data = json.dumps(content).encode()
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except OSError:
            # > The client is gone, e.g. because ORCA was stopped, or it does not read the reply in
            # > time. Nobody waits for the reply.
            pass

    def log_message(self, *_args: Any) -> None:
        """Do not log requests."""


class PythonMethodServer:
    """
    Server in this Python process that answers the calculations ORCA requests from an external
    method with a Python function.

    The server runs in a background thread. It is started with `start()` or by entering the object
    as context manager, and it is stopped with `stop()` or when the context is left. It listens on
    a loopback address only and requires a random token, a new one at every start. While the
    server runs, the token is in the environment variable `OPI_EXT_TOKEN_<port>` of this process,
    from which ORCA and the client inherit it.

    Errors raised by the function are sent to ORCA, which stops the calculation, and are kept in
    `errors`.

    Notes
    -----
    Errors and files:

    - If a calculation fails, `Output.error_message()` of the job gives the reason, e.g. "The
      external method failed: RuntimeError: CUDA out of memory". It also reports that the server
      could not be reached or that its Python process was killed, e.g. by the out-of-memory killer.
      The full traceback of an exception of the function is in `errors`.
    - The client writes the reason to `opi_ext_client.<calculation>.err` next to the job, one small
      file per failed calculation, e.g. `opi_ext_client.job_EXT.err`. `error_message()` reads it,
      because the output of ORCA is lost if the Python process is killed. The files of a job are
      removed when the job is run again by OPI, and they can be deleted at any time.
    - While it runs, the server keeps a fast client script in a folder `opi_ext_<pid>_*` in the
      temporary folder (`TMPDIR`), which it removes when it stops. A killed server leaves the folder
      behind, a few kilobytes.
    """

    def __init__(
        self,
        function: PythonMethod,
        /,
        *,
        max_parallel: int | None = None,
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
        port : int | None, default: None
            Port of the server. None picks a free port.
        """
        if max_parallel is None:
            max_parallel = int(getattr(function, "max_parallel", 1))
        if max_parallel < 1:
            raise ValueError(f"'max_parallel' must be positive, got {max_parallel}.")
        self.function = function
        self.max_parallel = max_parallel
        self.host = _HOST
        self.requested_port = port
        self.port: int | None = None
        # > A new token is made at every start, see `start()`
        self.token = ""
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
        removed first, so ORCA never reads the result of an earlier calculation. The error file of
        the client from an earlier failed run is removed too.

        Parameters
        ----------
        extinp : Path
            Absolute path of the extinp file written by ORCA, `<basename>.extinp.tmp`.
        """
        if not extinp.is_absolute() or not extinp.name.endswith(EXTINP_SUFFIX):
            raise ValueError(f"Expected the absolute path of a '*{EXTINP_SUFFIX}' file: {extinp}")
        request = read_ext_request(extinp)
        engrad = extinp.parent / f"{request.basename}.engrad"
        hess = extinp.parent / f"{request.basename}.hess"
        pcgrad = extinp.parent / f"{request.basename}.pcgrad"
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
        checked = _check_result(request, result)

        if checked.hessian is not None:
            write_hessian(hess, checked.hessian)
        if checked.point_charge_gradient is not None:
            write_point_charge_gradient(pcgrad, checked.point_charge_gradient)
        write_engrad(engrad, request.natoms, checked.energy, checked.gradient)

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
        try:
            self.port = self._httpd.server_address[1]
            # > A new token for every start, so that a token seen by a process that took over the
            # > port of a stopped server is useless after a restart
            self.token = secrets.token_hex(32)
            os.environ[token_variable(self.port)] = self.token
            self._client_folder = _make_client_folder()
            self._client = _write_fast_client(self._client_folder)
            thread = threading.Thread(
                target=self._httpd.serve_forever,
                name=f"PythonMethodServer-{self.port}",
                daemon=True,
            )
            thread.start()
        except BaseException:
            # > Close the socket, remove the token and the folder again
            self._release()
            raise
        self._thread = thread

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
def ase_method(*calculators: BaseCalculator) -> PythonMethod:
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
    *calculators : ase.calculators.calculator.BaseCalculator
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

    def __init__(self, calculators: tuple[BaseCalculator, ...], /) -> None:
        self.max_parallel = len(calculators)
        self._free: queue.SimpleQueue[BaseCalculator] = queue.SimpleQueue()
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


def _ase_calculate(calculator: BaseCalculator, request: ExtRequest, /) -> ExtResult:
    """Energy and, if requested, gradient of `request` with an ASE calculator."""
    # > Results cached for the same positions may belong to another charge or multiplicity.
    # > File-based calculators (GenericFileIOCalculator) have no reset(), so their cache is
    # > cleared as reset() of Calculator does it.
    reset = getattr(calculator, "reset", None)
    if callable(reset):
        reset()
    else:
        calculator.atoms = None
        calculator.results = {}
    # > ase-stubs expects a Calculator, but ASE accepts every BaseCalculator.
    atoms = AseAtoms(
        symbols=list(request.elements),
        positions=request.coordinates * AU_TO_ANGST,
        calculator=calculator,  # type: ignore[arg-type]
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


def _ase_hessian(calculator: BaseCalculator, atoms: AseAtoms, /) -> _FloatArray:
    """
    Cartesian Hessian from `get_hessian()` of an ASE calculator.

    Returns
    -------
    npt.NDArray[np.float64]
        Hessian in Eh/Bohr^2, shape (3 * natoms, 3 * natoms), ordered atom 1 x, y, z, atom 2 ...
    """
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
