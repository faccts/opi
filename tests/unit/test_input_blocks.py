import pytest
from pydantic import ValidationError

from opi.core import Calculator
from opi.input.blocks import (
    BasisShell,
    Block,
    BlockABC,
    BlockAutoCI,
    BlockBasis,
    BlockCasscf,
    BlockCis,
    BlockDocker,
    BlockEprnmr,
    BlockFrag,
    BlockFreq,
    BlockGeom,
    BlockGoat,
    BlockIce,
    BlockIrc,
    BlockMdci,
    BlockMethod,
    BlockNeb,
    BlockQmmm,
    BlockScf,
    Constraint,
    MrciNewBlock,
    NewBasis,
    Nuclei,
    NucleiFlag,
    Scan,
    Stab,
    Trah,
    TSMode,
)
from opi.input.blocks.block_frag import FragProc
from opi.input.simple_keywords import BasisSet
from opi.utils.element import Element

"""
This module contains tests for block-related operations including:
- Addition of blocks
- Removal of blocks
- Getting of blocks
- Checking whether block exists in a `Calculator` object
- Clearing all blocks
- Merging of blocks (`Block.__or__` and the default merge-on-add behavior of `Input.add_blocks()`)
"""


@pytest.fixture
def empty_calc():
    """An empty instance of `Calculator`."""
    return Calculator("test", version_check=False)


@pytest.fixture
def calc():
    """An instance of `Calculator` with multiple instances of `BlockABC`."""
    calc = Calculator("test", version_check=False)
    calc.input.add_blocks(
        BlockMethod(
            d3s6=0.64,
            d3a1=0.3065,
            d3s8=0.9147,
            d3a2=5.0570,
        ),
        BlockEprnmr(
            gtensor=True,
            nuclei=Nuclei(atom=Element.HYDROGEN, flags=NucleiFlag(adip=True, aiso=True, aorb=True)),
        ),
    )
    return calc


@pytest.fixture
def empty_test_block():
    """An empty instance of `BlockABC`."""
    return BlockScf()


@pytest.fixture
def calc_with_test_block(empty_test_block):
    """An instance of `Calculator` with an empty test block."""
    calc = Calculator("test", version_check=False)
    calc.input.add_blocks(empty_test_block)
    return calc


@pytest.fixture(
    params=[
        (
            BlockEprnmr(
                gtensor=True,
                nuclei=Nuclei(
                    atom=Element.HYDROGEN, flags=NucleiFlag(adip=True, aiso=True, aorb=True)
                ),
            ),
        ),
        (
            BlockEprnmr(
                gtensor=True,
                nuclei=Nuclei(
                    atom=Element.HYDROGEN, flags=NucleiFlag(adip=True, aiso=True, aorb=True)
                ),
            ),
            BlockMethod(d3s6=0.64, d3a1=0.3065),
        ),
    ]
)
def blocks(request) -> tuple:
    """Provide different block combinations for parameterized testing."""
    return request.param


@pytest.mark.unit
@pytest.mark.input
def test_add_blocks(empty_calc: Calculator, blocks: tuple):
    """Test for `Input.add_blocks()` with singular and multiple blocks."""
    empty_calc.input.add_blocks(*blocks)
    assert all(empty_calc.input.has_blocks(*blocks))


@pytest.mark.unit
@pytest.mark.input
def test_add_blocks_strict(calc: Calculator, blocks: tuple):
    """Test for `Input.add_blocks()` with `strict=True`. When `strict=True`, a `ValueError` should be raised
    if that BlockABC instance has already been added."""
    with pytest.raises(ValueError):
        calc.input.add_blocks(*blocks, strict=True)


@pytest.mark.unit
@pytest.mark.input
def test_add_blocks_overwrite(calc: Calculator):
    """Test for `Input.add_blocks()` with `overwritten=True`. When `overwritten=True`, the existing `BlockABC` instance
    should be overwritten if it exists."""
    calc.input.add_blocks(BlockMethod(d3s6=0.75), overwrite=True)

    assert calc.input.blocks["method"].d3s6 == 0.75


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "blocks,expected",
    [
        ((BlockEprnmr(),), (False,)),
        ((BlockEprnmr(), BlockMethod()), (False, False)),
    ],
)
def test_remove_block(calc: Calculator, blocks: tuple, expected: tuple):
    """Test for `Input.remove_blocks()`.
    Test for singular and multiple blocks."""
    calc.input.remove_blocks(*blocks)
    assert calc.input.has_blocks(*blocks) == expected


