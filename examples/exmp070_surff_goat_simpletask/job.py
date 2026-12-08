#!/usr/bin/env python3

"""
Conformer search for ibuprofen with GOAT on the SURFF force field, set up with the simple task
interface.

The simple task only needs the method and the structure. SURFF is cheap enough to explore the
conformers of a flexible molecule within seconds. The number of GOAT iterations is limited to keep
the example short. The final ensemble is returned as structures with their energies.
"""

import sys
from pathlib import Path

from opi.input.structures import Properties, Structure
from opi.simple_tasks import GoatSettings, GoatTask


def run_exmp070(
    structure: Structure | None = None, working_dir: Path = Path("RUN")
) -> tuple[list[Structure], list[Properties]]:
    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    goat_task = GoatTask("surff", task_settings=GoatSettings(goat_maxiter=16))
    goat_result = goat_task.run("job", structure, working_dir=working_dir, ncores=4)

    # > check if the ORCA calculation terminated normally
    if not goat_result.status:
        print("GOAT task failed")
        sys.exit(1)
    # << END OF IF

    structures, properties_list = goat_result.primary_property

    # > The ensemble is sorted by energy, the first conformer is the lowest one
    n_shown = min(5, len(structures))
    print(f"Lowest {n_shown} of {len(structures)} conformers:")
    for i, properties in enumerate(properties_list[:n_shown], start=1):
        print(
            f"Conformer {i}: {properties.energy_total:.8f} Eh"
            f"  ({properties.energy_relative:.2f} kcal/mol)"
        )

    return structures, properties_list


if __name__ == "__main__":
    run_exmp070()
