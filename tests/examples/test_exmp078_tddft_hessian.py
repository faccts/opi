import numpy as np
import pytest

from examples.exmp078_tddft_hessian.job import run_exmp078
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.json_files
def test_exmp078_tddft_hessian(example_input_file, tmp_path, json_files_exporter) -> None:
    """The excited state of LiH has a longer bond and a lower frequency than the ground state."""
    structure = Structure.from_xyz(example_input_file(run_exmp078))

    output_gs, output_es = run_exmp078(structure=structure, working_dir=tmp_path)

    bond_lengths = [
        np.linalg.norm(np.diff(output.get_structure().get_coordinates(), axis=0))
        for output in (output_gs, output_es)
    ]
    assert bond_lengths[1] > bond_lengths[0]
    freq_gs = list(output_gs.get_frequencies().values())[-1]
    freq_es = list(output_es.get_frequencies().values())[-1]
    # > Both are minima on their surface, the excited-state bond is weaker
    assert 0 < freq_es < freq_gs

    # > optional export of the JSON files as test fixtures
    json_files_exporter.export_jsons_from(tmp_path)
