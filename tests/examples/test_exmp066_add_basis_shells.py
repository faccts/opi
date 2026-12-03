import pytest

from examples.exmp066_add_basis_shells.job import run_exmp066
from opi.input.structures import Structure
from opi.output.core import Output


@pytest.mark.examples
@pytest.mark.orca
def test_exmp066_add_basis_shells(example_input_file, tmp_path) -> None:
    """Ensure the shells added with `addgto` end up in the basis set of oxygen."""
    input_file = example_input_file(run_exmp066)
    structure = Structure.from_xyz(input_file)

    output = run_exmp066(structure=structure, working_dir=tmp_path)
    reference = Output("job_ref", working_dir=tmp_path, parse=True)

    # Assert one s and three p functions were added
    assert output.get_nbf() == reference.get_nbf() + 4

    # Assert the added shells are the last shells of oxygen in the gbw data
    basis_o = output.results_gbw[0].molecule.atoms[0].basis
    assert [(shell.shell, shell.exponents) for shell in basis_o[-2:]] == [
        ("s", [pytest.approx(0.07896)]),
        ("p", [pytest.approx(0.06856)]),
    ]

    # Assert the variational principle: the larger basis set lowers the energy
    assert output.get_final_energy() < reference.get_final_energy() < 0
