#!/usr/bin/env python3
"""
Tests for the error message of a calculation whose external method, a Python function served by a
`PythonMethodServer`, raises an exception, e.g. because a model runs out of GPU memory, or whose
Python process is killed, e.g. by the out-of-memory killer.
"""

import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

from opi.core import Calculator
from opi.external_methods import ExtRequest, ExtResult, PythonMethodServer
from opi.input.simple_keywords import Opt
from opi.input.structures import Structure
from opi.output.core import Output


def _fails_on_third_call() -> object:
    calls = 0

    def method(request: ExtRequest) -> ExtResult:
        nonlocal calls
        calls += 1
        if calls == 3:
            raise RuntimeError("CUDA out of memory. Tried to allocate 20.00 GiB")
        bond = request.coordinates[1] - request.coordinates[0]
        r = float(np.linalg.norm(bond))
        x = np.exp(-(r - 1.4))
        dedr = 0.34 * x * (1 - x)
        unit = bond / r
        return ExtResult(energy=0.17 * (1 - x) ** 2, gradient=np.array([-dedr * unit, dedr * unit]))

    return method


@pytest.mark.orca
def test_exception_of_the_external_method(tmp_path: Path) -> None:
    (tmp_path / "inp.xyz").write_text("2\n\nH 0 0 0\nH 0 0 1.0\n")
    calc = Calculator(basename="job", working_dir=tmp_path)
    calc.structure = Structure.from_xyz(tmp_path / "inp.xyz")
    calc.input.add_simple_keywords(Opt.OPT)
    with PythonMethodServer(_fails_on_third_call()) as server:
        server.method().add_to(calc.input)
        calc.write_and_run()

    output = calc.get_output()
    assert not output.terminated_normally()
    assert output.error_message() == (
        "The external method failed: RuntimeError: CUDA out of memory. Tried to allocate 20.00 GiB"
    )
    assert len(server.errors) == 1


# > Runs ORCA with a server whose Python process kills itself with SIGKILL on the third call
_KILLED = """
import os, signal, sys
from pathlib import Path
import numpy as np
from opi.core import Calculator
from opi.external_methods import ExtResult, PythonMethodServer
from opi.input.simple_keywords import Opt
from opi.input.structures import Structure

calls = 0

def method(request):
    global calls
    calls += 1
    if calls == 3:
        os.kill(os.getpid(), signal.SIGKILL)
    bond = request.coordinates[1] - request.coordinates[0]
    r = float(np.linalg.norm(bond))
    x = np.exp(-(r - 1.4))
    dedr = 0.34 * x * (1 - x)
    return ExtResult(energy=0.17 * (1 - x) ** 2, gradient=np.array([-dedr * bond / r, dedr * bond / r]))

folder = Path(sys.argv[1])
calc = Calculator(basename="job", working_dir=folder)
calc.structure = Structure.from_xyz(folder / "inp.xyz")
calc.input.add_simple_keywords(Opt.OPT)
with PythonMethodServer(method) as server:
    server.method().add_to(calc.input)
    calc.write_and_run()
"""


@pytest.mark.orca
@pytest.mark.skipif(sys.platform == "win32", reason="requires SIGKILL")
def test_killed_python_process(tmp_path: Path) -> None:
    """ORCA's output is lost with the killed process, but the client reports the kill."""
    (tmp_path / "inp.xyz").write_text("2\n\nH 0 0 0\nH 0 0 1.0\n")
    script = tmp_path / "killed.py"
    script.write_text(_KILLED)
    result = subprocess.run(
        [sys.executable, str(script), str(tmp_path)], capture_output=True, timeout=300
    )
    assert result.returncode == -9
    output = Output(basename="job", working_dir=tmp_path)
    assert output.error_message().startswith(
        "The external method failed: the Python process of the server ended during the calculation"
    )
