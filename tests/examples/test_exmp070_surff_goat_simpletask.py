import pytest

from examples.exmp070_surff_goat_simpletask.job import run_exmp070
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp070_surff_goat_simpletask(example_input_file, tmp_path) -> None:
    """GOAT on SURFF finds an ensemble of several conformers, starting with the lowest one."""
    structure = Structure.from_xyz(example_input_file(run_exmp070))

    structures, properties_list = run_exmp070(structure=structure, working_dir=tmp_path)

    assert len(structures) == len(properties_list) > 1
    assert all(len(conformer.atoms) == len(structure.atoms) for conformer in structures)
    energies = [properties.energy_total for properties in properties_list]
    assert energies[0] == min(energies) < 0
    assert properties_list[0].energy_relative == 0.0
