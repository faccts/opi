#!/usr/bin/env python3

"""
X-ray spectroscopy of CO with coupled-cluster methods.

1. Core ionization energies for X-ray photoelectron spectroscopy (XPS) with IP-EOM-DLPNO-CCSD.
   A core electron is removed from the molecule, one calculation for the O 1s and one for the C 1s
   orbital.
2. Core excitation energies for X-ray absorption spectroscopy (XAS) at the oxygen K-edge with
   STEOM-CCSD. A core electron is promoted into an unoccupied orbital, so the molecule stays
   neutral.

Core states lie hundreds of eV above the valence states. Both calculations therefore use
core-valence separation to reach the core states directly, and the core electrons are correlated.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockMdci
from opi.input.simple_keywords import Approximation, AuxBasisSet, BasisSet, Scf, Wft
from opi.input.structures import Structure
from opi.output.core import Output
from opi.utils.units import AU_TO_EV

# > Index of the core orbital of each edge
CORE_ORBITALS = {"O 1s": 0, "C 1s": 1}


def run_exmp086(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> dict[str, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    outputs: dict[str, Output] = {}

    # > 1. XPS: core ionization with IP-EOM-DLPNO-CCSD, one calculation per core orbital
    for edge, core_orbital in CORE_ORBITALS.items():
        calc = Calculator(basename=f"xps_{edge[0].lower()}1s", working_dir=working_dir)
        calc.structure = structure
        calc.input.add_simple_keywords(
            Wft.IP_EOM_DLPNO_CCSD,
            BasisSet.CC_PVDZ,
            AuxBasisSet.CC_PVDZ_C,
            Scf.EXTREMESCF,
            Approximation.NOFROZENCORE,
        )
        calc.input.add_blocks(
            BlockMdci(nroots=1, docvs=True, docore=True, coreorb={0: core_orbital})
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
        outputs[f"XPS {edge}"] = output

    # > 2. XAS: core excitation out of the O 1s orbital with STEOM-CCSD
    calc = Calculator(basename="xas_o1s", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(
        Wft.STEOM_CCSD, BasisSet.CC_PCVDZ, Scf.EXTREMESCF, Approximation.NOFROZENCORE
    )
    calc.input.add_blocks(
        BlockMdci(
            nroots=3,
            followcis=True,
            dosimpledens=False,
            docvs=True,
            docore=True,
            coreorb={0: [0, 0]},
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
    output.parse()
    outputs["XAS O K-edge"] = output

    for edge in CORE_ORBITALS:
        output = outputs[f"XPS {edge}"]
        energies = output.get_energies()
        e_ccsd = next(e for e in energies.values() if e.method.startswith("MDCI")).energy
        ionization_energy = (output.get_final_energy() - e_ccsd) * AU_TO_EV
        print(f"XPS {edge} ionization energy: {ionization_energy:8.2f} eV")

    steom = outputs["XAS O K-edge"].results_properties.geometries[0].steom
    print("XAS O K-edge excitation energies:")
    for root, energy in enumerate(steom.excitationenergies[0], start=1):
        print(f"  root {root}: {energy * AU_TO_EV:8.2f} eV")

    return outputs


if __name__ == "__main__":
    run_exmp086()
