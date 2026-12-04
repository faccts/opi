import pytest

from examples.exmp004_freq.job import run_exmp004
from opi.input.structures import Structure
from tests.helpers import OutFileExporter


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.out_files
def test_exmp004_freq(example_input_file, tmp_path, out_file_exporter: OutFileExporter) -> None:
    """Ensure frequency example runs successfully and produces a final energy and free energy."""
    # Get input file from example folder
    input_file = example_input_file(run_exmp004)
    structure = Structure.from_xyz(input_file)

    # Run the example in tmp_path
    output = run_exmp004(structure=structure, working_dir=tmp_path)

    # Assert negative final energy
    assert output.get_final_energy() < 0
    # Assert negative free energy
    assert output.get_free_energy() < 0
    # Assert positive zero-point energy
    assert output.get_zpe() > 0
    # Assert negative enthalpy
    assert output.get_enthalpy() < 0
    # Assert positive entropy
    assert output.get_entropy() > 0
    # Assert positive free energy difference
    assert output.get_free_energy_delta() > 0
    # Assert structure is a PES minimum (no imaginary frequencies)
    assert output.is_pes_minimum() is True

    # Export the plain-text .out fixture for the thermochemistry fallback
    out_file_exporter.export_from(tmp_path / "job.out", "job_fallback_freq.out")
