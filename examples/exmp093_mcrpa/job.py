#!/usr/bin/env python3

"""
Excitation energies of the OH radical from CASSCF linear response (MC-RPA).

MC-RPA computes excited states as the linear response of a CASSCF wave function, including
orbital relaxation. This makes UV/Vis and ECD spectra of large open-shell molecules accessible
with a single CASSCF reference.

The ground state of OH is a doubly degenerate X 2Pi state, so the first root is its second component
at about 0 eV and the next root is the A 2Sigma+ state. The excitation energies are read from the
absorption spectrum of the property file.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockCasscf, BlockMcrpa
from opi.input.simple_keywords import Approximation, AuxBasisSet, BasisSet
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp093(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> Output:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz (OH is a doublet radical)
    if structure is None:
        structure = Structure.from_xyz("inp.xyz", charge=0, multiplicity=2)

    calc = Calculator(basename="job", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(BasisSet.DEF2_SVP, AuxBasisSet.DEF2_JK, Approximation.RIJCOSX)
    # > Valence active space: O 2s, 2p and the sigma* orbital, 7 electrons
    calc.input.add_blocks(BlockCasscf(nel=7, norb=5, mult=2), BlockMcrpa(nroots=4))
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

    # > First entry: length representation
    spectrum = output.get_absorption_spectrum()[0]
    print(f"{'Root':>4s} {'Excitation energy / eV':>24s} {'Osc. strength':>14s}")
    for root, (energy, fosc) in enumerate(
        zip(spectrum.energies_ev, spectrum.oscillator_strengths), start=1
    ):
        print(f"{root:4d} {energy:24.3f} {fosc:14.6f}")

    return output


if __name__ == "__main__":
    run_exmp093()
