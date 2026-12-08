from dataclasses import dataclass
from enum import Enum

from rdkit import Chem

__all__ = ("Bond", "BondType")


class BondType(Enum):
    """
    Type of a bond, with the codes of the V3000 mol format.
    In RDKit, a coordination bond is called a dative bond.
    """

    SINGLE = 1
    DOUBLE = 2
    TRIPLE = 3
    AROMATIC = 4
    COORDINATION = 9
    HYDROGEN = 10

    @classmethod
    def from_rdkit(cls, rdkit_type: Chem.BondType, /) -> "BondType":
        """
        Convert an RDKit bond type.

        Parameters
        ----------
        rdkit_type : Chem.BondType
            RDKit bond type.

        Returns
        -------
        BondType
            The matching bond type.

        Raises
        ------
        ValueError
            If the RDKit bond type has no counterpart in the mol format (e.g. quadruple or ionic
            bonds).
        """
        for bond_type, rdkit_counterpart in _RDKIT_BOND_TYPES.items():
            if rdkit_type == rdkit_counterpart:
                return bond_type
        raise ValueError(f"The RDKit bond type {rdkit_type} has no counterpart in the mol format.")

    def to_rdkit(self) -> Chem.BondType:
        """
        Convert to the RDKit bond type.

        Returns
        -------
        Chem.BondType
            The matching RDKit bond type.
        """
        return _RDKIT_BOND_TYPES[self]


_RDKIT_BOND_TYPES: dict[BondType, Chem.BondType] = {
    BondType.SINGLE: Chem.BondType.SINGLE,
    BondType.DOUBLE: Chem.BondType.DOUBLE,
    BondType.TRIPLE: Chem.BondType.TRIPLE,
    BondType.AROMATIC: Chem.BondType.AROMATIC,
    BondType.COORDINATION: Chem.BondType.DATIVE,
    BondType.HYDROGEN: Chem.BondType.HYDROGEN,
}


@dataclass(frozen=True)
class Bond:
    """
    A bond between two different atoms of a structure.
    The order of the two atoms is kept as given, so `Bond(0, 1)` and `Bond(1, 0)` are not equal.

    Attributes
    ----------
    atom1: int
        Index of the first atom, counting starts at 0.
    atom2: int
        Index of the second atom, counting starts at 0.
    type: BondType
        Type of the bond.
    """

    atom1: int
    atom2: int
    type: BondType = BondType.SINGLE

    def __post_init__(self) -> None:
        """
        Raises
        ------
        ValueError
            If both atoms are the same or the type is no `BondType`.
        """
        if self.atom1 == self.atom2:
            raise ValueError(f"A bond needs two different atoms, got atom {self.atom1} twice.")
        if not isinstance(self.type, BondType):
            raise ValueError(f"The type of a bond has to be a BondType, got {self.type!r}.")

    @classmethod
    def from_mol_line(cls, line: str) -> "Bond":
        """
        Parse a bond line of a V3000 mol file like:
        M  V30 5 4 2 6
        with the bond index, the bond type and the two 1-based atom indices.

        Parameters
        ----------
        line: str
            Bond line from which to parse.

        Returns
        -------
        Bond
            The bond with 0-based atom indices.

        Raises
        ------
        ValueError
            If the line is no bond line or the bond type is unknown.
        """
        fields = line.split()
        if len(fields) < 6 or fields[:2] != ["M", "V30"]:
            raise ValueError(f"Not a bond line of a V3000 mol file: {line!r}")
        try:
            return cls(
                atom1=int(fields[4]) - 1,
                atom2=int(fields[5]) - 1,
                type=BondType(int(fields[3])),
            )
        except ValueError as err:
            raise ValueError(f"Invalid bond line of a V3000 mol file: {line!r} ({err})") from err

    @classmethod
    def from_rdkit(cls, rdkit_bond: Chem.Bond, /) -> "Bond":
        """
        Convert an RDKit bond. The atom indices of RDKit start at 0, like the ones of OPI.

        Parameters
        ----------
        rdkit_bond : Chem.Bond
            RDKit bond, e.g. from `mol.GetBonds()`.

        Returns
        -------
        Bond
            The bond between the same atoms.

        Raises
        ------
        ValueError
            If the RDKit bond type has no counterpart in the mol format.
        """
        return cls(
            atom1=rdkit_bond.GetBeginAtomIdx(),
            atom2=rdkit_bond.GetEndAtomIdx(),
            type=BondType.from_rdkit(rdkit_bond.GetBondType()),
        )

    def to_mol_line(self, index: int, /) -> str:
        """
        Format the bond as a line of a V3000 mol file.

        Parameters
        ----------
        index: int
            Index of the bond in the file, counting starts at 1.

        Returns
        -------
        str
            Bond line with the 1-based atom indices.
        """
        return f"M  V30 {index} {self.type.value} {self.atom1 + 1} {self.atom2 + 1}"
