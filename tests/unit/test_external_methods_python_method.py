"""
Unit tests for `PythonMethodServer` and `opi_ext_client`. The ORCA calls are imitated by writing
the extinp and xyz files by hand.
"""

from __future__ import annotations

import http.client
import json
import os
import socket
import struct
import subprocess
import sys
import threading
import time
import urllib.request
from collections.abc import Callable
from pathlib import Path

import numpy as np
import pytest

from opi.ext_client import (
    CLIENT_NAME,
    JOB_VARIABLE,
    error_file,
    read_error_file,
    token_variable,
)
from opi.ext_client import __file__ as _client_file
from opi.ext_client import _json_string as client_json_string
from opi.ext_client import main as client_main
from opi.external_methods import (
    ExternalMethod,
    ExtRequest,
    ExtResult,
    PythonMethodServer,
    ase_method,
)
from opi.external_methods.python_method import find_client_executable
from opi.utils.units import ANGST_TO_AU, AU_TO_ANGST, AU_TO_EV

pytestmark = pytest.mark.unit

K = 0.3
REFERENCE = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 1.4]])


def harmonic(request: ExtRequest) -> ExtResult:
    """Harmonic potential around REFERENCE (Bohr) with a Hessian of K times the unit matrix."""
    displacement = request.coordinates - REFERENCE
    return ExtResult(
        energy=0.5 * K * float(np.sum(displacement**2)),
        gradient=K * displacement,
        hessian=K * np.eye(3 * request.natoms),
    )


def _write_job(
    folder: Path, *, gradient: bool = True, hessian: bool = False, point_charges: bool = False
) -> Path:
    """Write the files ORCA writes for an external calculation of H2 and return the extinp."""
    (folder / "job_EXT.xyz").write_text("2\n\nH 0.0 0.0 0.0\nH 0.0 0.0 1.0\n")
    pc_line = ""
    if point_charges:
        (folder / "job.pc").write_text("1\n1.0 0.0 0.0 3.0\n")
        pc_line = "job.pc"
    extinp = folder / "job_EXT.extinp.tmp"
    extinp.write_text(f"job_EXT.xyz\n0\n1\n1\n{int(gradient)}\n{pc_line}\n{int(hessian)}\n")
    return extinp


def _run_client(server: PythonMethodServer, extinp: Path) -> int:
    """Run the client in this process, as ORCA would run `opi_ext_client`."""
    return client_main([str(extinp), "--server", server.address])


def _read_engrad(path: Path) -> tuple[float, np.ndarray]:
    values = [line.split()[0] for line in path.read_text().splitlines() if line[0] != "#"]
    return float(values[1]), np.array([float(v) for v in values[2:]])


@pytest.fixture
def server() -> PythonMethodServer:
    with PythonMethodServer(harmonic) as server:
        yield server


def test_energy_gradient_and_hessian(server: PythonMethodServer, tmp_path: Path) -> None:
    extinp = _write_job(tmp_path, hessian=True)
    assert _run_client(server, extinp) == 0
    assert server.ncalls == 1

    displacement = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, ANGST_TO_AU - 1.4]])
    energy, gradient = _read_engrad(tmp_path / "job_EXT.engrad")
    assert energy == pytest.approx(0.5 * K * np.sum(displacement**2), rel=1e-10)
    np.testing.assert_allclose(gradient, K * displacement.ravel(), atol=1e-12)
    hess = (tmp_path / "job_EXT.hess").read_text()
    assert "$hessian\n6\n" in hess
    assert f"{K:19.10E}" in hess


def test_hessian_noise_is_symmetrized(tmp_path: Path) -> None:
    """Small asymmetry, as from float32 models, is averaged out instead of rejected."""
    hessian = K * np.eye(6)
    hessian[0, 1] = 1e-6

    def noisy(request: ExtRequest) -> ExtResult:
        return ExtResult(energy=0.0, gradient=np.zeros(6), hessian=hessian)

    extinp = _write_job(tmp_path, hessian=True)
    with PythonMethodServer(noisy) as server:
        assert _run_client(server, extinp) == 0
    rows = (tmp_path / "job_EXT.hess").read_text().split("$hessian\n6\n")[1].splitlines()
    # > Row 0 and row 1 of the first column block both hold the averaged value
    assert float(rows[1].split()[2]) == pytest.approx(5e-7)
    assert float(rows[2].split()[1]) == pytest.approx(5e-7)


