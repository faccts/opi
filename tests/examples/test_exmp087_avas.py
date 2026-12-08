import pytest

from examples.exmp087_avas.job import run_exmp087
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.json_files
def test_exmp087_avas(example_input_file, tmp_path, json_files_exporter) -> None:
    """AVAS selects the Co 3d CAS(7,5) of [CoCl4]2- and the pi CAS(6,6) of benzene."""
    structure = Structure.from_xyz(example_input_file(run_exmp087), charge=-2, multiplicity=4)

    output_metal, output_pi = run_exmp087(structure=structure, working_dir=tmp_path)

    for output, (nel, norb) in ((output_metal, (7, 5)), (output_pi, (6, 6))):
        active = [mo.occupancy for mo in output.get_mos()["mo"] if 0.0 < mo.occupancy < 2.0]
        assert (round(sum(active)), len(active)) == (nel, norb)

    # > optional export of the JSON files as test fixtures
    json_files_exporter.export_jsons_from(tmp_path)
