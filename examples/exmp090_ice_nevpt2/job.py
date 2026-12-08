#!/usr/bin/env python3

"""
ICE-CI as CI solver of the CASSCF reference for NEVPT2 for N2.

For large active spaces the exact CASCI becomes too expensive. The iterative configuration
expansion (ICE-CI) approximates it with a selected CI, whose accuracy is controlled by a
threshold. The approximate reference can then be used for fully internally contracted NEVPT2.

The full-valence active space of N2 is small enough to be treated exactly, so the example only
shows the setup. For larger active spaces, the ICE-CASSCF is converged first and NEVPT2 is run
afterwards on its orbitals.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockCasscf, CasscfCi, CasscfPtSettings
from opi.input.simple_keywords import BasisSet
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp090(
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
    calc.input.add_simple_keywords(BasisSet.CC_PVDZ)
    calc.input.add_blocks(
        BlockCasscf(
            nel=10,
            norb=8,
            mult=1,
            # > ICE-CI as CI solver with the generator threshold TGen
            cistep="ice",
            ci=CasscfCi(tgen=1e-4),
            # > FIC-NEVPT2 on top of the ICE reference
            ptmethod="fic_nevpt2",
            ptsettings=CasscfPtSettings(d4step="fly", casci_approx=True),
        )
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

    energies = output.get_energies()
    e_casscf = next(e for e in energies.values() if e.method == "CASSCF").energy
    print(f"ICE-CASSCF(10,8) energy: {e_casscf:.8f} Eh")
    print(f"FIC-NEVPT2 energy:       {output.get_final_energy():.8f} Eh")

    return output


if __name__ == "__main__":
    run_exmp090()
