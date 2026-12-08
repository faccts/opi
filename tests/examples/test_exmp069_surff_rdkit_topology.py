import pytest
from rdkit import Chem

from examples.exmp069_surff_rdkit_topology.job import run_exmp069


@pytest.mark.examples
@pytest.mark.orca
def test_exmp069_surff_rdkit_topology(tmp_path) -> None:
    """
    The same cyclohexene geometry stays cyclohexene with the product topology from RDKit and
    without topology, but separates into butadiene and ethylene with the reactant topology.
    """
    outputs = run_exmp069(working_dir=tmp_path)

    sizes = {}
    for name, output in outputs.items():
        assert output.geometry_optimization_converged()
        optimized = output.get_structure()
        mol = optimized.to_rdkitmol(optimized, bonds=output.get_surff_bonds())
        sizes[name] = sorted(len(molecule) for molecule in Chem.GetMolFrags(mol))

    assert sizes == {"product": [16], "reactants": [6, 10], "automatic": [16]}
