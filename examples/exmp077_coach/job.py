#!/usr/bin/env python3

"""
Ionization potential of benzene with the COACH functional, comparing RIJCOSX and RIJK.

COACH is a range-separated hybrid meta-GGA that comes with its own non-local and dispersion
corrections. As a hybrid functional it needs Coulomb and exchange integrals, which are
approximated here in two ways: RIJCOSX (RI for Coulomb, chain-of-spheres for exchange) and RIJK
(RI for both).

For both approximations the neutral molecule and the cation are computed. The timings show which
approximation is faster for this system, the total energies how much the two approximations
differ, and the vertical ionization potential that this difference largely cancels in energy
differences.
"""

import shutil
import sys
import time
from pathlib import Path

from opi.core import Calculator
from opi.input.simple_keywords import Approximation, AuxBasisSet, BasisSet, Dft
from opi.input.structures import Structure
from opi.output.core import Output
from opi.utils.units import AU_TO_EV

# > Integral approximation and the simple keywords selecting it
APPROXIMATIONS = {
    "RIJCOSX": [AuxBasisSet.DEF2_J, Approximation.RIJCOSX],
    "RIJK": [AuxBasisSet.DEF2_JK, Approximation.RIJK],
}


def run_exmp077(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> dict[str, tuple[Output, Output]]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")
    # > The cation has the same geometry (vertical IP) and is a doublet
    cation = Structure(structure.atoms, charge=structure.charge + 1, multiplicity=2)

    outputs: dict[str, tuple[Output, Output]] = {}
    timings: dict[str, float] = {}
    for name, keywords in APPROXIMATIONS.items():
        pair = []
        timings[name] = 0.0
        for label, molecule in (("neutral", structure), ("cation", cation)):
            calc = Calculator(basename=f"{label}_{name.lower()}", working_dir=working_dir)
            calc.structure = molecule
            calc.input.add_simple_keywords(Dft.COACH, BasisSet.DEF2_TZVP, *keywords)
            calc.input.ncores = 4
            calc.write_input()

            start = time.perf_counter()
            calc.run()
            timings[name] += time.perf_counter() - start

            output = calc.get_output()
            if not output.terminated_normally():
                print(f"ORCA calculation failed, see output file: {output.get_outfile()}")
                print(output.error_message())
                sys.exit(1)
            # << END OF IF
            output.parse()
            pair.append(output)
        outputs[name] = (pair[0], pair[1])

    print(f"{'Approximation':13s} {'Time / s':>9s} {'E(neutral) / Eh':>17s} {'IP / eV':>9s}")
    ips: dict[str, float] = {}
    for name, (neutral, cation_output) in outputs.items():
        energy = neutral.get_final_energy()
        ips[name] = (cation_output.get_final_energy() - energy) * AU_TO_EV
        print(f"{name:13s} {timings[name]:9.1f} {energy:17.8f} {ips[name]:9.4f}")

    # > Differences of RIJK with respect to RIJCOSX
    delta_e = outputs["RIJK"][0].get_final_energy() - outputs["RIJCOSX"][0].get_final_energy()
    print(f"Speed-up RIJK vs. RIJCOSX:        {timings['RIJCOSX'] / timings['RIJK']:.2f}")
    print(f"Energy difference RIJK - RIJCOSX: {delta_e * 1e6:.1f} uEh")
    print(f"IP difference RIJK - RIJCOSX:     {(ips['RIJK'] - ips['RIJCOSX']) * 1e3:.2f} meV")

    return outputs


if __name__ == "__main__":
    run_exmp077()
