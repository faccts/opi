import pytest

from examples.exmp053_opencosmors.job import run_exmp053
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.json_files
def test_exmp053_opencosmors(example_input_file, tmp_path, json_files_exporter) -> None:
    """Run OpenCOSMO-RS task."""
    # Get input file from example folder
    input_file = example_input_file(run_exmp053)
    structure = Structure.from_xyz(input_file)

    # Run the example in tmp_path
    output_object = run_exmp053(structure=structure, working_dir=tmp_path)

    free_solvation_energy = output_object.get_free_solvation_energy_opencosmors()

    assert isinstance(free_solvation_energy, float)

    # > optional export of the JSON files as test fixtures
    json_files_exporter.export_jsons_from(tmp_path)
