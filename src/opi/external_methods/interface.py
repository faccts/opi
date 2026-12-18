"""
Files that ORCA exchanges with an external method (`! ExtOpt`).

ORCA writes `<basename>.extinp.tmp` and `<basename>.xyz` and calls the external program with the
path of the extinp file. The program writes `<basename>.engrad` and, if requested,
`<basename>.hess` next to it. With point charges, the program also writes their gradient to
`<basename>.pcgrad`.

ORCA writes the coordinates of the atoms and of the point charges in Angstrom. `ExtRequest` and
`ExtResult` use atomic units throughout: coordinates in Bohr, energies in Eh, gradients in
Eh/Bohr and Hessians in Eh/Bohr^2.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import numpy.typing as npt

from opi.utils.units import ANGST_TO_AU

__all__ = (
    "ExtRequest",
    "ExtResult",
    "ExtoptInterface",
    "read_ext_request",
    "write_engrad",
    "write_hessian",
    "write_point_charge_gradient",
)


@dataclass(frozen=True)
class _ExtInput:
    """Content of the extinp file."""

    xyz_filename: str
    charge: int
    multiplicity: int
    ncores: int
    # > The flags as written, "" if the line is missing. Callers decide how to read them.
    gradient_flag: str
    point_charge_filename: str | None
    hessian_flag: str


def _parse_flag(value: str, name: str) -> bool:
    """Parse a 0/1 flag of the extinp file. A missing value means 0."""
    if not value:
        return False
    if value not in ("0", "1"):
        raise ValueError(f"'{name}' in the ORCA input file must be 0 or 1, got {value!r}.")
    return value == "1"


def _read_extinp(filepath: Path) -> _ExtInput:
    """
    Read the extinp file written by ORCA.

    Every line holds one value. Everything after '#' and after the first whitespace is ignored. The
    lines are positional, so a blank point charge line still counts. The last three lines (do
    gradient, point charge file and do Hessian) may be missing.
    """
    with open(filepath) as f:
        stripped = [line.partition("#")[0].strip() for line in f]
    values = [value.split()[0] if value else "" for value in stripped]
    values += [""] * (7 - len(values))
    if not all(values[:4]):
        raise ValueError(f"The ORCA input file {filepath} must have at least 4 non-empty lines.")
    try:
        charge, multiplicity, ncores = (int(value) for value in values[1:4])
    except ValueError as err:
        raise ValueError(f"Could not read charge, multiplicity or cores from {filepath}.") from err
    if multiplicity < 1:
        raise ValueError("Multiplicity must be a positive integer.")
    if ncores < 1:
        raise ValueError("NCores must be a positive integer.")
    return _ExtInput(
        xyz_filename=values[0],
        charge=charge,
        multiplicity=multiplicity,
        ncores=ncores,
        gradient_flag=values[4],
        point_charge_filename=values[5] or None,
        hessian_flag=values[6],
    )


_Matrix = np.ndarray[tuple[int, int], np.dtype[np.float64]]


def _read_rows(lines: list[str], skip: int, filepath: Path, what: str) -> list[list[str]]:
    """
    Rows of the first four columns of a file that starts with their number.

    The number is the first value of the first line, and the rows start `skip` lines after it.
    """
    try:
        count = int(lines[0].split()[0])
    except (IndexError, ValueError):
        raise ValueError(f"The file {filepath} does not start with the number of {what}.") from None
    rows = [line.split()[:4] for line in lines[skip : skip + count]]
    if count < 0 or len(rows) != count or any(len(row) < 4 for row in rows):
        raise ValueError(f"The file {filepath} does not contain {count} {what} with 4 columns.")
    return rows


def _to_matrix(rows: list[list[str]], filepath: Path, what: str) -> _Matrix:
    """
    Convert rows of numbers in text to a matrix.

    Returns
    -------
    np.ndarray[tuple[int, int], np.dtype[np.float64]]
        Matrix of shape (number of rows, number of columns), in the units of the file.
    """
    try:
        matrix = np.array(rows, dtype=np.float64).reshape(len(rows), -1)
    except ValueError:
        raise ValueError(f"The {what} in the file {filepath} are not all numbers.") from None
    if not np.isfinite(matrix).all():
        raise ValueError(f"The {what} in the file {filepath} are not all finite numbers.")
    return matrix


def _read_xyz(filepath: Path) -> tuple[tuple[str, ...], _Matrix]:
    """
    Elements and coordinates from an xyz file with coordinates in Angstrom.

    Returns
    -------
    tuple[str, ...]
        Element symbols as written, e.g. with the marks of ghost atoms.
    np.ndarray[tuple[int, int], np.dtype[np.float64]]
        Cartesian coordinates in Bohr, shape (natoms, 3).
    """
    with open(filepath) as f:
        lines = f.read().splitlines()
    rows = _read_rows(lines, 2, filepath, "atoms")
    elements = tuple(row[0] for row in rows)
    coordinates = _to_matrix([row[1:] for row in rows], filepath, "coordinates")
    return elements, coordinates * ANGST_TO_AU


def _read_point_charges(filepath: Path) -> _Matrix:
    """
    Point charges from a point charge file of ORCA. Blank lines are skipped.

    Returns
    -------
    np.ndarray[tuple[int, int], np.dtype[np.float64]]
        Rows of (charge, x, y, z), shape (ncharges, 4). Charges in e, coordinates in Bohr.
    """
    with open(filepath) as f:
        lines = [line for line in f.read().splitlines() if line.strip()]
    charges = _to_matrix(_read_rows(lines, 1, filepath, "point charges"), filepath, "point charges")
    charges[:, 1:] *= ANGST_TO_AU
    return charges


@dataclass(frozen=True, eq=False)
class ExtRequest:
    """
    Calculation that ORCA requests from an external method. All values are in atomic units.

    Attributes
    ----------
    basename : str
        Base name of the files of the calculation, e.g. "job_EXT".
    elements : tuple[str, ...]
        Element symbols as written by ORCA.
    coordinates : np.ndarray[tuple[int, int], np.dtype[np.float64]]
        Cartesian coordinates in Bohr, shape (natoms, 3), converted from the Angstrom of the xyz
        file of ORCA.
    charge : int
        Total charge.
    multiplicity : int
        Spin multiplicity.
    ncores : int
        Number of cores ORCA grants the external method.
    gradient : bool
        Whether the gradient is requested.
    hessian : bool
        Whether the Hessian is requested.
    point_charges : np.ndarray[tuple[int, int], np.dtype[np.float64]] | None, default: None
        Point charges as rows of (charge, x, y, z), shape (ncharges, 4), with charges in e and
        coordinates in Bohr, converted from the Angstrom of the point charge file. None if ORCA
        passes no point charges.
    """

    basename: str
    elements: tuple[str, ...]
    coordinates: np.ndarray[tuple[int, int], np.dtype[np.float64]]
    charge: int
    multiplicity: int
    ncores: int
    gradient: bool
    hessian: bool
    point_charges: np.ndarray[tuple[int, int], np.dtype[np.float64]] | None = None

    @property
    def natoms(self) -> int:
        """Number of atoms."""
        return len(self.elements)


@dataclass(frozen=True, eq=False)
class ExtResult:
    """
    Result of an external method. All values are in atomic units.

    Attributes
    ----------
    energy : float
        Total energy in Eh.
    gradient : npt.ArrayLike | None, default: None
        Cartesian gradient in Eh/Bohr, shape (natoms, 3) or (3 * natoms,). Required if the
        gradient is requested.
    hessian : npt.ArrayLike | None, default: None
        Cartesian Hessian in Eh/Bohr^2, shape (3 * natoms, 3 * natoms), with rows and columns
        ordered as the gradient. Required if the Hessian is requested.
    point_charge_gradient : npt.ArrayLike | None, default: None
        Gradient with respect to the positions of the point charges in Eh/Bohr, shape
        (ncharges, 3). Required if the gradient is requested and ORCA passes point charges.
    """

    energy: float
    gradient: npt.ArrayLike | None = None
    hessian: npt.ArrayLike | None = None
    point_charge_gradient: npt.ArrayLike | None = None


def read_ext_request(extinp: Path, /) -> ExtRequest:
    """
    Read the calculation that ORCA requests from the extinp file and the files it points to.

    The xyz file is looked up next to the extinp file, a relative point charge file name too.

    Parameters
    ----------
    extinp : Path
        Path of the extinp file written by ORCA, `<basename>.extinp.tmp`.

    Returns
    -------
    ExtRequest
    """
    ext_input = _read_extinp(extinp)
    gradient = _parse_flag(ext_input.gradient_flag, "do gradient")
    hessian = _parse_flag(ext_input.hessian_flag, "do Hessian")
    # > Only the file name is used, so that the xyz file is never read from another folder.
    xyz_file = extinp.parent / Path(ext_input.xyz_filename).name
    elements, coordinates = _read_xyz(xyz_file)
    point_charges = None
    if ext_input.point_charge_filename is not None:
        point_charges = _read_point_charges(extinp.parent / ext_input.point_charge_filename)
    return ExtRequest(
        basename=xyz_file.name.removesuffix(".xyz"),
        elements=elements,
        coordinates=coordinates,
        charge=ext_input.charge,
        multiplicity=ext_input.multiplicity,
        ncores=ext_input.ncores,
        gradient=gradient,
        hessian=hessian,
        point_charges=point_charges,
    )


def write_engrad(
    filename: Path, /, nat: int, energy: float, gradient: npt.ArrayLike | None = None
) -> None:
    """
    Write the energy and gradient in the format that ORCA reads (`<basename>.engrad`).

    Parameters
    ----------
    filename : Path
        File to write.
    nat : int
        Number of atoms.
    energy : float
        Total energy in Eh.
    gradient : npt.ArrayLike | None, default: None
        Gradient in Eh/Bohr, ordered as atom 1 x, y, z, atom 2 x, ... Not written if None or empty.
    """
    output = f"#\n# Number of atoms\n#\n{nat}\n#\n# Total energy [Eh]\n#\n{energy:.12e}\n"
    if gradient is not None and (flat := np.asarray(gradient, dtype=np.float64).ravel()).size:
        output += "#\n# Gradient [Eh/Bohr] A1X, A1Y, A1Z, A2X, ...\n#\n"
        output += "\n".join(f"{g: .12e}" for g in flat) + "\n"
    with open(filename, "w") as f:
        f.write(output)


def write_hessian(filename: Path, /, hessian: npt.ArrayLike) -> None:
    """
    Write a Cartesian Hessian in the format of an ORCA .hess file.

    Parameters
    ----------
    filename : Path
        File to write.
    hessian : npt.ArrayLike
        Hessian in Eh/Bohr^2, shape (3 * natoms, 3 * natoms).
    """
    matrix = np.asarray(hessian, dtype=np.float64)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1] or matrix.shape[0] % 3:
        raise ValueError(f"The Hessian must have shape (3N, 3N), got {matrix.shape}.")
    ndim = matrix.shape[0]
    lines = ["$orca_hessian_file", "", "# Raw Cartesian Hessian in atomic units.", "$hessian"]
    lines.append(str(ndim))
    rows = matrix.tolist()
    for start in range(0, ndim, 5):
        end = min(start + 5, ndim)
        lines.append("".join(f"{column:19d}" for column in range(start, end)))
        # > One format per row of Python floats, about twice as fast as formatting numpy scalars
        row_format = "%4d" + "%19.10E" * (end - start)
        lines += [row_format % (row, *values[start:end]) for row, values in enumerate(rows)]
    lines += ["", "$end", ""]
    with open(filename, "w") as f:
        f.write("\n".join(lines))


def write_point_charge_gradient(filename: Path, /, gradient: npt.ArrayLike) -> None:
    """
    Write the gradient with respect to the point charges in the format that ORCA reads
    (`<basename>.pcgrad`).

    Parameters
    ----------
    filename : Path
        File to write.
    gradient : npt.ArrayLike
        Gradient in Eh/Bohr, shape (ncharges, 3).
    """
    matrix = np.asarray(gradient, dtype=np.float64)
    if matrix.ndim != 2 or matrix.shape[1] != 3:
        raise ValueError(f"The point charge gradient must have shape (N, 3), got {matrix.shape}.")
    lines = [str(matrix.shape[0])]
    lines += [" ".join(f"{value: .12e}" for value in row) for row in matrix]
    with open(filename, "w") as f:
        f.write("\n".join(lines) + "\n")


class ExtoptInterface:
    """
    Class for reading and writing ORCA files related to the ExtOpt keyword
    """

    def read_extopt_input(self, filepath: Path) -> tuple[str, int, int, int, bool, str | None]:
        """
        Reads an input file written by ORCA and returns the parsed values as a tuple.

        Attributes
        ----------
        filepath: Path
            Path to the EXT input file.

        Returns
        -------
        xyz_filename: str
        charge: int
        multiplicity: int
        number of cores: int
        do_gradient: bool
        pointcharge_filename: str | None
        """
        ext_input = _read_extinp(Path(filepath))
        # > The rules of this interface: the gradient line is required, and any integer other
        # > than 1 means no gradient
        if not ext_input.gradient_flag:
            raise ValueError("Input file must have at least 5 lines.")
        try:
            do_gradient = int(ext_input.gradient_flag) == 1
        except ValueError as err:
            raise ValueError("do_gradient from ORCA input must be 0 or 1.") from err
        return (
            ext_input.xyz_filename,
            ext_input.charge,
            ext_input.multiplicity,
            ext_input.ncores,
            do_gradient,
            ext_input.point_charge_filename,
        )

    def write_orca_input(
        self,
        filename: Path,
        nat: int,
        etot: float,
        grad: list[float] | None = None,
    ) -> None:
        """
        Writes an input for ORCA similar to external-tools format.

        Attributes
        ----------
        filepath: Path
            Path to file to write to.
        nat: int
            number of atoms
        etot: int
            total energy in Hartree
        grad: list[float]
            gradients as plain list in Hartee/Bohr
            if not present or empty, it is not written
        """
        write_engrad(filename, nat, etot, grad)