@pytest.mark.unit
@pytest.mark.input
def test_remove_blocks_strict(calc: Calculator, empty_test_block: BlockABC):
    """Test for `Input.remove_blocks()` with `strict = True`."""
    with pytest.raises(ValueError):
        calc.input.remove_blocks(empty_test_block, strict=True)


@pytest.mark.unit
@pytest.mark.input
def test_has_block_empty_calc(empty_calc: Calculator, empty_test_block: BlockABC):
    """Test for `Input.has_blocks()` when no blocks have been added."""
    calc = empty_calc
    assert calc.input.has_blocks(empty_test_block) == (False,)


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "blocks, expected",
    [
        ((BlockMethod(),), (True,)),
        ((BlockMethod(), BlockEprnmr()), (True, True)),
        ((BlockScf(),), (False,)),
    ],
)
def test_has_block(calc: Calculator, blocks: tuple, expected: tuple):
    """Test for `Input.has_blocks()` with different combinations of blocks and expected results"""
    assert calc.input.has_blocks(*blocks) == expected


@pytest.mark.unit
@pytest.mark.input
def test_get_block_empty(empty_calc: Calculator):
    """Test for `Input.get_block()` when no blocks have been added."""
    returned_block = empty_calc.input.get_blocks(BlockMethod)
    assert not returned_block


@pytest.mark.unit
@pytest.mark.input
def test_get_block(calc_with_test_block: Calculator, empty_test_block: BlockABC):
    """Test for `Input.get_blocks()`. Blocks are keyed by the name of the ORCA block."""
    type_instance = type(empty_test_block)
    assert calc_with_test_block.input.get_blocks(type_instance) == {"scf": empty_test_block}


@pytest.mark.unit
@pytest.mark.input
def test_get_blocks_create_missing(empty_calc: Calculator, empty_test_block: BlockABC):
    """Test for `Input.get_blocks()` with `create_missing=True`."""
    type_instance = type(empty_test_block)
    returned_blocks = empty_calc.input.get_blocks(type_instance, create_missing=True)
    assert "scf" in returned_blocks


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize("name", ["scf", "SCF", "%scf", "  % SCF  "])
def test_normalize_block_name(name: str):
    """Test that `BlockABC.normalize_name()` normalizes the spellings of an ORCA block name."""
    assert BlockABC.normalize_name(name) == "scf"


@pytest.mark.unit
@pytest.mark.input
def test_blocks_keyed_by_name(calc: Calculator):
    """Test that blocks are stored under the name of the ORCA block they model."""
    assert list(calc.input.blocks) == ["method", "eprnmr"]


@pytest.mark.unit
@pytest.mark.input
def test_get_block_by_name(calc_with_test_block: Calculator, empty_test_block: BlockABC):
    """Test that a block can be looked up by any spelling of its ORCA block name."""
    assert calc_with_test_block.input.get_blocks("  %SCF ") == {"scf": empty_test_block}


@pytest.mark.unit
@pytest.mark.input
def test_block_abc_is_abstract():
    """Test that the abstract `BlockABC` cannot be instantiated, as it models no ORCA block.
    `ABC` alone would not prevent it, since `BlockABC` defines no abstract method."""
    with pytest.raises(TypeError):
        BlockABC()


@pytest.mark.unit
@pytest.mark.input
def test_block_abc_class_rejected(calc: Calculator):
    """Test that the abstract `BlockABC` does not identify a block when passed as a class."""
    with pytest.raises(ValueError):
        calc.input.has_blocks(BlockABC)


@pytest.mark.unit
@pytest.mark.input
def test_block_without_name(empty_calc: Calculator):
    """Test that a subclass which defines no `_name` reports so instead of failing on a
    missing private attribute."""

    class BlockWithoutName(BlockABC):
        pass

    block = BlockWithoutName()

    with pytest.raises(AttributeError, match="does not define the name of an ORCA block"):
        block.name
    with pytest.raises(AttributeError, match="does not define the name of an ORCA block"):
        empty_calc.input.add_blocks(block)


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize("not_a_block", [dict, Element, 42, None, BlockScf])
def test_add_blocks_not_a_block(empty_calc: Calculator, not_a_block):
    """Test that `Input.add_blocks()` rejects anything but a block instance, block classes included."""
    with pytest.raises(TypeError):
        empty_calc.input.add_blocks(not_a_block)

    assert not empty_calc.input.blocks


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize("not_a_block", [dict, Element, 42, None])
def test_blocks_not_a_block(calc: Calculator, not_a_block):
    """Test that anything but a block, a block class or a block name raises a `TypeError`.
    Since every class is an instance of `type`, unrelated classes must be rejected as well."""
    with pytest.raises(TypeError):
        calc.input.has_blocks(not_a_block)
    with pytest.raises(TypeError):
        calc.input.remove_blocks(not_a_block)
    with pytest.raises(TypeError):
        calc.input.get_blocks(not_a_block)


