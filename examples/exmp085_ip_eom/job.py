#!/usr/bin/env python3

"""
Ionization energies of the OH radical with open-shell IP-EOM-DLPNO-CCSD.

For open-shell molecules, IP-EOM-CCSD removes either an alpha or a beta electron, so one
calculation is run for each. The open-shell DLPNO version is used with quasi-restricted orbitals.
The ionization energy is obtained from the property file as the energy of the ionized state minus
the DLPNO-CCSD ground-state energy.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockMdci
from opi.input.simple_keywords import AuxBasisSet, BasisSet, Scf, ShellType, Wft
from opi.input.structures import Structure
from opi.output.core import Output
from opi.utils.units import AU_TO_EV


def run_exmp085(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> dict[str, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz (OH is a doublet radical)
    if structure is None:
        structure = Structure.from_xyz("inp.xyz", charge=0, multiplicity=2)

    outputs: dict[str, Output] = {}
    for spin in ("alpha", "beta"):
        calc = Calculator(basename=spin, working_dir=working_dir)
        calc.structure = structure
        calc.input.add_simple_keywords(
            ShellType.UHF,
            Wft.IP_EOM_DLPNO_CCSD,
            BasisSet.AUG_CC_PVDZ,
            AuxBasisSet.AUG_CC_PVDZ_C,
            Scf.TIGHTSCF,
        )
        # > Remove an electron of the given spin
        calc.input.add_blocks(
            BlockMdci(nroots=3, useqros=True, doalpha=spin == "alpha", dobeta=spin == "beta")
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
        output.parse()
        outputs[spin] = output

    for spin, output in outputs.items():
        energies = output.get_energies()
        e_ccsd = next(e for e in energies.values() if e.method.startswith("MDCI")).energy
        ionization_energy = (output.get_final_energy() - e_ccsd) * AU_TO_EV
        print(f"Lowest ionization energy ({spin} electron): {ionization_energy:6.2f} eV")

    return outputs


if __name__ == "__main__":
    run_exmp085()
