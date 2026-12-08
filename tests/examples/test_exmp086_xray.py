import pytest

from examples.exmp086_xray.job import run_exmp086
from opi.input.structures import Structure
from opi.utils.units import AU_TO_EV


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.json_files
def test_exmp086_xray(example_input_file, tmp_path, json_files_exporter) -> None:
    """Core ionization and core excitation energies of CO lie in the X-ray range."""
    structure = Structure.from_xyz(example_input_file(run_exmp086))

    outputs = run_exmp086(structure=structure, working_dir=tmp_path)

    for edge in ("O 1s", "C 1s"):
        output = outputs[f"XPS {edge}"]
        energies = output.get_energies()
        e_ccsd = next(e for e in energies.values() if e.method.startswith("MDCI")).energy
        assert (output.get_final_energy() - e_ccsd) * AU_TO_EV > 250
    steom = outputs["XAS O K-edge"].results_properties.geometries[0].steom
    assert all(energy * AU_TO_EV > 500 for energy in steom.excitationenergies[0])

    # > optional export of the JSON files as test fixtures
    json_files_exporter.export_jsons_from(tmp_path)
