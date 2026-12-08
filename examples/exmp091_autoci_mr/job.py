#!/usr/bin/env python3

"""
Multireference correlation methods of the AUTOCI module on top of CASSCF for N2.

AUTOCI provides internally contracted multireference methods, which take the active space and
the roots from the CASSCF. The same CAS(6,6) is used for:

- RIC-MRCCSD: renormalized internally contracted multireference coupled cluster,
- FIC-NEVPTX(SD): the NEVPT perturbation series up to a chosen order.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockAutoCI, BlockCasscf
from opi.input.simple_keywords import BasisSet
from opi.input.structures import Structure
from opi.output.core import Output

# > AUTOCI multireference method and the %autoci block selecting it
METHODS = {
    "RIC-MRCCSD": BlockAutoCI(citype="RIC-MRCCSD"),
    "FIC-NEVPT6(SD)": BlockAutoCI(citype="FIC-NEVPTX(SD)", nevptorder=6),
}


def run_exmp091(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> dict[str, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    outputs: dict[str, Output] = {}
    for index, (method, block_autoci) in enumerate(METHODS.items()):
        calc = Calculator(basename=f"method{index}", working_dir=working_dir)
        calc.structure = structure
        calc.input.add_simple_keywords(BasisSet.CC_PVDZ)
        calc.input.add_blocks(BlockCasscf(nel=6, norb=6, mult=1), block_autoci)
        calc.input.ncores = 1

        calc.write_input()
        calc.run()

        output = calc.get_output()
        if not output.terminated_normally():
            print(f"ORCA calculation failed, see output file: {output.get_outfile()}")
            print(output.error_message())
            sys.exit(1)
        # << END OF IF
        output.parse()
        outputs[method] = output

    # > The CASSCF reference energy is the same in all calculations (its final energy is taken, as
    # > ORCA does not store the root energies of the reference when AUTOCI follows)
    casscf = outputs["RIC-MRCCSD"].get_energies()
    e_casscf = next(e for e in casscf.values() if e.method == "CASSCF").finalenergy
    print(f"{'Method':16s} {'Energy / Eh':>16s} {'E(corr) / Eh':>14s}")
    print(f"{'CASSCF(6,6)':16s} {e_casscf:16.8f}")
    for method, output in outputs.items():
        energy = output.get_final_energy()
        print(f"{method:16s} {energy:16.8f} {energy - e_casscf:14.8f}")

    return outputs


if __name__ == "__main__":
    run_exmp091()
