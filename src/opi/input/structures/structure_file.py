import filecmp
import os
import shutil
from abc import ABC
from enum import StrEnum
from pathlib import Path
from typing import ClassVar, cast

from opi.input.structures.bond import Bond

__all__ = (
    "StructureFileType",
    "BaseStructureFile",
    "XyzFile",
    "PdbFile",
    "GzmtFile",
    "MolFile",
    "SdfFile",
)


class StructureFileType(StrEnum):
    """Structure file types that ORCA reads with `*<type>file` in the input."""

    XYZ = "xyz"
    PDB = "pdb"
    GZMT = "gzmt"
    MOL = "mol"
    SDF = "sdf"


class BaseStructureFile(ABC):
    """
    Class to model structure file.
    The structure file is directly passed to ORCA.

    If the file is not in the working directory of the calculation, `Calculator.write_input()`
    copies it there, unless `copy_to_working_dir` is False. Then the absolute path of the file is
    written to the ORCA input instead. A different file of the same name in the working directory
    is never overwritten. A file within the working directory (or a subdirectory of
    it) is used in place. ORCA cannot read a path with whitespace or "#", so the path written to
    the input must not contain any.

    Attributes
    ----------
    _type: StructureFileType
        Type of the structure file.
        Use as prefix for ORCA input: `*<_type>file`
    copy_to_working_dir: bool
        Whether the file is copied into the working directory if it is not already there.
    """

    _type: ClassVar[StructureFileType]

    def __init__(
        self,
        file: Path | str | os.PathLike[str],
        /,
        *,
        charge: int = 0,
        multiplicity: int = 1,
        strict: bool = True,
        copy_to_working_dir: bool = True,
    ):
        self._strict = strict
        self.copy_to_working_dir = copy_to_working_dir
        self._file: Path
        self.file = cast(Path, file)
        self.charge = charge
        self.multiplicity = multiplicity

    @property
    def file(self) -> Path:
        return self._file

    @file.setter
    def file(self, val: Path | str | os.PathLike[str]) -> None:
        """
        Parameters
        ----------
        val : Path | str | os.PathLike[str]
        """
        self._file = Path(val).expanduser().resolve(strict=self._strict)

    def format_orca(self, working_dir: Path | None, /, *, original_path: bool = False) -> str:
        """
        Format respectively line in ORCA input. If the file lies within the working directory a
        relative path is used. If no working directory is set just the filename is employed. A file
        outside of the working directory is referred to by its filename if it is copied there (see
        `copy_to_working_dir`), otherwise by its absolute path.

        Parameters
        ----------
        working_dir : Path | None
            Path to the working directory.
        original_path : bool, default False
            If True, the original path will not be altered.

        Raises
        ------
        ValueError
            If the path written to the input contains whitespace or "#", which ORCA cannot read.
        """
        filename: str | Path
        if original_path:
            filename = self.file
        elif working_dir is None:
            filename = self.file.name
        elif self.file.is_relative_to(working_dir):
            filename = self.file.relative_to(working_dir)
        elif self.copy_to_working_dir:
            filename = self.file.name
        else:
            filename = self.file
        if any(char.isspace() or char == "#" for char in str(filename)):
            raise ValueError(
                f"ORCA cannot read the structure file path '{filename}' because it contains"
                " whitespace or '#'. Rename the file or move it to a path without them."
            )
        return f"*{self._type}file {self.charge} {self.multiplicity} {filename}"

    def copy_to(self, dest: Path, /) -> bool:
        """
        Copy the structure file to the destination. An existing file is never overwritten: if the
        destination is the structure file itself or a file with identical content, nothing is
        copied.

        Parameters
        ----------
        dest : Path
            Copy the self.file to dest.
            dest can point to a file or a folder. For details see documentation of `shutil.copy()`.

        Raises
        ------
        FileExistsError
            If a different file already exists at the destination.
        OSError
            If structure file cannot be copied.

        Returns
        -------
        bool:
            True if the file was copied, False otherwise.
        """
        target = dest / self.file.name if dest.is_dir() else dest
        if target.exists():
            if target.samefile(self.file) or filecmp.cmp(self.file, target, shallow=False):
                return False
            raise FileExistsError(
                f"Cannot copy {self.file} to {target}, because a different file with this name"
                " already exists. Remove or rename one of the files, or set"
                " copy_to_working_dir=False to use the structure file in place."
            )
        try:
            shutil.copy(self.file, target)
        except OSError as err:
            raise OSError(f"Could not copy {self.file} to {target}: {err}") from err
        return True


class XyzFile(BaseStructureFile):
    """
    Class to model .xyz structure file.
    """

    _type = StructureFileType.XYZ


class PdbFile(BaseStructureFile):
    """
    Class to model .pdb structure file.
    """

    _type = StructureFileType.PDB


class GzmtFile(BaseStructureFile):
    """
    Class to model .gzmt structure file.
    """

    _type = StructureFileType.GZMT


class MolFile(BaseStructureFile):
    """
    Class to model .mol structure file. Besides the coordinates, ORCA reads the connectivity
    between the atoms from it, which is used e.g. by the SURFF force field.
    """

    _type = StructureFileType.MOL

    def read_bonds(self) -> list[Bond]:
        """
        Read the bonds from the mol file. The V3000 format as written by ORCA and by
        `Structure.to_mol_file()` is
        supported, without continuation lines.

        Returns
        -------
        list[Bond]
            Bonds with 0-based atom indices, each bond listed once.

        Raises
        ------
        ValueError
            If the file is no V3000 mol file or a bond line cannot be parsed.
        """
        bonds: list[Bond] = []
        is_v3000 = False
        in_bond_block = False
        with self.file.open() as file:
            for line in file:
                fields = line.split()
                if fields[:4] == ["M", "V30", "BEGIN", "CTAB"]:
                    is_v3000 = True
                elif fields[:4] == ["M", "V30", "BEGIN", "BOND"]:
                    in_bond_block = True
                elif fields[:4] == ["M", "V30", "END", "BOND"]:
                    break
                elif in_bond_block:
                    bonds.append(Bond.from_mol_line(line))
        if not is_v3000:
            raise ValueError(f"{self.file} is no V3000 mol file.")
        return bonds


class SdfFile(BaseStructureFile):
    """
    Class to model .sdf structure file. Besides the coordinates, ORCA reads the connectivity
    between the atoms from it, which is used e.g. by the SURFF force field.
    """

    _type = StructureFileType.SDF
