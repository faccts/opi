#!/usr/bin/env python3
"""
Example: Add basis functions to an element with explicit shells in `%basis`.

A basis set keyword can be extended for a single element with `addgto` in `BlockBasis`. The added
functions are given as a list of `BasisShell` objects, each with its angular momentum and the
exponent and contraction coefficient of every primitive Gaussian.

The example adds a diffuse s and a diffuse p function (exponents of aug-cc-pVDZ) to oxygen in
water with HF/def2-SVP and compares the result to a calculation with the plain basis set.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BasisShell, BlockBasis, NewBasis
from opi.input.simple_keywords import BasisSet, Method, Scf, Task
from opi.input.structures import Structure
from opi.output.core import Output
from opi.utils.element import Element


def run_exmp066(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> Output:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    # > 1. Reference calculation with the plain def2-SVP basis set
    calc_ref = Calculator(basename="job_ref", working_dir=working_dir)
    calc_ref.structure = structure
    calc_ref.input.add_simple_keywords(Scf.NOAUTOSTART, Method.HF, BasisSet.DEF2_SVP, Task.SP)

    calc_ref.write_input()
    calc_ref.run()

    output_ref = calc_ref.get_output()
    if not output_ref.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_ref.get_outfile()}")
        print(output_ref.error_message())
        sys.exit(1)
    # << END OF IF

    # > Parse JSON files
    output_ref.parse()

    # > 2. Same calculation with a diffuse s and p shell added to oxygen. Each shell is a single
    # > primitive Gaussian given as (exponent, contraction coefficient). Contracted shells take
    # > several primitives.
    diffuse_shells = [
        BasisShell(angmom="s", primitives=[(0.07896, 1.0)]),
        BasisShell(angmom="p", primitives=[(0.06856, 1.0)]),
    ]
    # > `addgto` adds the shells to the basis set of the given keyword, `newgto` would replace it
    block = BlockBasis(addgto=NewBasis(element=Element.OXYGEN, shells=diffuse_shells))
    print("BASIS BLOCK")
    print(block.format_orca())

    calc = Calculator(basename="job", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(Scf.NOAUTOSTART, Method.HF, BasisSet.DEF2_SVP, Task.SP)
    calc.input.add_blocks(block)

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

    print("NUMBER OF BASIS FUNCTIONS (def2-SVP, def2-SVP + diffuse on O)")
    print(output_ref.get_nbf(), output.get_nbf())
    print("FINAL SINGLE POINT ENERGY (def2-SVP, def2-SVP + diffuse on O)")
    print(output_ref.get_final_energy(), output.get_final_energy())

    return output


if __name__ == "__main__":
    run_exmp066()
