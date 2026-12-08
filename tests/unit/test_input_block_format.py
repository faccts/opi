import pytest
from pydantic import ValidationError

from opi.input.blocks import (
    AtomRadii,
    Bias,
    Biases,
    BlockBasis,
    BlockCasscf,
    BlockCpcm,
    BlockDocker,
    BlockEprnmr,
    BlockFrag,
    BlockGeom,
    BlockLft,
    BlockMecp,
    BlockMethod,
    BlockMrci,
    BlockNdoparas,
    BlockNeb,
    BlockOutput,
    BlockPlots,
    BlockScf,
    CasscfRefs,
    FragBasis,
    FragConstraint,
    LftFunctions,
    LftParameters,
    MrciNewBlock,
    MrciRefs,
    PlotCommand,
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
        pytest.param(
            BlockGeom(
                bias=Biases(biases=[Bias(atom1=0, atom2=1, rmin=1.5), Bias(atom1=1, atom2=2)])
            ),
            "%geom\n    bias\n      { B 0 1 1.5 }\n    end\n    bias\n      { B 1 2 }\n    end\nend",
            id="geom-bias",
        ),
        pytest.param(
            BlockDocker(bias=Biases(biases=[Bias(atom1=0, atom2=1)])),
            "%docker\n    bias\n      { B 0 1 }\n    end\nend",
            id="docker-bias",
        ),
        pytest.param(
            BlockCasscf(nel=2, refs=CasscfRefs(entries=["{2 0}", "{1 1}"])),
            "%casscf\n    nel 2\n    refs\n      {2 0}\n      {1 1}\n    end\nend",
            id="casscf-refs",
        ),
        pytest.param(
            BlockLft(
                parameters=LftParameters(f2pp=0.5, custom={"DOh": 1.2}),
                functions=LftFunctions(elements=[(1, 1, 0.5), (1, 2, "{DOh}")]),
            ),
            "%lft\n    parameters\n      f2pp = 0.5\n      DOh = 1.2\n    end\n"
            '    functions\n      1 1 "0.5"\n      1 2 "{DOh}"\n    end\nend',
            id="lft",
        ),
        pytest.param(
            BlockMrci(
                newblock=[
                    MrciNewBlock(
                        mult=1,
                        irrep=0,
                        nroots=2,
                        excitations="cisd",
                        flags={"ss": True},
                        refs=MrciRefs(cas=(2, 2)),
                    ),
                    MrciNewBlock(mult=3),
                ]
            ),
            "%mrci\n    newblock 1 0\n      nroots 2\n      excitations cisd\n      flags[ss] 1\n"
            "      refs cas(2,2) end\n    end\n    newblock 3 *\n    end\nend",
            id="mrci-newblock",
        ),
        pytest.param(
            BlockMethod(adftxalpha={1: 0.7, 6: 0.8}, newncore={"Bi": 68, "Pb": 60}),
            "%method\n    newncore Bi 68 end\n    newncore Pb 60 end\n"
            "    adftxalpha [1] 0.7\n    adftxalpha [6] 0.8\nend",
            id="method-element-arrays",
        ),
        pytest.param(
            BlockNdoparas(p={(1, 1): 0.5, (6, 2): 1.0}, intfa={"ss_sigma": 1.0}),
            "%ndoparas\n    p[1,1] 0.5\n    p[6,2] 1.0\n    intfa[SS_SIGMA] 1.0\nend",
            id="ndoparas",
        ),
        pytest.param(
            BlockOutput(print={"p_mos": 1, "p_basis": 2}),
            "%output\n    print[ p_mos ] 1\n    print[ p_basis ] 2\nend",
            id="output-print",
        ),
        pytest.param(
            BlockMecp(casscf_weights=[[0.5, 0.5], [1.0]]),
            "%mecp\n    casscf_weights[0] = 0.5,0.5\n    casscf_weights[1] = 1.0\nend",
            id="mecp-casscf_weights",
        ),
        pytest.param(
            BlockPlots(
                commands=[
                    PlotCommand(type="mo", file="a.cube", orbital=0, operator=0),
                    PlotCommand(type="eldens", file="b.cube"),
                ]
            ),
            '%plots\n    MO("a.cube",0,0);\n    ELDENS("b.cube");\nend',
            id="plots-commands",
        ),
        pytest.param(
            BlockScf(rohf_norb=[1, 2], rohf_nel=[2, 1]),
            "%scf\n    rohf_norb[1] 1,2\n    rohf_nel[1] 2,1\nend",
            id="scf-rohf",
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


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize("index", [0, 500])
def test_cpcm_atom_radii_atom_index(index: int):
    """Test that `AtomRadii` takes any atom index counting from 0."""
    assert str(AtomRadii(n=index, radius=2.1)) == f"AtomRadii({index}, 2.1)"


@pytest.mark.unit
@pytest.mark.input
def test_cpcm_atom_radii_rejects_negative_index():
    """Test that `AtomRadii` rejects a negative atom index."""
    with pytest.raises(ValidationError):
        AtomRadii(n=-1, radius=2.1)
