#!/usr/bin/env python3

"""
Optimization of the hydrogen positions of a small protein with more than 1000 atoms with the
SURFF force field, set up with the simple task interface.

Experimental protein structures usually lack hydrogen atoms, so they are added afterwards and their
positions have to be relaxed while the heavy atoms are kept fixed. SURFF builds its parameters
automatically from the structure and the total charge, so no parameters have to be prepared even
for a system of this size. Together with an L-BFGS optimizer for large systems, the optimization
takes only seconds.
"""

import sys
from pathlib import Path

from opi.input.structures import Structure
from opi.simple_tasks import OptResults, OptSettings, OptTask


def run_exmp071(structure: Structure | None = None, working_dir: Path = Path("RUN")) -> OptResults:
    # > if no structure is given read structure from inp.xyz (neutral protein)
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    # > optimize only the hydrogen atoms with the L-BFGS optimizer
    opt_task = OptTask("surff", task_settings=OptSettings(opt_h=True, lopt=True))
    opt_result = opt_task.run("job", structure, working_dir=working_dir, ncores=4)

    # > check if the ORCA calculation terminated normally and the optimization converged
    if not opt_result.status:
        print("Opt task failed")
        sys.exit(1)
    # << END OF IF

    energy, optimized = opt_result.primary_property
    print(f"Number of atoms: {len(optimized.atoms)}")
    print(f"FINAL SURFF ENERGY: {energy:.8f} Eh")

    return opt_result


if __name__ == "__main__":
    run_exmp071()
