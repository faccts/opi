#!/usr/bin/env python3

"""
Excited-state geometry and frequencies of LiH with the analytic TD-DFT Hessian.

ORCA provides analytic Hessians for excited states with TD-DFT in the Tamm-Dancoff approximation.
After selecting an excited state, it is optimized and its harmonic frequencies are computed
analytically. For comparison, the same is done for the ground state.
"""

import shutil
import sys
from pathlib import Path

import numpy as np

from opi.core import Calculator
from opi.input.blocks import BlockTddft
from opi.input.simple_keywords import BasisSet, Dft, Task
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp078(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> tuple[Output, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    # > 1. Ground state: optimization and frequencies
    calc_gs = Calculator(basename="ground", working_dir=working_dir)
    calc_gs.structure = structure
    calc_gs.input.add_simple_keywords(Dft.PBE0, BasisSet.DEF2_SVP, Task.OPT, Task.FREQ)
    calc_gs.input.ncores = 1
    calc_gs.write_input()
    calc_gs.run()

    output_gs = calc_gs.get_output()
    if not output_gs.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_gs.get_outfile()}")
        print(output_gs.error_message())
        sys.exit(1)
    # << END OF IF
    output_gs.parse()

    # > 2. First excited singlet state: optimization and analytic TDA Hessian
    calc_es = Calculator(basename="excited", working_dir=working_dir)
    calc_es.structure = structure
    calc_es.input.add_simple_keywords(Dft.PBE0, BasisSet.DEF2_SVP, Task.OPT, Task.FREQ)
    calc_es.input.add_blocks(BlockTddft(nroots=1, iroot=1))
    calc_es.input.ncores = 1
    calc_es.write_input()
    calc_es.run()

    output_es = calc_es.get_output()
    if not output_es.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_es.get_outfile()}")
        print(output_es.error_message())
        sys.exit(1)
    # << END OF IF
    output_es.parse()

    # > The stretching vibration is the last mode of the diatomic
    for label, output in (("Ground state", output_gs), ("Excited state", output_es)):
        frequency = list(output.get_frequencies().values())[-1]
        coordinates = output.get_structure().get_coordinates()
        bond_length = np.linalg.norm(coordinates[1] - coordinates[0])
        print(
            f"{label:14s} r(Li-H) = {bond_length:.3f} A, "
            f"frequency = {frequency:7.1f} cm^-1, E = {output.get_final_energy():.8f} Eh"
        )

    return output_gs, output_es


if __name__ == "__main__":
    run_exmp078()