@pytest.mark.unit
@pytest.mark.input
def test_clear_blocks(calc: Calculator):
    """Test for `Input.clear_blocks()`."""
    calc.input.clear_blocks()
    assert not calc.input.blocks


@pytest.mark.unit
@pytest.mark.input
def test_clear_blocks_strict(empty_calc: Calculator):
    """Test for `Input.clear_blocks()` with `strict=True`."""
    with pytest.raises(ValueError):
        empty_calc.input.clear_blocks(strict=True)


# ---------------------------------------------------------------------------
# `Block.__or__` (merging two `Block` instances directly)
# ---------------------------------------------------------------------------


@pytest.mark.unit
@pytest.mark.input
def test_block_or_combines_disjoint_fields():
    """Test for `Block.__or__()`: fields set on only one side are both present in the merge."""
    left = BlockScf(maxiter=100)
    right = BlockScf(convergence="tight")

    merged = left | right

    assert merged.maxiter == 100
    assert merged.convergence == "tight"


@pytest.mark.unit
@pytest.mark.input
def test_block_or_other_takes_precedence_on_conflict():
    """Test for `Block.__or__()`: when both sides set the same field, `other`'s value wins."""
    left = BlockScf(maxiter=100)
    right = BlockScf(maxiter=200)

    merged = left | right

    assert merged.maxiter == 200


@pytest.mark.unit
@pytest.mark.input
def test_block_or_preserves_self_field_left_unset_by_other():
    """Test for `Block.__or__()`: a field left unset (`None`) on `other` does not clobber the
    value already present on `self`."""
    left = BlockScf(maxiter=100)
    right = BlockScf(convergence="tight")

    merged = left | right

    assert merged.maxiter == 100
    assert left.maxiter == 100


@pytest.mark.unit
@pytest.mark.input
def test_block_or_returns_new_instance_without_mutating_operands():
    """Test for `Block.__or__()`: the result is a new `Block` instance of the same type; neither
    operand is mutated."""
    left = BlockScf(maxiter=100)
    right = BlockScf(convergence="tight")

    merged = left | right

    assert isinstance(merged, BlockScf)
    assert merged is not left
    assert merged is not right
    assert left.convergence is None
    assert right.maxiter is None


@pytest.mark.unit
@pytest.mark.input
def test_block_or_nested_block_field_is_replaced_wholesale():
    """Test for `Block.__or__()`: a nested `BaseModel` field (e.g. `nuclei`) set on both sides is
    replaced wholesale by `other`'s value rather than being merged field-by-field."""
    left = BlockEprnmr(
        gtensor=1,
        nuclei=Nuclei(atom=Element.HYDROGEN, flags=NucleiFlag(adip=True, aiso=True)),
    )
    right = BlockEprnmr(nuclei=Nuclei(atom=Element.CARBON, flags=NucleiFlag(aorb=True)))

    merged = left | right

    assert merged.nuclei == right.nuclei
    assert merged.gtensor == 1  # preserved from `left`, untouched by `right`


@pytest.mark.unit
@pytest.mark.input
def test_block_or_combines_arbitrary_options():
    """Test for `Block.__or__()`: arbitrary options added via `add_option()` live on a private,
    non-model attribute, but are still carried over into the merge from both sides."""
    left = BlockScf(maxiter=100)
    left.add_option("foo", "bar")
    right = BlockScf(convergence="tight")
    right.add_option("baz", "qux")

    merged = left | right

    assert merged.get_option("foo") == "bar"
    assert merged.get_option("baz") == "qux"


@pytest.mark.unit
@pytest.mark.input
def test_block_or_other_option_takes_precedence_on_conflict():
    """Test for `Block.__or__()`: when both sides set the same arbitrary option, `other`'s value
    wins, just as it does for fields."""
    left = BlockScf()
    left.add_option("foo", "bar")
    right = BlockScf()
    right.add_option("foo", "qux")

    merged = left | right

    assert merged.get_option("foo") == "qux"


@pytest.mark.unit
@pytest.mark.input
def test_block_or_does_not_mutate_operand_options():
    """Test for `Block.__or__()`: the merged options are held by a dictionary of their own, so
    adding an option to the merged block does not leak back into either operand."""
    left = BlockScf()
    left.add_option("foo", "bar")
    right = BlockScf()

    merged = left | right
    merged.add_option("baz", "qux")

    assert not left.has_option("baz")
    assert not right.has_option("baz")


