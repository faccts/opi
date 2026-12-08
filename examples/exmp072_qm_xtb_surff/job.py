#!/usr/bin/env python3

"""
QM/MM optimization of phenol in a water cluster with GFN2-xTB in the QM region and SURFF as force
field.

With SURFF as force field no parameters have to be prepared: SURFF builds them for the whole
system on the fly. Only the QM method and the atoms of the QM region (phenol) are given. The
cluster is cheap enough to be optimized as a whole within seconds.
"""

import shutil
import sys
from pathlib import Path

import numpy as np

from opi.core import Calculator
from opi.input.blocks import BlockQmmm
from opi.input.simple_keywords import Opt, Qmmm, Sqm
from opi.input.structures import Structure
from opi.output.core import Output

# > Phenol is atom 0-12 (QM region)
QM_ATOMS = list(range(13))


def run_exmp072(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> Output:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    calc = Calculator(basename="job", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(Qmmm.QM_SURFF, Sqm.GFN2_XTB, Opt.L_OPT)
    calc.input.add_blocks(BlockQmmm(qmatoms=QM_ATOMS, charge_total=0))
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

    # > The property file holds the QM region only, the whole optimized cluster is in job.xyz
    optimized = Structure.from_xyz(working_dir / "job.xyz")

    print(f"FINAL QM/MM ENERGY: {output.get_final_energy():.8f} Eh")
    print(f"Optimization steps: {len(output.results_properties.geometries)}")
    # > Shortest hydrogen bond of the phenol OH group (H is atom 7) to a water oxygen
    for label, cluster in (("before", structure), ("after", optimized)):
        coordinates = cluster.get_coordinates()
        water_oxygens = [
            i for i, atom in enumerate(cluster.atoms) if i >= 13 and atom.element.value == "O"
        ]
        h_bond = min(np.linalg.norm(coordinates[i] - coordinates[7]) for i in water_oxygens)
        print(f"Shortest O-H...O(water) distance {label:6s}: {h_bond:.3f} A")

    return output


if __name__ == "__main__":
    run_exmp072()
