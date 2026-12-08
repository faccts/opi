import pytest

from examples.exmp080_rpa_sigma.job import run_exmp080
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.json_files
def test_exmp080_rpa_sigma(example_input_file, tmp_path, json_files_exporter) -> None:
    """
    RI-RPA yields a correlation energy, the sigma-functional corrects it on the same reference, and the
    RI-RPA optimization in C-PCM water converges.
    """
    structure = Structure.from_xyz(example_input_file(run_exmp080))

    output_rpa, output_sigma, output_opt = run_exmp080(structure=structure, working_dir=tmp_path)

    dft_rpa = output_rpa.results_properties.geometries[0].dft_energy
    dft_sigma = output_sigma.results_properties.geometries[0].dft_energy
    # > RPA correlation energy is negative and contained in the final energy
    assert dft_rpa.ecorr < 0
    assert dft_rpa.finalen == pytest.approx(output_rpa.get_final_energy())
    # > Both calculations share the same reference energy, they differ only by the sigma correction
    assert dft_rpa.finalen - dft_rpa.ecorr == pytest.approx(
        dft_sigma.finalen - dft_sigma.ecorr, abs=1e-6
    )
    assert dft_sigma.ecorr != pytest.approx(dft_rpa.ecorr, abs=1e-6)

    # > Optimization and solvation both lower the RPA energy of the input structure
    assert output_opt.geometry_optimization_converged()
    assert output_opt.get_final_energy() < output_rpa.get_final_energy()

    # > optional export of the JSON files as test fixtures
    json_files_exporter.export_jsons_from(tmp_path)
