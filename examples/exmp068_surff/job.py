#!/usr/bin/env python3

"""
Geometry optimizations of caffeine with the SURFF force field.

SURFF (Simple, Universal and Robust Force Field) covers all elements and builds its parameters
automatically from the connectivity of the atoms and the total charge, so no parameter files or
basis sets are needed. It is best combined with a linear-scaling optimizer.

1. Optimization starting from Cartesian coordinates. SURFF determines the connectivity from the
   coordinates and writes it to a mol file.
2. Optimization starting from that mol file, which provides the coordinates and the connectivity.
3. Optimization of a strongly distorted geometry. From its coordinates alone, SURFF would determine
   a wrong connectivity, build a force field for a different molecule and optimize towards a
   different structure. Instead, the bonds that SURFF determined in the first optimization are
   written together with the distorted coordinates to a new mol file, which is given as topology.
   So the force field of caffeine is kept and the optimization returns to the same minimum.
4. Single point calculation on the optimized geometry with an increased print level, which adds
   the atomic charges of SURFF to the output. The bonds and their types are read from the mol file
   that SURFF writes.
"""

import copy
import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockSurff
from opi.input.simple_keywords import ForceField, Opt
from opi.input.structures import MolFile, Structure
from opi.output.core import Output
from opi.utils.units import AU_TO_KCAL


def run_surff(
    basename: str,
    structure: Structure | MolFile,
    working_dir: Path,
    topology: Path | None = None,
    optimize: bool = True,
) -> Output:
    calc = Calculator(basename=basename, working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(ForceField.SURFF)
    if optimize:
        calc.input.add_simple_keywords(Opt.L_OPT)
        if topology is not None:
            calc.input.add_blocks(BlockSurff(topofile=str(topology)))
    else:
        # > The charges are only printed with an increased print level
        calc.input.add_blocks(BlockSurff(printlevel="high"))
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


def run_exmp068(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> dict[str, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    outputs: dict[str, Output] = {}

    # > 1. Optimization from Cartesian coordinates, SURFF writes the perceived topology
    outputs["xyz"] = run_surff("xyz", structure, working_dir)
    topology = outputs["xyz"].get_surff_topology_file()

    # > 2. Optimization from the mol file, which provides coordinates and connectivity
    outputs["mol"] = run_surff("mol", MolFile(topology), working_dir)

    # > 3. Strongly distorted geometry: all coordinates are stretched by 40 %
    distorted = copy.deepcopy(structure)
    for atom in distorted.atoms:
        atom.coordinates = atom.coordinates.coordinates * 1.4
    # > Write the bonds of the first optimization with the distorted coordinates as topology
    bonds = outputs["xyz"].get_surff_bonds()
    topology_file = distorted.to_mol_file(working_dir / "distorted_topology.mol", bonds)
    outputs["distorted"] = run_surff(
        "distorted", distorted, working_dir, topology=Path(topology_file.file.name)
    )

    # > 4. Single point on the optimized geometry that prints the SURFF charges
    optimized = outputs["xyz"].get_structure()
    outputs["charges"] = run_surff("charges", optimized, working_dir, optimize=False)

    # > All optimizations should end in the same minimum as the first one
    reference_energy = outputs["xyz"].get_final_energy()
    print("\nOptimizations")
    print(f"{'start':<12s} {'energy / Eh':>14s} {'dE / kcal/mol':>14s} {'RMSD / Angst':>13s}")
    for label in ("xyz", "mol", "distorted"):
        energy = outputs[label].get_final_energy()
        rmsd = optimized.rmsd_kabsch(outputs[label].get_structure())
        delta = (energy - reference_energy) * AU_TO_KCAL
        print(f"{label:<12s} {energy:14.8f} {delta:14.4f} {rmsd:13.4f}")

    atoms = optimized.atoms
    charges = outputs["charges"].get_surff_charges()
    print("\nAtomic charges:")
    for i, (atom, charge) in enumerate(zip(atoms, charges)):
        print(f"{i:3d} {atom.element.value:2s} {charge:8.4f}")
    print("Bonds:")
    for bond in outputs["charges"].get_surff_bonds():
        atom1 = f"{atoms[bond.atom1].element.value}{bond.atom1}"
        atom2 = f"{atoms[bond.atom2].element.value}{bond.atom2}"
        print(f"{atom1:4s} {atom2:4s} {bond.type.name.lower()}")

    return outputs


if __name__ == "__main__":
    run_exmp068()
