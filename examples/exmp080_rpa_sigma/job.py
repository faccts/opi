#!/usr/bin/env python3

"""
RI-RPA correlation energy, its sigma-functional correction and an RI-RPA geometry optimization in
implicit solvent.

Two single points are run on top of the same PBE reference:

1. RI-RPA: the exchange-correlation energy of PBE is replaced by exact exchange and the
   correlation energy of the random phase approximation.
2. RI-RPA with sigma-functional correction: a correction to the RPA correlation energy that is
   computed from the eigenvalues of the RPA response matrix, with parameters fitted for the
   chosen reference functional.

Both need an auxiliary basis set for the RI approximation of the correlation part.

Finally, the structure is optimized at the RI-RPA level in implicit water (C-PCM) with analytic
RI-RPA gradients that include the solvent.
"""

import shutil
import sys
from pathlib import Path

from opi.core import Calculator
from opi.input.blocks import BlockMethod
from opi.input.simple_keywords import AuxBasisSet, BasisSet, Dft, Opt, SolvationModel, Solvent, Wft
from opi.input.structures import Structure
from opi.output.core import Output


def run_exmp080(
    structure: Structure | None = None, working_dir: Path | None = Path("RUN")
) -> tuple[Output, Output, Output]:
    # > recreate the working dir
    shutil.rmtree(working_dir, ignore_errors=True)
    working_dir.mkdir()

    # > if no structure is given read structure from inp.xyz
    if structure is None:
        structure = Structure.from_xyz("inp.xyz")

    # > 1. RI-RPA correlation energy on top of PBE
    calc_rpa = Calculator(basename="rpa", working_dir=working_dir)
    calc_rpa.structure = structure
    calc_rpa.input.add_simple_keywords(
        Dft.PBE, Wft.RPAC, BasisSet.DEF2_SVP, AuxBasisSet.DEF2_J, AuxBasisSet.DEF2_SVP_C
    )
    calc_rpa.input.ncores = 4
    calc_rpa.write_input()
    calc_rpa.run()

    output_rpa = calc_rpa.get_output()
    if not output_rpa.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_rpa.get_outfile()}")
        print(output_rpa.error_message())
        sys.exit(1)
    # << END OF IF
    output_rpa.parse()

    # > 2. RI-RPA with sigma-functional correction, selected in the %method block
    calc_sigma = Calculator(basename="sigma", working_dir=working_dir)
    calc_sigma.structure = structure
    calc_sigma.input.add_simple_keywords(
        Dft.PBE, BasisSet.DEF2_SVP, AuxBasisSet.DEF2_J, AuxBasisSet.DEF2_SVP_C
    )
    calc_sigma.input.add_blocks(BlockMethod(dftrpac="rpa_sigma", sigma_dataset="PBE_S1"))
    calc_sigma.input.ncores = 4
    calc_sigma.write_input()
    calc_sigma.run()

    output_sigma = calc_sigma.get_output()
    if not output_sigma.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_sigma.get_outfile()}")
        print(output_sigma.error_message())
        sys.exit(1)
    # << END OF IF
    output_sigma.parse()

    # > The correlation energy is stored in the DFT energy of the property JSON,
    # > and the reference energy is the total energy minus the correlation energy.
    dft_rpa = output_rpa.results_properties.geometries[0].dft_energy
    dft_sigma = output_sigma.results_properties.geometries[0].dft_energy
    e_ref = dft_rpa.finalen - dft_rpa.ecorr
    e_sigma = dft_sigma.ecorr - dft_rpa.ecorr

    print(f"Reference energy (PBE orbitals, exact exchange): {e_ref:16.10f} Eh")
    print(f"RPA correlation energy:                          {dft_rpa.ecorr:16.10f} Eh")
    print(f"RPA total energy:                                {dft_rpa.finalen:16.10f} Eh")
    print(f"Sigma-functional correction:                     {e_sigma:16.10f} Eh")
    print(f"RPA+sigma total energy:                          {dft_sigma.finalen:16.10f} Eh")

    # > 3. RI-RPA geometry optimization in water (C-PCM)
    calc_opt = Calculator(basename="opt", working_dir=working_dir)
    calc_opt.structure = structure
    calc_opt.input.add_simple_keywords(
        Dft.PBE,
        Wft.RPAC,
        BasisSet.DEF2_SVP,
        AuxBasisSet.DEF2_J,
        AuxBasisSet.DEF2_SVP_C,
        SolvationModel.CPCM(Solvent.WATER),
        Opt.OPT,
    )
    calc_opt.input.ncores = 4
    calc_opt.write_input()
    calc_opt.run()

    output_opt = calc_opt.get_output()
    if not output_opt.terminated_normally():
        print(f"ORCA calculation failed, see output file: {output_opt.get_outfile()}")
        print(output_opt.error_message())
        sys.exit(1)
    # << END OF IF
    output_opt.parse()

    print(
        f"RPA energy, optimized in water (C-PCM):          {output_opt.get_final_energy():16.10f} Eh"
    )
    print("Optimized structure:")
    print(output_opt.get_structure().to_xyz_block())

    return output_rpa, output_sigma, output_opt


if __name__ == "__main__":
    run_exmp080()