@pytest.mark.unit
@pytest.mark.input
def test_block_or_other_default_overrides_self_explicit_value():
    """Test for `Block.__or__()`: `aftercoord` has a non-`None` default (`False`), so it is always
    included by `model_dump(exclude_none=True)`. As a result, `other`'s default silently overrides
    an explicit value set on `self`, even though `other` never touched it."""
    left = BlockScf(maxiter=100, aftercoord=True)
    right = BlockScf(convergence="tight")  # aftercoord left at its default (False)

    merged = left | right

    assert merged.aftercoord is False


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "left,right",
    [
        (BlockScf(maxiter=100), BlockMethod(d3s6=0.64)),
        (Block(name="arbit"), Block(name="other_arbit")),
        (BlockScf(maxiter=100), Block(name="arbit")),
    ],
    ids=["two_implemented", "two_arbitrary", "implemented_and_arbitrary"],
)
def test_block_or_rejects_blocks_of_different_names(left: BlockABC, right: BlockABC):
    """Test for `Block.__or__()`: merging blocks that model different ORCA blocks raises a
    `ValueError`, as the merged block could only carry one of the two names."""
    with pytest.raises(ValueError):
        left | right


@pytest.mark.unit
@pytest.mark.input
def test_block_or_rejects_non_block():
    """Test for `Block.__or__()`: merging with something that is not a block at all is not
    implemented, so Python raises a `TypeError` for the unsupported operand."""
    with pytest.raises(TypeError):
        BlockScf(maxiter=100) | "scf"


# ---------------------------------------------------------------------------
# `Block.__or__` (merging two arbitrary blocks, which are named at runtime)
# ---------------------------------------------------------------------------


@pytest.mark.unit
@pytest.mark.input
def test_arbitrary_block_or_combines_options_of_both_sides():
    """Test for `Block.__or__()` on arbitrary blocks: an arbitrary block keeps everything it holds
    in arbitrary options, so merging two of them combines those options."""
    left = Block(name="arbit", values={"first": "1"})
    right = Block(name="arbit", values={"second": "2"})

    merged = left | right

    assert merged.get_option("first") == "1"
    assert merged.get_option("second") == "2"


@pytest.mark.unit
@pytest.mark.input
def test_arbitrary_block_or_result_is_writable_to_orca_input():
    """Test for `Block.__or__()` on arbitrary blocks: the merged block still formats itself for the
    ORCA input, carrying the options of both sides under the shared block name."""
    left = Block(name="arbit", values={"first": "1"})
    right = Block(name="arbit", values={"second": "2"})

    merged = left | right

    assert merged.format_orca() == "%arbit\n    first 1\n    second 2\nend"


@pytest.mark.unit
@pytest.mark.input
def test_add_blocks_merges_existing_arbitrary_block(empty_calc: Calculator):
    """Test for `Input.add_blocks()`: an arbitrary block added twice under the same name is merged
    like any implemented block, combining the options of both."""
    empty_calc.input.add_blocks(Block(name="arbit", values={"first": "1"}))
    empty_calc.input.add_blocks(Block(name="arbit", values={"second": "2"}))

    assert len(empty_calc.input.blocks) == 1
    merged = empty_calc.input.get_block("arbit")
    assert merged.get_option("first") == "1"
    assert merged.get_option("second") == "2"


# ---------------------------------------------------------------------------
# `Input.add_blocks()` merge-on-add default behavior
# ---------------------------------------------------------------------------


@pytest.mark.unit
@pytest.mark.input
def test_add_blocks_merges_existing_block_by_default(calc: Calculator):
    """Test for `Input.add_blocks()`: adding a block of a type that is already present, without
    `strict` or `overwrite`, merges it into the existing block instead of replacing it wholesale."""
    calc.input.add_blocks(BlockMethod(d3s6=0.75))

    merged = calc.input.get_block("method")
    assert merged.d3s6 == 0.75  # new value takes precedence
    assert merged.d3a1 == 0.3065  # preserved from the previously-added block
    assert merged.d3s8 == 0.9147
    assert merged.d3a2 == 5.0570


@pytest.mark.unit
@pytest.mark.input
def test_add_blocks_merge_combines_multiple_new_blocks_of_same_type(empty_calc: Calculator):
    """Test for `Input.add_blocks()`: passing several blocks of the same type in a single call
    merges them sequentially, even when none was previously present."""
    empty_calc.input.add_blocks(BlockMethod(d3s6=0.64), BlockMethod(d3a1=0.3065))

    assert len(empty_calc.input.blocks) == 1
    merged = empty_calc.input.get_block("method")
    assert merged.d3s6 == 0.64
    assert merged.d3a1 == 0.3065


