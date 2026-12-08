import pytest

from examples.exmp072_qm_xtb_surff.job import QM_ATOMS, run_exmp072
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp072_qm_xtb_surff(example_input_file, tmp_path) -> None:
    """QM(GFN2-xTB)/SURFF optimizes the whole cluster, the property file holds the QM region."""
    structure = Structure.from_xyz(example_input_file(run_exmp072))

    output = run_exmp072(structure=structure, working_dir=tmp_path)

    assert len(output.results_properties.geometries) > 1
    # > The QM/MM energy decreases during the optimization
    assert output.get_final_energy() < output.get_final_energy(index=0)
    # > Only the QM region is stored in the property file, the whole cluster in job.xyz
    assert len(output.get_structure().atoms) == len(QM_ATOMS)
    assert len(Structure.from_xyz(tmp_path / "job.xyz").atoms) == len(structure.atoms)
