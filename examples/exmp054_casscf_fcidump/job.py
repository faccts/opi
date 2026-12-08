#!/usr/bin/env python3

"""
Export the active-space Hamiltonian of a CASSCF calculation as an FCIDUMP file, which external
solvers can read.

1. Dry run: the active space is set up and the integrals are exported right away, without
   optimizing the orbitals or solving the CI problem. The integrals refer to the starting orbitals
   and the reported energy is only the core energy.
2. Full CASSCF: the integrals are exported in the optimized CASSCF orbitals.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockCasscf, BlockOutput
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp054(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> dict[str, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    outputs: dict[str, Output] = {}

    # > 1. Dry run: only set up the active space and export the integrals
    calc = Calculator(basename="dryrun", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_blocks(BlockCasscf(nel=2, norb=2, dryrun=True))
    calc.input.ncores = 4
    calc.write_input()
    calc.run()

    output = calc.get_output()
    if not output.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output.get_outfile()}")
        print(output.error_message())
        sys.exit(1)
    # << END OF IF
    output.parse()
    outputs["dry run"] = output

    # > 2. Full CASSCF with export of the integrals in the optimized orbitals
    calc = Calculator(basename="casscf", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_blocks(BlockCasscf(nel=2, norb=2), BlockOutput(dumpactints=True))
    calc.input.ncores = 4
    calc.write_input()
    calc.run()

    output = calc.get_output()
    if not output.terminated_normally() or not output.casscf_converged():
        print(f"ORCA calculation failed, see output file: {output.get_outfile()}")
        print(output.error_message())
        sys.exit(1)
    # << END OF IF
    output.parse()
    outputs["CASSCF"] = output
    print(f"CASSCF energy: {output.get_final_energy():.8f} Eh")

    # > parse the FCIDUMP files
    for label, output in outputs.items():
        fcidump = output.get_fcidump()
        print(f"{label}: FCIDUMP written to {fcidump.path}")
        print("hcore matrix")
        print(fcidump.hcore_matrix)
        print("ERI tensor")
        print(fcidump.eri_tensor)

    return outputs


if __name__ == "__main__":
    run_exmp054()
