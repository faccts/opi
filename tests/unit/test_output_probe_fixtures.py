"""
Unit tests on property JSON fixtures of standalone ORCA runs that are not examples.

The files `tests/json_files/property/probe_<name>_job.property.json` are the unmodified property
JSON files of small ORCA calculations set up with OPI's `Calculator`. Only the property JSON is
kept. They cover properties that none of the examples writes. Unless stated otherwise, the molecule
is water. The inputs are:

- `scf_props`: HF/def2-SVP, `! DBOC MBIS`, `%elprop` with `Dipole`, `Quadrupole`, `Polar`,
  `Hyperpol`, `DipoleAtom`, `QuadrupoleAtom` and `PolarAtom` set to true,
  `%method MBIS_LARGEPRINT true`.
- `geom`: BP86/def2-SVP, water with a ghost hydrogen atom (`H:`) and a capped ECP (`Rb>`).
- `tddft_soc_sym`: HF/def2-SVP, `! UseSym`, `%tddft NRoots 3, DoSOC true`.
- `dtensor`: triplet O2, BP86/def2-SVP, `%eprnmr DTensor ssandso, DSOC qro`.
- `esd`: HF/STO-3G, `! ESD(FLUOR)`, `%tddft NRoots 3, IRoot 1`,
  `%esd GSHessian` (from a HF/STO-3G frequency run), `HessFlag VG`, `DoHT false`.
- `vpt2`: HF/STO-3G, `! VPT2`.
- `cosmors_sigma`: `! COSMORS(acetonitrile)`, `%cosmors SigmaProfile true`.
- `efg`: HCN, HF/def2-SVP, `%eprnmr Nuclei = all N { fgrad }`.
- `smartscf_vv10`: wB97M-V/def2-SVP, `! SmartSCF`.
- `pop_open`: triplet O2, HF/def2-SVP, `! CHELPG Hirshfeld MBIS`.
"""

import pytest


@pytest.mark.unit
@pytest.mark.output
def test_dboc_energy(output_object_factory):
    """The diagonal Born-Oppenheimer correction is a small positive energy."""
    dboc = output_object_factory("probe_scf_props").results_properties.geometries[0].dboc_energy

    assert 0 < dboc.dboc_energy < 0.01


@pytest.mark.unit
@pytest.mark.output
def test_atomic_electric_properties(output_object_factory):
    """The atomic dipoles, quadrupoles and polarizabilities add up to the molecular ones."""
    geometry = output_object_factory("probe_scf_props").results_properties.geometries[0]
    dipole = geometry.dipole_moment[0]
    quadrupole = geometry.quadrupole_moment[0]
    polarizability = geometry.polarizability[0]

    assert dipole.doatomicdipole
    assert len(dipole.atomicdipole) == 3
    for component, total in zip(zip(*dipole.atomicdipole), dipole.dipoletotal):
        assert sum(component) == pytest.approx(total[0], abs=1e-4)

    assert quadrupole.doatomicquad
    assert len(quadrupole.atomicquad) == 3
    for component, total in zip(zip(*quadrupole.atomicquad), quadrupole.quadtotal):
        assert sum(component) == pytest.approx(total[0], abs=1e-4)

    assert polarizability.doatomicpolar
    atomic = [value[0] for value in polarizability.atomicpolariso]
    assert sum(atomic) == pytest.approx(polarizability.isotropicpolar, abs=1e-4)


@pytest.mark.unit
@pytest.mark.output
def test_hyperpolarizability(output_object_factory):
    """The static hyperpolarizability holds the 27 Cartesian components of the SCF density."""
    hyperpolarizability = (
        output_object_factory("probe_scf_props").results_properties.geometries[0]
    ).hyperpolarizability[0]

    assert (hyperpolarizability.method, hyperpolarizability.mult) == ("SCF", 1)
    assert hyperpolarizability.state == -1
    assert len(hyperpolarizability.rawcartesian) == 27


@pytest.mark.unit
@pytest.mark.output
def test_mbis_multipoles(output_object_factory):
    """With MBIS_LARGEPRINT, the MBIS analysis contains the atomic multipoles."""
    mbis = output_object_factory("probe_scf_props").get_mbis()[0]

    assert [len(row) for row in mbis.atomicdipole] == [3] * 3
    assert [len(row) for row in mbis.atomicquadrupole] == [6] * 3
    assert [len(row) for row in mbis.atomicoctupole] == [10] * 3
    assert [len(row) for row in mbis.thirdradialmoment] == [1] * 3


