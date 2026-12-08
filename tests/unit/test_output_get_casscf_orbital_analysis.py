import shutil
from pathlib import Path

import numpy as np
import pytest

from opi.output.core import Output

"""
Unit tests for the getters of the CASSCF orbital correlation analysis, which ORCA prints to the
output file only. The fixture is an excerpt of a real ORCA output (CASSCF(10,8)/cc-pVDZ of N2 at
twice the equilibrium distance).
"""

_ORBANALYSIS_OUT = Path(__file__).parents[1] / "fixtures" / "job_casscf_orbanalysis.out"


@pytest.fixture
def output_orbanalysis(tmp_path: Path) -> Output:
    """Output object whose .out file contains the orbital entropies and mutual correlations."""
    shutil.copy(_ORBANALYSIS_OUT, tmp_path / "job.out")
    output = Output("job", version_check=False)
    output.working_dir = tmp_path
    return output


@pytest.mark.unit
@pytest.mark.output
def test_get_casscf_orbital_entropies(output_orbanalysis: Output) -> None:
    """One entropy per active orbital; the two nearly doubly occupied orbitals have small ones."""
    entropies = output_orbanalysis.get_casscf_orbital_entropies()

    assert entropies is not None
    assert sorted(entropies) == list(range(8))
    assert all(entropy >= 0 for entropy in entropies.values())
    assert entropies[0] < entropies[7]


@pytest.mark.unit
@pytest.mark.output
def test_get_casscf_mutual_correlation(output_orbanalysis: Output) -> None:
    """The mutual correlation is a symmetric 8x8 matrix assembled from two column blocks."""
    mutual_correlation = output_orbanalysis.get_casscf_mutual_correlation()

    assert mutual_correlation is not None
    assert mutual_correlation.shape == (8, 8)
    assert np.allclose(mutual_correlation, mutual_correlation.T)
    assert np.all(mutual_correlation >= 0)
    # > Elements from both column blocks are filled
    assert mutual_correlation[4, 5] > 0
    assert mutual_correlation[2, 7] > 0


@pytest.mark.unit
@pytest.mark.output
def test_get_casscf_orbital_analysis_missing(output_no_json: Output) -> None:
    """Without a CASSCF calculation in the output, None is returned."""
    assert output_no_json.get_casscf_orbital_entropies() is None
    assert output_no_json.get_casscf_mutual_correlation() is None
