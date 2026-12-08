#!/usr/bin/env python3

"""
QM/MM single point of phenol in a water cluster with r2SCAN-3c in the QM region and SURFF as force
field.

The setup is the same as for the QM/MM optimization with GFN2-xTB, but with DFT in the QM region.
The QM region is polarized by the point charges of the surrounding water molecules (electrostatic
embedding). The output contains the DFT energy of the QM region and the total QM/MM energy.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockQmmm
from opi.input.simple_keywords import Dft, Qmmm
from opi.input.structures import Structure
from opi.output.core import Output

# > Phenol is atom 0-12
QM_ATOMS = list(range(13))


def run_exmp073(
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
    calc.input.add_simple_keywords(Qmmm.QM_SURFF, Dft.R2SCAN_3C)
    calc.input.add_blocks(BlockQmmm(qmatoms=QM_ATOMS, charge_total=0))
    calc.input.ncores = 4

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

    # > The property file holds the QM region: its DFT energy (in the field of the MM charges)
    # > and the total QM/MM energy
    dft_energy = output.results_properties.geometries[0].dft_energy
    print(f"QM energy (r2SCAN-3c, embedded): {dft_energy.finalen:.8f} Eh")
    print(f"FINAL QM/MM ENERGY:               {output.get_final_energy():.8f} Eh")
    dipole = output.get_dipole()[0]
    print(f"Dipole moment of the QM region:   {dipole.dipolemagnitude:.4f} a.u.")

    return output


if __name__ == "__main__":
    run_exmp073()
