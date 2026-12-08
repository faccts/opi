#!/usr/bin/env python3

"""
Active spaces from the Atomic Valence Active Space (AVAS) procedure, followed by CASSCF.

AVAS rotates the starting orbitals to maximum overlap with atomic target orbitals of a minimal
basis and takes all orbitals with a sufficient overlap into the active space. It determines the
number of active electrons and orbitals itself, unless they are given for the CASSCF. Two typical
applications are shown:

1. The 3d shell of a transition-metal complex: all 3d orbitals of the metal are targeted. For
   tetrahedral [CoCl4]2- this gives a CAS(7,5), and the CASSCF averages over the quartet
   ligand-field states.
2. The pi system of an organic molecule: the pz orbitals of the carbon atoms are targeted. For
   benzene in the xy plane this gives the pi CAS(6,6).

The active space chosen by AVAS is read from the occupation numbers of the CASSCF natural
orbitals, as active orbitals have fractional occupations.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import Avas, AvasSystem, BlockCasscf, BlockScf
from opi.input.simple_keywords import Avas as AvasKeyword
from opi.input.simple_keywords import BasisSet, Scf
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp087(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> tuple[Output, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read the complex from inp.xyz: [CoCl4]2-, quartet
    if structure is None:
        structure = Structure.from_xyz("inp.xyz", charge=-2, multiplicity=4)
    benzene = Structure.from_xyz(Path(__file__).parent / "benzene.xyz")

    # > 1. 3d orbitals of the cobalt complex via the simple keyword
    calc_metal = Calculator(basename="cocl4", working_dir=working_dir)
    calc_metal.structure = structure
    calc_metal.input.add_simple_keywords(
        AvasKeyword.AVAS_VALENCE_D, BasisSet.DEF2_SVP, Scf.TIGHTSCF
    )
    # > NEl and NOrb are left out, so AVAS determines the active space
    calc_metal.input.add_blocks(BlockCasscf(mult=4, nroots=10))
    calc_metal.input.ncores = 1
    calc_metal.write_input()
    calc_metal.run()

    output_metal = calc_metal.get_output()
    if not output_metal.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_metal.get_outfile()}")
        print(output_metal.error_message())
        sys.exit(1)
    # << END OF IF
    output_metal.parse()

    # > 2. pi orbitals of benzene: pz (Shell 2, L 1, M_L 0) on the six carbon atoms 0-5
    avas = Avas(
        system=[AvasSystem(shell=[2] * 6, l=[1] * 6, m_l=[0] * 6, center=[0, 1, 2, 3, 4, 5])]
    )
    calc_pi = Calculator(basename="benzene", working_dir=working_dir)
    calc_pi.structure = benzene
    calc_pi.input.add_simple_keywords(BasisSet.DEF2_SVP)
    calc_pi.input.add_blocks(BlockScf(avas=avas), BlockCasscf(mult=1))
    calc_pi.input.ncores = 1
    calc_pi.write_input()
    calc_pi.run()

    output_pi = calc_pi.get_output()
    if not output_pi.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_pi.get_outfile()}")
        print(output_pi.error_message())
        sys.exit(1)
    # << END OF IF
    output_pi.parse()

    # > Active natural orbitals have fractional occupation numbers
    for label, output in (("[CoCl4]2- (3d)", output_metal), ("Benzene (pi)", output_pi)):
        active = [mo.occupancy for mo in output.get_mos()["mo"] if 0.0 < mo.occupancy < 2.0]
        print(f"{label:15s} AVAS active space: CAS({round(sum(active))},{len(active)})")
        print(f"{'':15s} natural occupations:", " ".join(f"{occ:.3f}" for occ in active))

    return output_metal, output_pi


if __name__ == "__main__":
    run_exmp087()
