"""Unit tests for reading and writing the files that ORCA exchanges with an external method."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from opi.external_methods import (
    ExtoptInterface,
    read_ext_request,
    write_engrad,
    write_hessian,
    write_point_charge_gradient,
)
from opi.utils.units import ANGST_TO_AU

pytestmark = pytest.mark.unit

XYZ = "2\ncomment\nH 0.0 0.0 0.0\nH\t0.0 0.0 0.74\n"


def _write_job(folder: Path, extinp: str, xyz: str = XYZ) -> Path:
    """Write an extinp file and `job_EXT.xyz` into `folder` and return the extinp path."""
    (folder / "job_EXT.xyz").write_text(xyz)
    path = folder / "job_EXT.extinp.tmp"
    path.write_text(extinp)
    return path


def test_read_full_input(tmp_path: Path) -> None:
    (tmp_path / "pc.pc").write_text("1\n-0.5 1.0 0.0 0.0\n")
    extinp = _write_job(
        tmp_path,
        "job_EXT.xyz # xyz filename\n-1 # charge\n2 # multiplicity\n4 # NCores\n"
        "1 # do gradient\npc.pc # point charge filename\n1 # do Hessian\n",
    )
    request = read_ext_request(extinp)
    assert request.basename == "job_EXT"
    assert request.elements == ("H", "H")
    assert request.natoms == 2
    assert (request.charge, request.multiplicity, request.ncores) == (-1, 2, 4)
    assert request.gradient and request.hessian
    np.testing.assert_allclose(request.coordinates[1], [0.0, 0.0, 0.74 * ANGST_TO_AU])
    assert request.point_charges is not None
    np.testing.assert_allclose(request.point_charges, [[-0.5, ANGST_TO_AU, 0.0, 0.0]])


def test_blank_point_charge_line_keeps_hessian_flag(tmp_path: Path) -> None:
    extinp = _write_job(tmp_path, "job_EXT.xyz\n0\n1\n1\n0\n\n1\n")
    request = read_ext_request(extinp)
    assert request.point_charges is None
    assert not request.gradient
    assert request.hessian


def test_tabs_and_missing_optional_lines(tmp_path: Path) -> None:
    extinp = _write_job(tmp_path, "job_EXT.xyz\t# xyz\n0\t# charge\n1\n2\n1\n")
    request = read_ext_request(extinp)
    assert request.ncores == 2
    assert request.gradient
    assert not request.hessian
    assert request.point_charges is None


def test_xyz_is_read_next_to_the_input(tmp_path: Path) -> None:
    """A path in the xyz line is ignored, only the file name counts."""
    extinp = _write_job(tmp_path, "../elsewhere/job_EXT.xyz\n0\n1\n1\n1\n")
    assert read_ext_request(extinp).natoms == 2


@pytest.mark.parametrize(
    ("extinp", "message"),
    [
        ("job_EXT.xyz\n0\n1\n", "must have at least 4 non-empty lines"),
        ("job_EXT.xyz\n0\n0\n1\n1\n", "Multiplicity must be a positive integer"),
        ("job_EXT.xyz\n0\n1\n0\n1\n", "NCores must be a positive integer"),
        ("job_EXT.xyz\n0\n1\n1\n2\n", "'do gradient' in the ORCA input file must be 0 or 1"),
        ("job_EXT.xyz\n0\n1\n1\n1\n\nyes\n", "'do Hessian' in the ORCA input file must be 0 or 1"),
        ("job_EXT.xyz\nzero\n1\n1\n1\n", "Could not read charge, multiplicity or cores"),
    ],
)
def test_invalid_input(tmp_path: Path, extinp: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        read_ext_request(_write_job(tmp_path, extinp))


@pytest.mark.parametrize(
    ("xyz", "message"),
    [
        ("", "does not start with the number of atoms"),
        ("three\n\nH 0 0 0\n", "does not start with the number of atoms"),
        ("3\n\nH 0 0 0\n", "does not contain 3 atoms"),
        ("1\n\nH 0 0\n", "does not contain 1 atoms with 4 columns"),
        ("1\n\nH 0 zero 0\n", "coordinates in the file .* are not all numbers"),
        ("1\n\nH 0 nan 0\n", "coordinates in the file .* are not all finite numbers"),
        ("1\n\nH 0 1e999 0\n", "coordinates in the file .* are not all finite numbers"),
    ],
)
def test_invalid_xyz(tmp_path: Path, xyz: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        read_ext_request(_write_job(tmp_path, "job_EXT.xyz\n0\n1\n1\n1\n", xyz))


def test_xyz_keeps_element_symbols_as_written(tmp_path: Path) -> None:
    """Marks such as that of ghost atoms are passed on, not interpreted."""
    request = read_ext_request(
        _write_job(tmp_path, "job_EXT.xyz\n0\n1\n1\n1\n", "2\n\nH: 0 0 0\nO 0 0 1 extra\n")
    )
    assert request.elements == ("H:", "O")
    assert request.coordinates.shape == (2, 3)


@pytest.mark.parametrize(
    ("charges", "message"),
    [
        ("\n", "does not start with the number of point charges"),
        ("2\n0.5 0 0 0\n", "does not contain 2 point charges"),
        ("1\nhalf 0 0 0\n", "point charges in the file .* are not all numbers"),
        ("1\ninf 0 0 0\n", "point charges in the file .* are not all finite numbers"),
    ],
)
def test_invalid_point_charges(tmp_path: Path, charges: str, message: str) -> None:
    (tmp_path / "pc.pc").write_text(charges)
    with pytest.raises(ValueError, match=message):
        read_ext_request(_write_job(tmp_path, "job_EXT.xyz\n0\n1\n1\n1\npc.pc\n"))


def test_extopt_interface_returns_file_names(tmp_path: Path) -> None:
    extinp = _write_job(tmp_path, "job_EXT.xyz\n1\n1\n1\n1\n\n1\n")
    assert ExtoptInterface().read_extopt_input(extinp) == ("job_EXT.xyz", 1, 1, 1, True, None)


def test_extopt_interface_keeps_its_gradient_line_rules(tmp_path: Path) -> None:
    """The gradient line is required, and any integer other than 1 means no gradient."""
    interface = ExtoptInterface()
    assert not interface.read_extopt_input(_write_job(tmp_path, "job_EXT.xyz\n0\n1\n1\n2\n"))[4]
    with pytest.raises(ValueError, match="at least 5 lines"):
        interface.read_extopt_input(_write_job(tmp_path, "job_EXT.xyz\n0\n1\n1\n"))
    with pytest.raises(ValueError, match="must be 0 or 1"):
        interface.read_extopt_input(_write_job(tmp_path, "job_EXT.xyz\n0\n1\n1\nyes\n"))


def test_write_engrad(tmp_path: Path) -> None:
    path = tmp_path / "job.engrad"
    write_engrad(path, 2, -1.5, np.arange(6.0).reshape(2, 3))
    values = [line.split()[0] for line in path.read_text().splitlines() if line[0] != "#"]
    assert int(values[0]) == 2
    assert float(values[1]) == -1.5
    np.testing.assert_allclose([float(v) for v in values[2:]], np.arange(6.0))

    write_engrad(path, 2, -1.5)
    assert "Gradient" not in path.read_text()


def _read_hessian(path: Path) -> np.ndarray:
    """Read the $hessian section of an ORCA .hess file."""
    lines = path.read_text().splitlines()
    start = lines.index("$hessian")
    ndim = int(lines[start + 1])
    hessian = np.zeros((ndim, ndim))
    index = start + 2
    while lines[index].strip():
        columns = [int(c) for c in lines[index].split()]
        for row in range(ndim):
            values = lines[index + 1 + row].split()
            assert int(values[0]) == row
            hessian[row, columns] = [float(v) for v in values[1:]]
        index += ndim + 1
    assert lines[index + 1] == "$end"
    return hessian


def test_write_hessian_round_trip(tmp_path: Path) -> None:
    """Six rows and columns need two blocks of at most five columns."""
    rng = np.random.default_rng(1)
    matrix = rng.normal(size=(6, 6))
    matrix = matrix + matrix.T
    path = tmp_path / "job.hess"
    write_hessian(path, matrix)
    assert path.read_text().startswith("$orca_hessian_file\n")
    np.testing.assert_allclose(_read_hessian(path), matrix, rtol=1e-9)


@pytest.mark.parametrize("shape", [(6,), (6, 5), (4, 4)])
def test_write_hessian_rejects_shape(tmp_path: Path, shape: tuple[int, ...]) -> None:
    with pytest.raises(ValueError, match=r"The Hessian must have shape \(3N, 3N\)"):
        write_hessian(tmp_path / "job.hess", np.zeros(shape))


def test_write_point_charge_gradient(tmp_path: Path) -> None:
    path = tmp_path / "job.pcgrad"
    write_point_charge_gradient(path, [[0.0, 0.0, -1.0e-3], [1.0, 2.0, 3.0]])
    lines = path.read_text().splitlines()
    assert lines[0] == "2"
    np.testing.assert_allclose([float(v) for v in lines[2].split()], [1.0, 2.0, 3.0])
    with pytest.raises(ValueError, match=r"must have shape \(N, 3\), got \(3,\)"):
        write_point_charge_gradient(path, [1.0, 2.0, 3.0])
