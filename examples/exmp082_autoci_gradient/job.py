#!/usr/bin/env python3

"""
Analytic CCSD(T) gradient of hydrogen fluoride with the AUTOCI module.

AUTOCI provides analytic nuclear gradients for many CI, coupled-cluster and perturbation theory
methods, so they can be used for, e.g., geometry optimizations. As these methods are expensive, a
small molecule is used.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.simple_keywords import BasisSet, Scf, Task, Wft
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp082(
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
    calc.input.add_simple_keywords(
        Wft.AUTOCI_CCSD_T, BasisSet.CC_PVDZ, Scf.VERYTIGHTSCF, Task.ENGRAD
    )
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

    print(f"CCSD(T) energy: {output.get_final_energy():.10f} Eh")
    print("CCSD(T) gradient (Eh/bohr):")
    gradient = output.get_gradient()
    for atom, i in zip(structure.atoms, range(0, len(gradient), 3)):
        x, y, z = gradient[i : i + 3]
        print(f"  {atom.element.value:2s} {x:14.8f} {y:14.8f} {z:14.8f}")

    return output


if __name__ == "__main__":
    run_exmp082()
