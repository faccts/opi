#!/usr/bin/env python3

"""
Restricted active space CI (RASCI) on top of a CASSCF reference for F2.

The RASCI module performs general CI expansions on top of references given as individual
configurations, a RAS or an ORMAS space, with excitations of various degrees. Here, a CASSCF for
the sigma/sigma* pair (starting orbitals from AVAS) is followed by an MRCISD-type RAS expansion.
Singlet and triplet roots are computed, and their transitions are read from the absorption
spectrum of the property file.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import Avas, AvasSystem, BlockCasscf, BlockRasci, BlockScf
from opi.input.simple_keywords import BasisSet, Scf
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp092(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> Output:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    # > AVAS guess for the sigma/sigma* pair: 2p_z (M_L = 0) on both fluorine atoms
    avas = Avas(system=[AvasSystem(shell=[2, 2], l=[1, 1], m_l=[0, 0], center=[0, 1])])

    calc = Calculator(basename="job", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(BasisSet.CC_PVDZ, Scf.VERYTIGHTSCF)
    calc.input.add_blocks(
        BlockScf(avas=avas),
        BlockCasscf(nel=2, norb=2, mult=1, cistep="csfci", trafostep="exact"),
        # > MRCISD-type RAS expansion for three singlet and three triplet roots
        BlockRasci(refs="RAS(14: 6 2 / 2 / 18 2)", mult=[1, 3], nroots=[3, 3], cistep="accci"),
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

    print(f"RASCI ground-state energy: {output.get_final_energy():.8f} Eh")
    # > Transitions from the singlet ground state (first entry: length representation)
    spectrum = output.get_absorption_spectrum()[0]
    print(f"{'Final mult.':>11s} {'Excitation energy / eV':>24s}")
    for (_, mult_final), energy in zip(spectrum.multiplicities, spectrum.energies_ev):
        print(f"{int(mult_final):11d} {energy:24.3f}")

    return output


if __name__ == "__main__":
    run_exmp092()
