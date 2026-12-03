from pathlib import Path

import pytest

from opi.input.simple_keywords import (
    Approximation,
    BasisSet,
    Method,
    RelativisticCorrection,
    ShellType,
)
from opi.output.models.json.gbw.gbw_results import GbwResults
from tests.pyscf_conversion.helpers import run_orca, scf_energy

"""
Tests for transferring orbitals of an X2C calculation between ORCA and PySCF.

These tests run ORCA and are not part of the CI.
"""

pyscf = pytest.importorskip("pyscf", reason="PySCF not installed")
pytestmark = pytest.mark.pyscf


@pytest.mark.orca
def test_x2c(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """
    ORCA's X2C is reproduced by PySCF's X2C with ORCA's speed of light, in both directions. The
    Hamiltonian itself is not part of the gbw data.
    """
    monkeypatch.setattr(pyscf.lib.param, "LIGHT_SPEED", 137.0359895)
    mol = pyscf.gto.M(atom="H 0 0 0; I 0 0 1.61", verbose=0)
    keywords = [
        Method.HF,
        ShellType.RHF,
        RelativisticCorrection.X2C,
        BasisSet.X2C_SVPALL,
        Approximation.NORI,
    ]
    output = run_orca(tmp_path, mol, keywords)

    # > ORCA -> PySCF
    assert output.results_gbw is not None
    mf = output.results_gbw[0].to_pyscf().x2c()
    assert mf.energy_tot() == pytest.approx(scf_energy(output), abs=1e-6)

    # > PySCF -> ORCA
    mf.kernel(dm0=mf.make_rdm1())
    moread_dir = tmp_path / "moread"
    moread_dir.mkdir()
    with pytest.warns(UserWarning, match="relativistic"):
        results = GbwResults.from_pyscf(mf)
    gbw_file = results.to_gbw_file(moread_dir / "guess.gbw")
    output_moread = run_orca(moread_dir, mol, keywords, moinp=gbw_file)
    # > PySCF's X2C agrees with ORCA's to 1e-8 Eh in PySCF 2.15, but only to 4e-7 Eh in PySCF 2.6
    assert output_moread.get_final_energy() == pytest.approx(mf.e_tot, abs=1e-6)
