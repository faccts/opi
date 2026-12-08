#!/usr/bin/env python3

"""
Topologies for the SURFF force field built with RDKit.

The topology tells SURFF which atoms are bonded and therefore which molecule its force field
describes. It can be taken from RDKit, e.g. from SMILES, and handed to SURFF as mol file.

The same geometry of cyclohexene is optimized with three topologies:

1. The bonds of cyclohexene from RDKit. The optimization stays at cyclohexene.
2. The bonds of butadiene and ethylene from RDKit, the reactants of the Diels-Alder reaction that
   forms cyclohexene. The two bonds formed in the reaction do not exist in this topology, so the
   optimization separates the ring into the two molecules.
3. No topology. SURFF determines the connectivity from the coordinates and finds cyclohexene.

RDKit numbers the atoms of both SMILES in the same order, so both topologies fit the same
coordinates. The bonds that SURFF used are handed back to RDKit to count the molecules in each
optimized structure. The energies with different topologies belong to different force fields and
are therefore not compared.
"""

import shutil
import sys
from pathlib import Path

import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

from opi.core import Calculator
from opi.input.blocks import BlockGeom
from opi.input.simple_keywords import ForceField, Opt
from opi.input.structures import Bond, MolFile, Structure
from opi.output.core import Output


def run_surff_opt(basename: str, structure: Structure | MolFile, working_dir: Path) -> Output:
    calc = Calculator(basename=basename, working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(ForceField.SURFF, Opt.OPT)
    # > Separating two molecules needs more optimization cycles than the default
    calc.input.add_blocks(BlockGeom(maxiter=300))
    calc.input.ncores = 1

    calc.write_input()
    calc.run()

    output = calc.get_output()
    if not output.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output.get_outfile()}")
        print(output.error_message())
        sys.exit(1)
    # << END OF IF

    # > Parse the property JSON file. SURFF has no orbitals, so no gbw JSON file is needed
    output.parse(read_gbw_json=False)
    return output


def run_exmp069(working_dir: Path = Path("RUN")) -> dict[str, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > Cyclohexene with 3D coordinates from RDKit
    cyclohexene = Chem.AddHs(Chem.MolFromSmiles("C1C=CCCC1"))
    embed_params = AllChem.ETKDGv3()
    embed_params.randomSeed = 7
    AllChem.EmbedMolecule(cyclohexene, embed_params)
    structure = Structure.from_rdkitmol(cyclohexene)

    # > Butadiene and ethylene with the same atom order, only their bonds are needed
    reactants = Chem.AddHs(Chem.MolFromSmiles("C=CC=C.C=C"))

    topologies = {
        "product": [Bond.from_rdkit(bond) for bond in cyclohexene.GetBonds()],
        "reactants": [Bond.from_rdkit(bond) for bond in reactants.GetBonds()],
    }

    # > The bonds formed in the Diels-Alder reaction
    product_pairs = {tuple(sorted((bond.atom1, bond.atom2))) for bond in topologies["product"]}
    reactant_pairs = {tuple(sorted((bond.atom1, bond.atom2))) for bond in topologies["reactants"]}
    formed_bonds = sorted(product_pairs - reactant_pairs)

    outputs: dict[str, Output] = {}
    # > 1. and 2. The topologies from RDKit are written with the coordinates to mol files,
    # > which are the input structures
    for name, bonds in topologies.items():
        mol_file = structure.to_mol_file(working_dir / f"topology_{name}.mol", bonds)
        outputs[name] = run_surff_opt(name, mol_file, working_dir)
    # > 3. Without topology, SURFF determines the connectivity from the coordinates
    outputs["automatic"] = run_surff_opt("automatic", structure, working_dir)

    print("Bonds formed in the Diels-Alder reaction:", formed_bonds)
    for name, output in outputs.items():
        optimized = output.get_structure()
        # > Hand the bonds that SURFF used to RDKit to find the separate molecules
        mol = optimized.to_rdkitmol(optimized, bonds=output.get_surff_bonds())
        molecules = Chem.GetMolFrags(mol)
        distances = [
            np.linalg.norm(
                optimized.atoms[i].coordinates.coordinates
                - optimized.atoms[j].coordinates.coordinates
            )
            for i, j in formed_bonds
        ]
        print(
            f"{name:10s} molecules: {len(molecules)}"
            f" (atoms: {', '.join(str(len(molecule)) for molecule in molecules)}),"
            f" lengths of the formed bonds: {', '.join(f'{d:.2f}' for d in distances)} Angstrom"
        )

    return outputs


if __name__ == "__main__":
    run_exmp069()
