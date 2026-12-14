"""Unit tests for the error message of a failed external program of `! ExtOpt`."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from opi.output.grepper.recipes import get_error_message

pytestmark = [pytest.mark.unit, pytest.mark.output]

ORCA_LINES = (
    "[file orca_main/main_util_external.cpp, line 112]: \n"
    "Error (ORCA/EXT): external program failed with exit code 256\n"
)
KILLED = (
    "the Python process of the server ended during the calculation. It was probably killed, e.g."
    " by the out-of-memory killer of the operating system."
)


def _job(tmp_path: Path, out: str) -> tuple[Path, Path]:
    """Write the input and output of a job and return the paths of its .out and .err files."""
    inp = tmp_path / "job.inp"
    inp.write_text("!ExtOpt Opt\n")
    # > The input was written when the job started
    started = inp.stat().st_mtime - 10
    os.utime(inp, (started, started))
    outfile = tmp_path / "job.out"
    outfile.write_text(out)
    return outfile, tmp_path / "job.err"


def _client_error(
    tmp_path: Path, call: str, text: str, *, job: str | None = "job", age: float = 0.0
) -> None:
    """Write the error file of the client for `call` of `job`, `age` seconds older than now."""
    path = tmp_path / f"opi_ext_client.{call}.err"
    summary, _, detail = text.partition("\n")
    path.write_text(f"{summary}\njob: {job}\n{detail}" if job else text)
    if age:
        mtime = path.stat().st_mtime - age
        os.utime(path, (mtime, mtime))


def test_exception_of_the_function(tmp_path: Path) -> None:
    out, err = _job(tmp_path, "Calling external program ...\n" + ORCA_LINES)
    _client_error(
        tmp_path,
        "job_EXT",
        "RuntimeError: CUDA out of memory\nthe calculation failed:\nTraceback ...\n",
    )
    assert get_error_message(out, err) == (
        "The external method failed: RuntimeError: CUDA out of memory"
    )


def test_killed_server(tmp_path: Path) -> None:
    """A killed server takes ORCA's output with it, which then ends without an error."""
    out, err = _job(tmp_path, " H 0 0 0 0.000 0.000 0.000\n")
    _client_error(tmp_path, "job_EXT", KILLED + "\n")
    assert get_error_message(out, err) == f"The external method failed: {KILLED}"


@pytest.mark.parametrize(
    "calls", [("job.goat.0.1_EXT", "job.goat.0.2_EXT"), ("job_D00001_EXT", "job_D00000_EXT")]
)
def test_first_failure_of_parallel_calculations(tmp_path: Path, calls: tuple[str, str]) -> None:
    """GOAT workers and NumFreq displacements have names of their own."""
    out, err = _job(tmp_path, ORCA_LINES)
    _client_error(tmp_path, calls[1], "ValueError: second\n")
    _client_error(tmp_path, calls[0], "ValueError: first\n", age=0.5)
    assert get_error_message(out, err) == "The external method failed: ValueError: first"


@pytest.mark.parametrize("job", ["job_1", None])
def test_other_job_in_the_same_folder(tmp_path: Path, job: str | None) -> None:
    """The file of job_1 is not one of job, whether it names its job or not."""
    out, err = _job(tmp_path, "****ORCA TERMINATED NORMALLY****\n")
    _client_error(tmp_path, "job_1_EXT", "ValueError: not this job\n", job=job)
    assert get_error_message(out, err) == ""


def test_error_file_without_job(tmp_path: Path) -> None:
    """ORCA not run by OPI: only the calculation of the job itself is recognized."""
    out, err = _job(tmp_path, ORCA_LINES)
    _client_error(tmp_path, "job_EXT", "ValueError: by hand\n", job=None)
    assert get_error_message(out, err) == "The external method failed: ValueError: by hand"


def test_error_file_removed_while_reading(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A file that disappears, e.g. removed by the server of a running job, is skipped."""
    out, err = _job(tmp_path, ORCA_LINES)
    _client_error(tmp_path, "job_EXT", "ValueError: gone\n")

    def removed(path: str) -> tuple[str, str | None]:
        raise FileNotFoundError(path)

    monkeypatch.setattr("opi.output.grepper.error_pattern.read_error_file", removed)
    assert "external program of ExtOpt failed" in get_error_message(out, err)


def test_error_file_of_an_earlier_run(tmp_path: Path) -> None:
    """An error file older than the input is left from an earlier run and ignored."""
    out, err = _job(tmp_path, "****ORCA TERMINATED NORMALLY****\n")
    _client_error(tmp_path, "job_EXT", "ValueError: old\n", age=60)
    assert get_error_message(out, err) == ""


@pytest.mark.parametrize("err_text", [None, "", ORCA_LINES])
def test_other_external_programs(tmp_path: Path, err_text: str | None) -> None:
    """Without an error file of the client, the generic message points to the .err file."""
    out, err = _job(tmp_path, ORCA_LINES)
    if err_text is not None:
        err.write_text(err_text)
    assert "external program of ExtOpt failed" in get_error_message(out, err)


def test_no_external_program(tmp_path: Path) -> None:
    out, err = _job(tmp_path, "****ORCA TERMINATED NORMALLY****\n")
    assert get_error_message(out, err) == ""
