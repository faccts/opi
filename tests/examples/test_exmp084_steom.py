import pytest

from examples.exmp084_steom.job import run_exmp084
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.json_files
def test_exmp084_steom(example_input_file, tmp_path, json_files_exporter) -> None:
    """STEOM-CCSD yields the requested excitation energies for both molecules."""
    structure = Structure.from_xyz(example_input_file(run_exmp084))

    outputs = run_exmp084(structure=structure, working_dir=tmp_path)

    assert len(outputs) == 2
    for output, nroots in zip(outputs.values(), (3, 10)):
        steom = output.results_properties.geometries[0].steom
        assert len(steom.excitationenergies[0]) == nroots

    # > optional export of the JSON files as test fixtures
    json_files_exporter.export_jsons_from(tmp_path)
