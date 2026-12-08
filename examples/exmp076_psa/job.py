#!/usr/bin/env python3

"""
Polar surface area (PSA) of methanol.

The polar surface area is computed on a molecular cavity built from the C-PCM atomic radii. By
default the polar atoms are O, N and the hydrogen atoms bound to them, but other elements or
atoms can be selected. The non-polar surface area is printed as well. Both are read from the
output file with `Output.get_polar_surface_area()`.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockMethod, MethodPsa
from opi.input.simple_keywords import BasisSet, Method
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp076(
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
    calc.input.add_simple_keywords(Method.HF, BasisSet.DEF2_SVP)
    calc.input.add_blocks(BlockMethod(psa=MethodPsa(dopsa=True, printnonpsa=True)))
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

    psa = output.get_polar_surface_area()
    non_psa = output.get_polar_surface_area(nonpolar=True)
    print("Polar surface area per atom (A^2):")
    for index, area in psa.items():
        print(f"  {structure.atoms[index].element.value}{index:<3d} {area:10.3f}")
    print(f"Total PSA:     {sum(psa.values()):10.3f} A^2")
    print(f"Total non-PSA: {sum(non_psa.values()):10.3f} A^2")

    return output


if __name__ == "__main__":
    run_exmp076()