@pytest.mark.unit
@pytest.mark.input
def test_add_blocks_merge_produces_object_distinct_from_both_inputs(empty_calc: Calculator):
    """Test for `Input.add_blocks()`: the stored, merged block is a new instance rather than
    either of the two blocks that were merged."""
    first = BlockMethod(d3s6=0.64)
    second = BlockMethod(d3a1=0.3065)
    empty_calc.input.add_blocks(first, second)

    merged = empty_calc.input.get_block("method")
    assert merged is not first
    assert merged is not second


@pytest.mark.unit
@pytest.mark.input
def test_add_blocks_merge_does_not_mutate_previously_stored_block(calc: Calculator):
    """Test for `Input.add_blocks()`: merging on add replaces the stored block with a new
    instance; the block object that was stored before does not get its fields mutated in place."""
    previously_stored = calc.input.get_block("method")

    calc.input.add_blocks(BlockMethod(d3s6=0.75))

    assert previously_stored.d3s6 == 0.64
    assert calc.input.blocks["method"] is not previously_stored


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "scan",
    [
        Scan(mode="B", atom1=0, atom2=1, valuelist=[1, 2, 3]),
        "B 0 1 [1.0 2.0 3.0]",
    ],
)
def test_scan_valuelist_format(scan: Scan | str):
    """Test for `Scan`: a valuelist is written space-separated and terminated with `end`."""
    assert "scan b 0 1 [1.0 2.0 3.0] end\n" in BlockGeom(scan=scan).format_orca()


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize("scan", ["B 0 1 = 1.0, 2.0, 3.5", "B 0 1 [1.0, 2.0]", "B 0 1 = 1, 2, 3 x"])
def test_scan_from_string_rejects_invalid(scan: str):
    """Test for `Scan.from_string()`: malformed or trailing input is rejected, not truncated."""
    with pytest.raises(ValueError, match="Invalid scan string"):
        BlockGeom(scan=scan)


@pytest.mark.unit
@pytest.mark.input
def test_newbasis_shells_format():
    """Test for `NewBasis`: explicit shells are written in ORCA's basis set syntax and order."""
    block = BlockBasis(
        addgto=NewBasis(
            element=Element.BISMUTH,
            shells=[
                BasisShell(angmom="g", primitives=[(0.4203, 1.0)]),
                BasisShell(angmom="s", primitives=[(10.0, 0.25), (1.5, 0.75)]),
            ],
        )
    )

    assert block.format_orca() == (
        "%basis\n"
        "    addgto Bi\n"
        "      G 1\n"
        "        1 0.4203 1.0\n"
        "      S 2\n"
        "        1 10.0 0.25\n"
        "        2 1.5 0.75\n"
        "    end\n"
        "end"
    )


@pytest.mark.unit
@pytest.mark.input
def test_newbasis_keyword_format():
    """Test for `NewBasis`: a basis set keyword is still written as quoted name."""
    block = BlockBasis(newgto=NewBasis(element=Element.OXYGEN, basis=BasisSet.MA_DEF2_SVP))

    assert block.format_orca() == '%basis\n    newgto O "ma-def2-svp" end\nend'


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "kwargs",
    [
        {},
        {"basis": BasisSet.DEF2_SVP, "shells": [BasisShell(angmom="g", primitives=[(1.0, 1.0)])]},
        {"shells": []},
    ],
)
def test_newbasis_requires_basis_or_shells(kwargs: dict):
    """Test for `NewBasis`: exactly one of `basis` and non-empty `shells` must be given."""
    with pytest.raises(ValueError):
        NewBasis(element=Element.BISMUTH, **kwargs)


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "primitives",
    [
        [],
        [(-1.0, 1.0)],
        [(0.0, 1.0)],
        [(float("nan"), 1.0)],
        [(float("inf"), 1.0)],
        [(1.0, float("nan"))],
        [(1.0, float("inf"))],
    ],
)
def test_basisshell_rejects_invalid_primitives(primitives: list):
    """Test for `BasisShell`: primitives need a positive, finite exponent and a finite coefficient."""
    with pytest.raises(ValueError):
        BasisShell(angmom="s", primitives=primitives)


@pytest.mark.unit
@pytest.mark.input
def test_newbasis_validates_assignment():
    """Test for `NewBasis`: shells assigned next to a basis set keyword are rejected."""
    newbasis = NewBasis(element=Element.OXYGEN, basis=BasisSet.DEF2_SVP)

    with pytest.raises(ValidationError):
        newbasis.shells = [BasisShell(angmom="s", primitives=[(0.1, 1.0)])]


