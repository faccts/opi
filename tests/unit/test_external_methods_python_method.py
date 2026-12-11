"""
Unit tests for `PythonMethodServer` and `opi_ext_client`. The ORCA calls are imitated by writing
the extinp and xyz files by hand.
"""

from __future__ import annotations

import http.client
import os
import subprocess
import sys
import threading
import time
import urllib.request
from collections.abc import Callable
from pathlib import Path

import numpy as np
import pytest

from opi.ext_client import CLIENT_NAME, token_variable
from opi.ext_client import main as client_main
from opi.external_methods import (
    ExternalMethod,
    ExtRequest,
    ExtResult,
    PythonMethodServer,
    ase_method,
)
from opi.external_methods.python_method import find_client_executable
from opi.utils.units import ANGST_TO_AU, AU_TO_EV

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


def test_installed_client(server: PythonMethodServer, tmp_path: Path) -> None:
    """ORCA runs the console script with the extinp file relative to its working directory."""
    extinp = _write_job(tmp_path)
    method = server.method()
    result = subprocess.run(
        [str(method.executable), extinp.name, *method.args],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "job_EXT.engrad").is_file()


def test_method(server: PythonMethodServer) -> None:
    method = server.method()
    assert isinstance(method, ExternalMethod)
    assert method.executable == find_client_executable()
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


@pytest.mark.parametrize("host", ["0.0.0.0", "192.168.1.1", "::1", "localhost"])
def test_only_loopback(host: str) -> None:
    with pytest.raises(ValueError, match="loopback"):
        PythonMethodServer(harmonic, host=host)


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


def test_restart(tmp_path: Path) -> None:
    server = PythonMethodServer(harmonic)
    server.start()
    server.stop()
    with server:
        assert _run_client(server, _write_job(tmp_path)) == 0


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
    with pytest.raises(ValueError):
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
    assert "does not support Hessians" in server.errors[0]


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
