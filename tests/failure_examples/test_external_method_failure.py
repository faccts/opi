#!/usr/bin/env python3
"""
Tests for the error message of a calculation whose external method, a Python function served by a
`PythonMethodServer`, raises an exception, e.g. because a model runs out of GPU memory.
"""

from pathlib import Path

import numpy as np
import pytest

from opi.core import Calculator
from opi.external_methods import ExtRequest, ExtResult, PythonMethodServer
from opi.input.simple_keywords import Opt
from opi.input.structures import Structure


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
