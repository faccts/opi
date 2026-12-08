from pathlib import Path

import pytest
from rdkit import Chem

from opi.input.structures import Bond, BondType, MolFile, PointCharge, Structure

"""
Unit tests for writing V3000 mol files with `Structure.to_mol_file()` and reading their bonds with
`MolFile.read_bonds()`. The fixture `job_surff.topo.mol` is the topology file that SURFF
wrote for caffeine.
"""

_SURFF_TOPOLOGY = Path(__file__).parents[1] / "fixtures" / "job_surff.topo.mol"

_ACETYLENE = """4

C 0.000000 0.000000 0.601500
C 0.000000 0.000000 -0.601500
H 0.000000 0.000000 1.661500
H 0.000000 0.000000 -1.661500
"""

_ACETYLENE_BONDS = [
    Bond(0, 1, BondType.TRIPLE),
    Bond(0, 2, BondType.SINGLE),
    Bond(1, 3, BondType.SINGLE),
]


@pytest.mark.unit
@pytest.mark.input
def test_read_bonds_surff_topology() -> None:
    """The bonds of the SURFF topology of caffeine are read with 0-based atom indices and types."""
    bonds = MolFile(_SURFF_TOPOLOGY).read_bonds()

    assert len(bonds) == 25
    assert bonds[0] == Bond(0, 16, BondType.SINGLE)
    assert {atom for bond in bonds for atom in (bond.atom1, bond.atom2)} == set(range(24))
    types = [bond.type for bond in bonds]
    assert types.count(BondType.DOUBLE) == 2
    assert types.count(BondType.AROMATIC) == 10


@pytest.mark.unit
@pytest.mark.input
def test_to_mol_file_round_trip(tmp_path: Path) -> None:
    """A written mol file contains the atoms and bonds of the structure and is read back as is."""
    structure = Structure.from_xyz_block(_ACETYLENE, charge=1, multiplicity=2)

    mol_file = structure.to_mol_file(tmp_path / "hcch.mol", _ACETYLENE_BONDS)

    assert mol_file.charge == 1
    assert mol_file.multiplicity == 2
    assert mol_file.read_bonds() == _ACETYLENE_BONDS
    lines = mol_file.file.read_text().splitlines()
    assert "M  V30 COUNTS 4 3 0 0 0" in lines
    assert "M  V30 1 C 0.000000 0.000000 0.601500 0" in lines
    assert "M  V30 1 3 1 2" in lines


@pytest.mark.unit
@pytest.mark.input
def test_to_mol_file_read_by_rdkit(tmp_path: Path) -> None:
    """RDKit reads the written mol file with the atoms, bond types and coordinates."""
    structure = Structure.from_xyz_block(_ACETYLENE)

    mol_file = structure.to_mol_file(tmp_path / "hcch.mol", _ACETYLENE_BONDS)

    mol = Chem.MolFromMolFile(str(mol_file.file), removeHs=False, sanitize=False)
    assert mol is not None
    assert [atom.GetSymbol() for atom in mol.GetAtoms()] == ["C", "C", "H", "H"]
    bond = mol.GetBondBetweenAtoms(0, 1)
    assert bond.GetBondType() == Chem.BondType.TRIPLE
    assert mol.GetConformer().GetAtomPosition(2).z == pytest.approx(1.6615)


@pytest.mark.unit
@pytest.mark.input
def test_to_mol_file_without_bonds(tmp_path: Path) -> None:
    """A structure without bonds is written without a bond block and read back without bonds."""
    structure = Structure.from_xyz_block("1\n\nAr 0.0 0.0 0.0\n")

    mol_file = structure.to_mol_file(tmp_path / "ar.mol", [])

    assert "BOND" not in mol_file.file.read_text()
    assert mol_file.read_bonds() == []


@pytest.mark.unit
@pytest.mark.input
def test_to_mol_file_invalid(tmp_path: Path) -> None:
    """Point charges, bonds to atoms outside of the structure and repeated bonds cannot be written."""
    structure = Structure.from_xyz_block(_ACETYLENE)
    with pytest.raises(ValueError, match="not in the structure"):
        structure.to_mol_file(tmp_path / "hcch.mol", [Bond(0, 4)])
    with pytest.raises(ValueError, match="bonded more than once"):
        structure.to_mol_file(tmp_path / "hcch.mol", [Bond(0, 1), Bond(1, 0, BondType.TRIPLE)])

    structure.atoms = [*structure.atoms, PointCharge(0.5, coordinates=(0.0, 0.0, 5.0))]
    with pytest.raises(ValueError, match="nothing but atoms"):
        structure.to_mol_file(tmp_path / "hcch.mol", _ACETYLENE_BONDS)


