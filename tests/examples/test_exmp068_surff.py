import pytest

from examples.exmp068_surff.job import run_exmp068
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp068_surff(example_input_file, tmp_path) -> None:
    """
    SURFF optimizes caffeine from Cartesian coordinates, from the written mol file and from a
    distorted geometry with the mol file as topology, which all end in the same minimum. A single
    point with an increased print level provides the SURFF charges and bonds.
    """
    structure = Structure.from_xyz(example_input_file(run_exmp068))

    outputs = run_exmp068(structure=structure, working_dir=tmp_path)

    assert (tmp_path / "xyz.topo.mol").is_file()
    energy = outputs["xyz"].get_final_energy()
    assert energy < 0
    # > Same connectivity and therefore the same force field and minimum
    assert outputs["mol"].get_final_energy() == pytest.approx(energy, abs=1e-3)
    assert outputs["distorted"].get_final_energy() == pytest.approx(energy, abs=1e-3)
    assert len(outputs["distorted"].get_structure().atoms) == len(structure.atoms)
    # > Charges and bonds of the single point on the optimized geometry
    charges = outputs["charges"].get_surff_charges()
    assert len(charges) == len(structure.atoms)
    assert sum(charges) == pytest.approx(0.0, abs=0.05)
    assert len(outputs["charges"].get_surff_bonds()) == 25
