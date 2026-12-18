#!/usr/bin/env python3
"""
Example: a Python function as external method for ORCA.

We set up a simple made-up potential for H2, a double well: the energy depends only on the H-H
distance and has two minima, a short bond and a long bond, with a small barrier in between. The
potential is a few lines of Python. ORCA uses it instead of a quantum-chemical method: for every
geometry, it asks our function for the energy, the gradient and, if needed, the Hessian.

Starting near the top of the barrier, ORCA searches the transition state (OptTS) and confirms it
with a frequency calculation, which gives exactly one imaginary frequency.

This potential is a toy, not chemistry. Do not use it for real calculations. The example only
shows how little is needed to plug your own Python function into ORCA. The same works for real
models, e.g. a machine-learned potential, and for ASE calculators via `ase_method()`, see
exmp095.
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

# > Parameters of the double well in atomic units: the barrier sits at R0 = 2.0 Bohr (1.06 Angstrom),
# > the two minima W = 0.5 Bohr to either side, at 0.79 and 1.32 Angstrom. D sets the height of
# > the barrier, D * W^4 = 0.00625 Eh, about 4 kcal/mol.
D, R0, W = 0.1, 2.0, 0.5


def double_well(request: ExtRequest) -> ExtResult:
    """
    Double-well potential of a diatomic molecule, a toy for this example.

    The energy depends only on the bond length r:

        E(r) = D * ((r - R0)^2 - W^2)^2

    It is zero at the two minima r = R0 - W and r = R0 + W, and has a barrier of height D * W^4
    at r = R0. ORCA passes the geometry in `request` and gets back the energy and its first and
    second derivatives with respect to the Cartesian coordinates of both atoms.

    Parameters
    ----------
    request : ExtRequest
        Geometry from ORCA, coordinates in Bohr, shape (2, 3).

    Returns
    -------
    ExtResult
        Energy in Eh, gradient in Eh/Bohr, shape (2, 3), and Hessian in Eh/Bohr^2, shape (6, 6).
        ORCA uses only what it requested; computing the Hessian every time is cheap here.
    """
    bond = request.coordinates[1] - request.coordinates[0]
    r = float(np.linalg.norm(bond))
    unit = bond / r
    x = (r - R0) ** 2 - W**2
    energy = D * x**2
    dedr = 4 * D * x * (r - R0)
    d2edr2 = 4 * D * (x + 2 * (r - R0) ** 2)
    gradient = np.array([-dedr * unit, dedr * unit])
    # > Curvature along the bond plus a term perpendicular to it, which comes from the bond
    # > direction changing when the atoms move sideways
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

    # > Verify that the geometry optimization converged
    if not output.geometry_optimization_converged():
        print(
            f"ORCA geometry optimization failed to converge, see output file: {output.get_outfile()}"
        )
        sys.exit(1)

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
