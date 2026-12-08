#!/usr/bin/env python3

"""
Multiconfiguration pair-density functional theory (MC-PDFT) on top of CASSCF for N2.

CAS-DFT methods add dynamic correlation to a CASSCF wave function with a density functional that
uses the on-top pair density. They are selected by adding a CAS-DFT functional (`CasDft` keyword
box) to a CASSCF calculation. Translated and complex translated MC-PDFT functionals,
short-range DFT and CI-DFT variants are available.

Here the CASSCF averages over three singlet and two triplet states, and the MC-PDFT energies of
all states are listed with their excitation energies. The final energy of the calculation is the
CASSCF energy, the MC-PDFT energies are read with `Output.get_mcpdft_states()`.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockCasscf
from opi.input.simple_keywords import AuxBasisSet, BasisSet, CasDft, Scf
from opi.input.structures import Structure
from opi.output.core import Output
from opi.utils.units import AU_TO_EV


def run_exmp089(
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
    calc.input.add_simple_keywords(Scf.TRAH, CasDft.CTPBE, BasisSet.CC_PVDZ, AuxBasisSet.AUTOAUX)
    calc.input.add_blocks(BlockCasscf(nel=6, norb=6, mult=[1, 3], nroots=[3, 2]))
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

    print(f"CASSCF(6,6) energy (state average): {output.get_final_energy():.8f} Eh")

    # > MC-PDFT energy of every state, with the excitation energy relative to the lowest state
    states = output.get_mcpdft_states()
    lowest = min(state.energy for state in states)
    print("\nMC-PDFT (ctPBE) states")
    print(f"{'mult':>4s} {'root':>4s} {'energy / Eh':>16s} {'dE / eV':>8s}")
    for state in states:
        excitation = (state.energy - lowest) * AU_TO_EV
        print(f"{state.mult:4d} {state.root:4d} {state.energy:16.8f} {excitation:8.3f}")

    return output


if __name__ == "__main__":
    run_exmp089()
