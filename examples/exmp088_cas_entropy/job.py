#!/usr/bin/env python3

"""
Selection of an active space from the CASSCF orbital correlation analysis.

After every CASSCF calculation, ORCA prints the single-orbital entropy of each active orbital and
the mutual correlation of each pair of active orbitals. Orbitals with a large entropy are strongly
entangled with the rest of the active space. Orbitals with an entropy close to zero do not
contribute to the static correlation and can be dropped.

Workflow for N2 with a stretched bond:

1. Full-valence CASSCF. For larger systems, an approximate CI solver would be used for this large
   active space.
2. Keep the orbitals with an entropy above a threshold. The dropped orbitals are nearly doubly
   occupied (they become inactive) or nearly empty (they become virtual).
3. CASSCF in the smaller active space, starting from the orbitals of step 1.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockCasscf
from opi.input.simple_keywords import BasisSet, Scf
from opi.input.structures import Structure
from opi.output.core import Output

# > Orbitals with a single-orbital entropy below this threshold are removed from the active space
ENTROPY_THRESHOLD = 0.1


def run_exmp088(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> tuple[Output, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    # > 1. Full-valence CASSCF(10,8)
    calc_large = Calculator(basename="cas_10_8", working_dir=working_dir)
    calc_large.structure = structure
    calc_large.input.add_simple_keywords(BasisSet.CC_PVDZ)
    calc_large.input.add_blocks(BlockCasscf(nel=10, norb=8, mult=1))
    calc_large.input.ncores = 1
    calc_large.write_input()
    calc_large.run()

    output_large = calc_large.get_output()
    if not output_large.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_large.get_outfile()}")
        print(output_large.error_message())
        sys.exit(1)
    # << END OF IF
    output_large.parse()

    # > 2. Select the active orbitals by their entropy
    entropies = output_large.get_casscf_orbital_entropies()
    mutual_correlation = output_large.get_casscf_mutual_correlation()
    # > Natural occupation numbers of the active orbitals (first active orbital follows the
    # > inactive ones, which are doubly occupied)
    occupations = [mo.occupancy for mo in output_large.get_mos()["mo"]]
    n_inactive = occupations.index(next(occ for occ in occupations if occ < 2.0))
    active_occupations = occupations[n_inactive : n_inactive + len(entropies)]

    print(f"{'Orbital':>7s} {'Occupation':>11s} {'Entropy':>9s} {'Max. mutual corr.':>18s}")
    for orbital, entropy in entropies.items():
        print(
            f"{orbital:7d} {active_occupations[orbital]:11.4f} {entropy:9.4f} "
            f"{mutual_correlation[orbital].max():18.4f}"
        )

    selected = [orbital for orbital, entropy in entropies.items() if entropy > ENTROPY_THRESHOLD]
    # > Dropped orbitals with an occupation close to 2 become inactive and remove two electrons
    n_dropped_occupied = sum(
        1 for orbital in entropies if orbital not in selected and active_occupations[orbital] > 1.0
    )
    nel = 10 - 2 * n_dropped_occupied
    norb = len(selected)
    print(f"Selected orbitals {selected} -> CAS({nel},{norb})")

    # > 3. CASSCF in the selected active space, starting from the CASSCF(10,8) orbitals. The
    # > natural orbitals are sorted by occupation, so the selected ones are contiguous.
    calc_small = Calculator(basename=f"cas_{nel}_{norb}", working_dir=working_dir)
    calc_small.structure = structure
    calc_small.input.add_simple_keywords(BasisSet.CC_PVDZ, Scf.MOREAD)
    calc_small.input.moinp = working_dir / "cas_10_8.gbw"
    calc_small.input.add_blocks(BlockCasscf(nel=nel, norb=norb, mult=1))
    calc_small.input.ncores = 1
    calc_small.write_input()
    calc_small.run()

    output_small = calc_small.get_output()
    if not output_small.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_small.get_outfile()}")
        print(output_small.error_message())
        sys.exit(1)
    # << END OF IF
    output_small.parse()

    print(f"CASSCF(10,8) energy:        {output_large.get_final_energy():.8f} Eh")
    print(f"CASSCF({nel},{norb}) energy:         {output_small.get_final_energy():.8f} Eh")

    return output_large, output_small


if __name__ == "__main__":
    run_exmp088()
