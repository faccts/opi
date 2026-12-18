#!/usr/bin/env python3
"""
Example: optimize several structures with a Python model in one script.

With `PythonMethodServer`, the model runs in the Python process of the script. When a script
optimizes many structures in bulk, e.g. 100 with a fast machine-learned potential, a single crash
of the model, e.g. because the operating system kills the process for using too much memory, ends
the whole script, and all remaining structures are not optimized.

Here, every ORCA job therefore runs in a separate worker process, which loads the model once and
keeps it for the following jobs. If the model crashes the worker, only the current job is lost.
The script starts a new worker and continues with the next structure.

The worker imports this file to find `optimize()`, so the function must be defined in a script
or module, not in a notebook. The Lennard-Jones potential for argon from exmp095 stands in for a
machine-learned potential such as MACE, and three small argon clusters are optimized.
"""

import multiprocessing
import shutil
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path

from ase.calculators.lj import LennardJones

from opi.core import Calculator
from opi.external_methods import PythonMethodServer, ase_method
from opi.input.simple_keywords import Opt
from opi.input.structures import Structure
from opi.output.core import Output

# > Lennard-Jones parameters of argon in eV and Angstrom, see exmp095
EPSILON, SIGMA, CUTOFF = 0.0103, 3.4, 100.0

# > The model, loaded in the worker process by the first call of optimize()
model = None


def optimize(basename: str, structure: Structure, working_dir: Path) -> None:
    """
    Optimize one structure with the model. Runs in the worker process, not in the script.

    The model is loaded at the first call and kept in the global variable `model` of the worker,
    so the following jobs of the same worker reuse it. A new worker, started after a crash, loads
    it again. The server runs only while ORCA runs, as in exmp095.

    Nothing is returned: ORCA writes the results to files in `working_dir`, which the script
    reads. The arguments are sent to the worker process, so they must be plain Python objects
    such as strings, paths and structures.

    Parameters
    ----------
    basename : str
        Base name of the ORCA job, e.g. "job_1".
    structure : Structure
        Structure to optimize.
    working_dir : Path
        Folder in which ORCA runs.
    """
    global model
    if model is None:
        # > With MACE, e.g.: model = mace_mp(model="small", default_dtype="float64")
        model = LennardJones(epsilon=EPSILON, sigma=SIGMA, rc=CUTOFF, smooth=False)

    calc = Calculator(basename=basename, working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(Opt.TIGHTOPT)
    with PythonMethodServer(ase_method(model)) as server:
        server.method().add_to(calc.input)
        calc.write_and_run()


def run_exmp096(
    structures: list[Structure] | None = None, working_dir: Path | None = Path("RUN")
) -> list[Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structures are given read all structures from inp.xyz
    if structures is None:
        structures = Structure.from_trj_xyz("inp.xyz")

    # > One worker process. "spawn" starts it as a fresh Python process, which is safe with PyTorch.
    spawn = multiprocessing.get_context("spawn")
    worker = ProcessPoolExecutor(max_workers=1, mp_context=spawn)

    outputs = []
    for index, structure in enumerate(structures, start=1):
        basename = f"job_{index}"
        try:
            # > Run the job in the worker and wait until it is done
            worker.submit(optimize, basename, structure, working_dir).result()
        except BrokenProcessPool:
            # > The worker died: only this job is lost, a new worker runs the next one
            worker = ProcessPoolExecutor(max_workers=1, mp_context=spawn)

        # > ORCA wrote the results to files, which are read here as for any other job
        output = Output(basename=basename, working_dir=working_dir)
        if not output.terminated_normally() or not output.geometry_optimization_converged():
            print(f"{basename} failed: {output.error_message()}")
            continue
        # << END OF IF
        output.parse(read_gbw_json=False)
        print(f"{basename}: Ar{len(structure)}, final energy {output.get_final_energy():.8f} Eh")
        outputs.append(output)
    worker.shutdown()

    return outputs


if __name__ == "__main__":
    run_exmp096()
