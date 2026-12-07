import pytest

from opi.exceptions import OpiOutputNotParsedError
from opi.input.structures import Structure
from opi.output.core import Output

"""
Unit tests for Output structure getters.

This module contains tests for structure-related getters for attributes such as:
- Gradients at either default or specified index
- Structure data with or without fragments
"""


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("task", ["mp2"])
def test_get_gradient_default_index(output_object_factory, task: str):
    """Test to check if `Output.get_gradient()` returns None when expected."""
    output_object = output_object_factory(task)
    assert not output_object.get_gradient()


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize(
    "task, index",
    [("opt", 0), ("opt", 1)],
)
def test_get_gradient_with_index(output_object_factory, task: str, index: int):
    """Test to check if `Output.get_gradient()` returns expected values when given index."""
    output_object = output_object_factory(task)
    assert isinstance(output_object.get_gradient(index=index), list)


@pytest.mark.unit
@pytest.mark.output
def test_get_gradient_not_parsed(empty_output_object: Output):
    """Test that `Output.get_gradient()` raises if there is neither parsed JSON nor a `.out` file."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_gradient()


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("task", ["opt", "led"])
def test_get_structure_no_fragments(output_object_factory, task: str):
    """Test to check if `Output.get_structure()` returns `Structure` object."""
    output_object = output_object_factory(task)
    assert isinstance(output_object.get_structure(), Structure)


@pytest.mark.unit
@pytest.mark.output
@pytest.mark.parametrize("task", ["led"])
def test_get_structure_with_fragments(output_object_factory, task: str):
    """Test to check if `Output.get_structure()` returns `Structure` object with fragment ids when `with_fragments=True`."""
    output_object = output_object_factory(task)
    structure = output_object.get_structure(with_fragments=True)
    for atom in structure.atoms:
        assert atom.fragment_id


@pytest.mark.unit
@pytest.mark.output
def test_get_structure_not_parsed(empty_output_object: Output):
    """Test that `Output.get_structure()` raises if there is neither parsed JSON nor a `.out` file."""
    with pytest.raises(OpiOutputNotParsedError):
        empty_output_object.get_structure()


@pytest.mark.unit
@pytest.mark.output
def test_get_structure_fallback(output_no_json):
    """Test that `get_structure()` falls back to grepping the .out file when no JSON is present."""
    structure = output_no_json.get_structure()
    assert isinstance(structure, Structure)
    assert len(structure.atoms) == 3


@pytest.mark.unit
@pytest.mark.output
def test_get_structure_fallback_index(output_no_json):
    """Test that grepper fallback respects the index argument and returns different geometries."""
    s0 = output_no_json.get_structure(index=0)
    s_last = output_no_json.get_structure(index=-1)
    assert isinstance(s0, Structure)
    assert isinstance(s_last, Structure)
    assert s0.atoms[0].coordinates != s_last.atoms[0].coordinates


@pytest.mark.unit
@pytest.mark.output
def test_get_structure_no_fallback(output_no_json):
    """Test that `get_structure(fallback=False)` raises `OpiOutputNotParsedError` when no JSON is present."""
    with pytest.raises(OpiOutputNotParsedError):
        output_no_json.get_structure(fallback=False)


@pytest.mark.unit
@pytest.mark.output
def test_get_gradient_fallback(output_no_json):
    """Test that `get_gradient()` falls back to grepping the .out file when no JSON is present."""
    gradient = output_no_json.get_gradient(index=0)
    assert isinstance(gradient, list)
    assert len(gradient) == 9  # 3 atoms * 3 components


@pytest.mark.unit
@pytest.mark.output
def test_get_gradient_no_fallback(output_no_json):
    """Test that `get_gradient(fallback=False)` raises `OpiOutputNotParsedError` when no JSON is present."""
    with pytest.raises(OpiOutputNotParsedError):
        output_no_json.get_gradient(index=0, fallback=False)


# > Final structure as written by ORCA 7 to `job.xyz` at the end of an optimization of water.
_XYZ_FILE = """3
Coordinates from ORCA-job job E -76.358816315636
  O           0.00861269096383      0.00000000000000      0.00871319524553
  H          -0.00825793280883     -0.00000000000000      0.95863181631354
  H           0.92103488055388      0.00000000000000     -0.25607564193337
"""


@pytest.fixture
def output_xyz_only(tmp_path) -> Output:
    """Output object whose .out file holds no coordinates, only a `job.xyz` file is present."""
    (tmp_path / "job.out").write_text(
        "                             ****ORCA TERMINATED NORMALLY****\n"
    )
    (tmp_path / "job.xyz").write_text(_XYZ_FILE)
    output = Output("job", version_check=False)
    output.working_dir = tmp_path
    return output


@pytest.mark.unit
@pytest.mark.output
def test_get_structure_xyz_fallback(output_xyz_only: Output):
    """Without coordinates in JSON and .out file, the final structure is read from `job.xyz`."""
    structure = output_xyz_only.get_structure()

    assert isinstance(structure, Structure)
    assert [atom.element.value for atom in structure.atoms] == ["O", "H", "H"]
    assert structure.atoms[1].coordinates.coordinates[2] == pytest.approx(0.95863181631354)


@pytest.mark.unit
@pytest.mark.output
def test_get_structure_xyz_fallback_only_final(output_xyz_only: Output):
    """`job.xyz` only holds the final structure, other indices are not available."""
    assert output_xyz_only.get_structure(index=0) is None


@pytest.mark.unit
@pytest.mark.output
def test_get_structure_xyz_no_fallback(output_xyz_only: Output):
    """Without fallback, the unparsed JSON is reported instead of reading `job.xyz`."""
    with pytest.raises(OpiOutputNotParsedError):
        output_xyz_only.get_structure(fallback=False)


@pytest.mark.unit
@pytest.mark.output
def test_get_structure_out_preferred_over_xyz(output_no_json: Output):
    """Coordinates in the .out file take precedence over the `job.xyz` file."""
    expected = output_no_json.get_structure()
    (output_no_json.working_dir / "job.xyz").write_text(_XYZ_FILE)

    structure = output_no_json.get_structure()

    assert structure is not None and expected is not None
    assert structure.atoms[0].coordinates.coordinates.tolist() == (
        expected.atoms[0].coordinates.coordinates.tolist()
    )
