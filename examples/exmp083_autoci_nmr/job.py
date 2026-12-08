#!/usr/bin/env python3

"""
CCSD(T) NMR shieldings of hydrogen fluoride with the AUTOCI module.

The NMR shieldings are computed from the relaxed CCSD(T) density. The property file contains the
shieldings of the Hartree-Fock reference and of CCSD(T), and both are printed for comparison.
Accurate shieldings need larger basis sets and tighter convergence thresholds than this small,
fast example.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockAutoCI
from opi.input.simple_keywords import Approximation, BasisSet, Property, Scf, Wft
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp083(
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
        Wft.AUTOCI_CCSD_T,
        Property.NMR,
        Approximation.NOFROZENCORE,
        BasisSet.PCSSEG_1,
        Scf.VERYTIGHTSCF,
    )
    calc.input.add_blocks(BlockAutoCI(density="relaxed"))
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

    # > Isotropic shieldings of every nucleus, for the HF reference ("SCF") and CCSD(T) ("AUTOCI")
    print(f"{'Method':8s} {'Nucleus':>8s} {'Isotropic shielding / ppm':>26s}")
    for shielding in output.get_chemical_shift():
        for nucleus, sigma in zip(shielding.nuc, shielding.siso):
            element = structure.atoms[nucleus].element.value
            print(f"{shielding.method:8s} {element + str(nucleus):>8s} {sigma:26.3f}")

    return output


if __name__ == "__main__":
    run_exmp083()