@pytest.mark.unit
@pytest.mark.input
def test_newbasis_rejects_shells_emptied_in_place():
    """Test for `NewBasis`: shells removed from the list after creation are not written as empty."""
    newbasis = NewBasis(
        element=Element.OXYGEN, shells=[BasisShell(angmom="s", primitives=[(0.1, 1.0)])]
    )
    assert newbasis.shells is not None
    newbasis.shells.clear()

    with pytest.raises(ValueError, match="must not be empty"):
        BlockBasis(addgto=newbasis).format_orca()


@pytest.mark.unit
@pytest.mark.input
def test_newecp_rejects_shells():
    """Test for `BlockBasis.newecp`: ECPs cannot be given as basis set shells, also if assigned later."""
    shells = [BasisShell(angmom="g", primitives=[(1.0, 1.0)])]
    block = BlockBasis()

    with pytest.raises(ValueError, match="newecp"):
        block.newecp = NewBasis(element=Element.BISMUTH, shells=shells)
    with pytest.raises(ValueError, match="newecp"):
        BlockBasis(newecp=NewBasis(element=Element.BISMUTH, shells=shells))


@pytest.mark.unit
@pytest.mark.input
def test_basisshell_accepts_uppercase_angmom():
    """Test for `BasisShell`: the angular momentum may be given in uppercase, as ORCA prints it."""
    shell = BasisShell(angmom="G", primitives=[(0.4203, 1.0)])

    assert shell.angmom == "g"
    assert str(shell) == "G 1\n  1 0.4203 1.0"


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize("angmom", ["i", "k", "l", "m", "n"])
def test_basisshell_accepts_high_angmom(angmom: str):
    """Test for `BasisShell`: ORCA supports shells up to l = 10 (n), skipping the letter j."""
    shell = BasisShell(angmom=angmom, primitives=[(1.0, 1.0)])

    assert str(shell).startswith(f"{angmom.upper()} 1")


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize("angmom", ["j", "o"])
def test_basisshell_rejects_unsupported_angmom(angmom: str):
    """Test for `BasisShell`: ORCA has no j shell and supports no shells above l = 10."""
    with pytest.raises(ValueError):
        BasisShell(angmom=angmom, primitives=[(1.0, 1.0)])


# ---------------------------------------------------------------------------
# `Rotate` (formatting of `BlockScf.rotate`)
# ---------------------------------------------------------------------------


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "rotate, expected",
    [
        ([19, 20], "rotate {19, 20} end\n"),
        ([19, 20, 90.0], "rotate {19, 20, 90.0} end\n"),
        ([[251, 253], [252, 255], [263, 267]], "rotate {251, 253} {252, 255} {263, 267} end\n"),
        ([[251, 253], [252, 255, 45.0]], "rotate {251, 253} {252, 255, 45.0} end\n"),
    ],
)
def test_rotate_format(rotate: list, expected: str):
    """Test for `Rotate`: one or several rotations are written inside a single `rotate ... end`."""
    assert expected in BlockScf(rotate=rotate).format_orca()


@pytest.mark.unit
@pytest.mark.input
def test_rotate_rejects_invalid():
    """Test for `Rotate`: each rotation is validated, also when several are given."""
    with pytest.raises(ValidationError, match="Third element must be a float"):
        BlockScf(rotate=[[251, 253], [252, 255, 90]])


# ---------------------------------------------------------------------------
# Case-insensitive `Literal` options
# ---------------------------------------------------------------------------


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "block_cls, field, value, expected",
    [
        (BlockScf, "scfmode", "Direct", "direct"),
        (BlockScf, "convergence", "VERYTIGHT", "verytight"),
        (BlockGoat, "gfnuphill", "XTB2", "xtb2"),
        (BlockIce, "icetype", "CSFs", "csfs"),
        (BlockQmmm, "forcefieldinput", "Amber", "amber"),
        (BlockAutoCI, "citype", "CCSD(T)", "ccsd(t)"),
    ],
)
def test_literal_case_insensitive(block_cls: type, field: str, value: str, expected: str):
    """Test for `BlockABC`: a `Literal` option accepts any casing and stores it in lowercase."""
    assert getattr(block_cls(**{field: value}), field) == expected


