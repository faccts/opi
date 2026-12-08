import pytest

from opi.exceptions import OpiOutputNotParsedError
from opi.output.core import Output
from opi.output.models.json.property.properties.calc_time import CalculationTiming

"""
Unit tests for Output system property getters. 

This module contsins tests for getter methods of basic system properties such as:
- Hartree-Fock type
- Molecular charge 
- Spin multiplicity
- Number of electrons
- Number of basis sets 
"""


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize(
    "task, expected_values",
    [
        ("opt", "rhf"),
        ("roci", "rohf"),
    ],
)
def test_get_hftype(output_object_factory, task: str, expected_values: str):
    """Test to check if `Output.get_hftype()` returns expected value."""
    output_object = output_object_factory(task)
    assert output_object.get_hftype() == expected_values


@pytest.mark.unit
@pytest.mark.output
def test_get_hftype_nonexistent(empty_output_object):
    """Test to check if `Output.get_hftype()` raises `OpiOutputNotParsedError` without parsed output."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_hftype()


@pytest.mark.unit
@pytest.mark.output
def test_get_charge_not_parsed(empty_output_object: Output):
    """Test that `Output.get_charge()` raises if there is neither parsed JSON nor a `.out` file."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_charge()


@pytest.mark.unit
@pytest.mark.output
def test_get_mult_not_parsed(empty_output_object: Output):
    """Test that `Output.get_mult()` raises if there is neither parsed JSON nor a `.out` file."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_mult()


@pytest.mark.unit
@pytest.mark.output
def test_get_charge_fallback(output_no_json):
    """Test that `get_charge()` falls back to grepping the .out file when no JSON is present."""
    assert output_no_json.get_charge() == 0


@pytest.mark.unit
@pytest.mark.output
def test_get_charge_no_fallback(output_no_json):
    """Test that `get_charge(fallback=False)` raises `OpiOutputNotParsedError` when no JSON is present."""
    with pytest.raises(OpiOutputNotParsedError):
        output_no_json.get_charge(fallback=False)


@pytest.mark.unit
@pytest.mark.output
def test_get_mult_fallback(output_no_json):
    """Test that `get_mult()` falls back to grepping the .out file when no JSON is present."""
    assert output_no_json.get_mult() == 1


@pytest.mark.unit
@pytest.mark.output
def test_get_mult_no_fallback(output_no_json):
    """Test that `get_mult(fallback=False)` raises `OpiOutputNotParsedError` when no JSON is present."""
    with pytest.raises(OpiOutputNotParsedError):
        output_no_json.get_mult(fallback=False)


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize(
    "coord_line, expected",
    [
        ("* xyz -1 2", (-1, 2)),
        ("*xyzfile 1 3 inp.xyz", (1, 3)),
        ("* GZMT 0 1", (0, 1)),
    ],
)
def test_get_charge_mult_input_fallback(tmp_path, coord_line: str, expected: tuple[int, int]):
    """Test that `get_charge()`/`get_mult()` fall back to the input file echoed in the .out file."""
    (tmp_path / "job.out").write_text(f"|  1> ! b3lyp def2-svp\n|  2> {coord_line}\n|  3> *\n")
    output = Output("job", version_check=False)
    output.working_dir = tmp_path
    assert (output.get_charge(), output.get_mult()) == expected


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize(
    "task, expected_values",
    [("opt", 8), ("roci", 11)],
)
def test_get_nelectrons_not_spin_resolved(output_object_factory, task: str, expected_values: int):
    """Test to check if `Output.get_nelectrons()` returns expected values."""
    output_object = output_object_factory(task)
    x, y = output_object.get_nelectrons()
    assert (x == expected_values) and (not y)


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize(
    "task, expected_values",
    [
        ("cipsi", (5, 5)),
        ("roci", (6, 5)),
        # > Triplet with 16 and quartet with 97 electrons
        ("probe_pop_open_job", (9, 7)),
        ("avas_cocl4", (50, 47)),
    ],
)
def test_get_nelectrons_spin_resolved(
    output_object_factory, task: str, expected_values: tuple[int, int]
):
    """Test to check if `Output.get_nelectrons()` returns expected values, when `spin_resolved` is True."""
    output_object = output_object_factory(task)
    assert output_object.get_nelectrons(spin_resolved=True) == expected_values


@pytest.mark.unit
@pytest.mark.output
def test_get_nelectrons_nonexistent(empty_output_object: Output):
    """Test to check if `Output.get_nelectrons()` raises `OpiOutputNotParsedError` without parsed output."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_nelectrons()


@pytest.mark.unit
@pytest.mark.output
def test_get_nbf_nonexistent(empty_output_object: Output):
    """Test to check if `Output.get_nbf()` raises `OpiOutputNotParsedError` without parsed output."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_nbf()


@pytest.mark.unit
@pytest.mark.output
def test_get_timings(output_object_factory):
    """Test to check if `Output.get_timings()` returns the expected timings."""
    output_object = output_object_factory("opt")
    timings = output_object.get_timings()
    # > Check that the timings are non-negative
    assert timings.scf >= 0.0
    assert timings.sum >= 0.0


@pytest.mark.unit
@pytest.mark.output
def test_get_timings_negative_clamped():
    """Test that negative timings reported by ORCA are clamped to zero instead of raising."""
    timings = CalculationTiming.model_validate({"scf": -1.0e-6, "sum": 1.0})
    assert timings.scf == 0.0
    assert timings.sum == pytest.approx(1.0)


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("task", ["epr", "densities"])
def test_get_s2_uhf_from_property_json(output_object_factory, task: str):
    """For UHF, S² is read from the property JSON with the ideal doublet value."""
    output_object = output_object_factory(task)

    expec_s2, ideal_s2 = output_object.get_s2()

    # > A doublet with a little spin contamination
    assert isinstance(expec_s2, float) and 0.75 <= expec_s2 < 0.8
    assert ideal_s2 == pytest.approx(0.75)
