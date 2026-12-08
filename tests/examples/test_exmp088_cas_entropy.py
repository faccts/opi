import pytest

from examples.exmp088_cas_entropy.job import run_exmp088
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp088_cas_entropy(example_input_file, tmp_path) -> None:
    """The orbital entropies reduce the full-valence CAS(10,8) of stretched N2 to CAS(6,6)."""
    structure = Structure.from_xyz(example_input_file(run_exmp088))

    output_large, output_small = run_exmp088(structure=structure, working_dir=tmp_path)

    assert len(output_large.get_casscf_orbital_entropies()) == 8
    assert output_large.get_casscf_mutual_correlation().shape == (8, 8)
    assert len(output_small.get_casscf_orbital_entropies()) == 6
    # > The smaller active space recovers less static correlation
    assert output_small.get_final_energy() > output_large.get_final_energy()