@pytest.mark.unit
@pytest.mark.input
def test_literal_case_insensitive_sub_blocks():
    """Test for the sub-block models: their `Literal` fields accept any casing, too."""
    assert Trah(precond="Full").precond == "full"
    nuclei = Nuclei(mode="ALL", atom=Element.HYDROGEN, flags=NucleiFlag(aiso=True))
    assert nuclei.mode == "all"
    constraint = Constraint(mode="B", atom1=0, atom2=1)
    assert constraint.mode == "b"
    assert str(constraint) == "{ b 0 1 c }"
    assert Constraint.from_string("{ B 0 1 C }") == constraint
    newblock = MrciNewBlock(mult=1, excitations="CISD", flags={"IJSS": False})
    assert newblock.excitations == "cisd"
    assert newblock.flags == {"ijss": False}


@pytest.mark.unit
@pytest.mark.input
def test_literal_case_insensitive_rejects_unknown():
    """Test for `BlockABC`: a string that matches no `Literal` value is still rejected."""
    with pytest.raises(ValidationError):
        BlockScf(scfmode="semi-direct")


@pytest.mark.unit
@pytest.mark.input
def test_literal_case_insensitive_on_assignment():
    """Test for `BlockABC` and the sub-block models: an assigned `Literal` option is lowercased."""
    block = BlockAutoCI()
    block.citype = "CCSD"
    assert block.citype == "ccsd"
    assert "citype ccsd\n" in block.format_orca()
    constraint = Constraint(mode="b", atom1=0, atom2=1)
    constraint.mode = "B"
    assert constraint.mode == "b"


@pytest.mark.unit
@pytest.mark.input
def test_assignment_is_validated():
    """Test for `BlockABC` and the sub-block models: an invalid assigned value is rejected."""
    block = BlockScf()
    with pytest.raises(ValidationError):
        block.scfmode = "semi-direct"
    assert block.scfmode is None
    with pytest.raises(ValidationError):
        Trah().precond = "partial"


@pytest.mark.unit
@pytest.mark.input
def test_literal_list_case_insensitive():
    """Test for `CaseInsensitiveLiteralModel`: the items of a list of `Literal`s accept any casing."""
    fragproc = FragProc(flags=["Extend", "WATER"])
    assert fragproc.flags == ["extend", "water"]
    fragproc.flags = ["DelWater"]
    assert fragproc.flags == ["delwater"]
    assert FragProc.from_string("Extend, Water").flags == ["extend", "water"]


@pytest.mark.unit
@pytest.mark.input
def test_scf_sub_block_from_dict_is_validated():
    """Test for the SCF sub-blocks: options given as dict are lowercased and validated."""
    assert BlockScf(trah={"precond": "Full"}).trah.precond == "full"
    with pytest.raises(ValidationError):
        BlockScf(trah={"precond": "bogus"})


@pytest.mark.unit
@pytest.mark.input
def test_geom_coordinate_can_be_edited_stepwise():
    """
    Test for the `BlockGeom` coordinate models: their mode and atoms depend on each other, so
    assigned values are not validated, which allows invalid intermediate states.
    """
    constraint = Constraint(mode="b", atom1=0, atom2=1)
    constraint.atom2 = None
    constraint.mode = "C"
    assert str(constraint) == "{ c 0 c }"


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "exchange, correlation",
    [("x_becke", "gga_c_p86"), ("gga_x_b88", "lda_c_pz"), ("hyb_gga_x_cam_s12g", "mgga_c_bc95")],
)
def test_block_method_libxc_components(exchange: str, correlation: str):
    """Test for `BlockMethod`: LibXC exchange and correlation components are accepted and written."""
    block = BlockMethod(method="dft", exchange=exchange, correlation=correlation)
    assert f"exchange {exchange}\n" in block.format_orca()
    assert f"correlation {correlation}\n" in block.format_orca()


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "field, value", [("exchange", "gga_c_p86"), ("correlation", "gga_xc_b97_d")]
)
def test_block_method_rejects_wrong_libxc_component(field: str, value: str):
    """Test for `BlockMethod`: a LibXC component of the wrong kind is rejected."""
    with pytest.raises(ValidationError):
        BlockMethod(**{field: value})


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "coreorb, lines",
    [
        ({0: [0, 3]}, ["    coreorb[0]=0,3\n"]),
        ({0: 2}, ["    coreorb[0]=2\n"]),
        ({0: [0, 1], 1: [0, 1]}, ["    coreorb[0]=0,1\n", "    coreorb[1]=0,1\n"]),
    ],
)
def test_mdci_coreorb_format(coreorb: dict[int, int | list[int]], lines: list[str]):
    """Test for `IndexedNumList`: `CoreOrb` is written as one `CoreOrb[index]=values` line per spin."""
    formatted = BlockMdci(docore=True, coreorb=coreorb).format_orca()
    assert "".join(lines) in formatted