@pytest.mark.parametrize("script", ["method", "installed"])
def test_client_script(server: PythonMethodServer, tmp_path: Path, script: str) -> None:
    """
    ORCA runs the client with the extinp file relative to its working directory: the script of the
    server or, as fallback, the installed console script.
    """
    extinp = _write_job(tmp_path)
    method = server.method()
    executable = method.executable if script == "method" else find_client_executable()
    result = subprocess.run(
        [str(executable), extinp.name, *method.args],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "job_EXT.engrad").is_file()


@pytest.mark.skipif(os.name != "posix", reason="the fast client needs a shebang line")
def test_fast_client() -> None:
    """On POSIX, the server writes the client as script that Python runs with -I -S."""
    with PythonMethodServer(harmonic) as server:
        client = server.method().executable
        assert client.name == CLIENT_NAME
        assert client != find_client_executable()
        assert client.read_text().splitlines()[0] == f"#!{sys.executable} -IS"
        assert os.access(client, os.X_OK)
    assert not client.exists()


def test_fast_client_falls_back_to_the_console_script(monkeypatch: pytest.MonkeyPatch) -> None:
    """A path with whitespace cannot be used in a shebang line."""
    monkeypatch.setattr(sys, "executable", "/path with space/python")
    with PythonMethodServer(harmonic) as server:
        assert server.method().executable == find_client_executable()


def test_method(server: PythonMethodServer) -> None:
    method = server.method()
    assert isinstance(method, ExternalMethod)
    assert method.executable.name.startswith(CLIENT_NAME)
    # > The token is never written to the input file
    assert method.args == ("--server", server.address)
    assert server.token not in str(method.block().Ext_Params)


def test_token_lives_in_the_environment(tmp_path: Path) -> None:
    server = PythonMethodServer(harmonic)
    with server:
        variable = token_variable(server.port)
        assert os.environ[variable] == server.token
    assert variable not in os.environ


