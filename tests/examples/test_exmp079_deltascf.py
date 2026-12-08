import pytest

from examples.exmp079_deltascf.job import NROOTS, run_exmp079
from opi.input.structures import Structure


@pytest.mark.examples
@pytest.mark.orca
def test_exmp079_deltascf(example_input_file, tmp_path) -> None:
    """DeltaSCF yields positive spin-purified singlet and triplet excitation energies."""
    structure = Structure.from_xyz(example_input_file(run_exmp079))

    results = run_exmp079(structure=structure, working_dir=tmp_path)

    assert len(results) == NROOTS
    # > The lowest excitation by orbital energy gap is HOMO→LUMO (n→π* of formaldehyde)
    assert results[0][0] == "HOMO-0->LUMO+0"
    for _, singlet, triplet in results:
        # > Excited states lie above the ground state, triplets below their singlets
        assert 0 < triplet < singlet
