import pytest

from examples.exmp073_qm_dft_surff.job import run_exmp073
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp073_qm_dft_surff(example_input_file, tmp_path) -> None:
    """QM(r2SCAN-3c)/SURFF single point: the total energy is not only the QM region's DFT energy."""
    structure = Structure.from_xyz(example_input_file(run_exmp073))

    output = run_exmp073(structure=structure, working_dir=tmp_path)

    qm_energy = output.results_properties.geometries[0].dft_energy.finalen
    assert qm_energy < 0
    # > The total QM/MM energy contains the SURFF energy of the whole system on top
    assert output.get_final_energy() != pytest.approx(qm_energy)
