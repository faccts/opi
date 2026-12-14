"""Unit tests for the error message of a failed external program of `! ExtOpt`."""

from __future__ import annotations

from pathlib import Path

import pytest

from opi.output.grepper.recipes import get_error_message

pytestmark = [pytest.mark.unit, pytest.mark.output]

ORCA_LINES = (
    "[file orca_main/main_util_external.cpp, line 112]: \n"
    "Error (ORCA/EXT): external program failed with exit code 256\n"
)
TRACEBACK = (
    "opi_ext_client: the calculation failed:\n"
    "Traceback (most recent call last):\n"
    '  File "python_method.py", line 391, in calculate\n'
    "    result = self.function(request)\n"
    "             ~~~~~~~~~~~~~^^^^^^^^^\n"
    '  File "job.py", line 30, in model\n'
    '    raise RuntimeError("CUDA out of memory. Tried to allocate 20.00 GiB")\n'
    "RuntimeError: CUDA out of memory. Tried to allocate 20.00 GiB\n"
    "\n"
)


def _files(tmp_path: Path, err: str | None) -> tuple[Path, Path]:
    out = tmp_path / "job.out"
    out.write_text("Calling opi_ext_client job_EXT.extinp.tmp ... " + ORCA_LINES)
    errfile = tmp_path / "job.err"
    if err is not None:
        errfile.write_text(err)
    return out, errfile


def test_exception_of_the_function(tmp_path: Path) -> None:
    out, err = _files(tmp_path, TRACEBACK + ORCA_LINES)
    assert get_error_message(out, err) == (
        "The external method failed: RuntimeError: CUDA out of memory. Tried to allocate 20.00 GiB"
    )


def test_server_not_reachable(tmp_path: Path) -> None:
    out, err = _files(
        tmp_path,
        "opi_ext_client: could not reach the server at 127.0.0.1:9: [Errno 111] Connection"
        " refused\n" + ORCA_LINES,
    )
    assert get_error_message(out, err) == (
        "The external method failed: could not reach the server at 127.0.0.1:9: [Errno 111]"
        " Connection refused"
    )


@pytest.mark.parametrize("err", [None, "", ORCA_LINES])
def test_other_external_programs(tmp_path: Path, err: str | None) -> None:
    """Without a message of the client, the generic message points to the .err file."""
    out, errfile = _files(tmp_path, err)
    assert "external program of ExtOpt failed" in get_error_message(out, errfile)


def test_no_external_program(tmp_path: Path) -> None:
    out = tmp_path / "job.out"
    out.write_text("****ORCA TERMINATED NORMALLY****\n")
    assert get_error_message(out, tmp_path / "job.err") == ""