@pytest.mark.unit
@pytest.mark.input
def test_read_bonds_v2000(tmp_path: Path) -> None:
    """Mol files in the V2000 format are rejected."""
    path = tmp_path / "v2000.mol"
    path.write_text("\n  OPI\n\n  1  0  0  0  0  0  0  0  0  0999 V2000\nM  END\n")
    with pytest.raises(ValueError):
        MolFile(path).read_bonds()


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "line", ["M  V30 1 C 0.0 0.0 0.0 0", "M  V30 1 7 1 2", "M  V30 1 1 2 2", "  1  2  1  0"]
)
def test_bond_from_mol_line_invalid(line: str) -> None:
    """Lines that are no V3000 bond lines, have an unknown bond type or bond an atom to itself are
    rejected."""
    with pytest.raises(ValueError, match="V3000"):
        Bond.from_mol_line(line)


@pytest.mark.unit
@pytest.mark.input
def test_bond_invalid() -> None:
    """A bond needs two different atoms and a `BondType`."""
    with pytest.raises(ValueError):
        Bond(1, 1)
    with pytest.raises(ValueError):
        Bond(0, 1, 2)  # type: ignore[arg-type]


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    ("bond_type", "rdkit_type"),
    [
        (BondType.SINGLE, Chem.BondType.SINGLE),
        (BondType.DOUBLE, Chem.BondType.DOUBLE),
        (BondType.TRIPLE, Chem.BondType.TRIPLE),
        (BondType.AROMATIC, Chem.BondType.AROMATIC),
        (BondType.COORDINATION, Chem.BondType.DATIVE),
        (BondType.HYDROGEN, Chem.BondType.HYDROGEN),
    ],
)
def test_bond_type_rdkit(tmp_path: Path, bond_type: BondType, rdkit_type: Chem.BondType) -> None:
    """Each bond type matches the RDKit bond type that RDKit reads from its code in a mol file."""
    assert bond_type.to_rdkit() == rdkit_type
    assert BondType.from_rdkit(rdkit_type) is bond_type

    structure = Structure.from_xyz_block(_ACETYLENE)
    mol_file = structure.to_mol_file(tmp_path / "bond.mol", [Bond(0, 1, bond_type)])
    mol = Chem.MolFromMolFile(str(mol_file.file), removeHs=False, sanitize=False)
    assert mol.GetBondBetweenAtoms(0, 1).GetBondType() == rdkit_type


@pytest.mark.unit
@pytest.mark.input
def test_bond_type_from_rdkit_unsupported() -> None:
    """RDKit bond types without a code in the mol format are rejected."""
    with pytest.raises(ValueError):
        BondType.from_rdkit(Chem.BondType.QUADRUPLE)


@pytest.mark.unit
@pytest.mark.input
def test_bond_from_rdkit() -> None:
    """The bonds of an RDKit molecule are converted with their atoms and types."""
    mol = Chem.AddHs(Chem.MolFromSmiles("C#C"))

    bonds = [Bond.from_rdkit(bond) for bond in mol.GetBonds()]

    assert bonds == _ACETYLENE_BONDS


@pytest.mark.unit
@pytest.mark.input
def test_to_rdkitmol_with_bonds() -> None:
    """With bonds, the RDKit molecule contains exactly these bonds and the 3D coordinates."""
    structure = Structure.from_xyz_block(_ACETYLENE)

    mol = structure.to_rdkitmol(structure, bonds=_ACETYLENE_BONDS)

    assert [Bond.from_rdkit(bond) for bond in mol.GetBonds()] == _ACETYLENE_BONDS
    assert mol.GetConformer().Is3D()
    assert mol.GetConformer().GetAtomPosition(0).z == pytest.approx(0.6015)
    # > Without bonds, RDKit gets no bonds
    assert structure.to_rdkitmol(structure).GetNumBonds() == 0