def test_wrong_token(
    server: PythonMethodServer,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    extinp = _write_job(tmp_path)
    monkeypatch.setenv(token_variable(server.port), "wrong")
    assert _run_client(server, extinp) == 1
    assert "Invalid token" in capsys.readouterr().err
    assert server.ncalls == 0
    assert not (tmp_path / "job_EXT.engrad").exists()


def test_error_of_the_function(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    def broken(_request: ExtRequest) -> ExtResult:
        raise RuntimeError("model exploded")

    extinp = _write_job(tmp_path)
    # > A result of an earlier calculation must not survive
    (tmp_path / "job_EXT.engrad").write_text("stale")
    with PythonMethodServer(broken) as server:
        assert _run_client(server, extinp) == 1
    assert "model exploded" in capsys.readouterr().err
    assert len(server.errors) == 1
    assert "model exploded" in server.errors[0]
    assert not (tmp_path / "job_EXT.engrad").exists()


@pytest.mark.parametrize(
    ("result", "hessian", "message"),
    [
        (ExtResult(energy=float("nan"), gradient=np.zeros(6)), False, "energy is not finite"),
        (ExtResult(energy=0.0), False, "returned none"),
        (ExtResult(energy=0.0, gradient=np.zeros(5)), False, "gradient must have shape"),
        (ExtResult(energy=0.0, gradient=np.full(6, np.inf)), False, "gradient is not finite"),
        (ExtResult(energy=0.0, gradient=np.zeros(6)), True, "Hessian, but"),
        (ExtResult(energy=0.0, gradient=np.zeros(6), hessian=np.zeros((6, 5))), True, "shape"),
        (
            ExtResult(energy=0.0, gradient=np.zeros(6), hessian=np.full((6, 6), np.nan)),
            True,
            "Hessian is not finite",
        ),
        (
            ExtResult(energy=0.0, gradient=np.zeros(6), hessian=np.triu(np.ones((6, 6)))),
            True,
            "not symmetric",
        ),
    ],
)
def test_invalid_results(tmp_path: Path, result: ExtResult, hessian: bool, message: str) -> None:
    extinp = _write_job(tmp_path, hessian=hessian)
    with PythonMethodServer(lambda _request: result) as server:
        assert _run_client(server, extinp) == 1
    assert message in server.errors[0]


def test_point_charges(tmp_path: Path) -> None:
    def with_point_charges(request: ExtRequest) -> ExtResult:
        assert request.point_charges is not None
        return ExtResult(
            energy=0.0,
            gradient=np.zeros((request.natoms, 3)),
            point_charge_gradient=[[0.0, 0.0, 0.25]],
        )

    extinp = _write_job(tmp_path, point_charges=True)
    with PythonMethodServer(with_point_charges) as server:
        assert _run_client(server, extinp) == 0
    lines = (tmp_path / "job_EXT.pcgrad").read_text().splitlines()
    assert lines[0] == "1"
    assert float(lines[1].split()[2]) == 0.25

    # > Without the gradient for the point charges ORCA would stop
    with PythonMethodServer(harmonic) as server:
        assert _run_client(server, extinp) == 1
    assert "no gradient for the point charges" in server.errors[0]


def test_files_outside_of_the_job_are_rejected(server: PythonMethodServer, tmp_path: Path) -> None:
    extinp = _write_job(tmp_path)
    with pytest.raises(ValueError, match="absolute path"):
        server.calculate(Path("job_EXT.extinp.tmp"))
    with pytest.raises(ValueError, match="absolute path"):
        server.calculate(tmp_path / "job_EXT.xyz")
    server.calculate(extinp)
    assert server.ncalls == 1


def _max_concurrent_calls(max_parallel: int, tmp_path: Path) -> int:
    """Send four calculations at the same time and count the calls that overlapped."""
    lock = threading.Lock()
    running = 0
    peak = 0

    def slow(request: ExtRequest) -> ExtResult:
        nonlocal running, peak
        with lock:
            running += 1
            peak = max(peak, running)
        time.sleep(0.2)
        with lock:
            running -= 1
        return harmonic(request)

    folders = [tmp_path / str(i) for i in range(4)]
    with PythonMethodServer(slow, max_parallel=max_parallel) as server:
        codes: list[int] = []
        threads = []
        for folder in folders:
            folder.mkdir()
            extinp = _write_job(folder)
            threads.append(
                threading.Thread(target=lambda e=extinp: codes.append(_run_client(server, e)))
            )
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
    assert codes == [0, 0, 0, 0]
    assert server.ncalls == 4
    return peak


def test_calls_are_serialized_by_default(tmp_path: Path) -> None:
    assert _max_concurrent_calls(1, tmp_path) == 1


def test_parallel_calls(tmp_path: Path) -> None:
    assert 1 <= _max_concurrent_calls(2, tmp_path) <= 2


def test_lifetime(tmp_path: Path) -> None:
    server = PythonMethodServer(harmonic)
    with pytest.raises(RuntimeError, match="not been started"):
        server.method()
    with pytest.raises(ValueError, match="before"):
        with server:
            assert server.is_running()
            with urllib.request.urlopen(f"http://{server.address}/healthz", timeout=5) as reply:
                assert reply.status == 200
            with pytest.raises(RuntimeError, match="already running"):
                server.start()
            raise ValueError("before stop")
    assert not server.is_running()
    assert server.port is None
    # > The client of a stopped server fails, so ORCA stops
    assert client_main([str(_write_job(tmp_path)), "--server", "127.0.0.1:9"]) == 1
    server.stop()


def test_missing_token(
    server: PythonMethodServer,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv(token_variable(server.port))
    assert _run_client(server, _write_job(tmp_path)) == 1
    assert "no token" in capsys.readouterr().err
    assert server.ncalls == 0


@pytest.mark.parametrize("length", ["-1", "0", str(10**9), "many"])
def test_invalid_request_size(server: PythonMethodServer, length: str) -> None:
    """The body is not read if its size is invalid, so the server never waits for it."""
    connection = http.client.HTTPConnection(server.host, server.port, timeout=5)
    connection.putrequest("POST", "/calculate")
    connection.putheader("Content-Length", length)
    connection.endheaders()
    assert connection.getresponse().status == 400
    connection.close()


def test_binds_to_loopback_only(server: PythonMethodServer) -> None:
    assert server.host == "127.0.0.1"
    assert server.address == f"127.0.0.1:{server.port}"


def test_client_that_hangs_up(tmp_path: Path, capfd: pytest.CaptureFixture[str]) -> None:
    """A client that is killed during the calculation, e.g. when ORCA is stopped, is ignored."""
    started = threading.Event()

    def slow(request: ExtRequest) -> ExtResult:
        started.set()
        time.sleep(0.3)
        return harmonic(request)

    extinp = _write_job(tmp_path)
    with PythonMethodServer(slow) as server:
        body = json.dumps({"token": server.token, "extinp": str(extinp)}).encode()
        with socket.create_connection((server.host, server.port), timeout=5) as connection:
            connection.sendall(
                b"POST /calculate HTTP/1.0\r\nContent-Length: %d\r\n\r\n" % len(body) + body
            )
            assert started.wait(5)
            # > Close with a reset, as a killed process does
            connection.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
        time.sleep(0.6)
        assert _run_client(server, extinp) == 0
    assert server.errors == []
    assert "Traceback" not in capfd.readouterr().err


def test_stop_waits_for_running_calculations(tmp_path: Path) -> None:
    started = threading.Event()

    def slow(request: ExtRequest) -> ExtResult:
        started.set()
        time.sleep(0.5)
        return harmonic(request)

    extinp = _write_job(tmp_path)
    server = PythonMethodServer(slow)
    server.start()
    client = threading.Thread(target=_run_client, args=(server, extinp))
    client.start()
    assert started.wait(5)
    server.stop()
    assert (tmp_path / "job_EXT.engrad").is_file()
    client.join()


def test_client_imports_only_the_standard_library() -> None:
    """ORCA starts the client for every calculation, so it must start fast."""
    code = "import sys, opi.ext_client; print(sorted({'numpy', 'pydantic'} & set(sys.modules)))"
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert result.stdout.strip() == "[]", result.stderr


def test_client_avoids_slow_imports() -> None:
    """`argparse`, `json` and `urllib` would triple the start-up time of the client."""
    code = (
        "import sys; path = sys.argv[1];"
        " exec(compile(open(path).read(), path, 'exec'), {'__name__': 'client'});"
        " print(sorted({'argparse', 'json', 'urllib', 'pathlib', 'opi'} & set(sys.modules)))"
    )
    result = subprocess.run(
        [sys.executable, "-I", "-S", "-c", code, _client_file], capture_output=True, text=True
    )
    assert result.stdout.strip() == "[]", result.stderr


@pytest.mark.parametrize(
    "text", ["plain", 'quote " and \\ backslash', "new\nline\ttab", "ümlaut €", "\udcff", ""]
)
def test_client_json_string(text: str) -> None:
    assert json.loads(client_json_string(text)) == text


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["job.extinp.tmp"],
        ["--server", "127.0.0.1:1"],
        ["a", "b", "--server", "x:1"],
        ["a", "--server"],
        ["a", "--server", "127.0.0.1:70000"],
        ["a", "--server", "127.0.0.1:0"],
        ["a", "--server", "hös:1"],
        ["a", "--server", "127.0.0.1:1", "--timeout", "nan"],
        ["a", "--server", "127.0.0.1:1", "--timeout", "0"],
    ],
)
def test_client_invalid_arguments(argv: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert client_main(argv) == 2
    assert "usage" in capsys.readouterr().err


def test_restart(tmp_path: Path) -> None:
    server = PythonMethodServer(harmonic)
    server.start()
    old_token = server.token
    server.stop()
    with server:
        assert _run_client(server, _write_job(tmp_path)) == 0
        # > A token seen while the server was stopped is useless after the restart
        assert server.token != old_token


def test_start_after_the_thread_ended(tmp_path: Path) -> None:
    """A server whose thread ended without stop() is cleaned up when started again."""
    server = PythonMethodServer(harmonic)
    server.start()
    old_port = server.port
    server._httpd.shutdown()
    server._thread.join()
    assert not server.is_running()
    with server:
        assert token_variable(old_port) not in os.environ or server.port == old_port
        assert _run_client(server, _write_job(tmp_path)) == 0


def test_invalid_max_parallel() -> None:
    with pytest.raises(ValueError, match="'max_parallel' must be positive, got 0"):
        PythonMethodServer(harmonic, max_parallel=0)


@pytest.mark.ase
def test_ase_method(tmp_path: Path) -> None:
    pytest.importorskip("ase")
    from ase.calculators.lj import LennardJones

    sigma, epsilon = 0.9, 0.01
    method: Callable[[ExtRequest], ExtResult] = ase_method(
        LennardJones(sigma=sigma, epsilon=epsilon, rc=10.0, smooth=False)
    )
    extinp = _write_job(tmp_path)
    with PythonMethodServer(method) as server:
        assert _run_client(server, extinp) == 0

    # > E = 4 eps ((s/r)^12 - (s/r)^6) with r = 1 Angstrom, shifted by its value at the cutoff
    energy, gradient = _read_engrad(tmp_path / "job_EXT.engrad")

    def lennard_jones(r: float) -> float:
        return 4 * epsilon * ((sigma / r) ** 12 - (sigma / r) ** 6) / AU_TO_EV

    r = 1.0
    assert energy == pytest.approx(lennard_jones(r) - lennard_jones(10.0), rel=1e-9)
    dedr = 4 * epsilon * (-12 * sigma**12 / r**13 + 6 * sigma**6 / r**7) / AU_TO_EV / ANGST_TO_AU
    np.testing.assert_allclose(gradient, [0, 0, -dedr, 0, 0, dedr], atol=1e-10)

    extinp = _write_job(tmp_path, hessian=True)
    with PythonMethodServer(method) as server:
        assert _run_client(server, extinp) == 1
    assert "has no get_hessian()" in server.errors[0]
    assert "NumFreq" in server.errors[0]


@pytest.mark.ase
def test_ase_method_recomputes_for_new_charge() -> None:
    """ASE would reuse the result for the same geometry although the charge changed."""
    pytest.importorskip("ase")
    from ase.calculators.lj import LennardJones

    class Counting(LennardJones):  # type: ignore[misc]
        ncalculations = 0

        def calculate(self, *args: object, **kwargs: object) -> None:
            Counting.ncalculations += 1
            super().calculate(*args, **kwargs)

    method = ase_method(Counting())
    coordinates = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 2.0]])
    for charge in (0, 1):
        method(ExtRequest("job", ("H", "H"), coordinates, charge, 2 - charge, 1, True, False))
    assert Counting.ncalculations == 2


