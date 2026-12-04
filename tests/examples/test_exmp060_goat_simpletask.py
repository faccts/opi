import pytest

from examples.exmp060_goat_simpletask.job import run_exmp060
from opi.input.structures import Structure
from opi.utils.units import AU_TO_KCAL


@pytest.mark.examples
@pytest.mark.orca
def test_exmp060_goat_simpletask(example_input_file, tmp_path) -> None:
    """Ensure the GOAT simple task returns the ensemble with relative energies."""
    input_file = example_input_file(run_exmp060)
    structure = Structure.from_xyz(input_file)

    structures, properties_list = run_exmp060(structure=structure, working_dir=tmp_path)

    assert len(structures) == len(properties_list) > 0
    totals = [properties.energy_total for properties in properties_list]
    relatives = [properties.energy_relative for properties in properties_list]
    # > Relative energies in kcal/mol with respect to the lowest conformer
    assert min(relatives) == 0.0
    assert relatives == pytest.approx([(total - min(totals)) * AU_TO_KCAL for total in totals])
