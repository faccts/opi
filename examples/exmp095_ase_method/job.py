#!/usr/bin/env python3
"""
Example: an ASE calculator as external method for ORCA, with parallel calls.

A Lennard-Jones potential for argon from ASE provides energies and forces. ORCA optimizes a
distorted Ar13 cluster to the icosahedron, which is the global minimum, and confirms it with
numerical frequencies. The numerical frequencies run on 4 cores, so ORCA requests several
gradients at the same time. `ase_method` gets one calculator per core and hands every
calculation a free one, because an ASE calculator handles only one calculation at a time.

Any other ASE calculator, e.g. a machine-learned potential like MACE or AIMNet2, is used in the
same way. Calculators with `get_hessian()` also provide analytic Hessians for `Freq` and `OptTS`.
"""

import shutil
import sys
from pathlib import Path

from ase.calculators.lj import LennardJones

from opi.core import Calculator
from opi.external_methods import PythonMethodServer, ase_method
from opi.input.simple_keywords import Opt, Task
from opi.input.structures import Structure
from opi.output.core import Output

# > Lennard-Jones parameters of argon: well depth (eV) and zero crossing (Angstrom). The large
# > cutoff makes the shift of the energy at the cutoff negligible.
EPSILON, SIGMA, CUTOFF = 0.0103, 3.4, 100.0
NCORES = 4


def run_exmp095(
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
    calc.input.add_simple_keywords(Opt.VERYTIGHTOPT, Task.NUMFREQ)
    calc.input.ncores = NCORES

    # > One calculator per core, so that the parallel calls of ORCA for the numerical frequencies
    # > do not wait for each other. The server runs as many calls at once as there are
    # > calculators. With a PyTorch model, also give each calculator one thread:
    # > torch.set_num_threads(1)
    calculators = [
        LennardJones(epsilon=EPSILON, sigma=SIGMA, rc=CUTOFF, smooth=False) for _ in range(NCORES)
    ]
    with PythonMethodServer(ase_method(*calculators)) as server:
        server.method().add_to(calc.input)
        calc.write_input()
        calc.run()
    print(f"Calls of the ASE calculators: {server.ncalls}")

    output = calc.get_output()
    if not output.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output.get_outfile()}")
        print(output.error_message())
        print("".join(server.errors))
        sys.exit(1)
    # << END OF IF

    # > Parse JSON files. External methods write no gbw file.
    output.parse(read_gbw_json=False)

    print("FINAL SINGLE POINT ENERGY")
    print(output.get_final_energy())
    print("NUMBER OF IMAGINARY FREQUENCIES")
    print(len(output.get_imaginary_frequencies()))

    return output


if __name__ == "__main__":
    run_exmp095()
