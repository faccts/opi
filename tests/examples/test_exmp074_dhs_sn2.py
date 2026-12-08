import numpy as np
import pytest

from examples.exmp074_dhs_sn2.job import run_exmp074
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp074_dhs_sn2(example_input_file, tmp_path) -> None:
    """DHS-TS finds the SN2 transition state between the reactant and the product complex."""
    input_file = example_input_file(run_exmp074)
    reactant = Structure.from_xyz(input_file, charge=-1, multiplicity=1).get_coordinates()
    product = Structure.from_xyz(input_file.parent / "prod.xyz").get_coordinates()

    output = run_exmp074(
        structure=Structure.from_xyz(input_file, charge=-1, multiplicity=1), working_dir=tmp_path
    )

    # > DHS wrote its TS candidate, which was refined by the TS optimization
    assert (tmp_path / "job_DHS_TS.xyz").is_file()
    ts = output.get_structure().get_coordinates()

    # > Atom order: C, H, H, H, Cl, Br. In the TS both halogens are partially bound to carbon.
    def bond(coordinates: np.ndarray, atom: int) -> float:
        return float(np.linalg.norm(coordinates[atom] - coordinates[0]))

    assert bond(product, 4) < bond(ts, 4) < bond(reactant, 4)
    assert bond(reactant, 5) < bond(ts, 5) < bond(product, 5)
