"""
Unit tests on the JSON fixtures of the examples. They check that values
which only occur in these calculations are accepted by the models and returned by the getters.
"""

import json
import shutil

import pytest

from opi.output.core import Output
from opi.output.models.json.property.property_results import PropertyResults
from opi.utils.misc import dict_to_lower


@pytest.mark.unit
@pytest.mark.output
def test_state_averaged_casscf_multiplicity(output_object_factory):
    """SA-CASSCF properties of the state-averaged density carry the multiplicity -1."""
    output = output_object_factory("avas_cocl4")

    assert output.get_dipole()[0].mult == -1
    assert output.get_mulliken()[0].mult == -1


@pytest.mark.unit
@pytest.mark.output
def test_rasci_spectrum_root_zero(output_object_factory):
    """RASCI transitions to the first root of another multiplicity block have the state index 0."""
    spectrum = output_object_factory("rasci").get_absorption_spectrum()[0]

    assert any(state[2] == 0 for state in spectrum.states)
    assert {int(final) for _, final in spectrum.multiplicities} == {1, 3}


@pytest.mark.unit
@pytest.mark.output
def test_tddft_orbital_window_from_mo_zero(output_object_factory):
    """Without frozen core (LiH), the TD-DFT orbital window of the gbw JSON starts at MO 0."""
    output = output_object_factory("tddft_hessian_excited")

    assert output.results_gbw[0].molecule.td_dft[0].orbwin[0] == 0


@pytest.mark.unit
@pytest.mark.output
def test_autoci_chemical_shift(output_object_factory):
    """AUTOCI-CCSD(T) NMR shieldings are stored next to those of the SCF reference."""
    shieldings = output_object_factory("autoci_nmr").get_chemical_shift()

    assert {(cs.method, cs.level) for cs in shieldings} == {
        ("SCF", "Relaxed density"),
        ("AUTOCI", "Relaxed density"),
    }


@pytest.mark.unit
@pytest.mark.output
def test_rpa_correlation_energy(output_object_factory):
    """The RI-RPA correlation energy is part of the DFT energy, the sigma correction adds to it."""
    dft_rpa = output_object_factory("rpa_sigma_rpa").results_properties.geometries[0].dft_energy
    dft_sigma = output_object_factory("rpa_sigma_sigma").results_properties.geometries[0].dft_energy

    assert dft_rpa.ecorr < 0
    assert dft_sigma.ecorr < dft_rpa.ecorr


@pytest.mark.unit
@pytest.mark.output
def test_steom_excitation_energies(output_object_factory):
    """STEOM-CCSD writes its excitation energies and active characters per root."""
    steom = output_object_factory("xray_xas_o1s").results_properties.geometries[0].steom

    assert len(steom.excitationenergies[0]) == len(steom.percentageactivecharacter[0]) == 3
    assert all(energy > 0 for energy in steom.excitationenergies[0])


@pytest.mark.unit
@pytest.mark.output
def test_s2_numerical_noise(json_dir):
    """The closed-shell <S**2> of the broken-symmetry run is numerical noise around zero.

    The sign of the noise changes between runs, so the value is parsed with both signs.
    """
    data = dict_to_lower(
        json.loads((json_dir / "property/test_exmp013_bs_job.property.json").read_text())
    )
    energy = data["geometries"][0]["energy"][0]
    noise = energy["s2"][0][0]
    assert 0 < abs(noise) < 1e-8

    for value in (noise, -noise):
        energy["s2"] = [[value]]
        parsed = PropertyResults.model_validate(data)
        assert parsed.geometries[0].energy[0].s2 == [[value]]


@pytest.mark.unit
@pytest.mark.output
def test_thermochemistry_entropy_contributions(output_object_factory):
    """The electronic, rotational, translational and vibrational T*S terms add up to T*S."""
    geometries = output_object_factory("tddft_hessian_ground").results_properties.geometries
    thermo = next(g.thermochemistry_energies[0] for g in geometries if g.thermochemistry_energies)

    assert thermo.qtrans > 0
    assert thermo.qel + thermo.qrot + thermo.qtrans + thermo.qvib == pytest.approx(thermo.entropys)


@pytest.mark.unit
@pytest.mark.output
def test_opencosmors_parameters(output_object_factory):
    """openCOSMO-RS writes its parameters and the energies of the solute and the solvent."""
    cosmors = output_object_factory("opencosmors").results_properties.geometries[0].cosmors

    assert cosmors.temp == pytest.approx(298.15)
    assert cosmors.doorbs is False
    assert cosmors.sigma_profile_printing is False
    assert cosmors.sigma_profile_solute is None
    # > The CPCM energy of the solute is below its vacuum energy
    assert cosmors.energy_cpcmsolute < cosmors.energy_vac < 0
    assert cosmors.energy_cpcmsolvent < 0


@pytest.mark.unit
@pytest.mark.output
def test_free_solvation_energy_opencosmors(json_dir, tmp_path):
    """The free solvation energy is read from `<basename>_opencosmors_out.json`."""
    output = Output("job", working_dir=tmp_path, version_check=False)
    with pytest.raises(FileNotFoundError):
        output.get_free_solvation_energy_opencosmors()

    shutil.copy(
        json_dir / "other/test_exmp053_opencosmors_job_opencosmors_out.json",
        tmp_path / "job_opencosmors_out.json",
    )
    assert isinstance(output.get_free_solvation_energy_opencosmors(), float)


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("task", ["steom_closed_shell", "steom_open_shell"])
def test_steom_states(output_object_factory, task):
    """STEOM-CCSD writes <S**2> and the active character of each requested root."""
    steom = output_object_factory(task).results_properties.geometries[0].steom

    nroots = 3 if task == "steom_closed_shell" else 10
    assert steom.method == "MDCI(STEOM)"
    assert steom.nroots == [[nroots]]
    assert len(steom.s2[0]) == len(steom.percentageactivecharacter[0]) == nroots
    if task == "steom_closed_shell":
        assert steom.s2 == [[0.0, 0.0, 0.0]]
    else:
        # > Unlike the closed-shell states, the states of the radical have non-zero <S**2>
        assert all(s2 > 0 for s2 in steom.s2[0])
