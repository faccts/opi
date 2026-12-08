#!/usr/bin/env python3

"""
Intrinsic reaction coordinate (IRC) of the SN2 reaction Cl- + CH3Br -> CH3Cl + Br-.

Starting from the transition state, the IRC follows the minimum energy path downhill in both
directions. The full path is read from the trajectory file written by ORCA. Following the path
confirms that the transition state connects the reactant and the product complex.
"""

import shutil
import sys
from pathlib import Path

import numpy as np

from opi.core import Calculator
from opi.input.blocks import BlockIrc
from opi.input.simple_keywords import Irc, Sqm
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp075(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> Output:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read the transition state from inp.xyz (an anion)
    if structure is None:
        structure = Structure.from_xyz("inp.xyz", charge=-1, multiplicity=1)

    calc = Calculator(basename="job", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(Sqm.NATIVE_GFN2_XTB, Irc.IRC)
    # > Follow the path in both directions (default) with at most 50 steps each
    calc.input.add_blocks(BlockIrc(direction="both", maxiter=50))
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

    # > Read the full path, it runs from the end of the backward to the end of the forward branch
    path = Structure.from_trj_xyz(working_dir / "job_IRC_Full_trj.xyz", charge=-1, multiplicity=1)

    # > Atom order: C, H, H, H, Cl, Br
    print(f"{'IRC point':>10s} {'d(C-Cl) / A':>12s} {'d(C-Br) / A':>12s}")
    for index, point in enumerate(path):
        coordinates = point.get_coordinates()
        d_c_cl = np.linalg.norm(coordinates[4] - coordinates[0])
        d_c_br = np.linalg.norm(coordinates[5] - coordinates[0])
        print(f"{index:10d} {d_c_cl:12.3f} {d_c_br:12.3f}")

    return output


if __name__ == "__main__":
    run_exmp075()