@pytest.mark.ase
def test_ase_method_recomputes_without_reset() -> None:
    """Calculators that derive only from BaseCalculator, e.g. file-based ones, have no reset()."""
    pytest.importorskip("ase")
    from ase.calculators.calculator import BaseCalculator

    class Counting(BaseCalculator):  # type: ignore[misc]
        implemented_properties = ["energy", "forces"]
        ncalculations = 0

        def calculate(self, atoms: object, *_args: object) -> None:
            Counting.ncalculations += 1
            self.results = {"energy": float(atoms.info["charge"]), "forces": np.zeros((2, 3))}  # type: ignore[attr-defined]

    assert not hasattr(Counting(), "reset")
    method = ase_method(Counting())
    coordinates = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 2.0]])
    energies = [
        method(
            ExtRequest("job", ("H", "H"), coordinates, charge, 2 - charge, 1, True, False)
        ).energy
        for charge in (0, 1)
    ]
    assert Counting.ncalculations == 2
    assert energies[1] > energies[0]


@pytest.mark.ase
def test_ase_method_pool(tmp_path: Path) -> None:
    """Parallel calculations use separate calculators, each one calculation at a time."""
    pytest.importorskip("ase")
    from ase.calculators.lj import LennardJones

    lock = threading.Lock()
    busy: set[int] = set()
    used: set[int] = set()
    overlaps: list[int] = []

    class Slow(LennardJones):  # type: ignore[misc]
        def calculate(self, *args: object, **kwargs: object) -> None:
            with lock:
                if id(self) in busy:
                    overlaps.append(id(self))
                busy.add(id(self))
                used.add(id(self))
            time.sleep(0.1)
            super().calculate(*args, **kwargs)
            with lock:
                busy.discard(id(self))

    folders = [tmp_path / str(i) for i in range(6)]
    for folder in folders:
        folder.mkdir()
    # > max_parallel defaults to the number of calculators
    with PythonMethodServer(ase_method(Slow(), Slow())) as server:
        assert server.max_parallel == 2
        threads = [
            threading.Thread(target=_run_client, args=(server, _write_job(folder)))
            for folder in folders
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
    assert server.errors == []
    assert all((folder / "job_EXT.engrad").is_file() for folder in folders)
    assert overlaps == []
    assert len(used) == 2


@pytest.mark.ase
def test_ase_method_needs_separate_calculators() -> None:
    pytest.importorskip("ase")
    from ase.calculators.lj import LennardJones

    with pytest.raises(ValueError, match="at least one"):
        ase_method()
    calculator = LennardJones()
    with pytest.raises(ValueError, match="more than once"):
        ase_method(calculator, calculator)


@pytest.mark.skipif(os.name != "posix", reason="the fast client needs a shebang line")
def test_failed_start_cleans_up(monkeypatch: pytest.MonkeyPatch) -> None:
    """If the client cannot be prepared, the socket is closed and the token removed."""

    def fail(*_args: object, **_kwargs: object) -> None:
        raise PermissionError("temporary folder not writable")

    monkeypatch.setattr("opi.external_methods.python_method.tempfile.mkdtemp", fail)
    before = {key for key in os.environ if key.startswith("OPI_EXT_TOKEN")}
    server = PythonMethodServer(harmonic)
    with pytest.raises(PermissionError):
        server.start()
    assert {key for key in os.environ if key.startswith("OPI_EXT_TOKEN")} == before
    assert server.port is None and server._httpd is None


def test_fast_client_without_noexec_flag(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """macOS has no `os.ST_NOEXEC`."""
    from opi.external_methods.python_method import _write_fast_client

    monkeypatch.delattr(os, "ST_NOEXEC", raising=False)
    script = _write_fast_client(tmp_path)
    assert script is None or script.is_file()


@pytest.mark.ase
@pytest.mark.parametrize("shape", ["mace", "square", "wrong"])
def test_ase_method_hessian(tmp_path: Path, shape: str) -> None:
    """The Hessian of get_hessian() in eV/Angstrom^2 is converted to Eh/Bohr^2."""
    pytest.importorskip("ase")
    from ase.calculators.lj import LennardJones

    k = 2.0  # eV/Angstrom^2

    class WithHessian(LennardJones):  # type: ignore[misc]
        def get_hessian(self, atoms: object = None) -> np.ndarray:
            hessian = k * np.eye(6)
            # > MACE returns shape (3N, N, 3), AIMNet2 (3N, 3N)
            return {"mace": hessian.reshape(6, 2, 3), "square": hessian, "wrong": hessian[:5]}[
                shape
            ]

    extinp = _write_job(tmp_path, hessian=True)
    with PythonMethodServer(ase_method(WithHessian())) as server:
        status = _run_client(server, extinp)
    if shape == "wrong":
        assert status == 1
        assert "expected 36 values" in server.errors[0]
        return
    assert status == 0
    expected = k * AU_TO_ANGST**2 / AU_TO_EV
    rows = (tmp_path / "job_EXT.hess").read_text().split("$hessian\n6\n")[1].splitlines()
    assert float(rows[1].split()[1]) == pytest.approx(expected)
    assert float(rows[1].split()[2]) == 0.0


@pytest.mark.ase
def test_max_parallel_default() -> None:
    """The number of calculators of ase_method, 1 for other functions, unless it is given."""
    pytest.importorskip("ase")
    from ase.calculators.lj import LennardJones

    pool = ase_method(LennardJones(), LennardJones(), LennardJones())
    assert PythonMethodServer(pool).max_parallel == 3
    assert PythonMethodServer(pool, max_parallel=1).max_parallel == 1
    assert PythonMethodServer(harmonic).max_parallel == 1


@pytest.mark.parametrize(
    ("extinp", "expected"),
    [
        ("job_EXT.extinp.tmp", "opi_ext_client.job_EXT.err"),
        # > GOAT workers
        ("goat.goat.0.1_EXT.extinp.tmp", "opi_ext_client.goat.goat.0.1_EXT.err"),
    ],
)
def test_error_file(tmp_path: Path, extinp: str, expected: str) -> None:
    assert error_file(str(tmp_path / extinp)) == str(tmp_path / expected)


def test_error_file_of_an_exception(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The exception goes to the error file, which the next successful call removes."""
    fail = True

    def method(request: ExtRequest) -> ExtResult:
        if fail:
            raise RuntimeError("CUDA out of memory")
        return harmonic(request)

    extinp = _write_job(tmp_path)
    with PythonMethodServer(method) as server:
        assert _run_client(server, extinp) == 1
        lines = Path(error_file(str(extinp))).read_text().splitlines()
        assert lines[0] == "RuntimeError: CUDA out of memory"
        assert lines[1] == "the calculation failed:"
        assert "Traceback" in lines[2]
        # > The job that OPI names in the environment
        monkeypatch.setenv(JOB_VARIABLE, "job")
        assert _run_client(server, extinp) == 1
        assert read_error_file(error_file(str(extinp))) == (
            "RuntimeError: CUDA out of memory",
            "job",
        )
        fail = False
        assert _run_client(server, extinp) == 0
    assert not Path(error_file(str(extinp))).exists()


def test_error_file_if_the_server_is_not_reachable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    with socket.socket() as unused:
        unused.bind(("127.0.0.1", 0))
        port = unused.getsockname()[1]
    monkeypatch.setenv(token_variable(port), "0" * 64)
    extinp = _write_job(tmp_path)
    assert client_main([str(extinp), "--server", f"127.0.0.1:{port}"]) == 1
    assert (
        Path(error_file(str(extinp)))
        .read_text()
        .startswith("could not reach the server at 127.0.0.1:")
    )


@pytest.mark.parametrize("reset", [False, True])
def test_error_file_if_the_server_process_ends(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reset: bool
) -> None:
    """
    A server process that is killed during the calculation closes its connections without a
    reply: with FIN, or with RST if the request was not read.
    """
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        port = listener.getsockname()[1]

        def die() -> None:
            connection, _ = listener.accept()
            connection.recv(65536)
            if reset:
                # > Linger 0 sends RST on close
                connection.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
            connection.close()

        thread = threading.Thread(target=die)
        thread.start()
        monkeypatch.setenv(token_variable(port), "0" * 64)
        extinp = _write_job(tmp_path)
        assert client_main([str(extinp), "--server", f"127.0.0.1:{port}"]) == 1
        thread.join()
    text = Path(error_file(str(extinp))).read_text()
    assert text.startswith("the Python process of the server ended during the calculation")
    assert "out-of-memory killer" in text


def test_error_file_if_stderr_is_broken(tmp_path: Path) -> None:
    """
    OPI passes ORCA's stderr through the Python process of the server. If that process was
    killed, stderr is a broken pipe, and the error file must still be written.
    """
    read_end, write_end = os.pipe()
    os.close(read_end)
    extinp = _write_job(tmp_path)
    env = {key: value for key, value in os.environ.items() if not key.startswith("OPI_EXT_TOKEN")}
    try:
        result = subprocess.run(
            [sys.executable, "-I", _client_file, str(extinp), "--server", "127.0.0.1:9"],
            stderr=write_end,
            env=env,
        )
    finally:
        os.close(write_end)
    assert result.returncode == 1
    assert Path(error_file(str(extinp))).read_text().startswith("no token")


def test_error_file_of_a_multiline_exception(tmp_path: Path) -> None:
    """The type and first line of the message, not the last line of the traceback."""

    def method(request: ExtRequest) -> ExtResult:
        raise ValueError("1 validation error for Settings\nradius\n  Input should be positive")

    extinp = _write_job(tmp_path)
    with PythonMethodServer(method) as server:
        assert _run_client(server, extinp) == 1
    assert read_error_file(error_file(str(extinp)))[0] == (
        "ValueError: 1 validation error for Settings"
    )


def test_function_that_returns_no_ext_result(tmp_path: Path) -> None:
    extinp = _write_job(tmp_path)
    with PythonMethodServer(lambda _request: {"energy": 0.0}) as server:
        assert _run_client(server, extinp) == 1
    assert "The method must return an ExtResult, got dict." in server.errors[0]


@pytest.mark.parametrize(
    ("point_charge_gradient", "message"),
    [
        ([[0.0, 0.0]], "The point charge gradient must have shape (1, 3), got (1, 2)."),
        ([[np.nan, 0.0, 0.0]], "The point charge gradient is not finite."),
    ],
)
def test_invalid_point_charge_gradient(
    tmp_path: Path, point_charge_gradient: list[list[float]], message: str
) -> None:
    def with_point_charges(request: ExtRequest) -> ExtResult:
        return ExtResult(
            energy=0.0,
            gradient=np.zeros((request.natoms, 3)),
            point_charge_gradient=point_charge_gradient,
        )

    extinp = _write_job(tmp_path, point_charges=True)
    with PythonMethodServer(with_point_charges) as server:
        assert _run_client(server, extinp) == 1
    assert message in server.errors[0]


@pytest.mark.ase
def test_ase_method_rejects_point_charges() -> None:
    pytest.importorskip("ase")
    from ase.calculators.lj import LennardJones

    request = ExtRequest(
        "job", ("H", "H"), np.zeros((2, 3)), 0, 1, 1, True, False, np.zeros((1, 4))
    )
    with pytest.raises(ValueError, match="ase_method does not support point charges."):
        ase_method(LennardJones())(request)


def test_error_file_if_the_server_does_not_reply_in_time(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """With `--timeout`, a server that accepts the request but never replies is reported."""
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        port = listener.getsockname()[1]
        monkeypatch.setenv(token_variable(port), "0" * 64)
        extinp = _write_job(tmp_path)
        argv = [str(extinp), "--server", f"127.0.0.1:{port}", "--timeout", "0.2"]
        assert client_main(argv) == 1
    assert (
        Path(error_file(str(extinp)))
        .read_text()
        .startswith("the server did not reply within 0.2 s")
    )


@pytest.mark.parametrize(
    "body",
    [
        b"[" * 100_000,
        b'{"token": "\\ud800", "extinp": "/job_EXT.extinp.tmp"}',
        b'{"token": 1, "extinp": "/job_EXT.extinp.tmp"}',
        b'{"token": "x", "extinp": ["/job_EXT.extinp.tmp"]}',
        b"[]",
    ],
)
def test_malformed_requests_are_answered(
    server: PythonMethodServer, body: bytes, capfd: pytest.CaptureFixture[str]
) -> None:
    """Requests that are not as expected get a reply instead of breaking the handler."""
    connection = http.client.HTTPConnection(server.host, server.port, timeout=5)
    connection.request("POST", "/calculate", body=body)
    assert connection.getresponse().status in (400, 403)
    connection.close()
    assert "Traceback" not in capfd.readouterr().err
    assert server.ncalls == 0


def test_stop_does_not_wait_for_an_incomplete_request(
    monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    """
    Other users can connect to loopback. A connection that never sends its body is closed after
    the timeout, so it cannot block `stop()` forever.
    """
    monkeypatch.setattr("opi.external_methods.python_method._Handler.timeout", 0.3)
    server = PythonMethodServer(harmonic)
    server.start()
    with socket.create_connection((server.host, server.port), timeout=5) as connection:
        connection.sendall(b"POST /calculate HTTP/1.0\r\nContent-Length: 10\r\n\r\n")
        time.sleep(0.1)
        start = time.perf_counter()
        server.stop()
        assert time.perf_counter() - start < 3
    assert "Traceback" not in capfd.readouterr().err


def test_timeout_does_not_limit_the_calculation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The timeout covers reading the request and sending the reply, not the function."""
    monkeypatch.setattr("opi.external_methods.python_method._Handler.timeout", 0.2)

    def slow(request: ExtRequest) -> ExtResult:
        time.sleep(0.6)
        return harmonic(request)

    with PythonMethodServer(slow) as server:
        assert _run_client(server, _write_job(tmp_path)) == 0
