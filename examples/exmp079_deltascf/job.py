#!/usr/bin/env python3

"""
Spin-purified DeltaSCF excitation energies of formaldehyde.

DeltaSCF describes an excited state by converging the SCF to a non-aufbau occupation, usually a
saddle point of the electronic energy. Starting from the ground-state orbitals, the lowest single
excitations are selected by their orbital energy gap. Each excitation is converged once with a
singly excited, spin-mixed occupation and once as the corresponding triplet. The spin-mixed state
breaks the spin symmetry, so the singlet energy is obtained by spin purification,
E(singlet) = 2 E(mixed) - E(triplet).

The occupations are given relative to the frontier orbitals, e.g. ``AlphaConf 0,1`` for a
HOMO→LUMO and ``AlphaConf 0,1,1`` for a HOMO-1→LUMO excitation.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockScf
from opi.input.simple_keywords import BasisSet, Dft, Scf, ShellType
from opi.input.structures import Structure
from opi.output.core import Output
from opi.utils.units import AU_TO_EV

# > Number of excitations to compute
NROOTS = 3


def run_calc(
    basename: str,
    structure: Structure,
    working_dir: Path,
    *,
    multiplicity: int = 1,
    scf: BlockScf | None = None,
    moinp: Path | None = None,
) -> Output:
    calc = Calculator(basename=basename, working_dir=working_dir)
    calc.structure = Structure(atoms=structure.atoms, charge=0, multiplicity=multiplicity)
    calc.input.add_simple_keywords(Dft.PBE, BasisSet.DEF2_SVP, ShellType.UKS)
    if scf is not None:
        calc.input.add_simple_keywords(Scf.DELTASCF, Scf.FRSOSCF)
        calc.input.add_blocks(scf)
    if moinp is not None:
        calc.input.add_simple_keywords(Scf.MOREAD)
        calc.input.moinp = moinp
    calc.input.ncores = 4
    calc.write_input()
    calc.run()

    output = calc.get_output()
    if not output.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output.get_outfile()}")
        print(output.error_message())
        sys.exit(1)
    # << END OF IF
    output.parse()
    return output


def run_exmp079(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> list[tuple[str, float, float]]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    # > 1. Ground state
    output_gs = run_calc("gs", structure, working_dir)
    e_gs = output_gs.get_final_energy()
    gs_gbw = working_dir / "gs.gbw"

    # > 2. Select the single excitations occupied (HOMO-i) → virtual (LUMO+j) with the smallest
    # > orbital energy gaps
    mos = output_gs.get_mos()["alpha"]
    homo = output_gs.get_homo().index
    pairs = [
        (mos[a].orbitalenergy - mos[i].orbitalenergy, homo - i, a - homo - 1)
        for i in range(homo + 1)
        for a in range(homo + 1, len(mos))
    ]
    excitations = [(i, j) for _, i, j in sorted(pairs)[:NROOTS]]

    results = []
    for i, j in excitations:
        label = f"HOMO-{i}->LUMO+{j}"
        # > 3. Spin-mixed state: move the alpha electron from HOMO-i to LUMO+j
        alphaconf = [0] + [1] * i + [0] * j + [1]
        output_mixed = run_calc(
            f"mixed_{i}_{j}",
            structure,
            working_dir,
            scf=BlockScf(alphaconf=alphaconf, domom=False),
            moinp=gs_gbw,
        )

        # > 4. Triplet: the aufbau triplet occupies the LUMO in alpha and empties the HOMO in beta,
        # > so only the deviations from it are given
        scf_triplet = None
        if i > 0 or j > 0:
            scf_triplet = BlockScf(domom=False)
            if j > 0:
                scf_triplet.alphaconf = [0] + [0] * (j - 1) + [1]
            if i > 0:
                scf_triplet.betaconf = [0] + [1] * i
        output_triplet = run_calc(
            f"triplet_{i}_{j}",
            structure,
            working_dir,
            multiplicity=3,
            scf=scf_triplet,
            moinp=gs_gbw,
        )

        e_mixed = output_mixed.get_final_energy()
        e_triplet = output_triplet.get_final_energy()
        e_singlet = 2 * e_mixed - e_triplet
        results.append((label, (e_singlet - e_gs) * AU_TO_EV, (e_triplet - e_gs) * AU_TO_EV))

    print(f"{'Excitation':<18} {'Singlet / eV':>13} {'Triplet / eV':>13}")
    for label, singlet, triplet in results:
        print(f"{label:<18} {singlet:13.3f} {triplet:13.3f}")

    return results


if __name__ == "__main__":
    run_exmp079()
