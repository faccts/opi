import pytest

from examples.exmp092_rasci.job import run_exmp092
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.json_files
def test_exmp092_rasci(example_input_file, tmp_path, json_files_exporter) -> None:
    """RASCI yields transitions to singlet and triplet roots."""
    structure = Structure.from_xyz(example_input_file(run_exmp092))

    output = run_exmp092(structure=structure, working_dir=tmp_path)

    spectrum = output.get_absorption_spectrum()[0]
    assert {int(final) for _, final in spectrum.multiplicities} == {1, 3}
    assert all(energy > 0 for energy in spectrum.energies_ev)

    # > optional export of the JSON files as test fixtures
    json_files_exporter.export_jsons_from(tmp_path)
