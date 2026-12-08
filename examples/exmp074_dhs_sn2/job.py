#!/usr/bin/env python3

"""
Transition state of the SN2 reaction Cl- + CH3Br -> CH3Cl + Br- with the Dewar-Healy-Stewart
(DHS) method.

Like NEB, DHS is a double-ended method. Starting from the reactant and the product complex, both
structures are moved towards each other until they bracket the transition state, which is then
refined by a transition-state optimization. Unlike NEB, which optimizes a chain of images, DHS
only moves two structures towards each other.

DHS needs well converged endpoints, so both complexes are provided as optimized structures.
GFN2-xTB keeps the example cheap. It runs on one core, as the many small energy and gradient
calculations would otherwise be dominated by the parallel startup.
"""

import shutil
import sys
from pathlib import Path

import numpy as np

from opi.core import Calculator
from opi.input.blocks import BlockDhs
from opi.input.simple_keywords import Dhs, Sqm
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp074(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> Output:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz (the complex is an anion)
    if structure is None:
        structure = Structure.from_xyz("inp.xyz", charge=-1, multiplicity=1)

    # > The product structure has to be next to the input file
    shutil.copy(Path(__file__).parent / "prod.xyz", working_dir / "prod.xyz")

    calc = Calculator(basename="job", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(Sqm.NATIVE_GFN2_XTB, Dhs.DHS_TS)
    calc.input.add_blocks(BlockDhs(product="prod.xyz"))
    calc.input.ncores = 1

    calc.write_input()
    calc.run()

    output = calc.get_output()
    if not output.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output.get_outfile()}")
        print(output.error_message())
        sys.exit(1)
    # << END OF IF

    # > Parse JSON files
    output.parse()

    # > Atom order: C, H, H, H, Cl, Br
    reactant = structure
    product = Structure.from_xyz(working_dir / "prod.xyz", charge=-1, multiplicity=1)
    ts_guess = Structure.from_xyz(working_dir / "job_DHS_TS.xyz", charge=-1, multiplicity=1)
    ts = output.get_structure()

    print(f"{'':20s} {'d(C-Cl) / A':>12s} {'d(C-Br) / A':>12s}")
    for label, struc in (
        ("Reactant complex", reactant),
        ("DHS TS candidate", ts_guess),
        ("Optimized TS", ts),
        ("Product complex", product),
    ):
        coordinates = struc.get_coordinates()
        d_c_cl = np.linalg.norm(coordinates[4] - coordinates[0])
        d_c_br = np.linalg.norm(coordinates[5] - coordinates[0])
        print(f"{label:20s} {d_c_cl:12.3f} {d_c_br:12.3f}")
    print(f"Energy of the TS: {output.get_final_energy():.8f} Eh")

    return output


if __name__ == "__main__":
    run_exmp074()
