import pytest

from examples.exmp083_autoci_nmr.job import run_exmp083
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
@pytest.mark.json_files
def test_exmp083_autoci_nmr(example_input_file, tmp_path, json_files_exporter) -> None:
    """AUTOCI-CCSD(T) NMR shieldings are stored next to the Hartree-Fock ones."""
    structure = Structure.from_xyz(example_input_file(run_exmp083))

    output = run_exmp083(structure=structure, working_dir=tmp_path)

    shieldings = {cs.method: cs for cs in output.get_chemical_shift()}
    assert set(shieldings) == {"SCF", "AUTOCI"}
    for method in shieldings.values():
        assert method.nuc == [0, 1]
        assert len(method.siso) == 2
    # > Correlation changes the shieldings
    assert shieldings["AUTOCI"].siso[1] != pytest.approx(shieldings["SCF"].siso[1], abs=0.1)

    # > optional export of the JSON files as test fixtures
    json_files_exporter.export_jsons_from(tmp_path)
