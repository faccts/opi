#!/usr/bin/env python3

"""
Excitation energies with STEOM-CCSD for a closed-shell and an open-shell molecule.

1. Carbon monoxide with DLPNO-STEOM-CCSD, which combines STEOM-CCSD with the DLPNO approximation
   and needs an auxiliary basis set.
2. The nitrogen and oxygen K-edge core excitations of the NO radical with STEOM-CCSD on a UHF
   reference. The core orbitals are selected for each spin channel, and the core-valence
   separation restricts the excitations to those out of the core orbitals.

The excitation energies of the requested roots are read from the property file.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockMdci
from opi.input.simple_keywords import (
    Approximation,
    AuxBasisSet,
    BasisSet,
    Miscellaneous,
    Scf,
    ShellType,
    Wft,
)
from opi.input.structures import Structure
from opi.output.core import Output
from opi.utils.units import AU_TO_EV


def run_exmp084(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> dict[str, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz (CO)
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")
    # > The NO radical is a doublet
    radical = Structure.from_xyz(Path(__file__).parent / "no.xyz", charge=0, multiplicity=2)

    # > 1. DLPNO-STEOM-CCSD for the closed-shell molecule
    calc_closed = Calculator(basename="closed_shell", working_dir=working_dir)
    calc_closed.structure = structure
    calc_closed.input.add_simple_keywords(
        Wft.STEOM_DLPNO_CCSD, BasisSet.DEF2_SVP, AuxBasisSet.AUTOAUX, Scf.TIGHTSCF
    )
    calc_closed.input.add_blocks(BlockMdci(nroots=3))
    calc_closed.input.ncores = 1
    calc_closed.write_input()
    calc_closed.run()

    output_closed = calc_closed.get_output()
    if not output_closed.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_closed.get_outfile()}")
        print(output_closed.error_message())
        sys.exit(1)
    # << END OF IF
    output_closed.parse()

    # > 2. Core excitations with STEOM-CCSD on a UHF reference for the open-shell molecule.
    # > The core orbitals 0 (N 1s) and 1 (O 1s) are given for both spin channels.
    calc_open = Calculator(basename="open_shell", working_dir=working_dir)
    calc_open.structure = radical
    calc_open.input.add_simple_keywords(
        ShellType.UHF,
        Wft.STEOM_CCSD,
        BasisSet.CC_PCVDZ,
        Scf.EXTREMESCF,
        Approximation.NOFROZENCORE,
        Miscellaneous.USESYM,
    )
    calc_open.input.add_blocks(
        BlockMdci(nroots=10, docvs=True, docore=True, coreorb={0: [0, 1], 1: [0, 1]})
    )
    calc_open.input.ncores = 1
    calc_open.write_input()
    calc_open.run()

    output_open = calc_open.get_output()
    if not output_open.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_open.get_outfile()}")
        print(output_open.error_message())
        sys.exit(1)
    # << END OF IF
    output_open.parse()

    outputs = {"CO, DLPNO-STEOM-CCSD": output_closed, "NO, core STEOM-CCSD": output_open}
    for label, output in outputs.items():
        steom = output.results_properties.geometries[0].steom
        print(label)
        for root, energy in enumerate(steom.excitationenergies[0], start=1):
            print(f"  root {root}: {energy * AU_TO_EV:8.3f} eV")

    return outputs


if __name__ == "__main__":
    run_exmp084()
