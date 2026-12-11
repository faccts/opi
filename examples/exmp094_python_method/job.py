#!/usr/bin/env python3
"""
Example: a Python function as external method for ORCA.

A model bond potential with two minima, written in Python, provides energies, gradients and
Hessians. ORCA requests them from a PythonMethodServer, which runs the function in this
Python process. A transition-state search starts from the analytic Hessian of the function and
locates the barrier between the two minima, and a frequency calculation confirms it with exactly
one imaginary frequency.

Any Python function that maps an ExtRequest to an ExtResult can be used in the same way, e.g.
a machine-learned potential, and an ASE calculator via `ase_method()`.
"""

import shutil
import sys
from pathlib import Path

import numpy as np

from opi.core import Calculator
from opi.external_methods import ExtRequest, ExtResult, PythonMethodServer
from opi.input.blocks import BlockGeom
from opi.input.simple_keywords import Opt, Task
from opi.input.structures import Structure
from opi.output.core import Output

# > Double well along the bond length r (Bohr): E = D ((r - R0)^2 - W^2)^2 with minima at
# > R0 - W and R0 + W and the barrier at R0
D, R0, W = 0.1, 2.0, 0.5


def double_well(request: ExtRequest) -> ExtResult:
    """Energy (Eh), gradient (Eh/Bohr) and Hessian (Eh/Bohr^2) of a diatomic molecule."""
    bond = request.coordinates[1] - request.coordinates[0]
    r = float(np.linalg.norm(bond))
    unit = bond / r
    x = (r - R0) ** 2 - W**2
    energy = D * x**2
    dedr = 4 * D * x * (r - R0)
    d2edr2 = 4 * D * (x + 2 * (r - R0) ** 2)
    gradient = np.array([-dedr * unit, dedr * unit])
    # > Second derivative along the bond plus the rotational part perpendicular to it
    block = d2edr2 * np.outer(unit, unit) + dedr / r * (np.eye(3) - np.outer(unit, unit))
    hessian = np.block([[block, -block], [-block, block]])
    return ExtResult(energy=energy, gradient=gradient, hessian=hessian)


def run_exmp094(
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
    calc.input.add_simple_keywords(Opt.OPTTS, Task.FREQ)
    # > Start the TS optimization from the Hessian of the function
    calc.input.add_blocks(BlockGeom(calc_hess=True))

    # > The server runs while ORCA runs and is stopped when the with block is left
    with PythonMethodServer(double_well) as server:
        server.method().add_to(calc.input)
        calc.write_input()
        calc.run()
    print(f"Calls of the Python function: {server.ncalls}")

    output = calc.get_output()
    if not output.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output.get_outfile()}")
        print(output.error_message())
        print("".join(server.errors))
        sys.exit(1)
    # << END OF IF

    # > Parse JSON files. External methods write no gbw file.
    output.parse(read_gbw_json=False)

    print("IMAGINARY FREQUENCIES [cm-1]")
    for mode, freq in output.get_imaginary_frequencies().items():
        print(f"  Mode {mode:3d}: {freq:12.4f}")
    print("Is PES transition state")
    print(output.is_pes_transition_state())
    print("FINAL SINGLE POINT ENERGY")
    print(output.get_final_energy())

    return output


if __name__ == "__main__":
    run_exmp094()
