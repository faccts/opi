import pytest
from pydantic import ValidationError

from opi.input.blocks import (
    AtomRadii,
    BlockBasis,
    BlockCpcm,
    BlockEprnmr,
    BlockFrag,
    BlockGeom,
    BlockMethod,
    BlockNeb,
    FragBasis,
    FragConstraint,
    Radius,
)
from opi.input.simple_keywords import BasisSet

"""
This module contains tests for the exact text that `BlockABC.format_orca()` writes for options
whose value spans several lines: nested sub-blocks closed by `end`, and options repeated on
several lines.
"""


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "block, expected",
    [
        pytest.param(
            BlockGeom(constraints=["{B 0 1 C}", "{A 0 1 2 C}"]),
            "%geom\n    constraints\n      { b 0 1 c }\n      { a 0 1 2 c }\n    end\nend",
            id="geom-constraints",
        ),
        pytest.param(
            BlockGeom(modify_internal=["{B 0 1 A}", "{D 0 1 2 3 R}"]),
            "%geom\n    modify_internal\n      { b 0 1 a }\n      { d 0 1 2 3 r }\n    end\nend",
            id="geom-modify_internal",
        ),
        pytest.param(
            BlockGeom(connectfragments=["{1 2 C 0 3}", "{1 3 O}"]),
            "%geom\n    connectfragments\n      { 1 2 c 0 3 }\n      { 1 3 o }\n    end\nend",
            id="geom-connectfragments",
        ),
        pytest.param(
            BlockGeom(frags=["1 {0:2}", "2 {3 4}"]),
            "%geom\n    frags\n      1 { 0:2 } end\n      2 { 3 4 } end\nend",
            id="geom-frags",
        ),
        pytest.param(
            BlockNeb(monitor_internals=["{B 1 2}", "{A 1 2 3}"]),
            "%neb\n    monitor_internals\n      { b 1 2 }\n      { a 1 2 3 }\n    end\nend",
            id="neb-monitor_internals",
        ),
        pytest.param(
            BlockFrag(definition=["1 {0:2}", "2 {3 4}"]),
            "%frag\n    definition\n      1 { 0:2 } end\n      2 { 3 4 } end\n    end\nend",
            id="frag-definition",
        ),
        pytest.param(
            BlockEprnmr(nmrspecequiv="1 {0 1}, 2 {2 3 4}"),
            "%eprnmr\n    nmrspecequiv\n      1 { 0 1 } end\n      2 { 2 3 4 } end\n    end\nend",
            id="eprnmr-nmrspecequiv",
        ),
        pytest.param(
            BlockMethod(extparamx={"_bt": 0.00444, "_alpha": 19.823391}),
            '%method\n    extparamx "_bt" 0.00444\n    extparamx "_alpha" 19.823391\nend',
            id="method-extparamx",
        ),
        pytest.param(
            BlockBasis(fragbasis=FragBasis(frag={1: BasisSet.DEF2_TZVP, 2: BasisSet.DEF2_QZVP})),
            '%basis\n    fragbasis 1 "def2-tzvp"\n    fragbasis 2 "def2-qzvp"\nend',
            id="basis-fragbasis",
        ),
        pytest.param(
            BlockCpcm(
                epsilon=80.0,
                radius=Radius(n=1, value=1.2),
                atomradii=AtomRadii(n=2, radius=1.5),
                solvent="WATER",
            ),
            '%cpcm\n    epsilon 80.0\n    radius[1] 1.2\n    AtomRadii(2, 1.5)\n    solvent "water"\nend',
            id="cpcm",
        ),
    ],
)
def test_multi_line_option_format(block, expected):
    """Test for `BlockABC.format_orca()`: the exact text of options that span several lines."""
    assert block.format_orca() == expected


@pytest.mark.unit
@pytest.mark.input
def test_frag_constraint_atom_pair():
    """Test for `FragConstraint`: the connecting atoms are given as a pair or not at all."""
    assert str(FragConstraint(fragment1=1, fragment2=2, action="C")) == "{ 1 2 c }"
    assert str(FragConstraint.from_string("{1 2 O 4 9}")) == "{ 1 2 o 4 9 }"
    with pytest.raises(ValidationError, match="atom1"):
        FragConstraint(fragment1=1, fragment2=2, action="c", atom1=0)


@pytest.mark.unit
@pytest.mark.input
def test_frag_constraint_can_be_edited_stepwise():
    """
    Test for `FragConstraint`: its two atoms depend on each other, so assigned values are not
    validated, which allows setting them one after the other.
    """
    constraint = FragConstraint(fragment1=1, fragment2=2, action="c")
    constraint.atom1 = 0
    constraint.atom2 = 3
    constraint.action = "O"
    assert str(constraint) == "{ 1 2 o 0 3 }"
