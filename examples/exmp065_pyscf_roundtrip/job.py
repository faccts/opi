#!/usr/bin/env python3
"""
Example: Transfer molecular orbitals between ORCA and PySCF.

ORCA -> PySCF:
    `mf = output.results_gbw[0].to_pyscf()` creates a PySCF mean-field object from the gbw data
    of an ORCA calculation. The object holds ORCA's structure, basis set, effective core
    potentials (ECPs), and molecular orbitals, but no SCF has been run with it.

PySCF -> ORCA:
    `GbwResults.from_pyscf(mf).to_gbw_file(gbw_file)` writes PySCF's orbitals into a gbw file,
    which ORCA reads as SCF guess with `MORead`.

The example runs both directions as a round trip: ORCA's Hartree-Fock orbitals of BiH3 are
converted to PySCF, which reproduces ORCA's SCF energy and runs its own SCF. PySCF's orbitals are
then converted back and read by ORCA, whose SCF converges immediately. Bismuth carries an ECP
with def2-QZVPP, which is transferred along with the basis set.

Requires the optional dependency PySCF (`pip install "orca-pi[pyscf]"`).
"""

import importlib.util
import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.simple_keywords import Approximation, BasisSet, Method, Scf, Task
from opi.input.structures import Structure
from opi.output.core import Output
from opi.output.models.json.gbw.gbw_results import GbwResults


def run_exmp065(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> Output:
    # > PySCF is an optional dependency of OPI, stop before running ORCA if it is missing
    if importlib.util.find_spec("pyscf") is None:
        print('This example requires PySCF: pip install "orca-pi[pyscf]"')
        sys.exit(1)
    # << END OF IF

    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    # > 1. ORCA calculation
    calc = Calculator(basename="job", working_dir=working_dir)
    calc.structure = structure
    calc.input.add_simple_keywords(
        Scf.NOAUTOSTART,
        Method.HF,
        BasisSet.DEF2_QZVPP,
        Approximation.NORI,
        Scf.VERYTIGHTSCF,
        Task.SP,
    )
    calc.input.ncores = 4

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

    print("ORCA SCF ENERGY")
    print(output.get_final_energy())

    # > 2. ORCA -> PySCF: The structure, the basis set, the ECP, and the orbitals are taken from
    # > the gbw data. `results_gbw[0]` is the main gbw file of the calculation.
    # > The returned object is a Hartree-Fock object (`scf.RHF`, `scf.UHF`, or `scf.ROHF`) with
    # > `mo_coeff`, `mo_occ`, and `mo_energy` set. For a DFT calculation, create a Kohn-Sham object
    # > from `mf.mol` yourself and copy these attributes, as the functional is not part of the gbw
    # > data.
    mf = output.results_gbw[0].to_pyscf()
    # > No SCF is needed to evaluate the energy of ORCA's orbitals
    print("PYSCF ENERGY OF ORCA'S ORBITALS")
    print(mf.energy_tot())

    # > Use the object like any other PySCF object, e.g., run an SCF starting from ORCA's orbitals
    mf.conv_tol = 1e-10
    mf.kernel(dm0=mf.make_rdm1())
    print("PYSCF SCF ENERGY")
    print(mf.e_tot)

    # > 3. PySCF -> ORCA: The orbitals of the mean-field object are written into a gbw file.
    # > Other orbitals, e.g., localized ones, can be passed with `mo_coeff` and `mo_occ`.
    # > The second calculation runs in a subfolder. The gbw file has to be created inside that
    # > folder, as ORCA only accepts a `%moinp` file below its own working directory.
    moread_dir = working_dir / "moread"
    moread_dir.mkdir()
    gbw_file = GbwResults.from_pyscf(mf).to_gbw_file(moread_dir / "from_pyscf.gbw")
    # > ORCA reads the gbw file with `MORead` and `%moinp`
    calc_moread = Calculator(basename="job_moread", working_dir=moread_dir)
    calc_moread.structure = structure
    calc_moread.input.add_simple_keywords(
        Scf.NOAUTOSTART,
        Method.HF,
        BasisSet.DEF2_QZVPP,
        Approximation.NORI,
        Scf.VERYTIGHTSCF,
        Task.SP,
        Scf.MOREAD,
    )
    calc_moread.input.moinp = gbw_file
    calc_moread.input.ncores = 4

    calc_moread.write_input()
    calc_moread.run()

    output_moread = calc_moread.get_output()
    if not output_moread.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_moread.get_outfile()}")
        print(output_moread.error_message())
        sys.exit(1)
    # << END OF IF

    # > Parse JSON files
    output_moread.parse()

    print("ORCA SCF ENERGY WITH PYSCF'S ORBITALS AS GUESS")
    print(output_moread.get_final_energy())

    return output_moread


if __name__ == "__main__":
    run_exmp065()
