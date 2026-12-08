import pytest

from opi.exceptions import OpiOutputNotParsedError
from opi.output.mo_data import MOData
from opi.output.models.json.gbw.properties.mo import MO

"""
Unit tests for Output molecular orbital (MO) property getters.

This module contains tests for the getters of MO-related properties such as:
- Individual MO data
- HOMO 
- LUMO
"""


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("task", [("led")])
def test_get_mos_returns_dict(output_object_factory, task: str):
    """Test to check if `Output.get_mos()` returns `dict` object."""
    output_object = output_object_factory(task)
    assert isinstance(output_object.get_mos(), dict)


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("task", [("led")])
def test_get_mos_returns_mo(output_object_factory, task: str):
    """Test to check if `Output.get_mos()` returns `dict` with `MO` objects."""
    output_object = output_object_factory(task)
    for value in output_object.get_mos().values():
        assert all(isinstance(mo, MO) for mo in value)


@pytest.mark.unit
@pytest.mark.output
def test_get_mos_returns_none(empty_output_object):
    """Test if `Output.get_mos()` raises `OpiOutputNotParsedError` without parsed output."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_mos()


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("task", [("led")])
def test_get_homo(output_object_factory, task: str):
    """Test to check if `Output.get_homo()` returns `MOData` object."""
    output_object = output_object_factory(task)
    assert isinstance(output_object.get_homo(), MOData)


@pytest.mark.unit
@pytest.mark.output
def test_get_homo_returns_none(empty_output_object):
    """Test if `Output.get_homo()` raises `OpiOutputNotParsedError` without parsed output."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_homo()


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("task", [("led")])
def test_get_lumo(output_object_factory, task: str):
    """Test to check if `Output.get_lumo()` returns `MOData` object."""
    output_object = output_object_factory(task)
    assert isinstance(output_object.get_lumo(), MOData)


@pytest.mark.unit
@pytest.mark.output
def test_get_lumo_returns_none(empty_output_object):
    """Test if `Output.get_lumo()` raises `OpiOutputNotParsedError` without parsed output."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_lumo()


@pytest.mark.unit
@pytest.mark.output
def test_get_hl_gap_restricted(output_object_factory):
    """A restricted calculation has one gap and None for the beta orbitals."""
    gap, gap_beta = output_object_factory("led").get_hl_gap()
    assert isinstance(gap, float) and gap > 0
    assert gap_beta is None


@pytest.mark.unit
@pytest.mark.output
def test_get_hl_gap_unrestricted(output_object_factory):
    """The open-shell UHF radical of the EPR example has separate alpha and beta gaps."""
    gaps = output_object_factory("test_exmp011_epr").get_hl_gap()
    assert all(isinstance(gap, float) and gap > 0 for gap in gaps)


@pytest.mark.unit
@pytest.mark.output
def test_get_hl_gap_not_parsed(empty_output_object):
    """Test if `Output.get_hl_gap()` raises `OpiOutputNotParsedError` without parsed output."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_hl_gap()