@pytest.mark.unit
@pytest.mark.output
def test_geometry_ghost_atoms_and_coreless_ecp(output_object_factory):
    """Ghost atoms and capped ECPs are flagged per atom by non-zero values."""
    geometry = output_object_factory("probe_geom").results_properties.geometries[0].geometry

    assert (geometry.nghostatoms, geometry.ncorelessecp) == (1, 1)
    assert [bool(flag[0]) for flag in geometry.ghostatoms] == [False, False, False, True, False]
    assert [bool(flag[0]) for flag in geometry.coreless_ecp] == [False, False, False, False, True]


@pytest.mark.unit
@pytest.mark.output
def test_energy_irreps_and_soc_states(output_object_factory):
    """With symmetry, the states carry irreps, and the SOC states their average multiplicity."""
    energies = output_object_factory("probe_tddft_soc_sym").results_properties.geometries[0].energy
    cis, soc = (energy for energy in energies if energy.method == "TDA/CIS")

    # > Singlets and triplets in two blocks
    assert (cis.relcorr, cis.nblocks, cis.nroots) == ("None", 2, [[3], [3]])
    assert len(cis.irrep) == len(cis.block) == len(cis.root) == cis.ntotalroots == 6
    assert cis.avgmult is None

    # > Three singlets and three triplets with three components each, all in one block
    assert (soc.relcorr, soc.nblocks, soc.nroots) == ("SOC-Corrected", 1, [[12]])
    assert soc.irrep is None
    assert sorted(round(mult[0]) for mult in soc.avgmult) == [1] * 3 + [3] * 9
    assert [root[0] for root in soc.root] == list(range(12))


@pytest.mark.unit
@pytest.mark.output
def test_d_tensor(output_object_factory):
    """The D tensor of triplet O2 is axial with D > 0 and E = 0."""
    d_tensor = output_object_factory("probe_dtensor").results_properties.geometries[0].d_tensor[0]

    assert (d_tensor.method, d_tensor.mult, d_tensor.state) == ("SCF", 3, -1)
    assert d_tensor.d > 0
    assert d_tensor.e == pytest.approx(0, abs=1e-8)
    assert [len(row) for row in d_tensor.d_raw] == [3] * 3


@pytest.mark.unit
@pytest.mark.output
def test_fluorescence_rate_constant(output_object_factory):
    """The ESD module writes the fluorescence rate constant in 1/s."""
    esd = output_object_factory("probe_esd").results_properties.geometries[-1]

    assert esd.excited_states_dynamics.fluorrateconstant > 0


@pytest.mark.unit
@pytest.mark.output
def test_vpt2_zero_point_energy_correction(output_object_factory):
    """VPT2 lowers the zero-point energy of water (correction in 1/cm)."""
    vpt2 = output_object_factory("probe_vpt2").results_properties.geometries[-1].vpt2[0]

    assert -100 < vpt2.zpeanharmoniccorr < 0


@pytest.mark.unit
@pytest.mark.output
def test_cosmors_sigma_profiles(output_object_factory):
    """With printing turned on, openCOSMO-RS writes the sigma profiles of solute and solvent."""
    cosmors = output_object_factory("probe_cosmors_sigma").results_properties.geometries[0].cosmors

    assert cosmors.sigma_profile_printing
    n_bins = round((cosmors.sigmapmax - cosmors.sigmapmin) / cosmors.sigmapbinsize) + 1
    for profile in (cosmors.sigma_profile_solute, cosmors.sigma_profile_solvent):
        assert len(profile) == n_bins
        assert profile[0][0] == pytest.approx(cosmors.sigmapmin)


@pytest.mark.unit
@pytest.mark.output
def test_efg_tensor(output_object_factory):
    """The electric field gradient tensor is traceless."""
    efg = output_object_factory("probe_efg").results_properties.geometries[0].efg_tensor[0]

    assert (efg.mult, efg.state, efg.numofnucs) == (1, -1, 1)
    assert (efg.nuc, efg.elems) == ([2], [7])
    assert efg.viso[0] == pytest.approx(0, abs=1e-10)


@pytest.mark.unit
@pytest.mark.output
def test_scf_timings_smartscf_vv10(output_object_factory):
    """The SCF timings contain the VV10 non-local correlation and the SmartSCF steps."""
    timings = output_object_factory("probe_smartscf_vv10").results_properties.geometries[0]

    assert timings.scf_timings.nonloc_dft > 0
    assert timings.scf_timings.smartscf_infrastructure > 0
    assert timings.scf_timings.nscfiterations > 0