@pytest.mark.unit
@pytest.mark.input
def test_cis_orbwin_xasloc_format():
    """Test that `OrbWin` and `XASLoc` are written as one `name[index]=values` line per spin."""
    formatted = BlockCis(
        orbwin={0: [1, 1, -1, -1], 1: [1, 1, -1, -1]}, xasloc={0: [1, 4]}
    ).format_orca()
    assert "    orbwin[0]=1,1,-1,-1\n    orbwin[1]=1,1,-1,-1\n" in formatted
    assert "    xasloc[0]=1,4\n" in formatted


@pytest.mark.unit
@pytest.mark.input
def test_casscf_weights_format():
    """Test that the CASSCF root `Weights` are written as one `weights[n]=values` line per block."""
    formatted = BlockCasscf(weights={0: [0.5, 0.2, 0.2, 0.2], 1: [0.7, 0.3]}).format_orca()
    assert "    weights[0]=0.5,0.2,0.2,0.2\n    weights[1]=0.7,0.3\n" in formatted


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "field",
    [
        "normalpnofraginter",
        "tightpnofraginter",
        "loosepnofraginter",
        "hffragmentinteraction",
        "hffraginter",
        "mp2fraginter",
        "covalent",
    ],
)
def test_mdci_fragment_pairs_format(field: str):
    """Test that the `%mdci` pair options are written as pairs, including `*` wildcards."""
    formatted = BlockMdci(**{field: [(1, 1), (2, "*")]}).format_orca()
    assert f"    {field} {{1 1}} {{2 *}}\n" in formatted


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "model_cls, field",
    [
        (BlockDocker, "bias"),
        (BlockDocker, "gridcenteratoms"),
        (BlockFrag, "definition"),
        (BlockFrag, "ghostfrags"),
        (BlockFreq, "hybrid_hess"),
        (BlockFreq, "partial_hess"),
        (BlockGeom, "bias"),
        (BlockGeom, "hybrid_hess"),
        (BlockGeom, "activeatoms"),
        (BlockGeom, "ts_active_atoms"),
        (BlockGeom, "ts_active_atoms2"),
        (BlockGeom, "constraints"),
        (BlockGeom, "scan"),
        (BlockGeom, "ts_mode"),
        (BlockGeom, "modify_internal"),
        (BlockGeom, "connectfragments"),
        (BlockGeom, "constrainfragments"),
        (BlockGeom, "rigidfrags"),
        (BlockGeom, "relaxfrags"),
        (BlockGeom, "relaxhfrags"),
        (BlockGeom, "ghostfrags"),
        (BlockGeom, "fixfrags"),
        (BlockGoat, "uphillatoms"),
        (BlockGoat, "topobreak"),
        (BlockGoat, "reactiveatoms"),
        (BlockIrc, "monitor_internals"),
        (BlockMethod, "extparamx"),
        (BlockMethod, "extparamc"),
        (BlockMethod, "extparamxc"),
        (BlockNeb, "monitor_internals"),
        (Stab, "orbwin"),
        (Stab, "ewin"),
    ],
)
def test_option_accepts_none(model_cls: type, field: str):
    """Test that an option with a converting validator can be set to None and is then omitted."""
    unset = model_cls()
    expected = unset.format_orca() if isinstance(unset, BlockABC) else str(unset)

    constructed = model_cls(**{field: None})
    assigned = model_cls()
    setattr(assigned, field, None)

    for model in (constructed, assigned):
        assert getattr(model, field) is None
        formatted = model.format_orca() if isinstance(model, BlockABC) else str(model)
        assert formatted == expected


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "atoms",
    [
        {"mode": "a", "atom1": 0, "atom2": 1},
        {"mode": "d", "atom1": 0, "atom2": 1, "atom3": 2},
    ],
)
def test_constraint_rejects_missing_atoms(atoms):
    """Test that angle and dihedral constraints need all their atoms, also if one index is 0."""
    with pytest.raises(ValidationError):
        Constraint(**atoms)


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "string, expected",
    [
        ("{ C 1 C }", "{ c 1 c }"),
        ("{ B 0 1 1.5 C }", "{ b 0 1 1.5 c }"),
        ("{ D 0 1 2 3 C }", "{ d 0 1 2 3 c }"),
    ],
)
def test_constraint_from_string(string, expected):
    """Test that constraints of all modes, including Cartesian ones, are read from strings."""
    assert str(Constraint.from_string(string)) == expected


@pytest.mark.unit
@pytest.mark.input
def test_tsmode_accepts_mode_zero():
    """Test that the TS mode can follow the first Hessian mode, which has index 0."""
    assert str(TSMode(mode="m", x=0)) == "{ m 0 }"
    with pytest.raises(ValidationError):
        TSMode(mode="m")
