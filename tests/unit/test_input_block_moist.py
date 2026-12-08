import pytest
from pydantic import ValidationError

from opi.input.blocks import (
    BlockMoist,
    MoistDrop,
    MoistLpb,
    MoistModel,
    MoistNonlocal,
    MoistPcm,
    MoistSolvent,
)
from opi.input.simple_keywords import Moist, PressureModel, SolvationModel, Solvent

"""
Tests for the MOIST input: the `%moist` block and the MOIST and pressure-model simple keywords.
The expected texts follow inputs that ORCA accepted.
"""


@pytest.mark.unit
@pytest.mark.input
def test_moist_block_format():
    """Options, element and atom radii, and sub-blocks written with a leading `%`."""
    block = BlockMoist(
        cavity="svdw",
        radius={8: 1.9, 1: 1.2},
        atomradii={0: 2.1},
        pcmtype="iefpcm",
        do_iefpcm=True,
        do_cpcm=False,
        epsilon=78.36,
        do_pv=True,
        pressure=1.5,
        solvent=MoistSolvent(name=Solvent.WATER, epsilon=78.36, refrac=1.333),
        drop=MoistDrop(wleb_prune=2, all_properties=False, isodensity_backend="orca"),
        pcm=MoistPcm(storage="matrix_free"),
        iefpcm=MoistModel(epsilon=80.0),
        lpb=MoistLpb(ionic_strength=0.15, kappa=0.127),
    )
    assert block.format_orca() == (
        "%moist\n"
        "    cavity svdw\n"
        "    radius[8] 1.9\n"
        "    radius[1] 1.2\n"
        "    atomradii(0,2.1)\n"
        "    pcmtype iefpcm\n"
        "    do_cpcm false\n"
        "    do_iefpcm true\n"
        "    epsilon 78.36\n"
        "    do_pv true\n"
        "    pressure 1.5\n"
        "    %solvent\n"
        '      name "water"\n'
        "      epsilon 78.36\n"
        "      refrac 1.333\n"
        "    end\n"
        "    %drop\n"
        "      wleb_prune 2\n"
        "      all_properties false\n"
        "      isodensity_backend orca\n"
        "    end\n"
        "    %pcm\n"
        "      storage matrix_free\n"
        "    end\n"
        "    %iefpcm\n"
        "      epsilon 80.0\n"
        "    end\n"
        "    %lpb\n"
        "      ionic_strength 0.15\n"
        "      kappa 0.127\n"
        "    end\n"
        "end"
    )


@pytest.mark.unit
@pytest.mark.input
def test_moist_block_empty():
    assert BlockMoist().format_orca() == "%moist\nend"


@pytest.mark.unit
@pytest.mark.input
def test_moist_nonlocal_written_by_orca_names():
    """`nonlocal` and `lambda` are Python keywords: set them by field name or by ORCA name."""
    by_field = BlockMoist(nonlocal_=MoistNonlocal(lambda_=20.0, eps_inf=1.78))
    by_alias = BlockMoist.model_validate({"nonlocal": {"lambda": 20.0, "eps_inf": 1.78}})
    expected = "%moist\n    %nonlocal\n      lambda 20.0\n      eps_inf 1.78\n    end\nend"
    assert by_field.format_orca() == expected
    assert by_alias.format_orca() == expected


@pytest.mark.unit
@pytest.mark.input
def test_moist_solvent_name_as_string():
    block = BlockMoist(solvent=MoistSolvent(name="Conductor"))
    assert block.format_orca() == '%moist\n    %solvent\n      name "conductor"\n    end\nend'


@pytest.mark.unit
@pytest.mark.input
def test_moist_literal_case_insensitive():
    block = BlockMoist(cavity="ISODENSITY", pcmtype="DPCM_Original")
    assert block.cavity == "isodensity"
    assert block.pcmtype == "dpcm_original"


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "data",
    [
        {"cavity": "gepol"},
        {"radius": {0: 1.9}},
        {"radius": {8: -1.0}},
        {"atomradii": {-1: 2.0}},
        {"drop": {"wleb_prune": 6}},
        {"drop": {"proj_level": 4}},
        {"pcm": {"solver": "direct"}},
    ],
)
def test_moist_block_invalid(data: dict):
    with pytest.raises(ValidationError):
        BlockMoist.model_validate(data)


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "keyword, expected",
    [
        (SolvationModel.IEFPCM(Solvent.WATER), "iefpcm(water)"),
        (SolvationModel.DPCM_ORIGINAL("water"), "dpcm-original(water)"),
        (Moist.SVDW_DROP, "svdw-drop"),
        (Moist.SOLVENT(Solvent.WATER), "solvent(water)"),
        (PressureModel.PV(1.5), "pv(1.5gpa)"),
        (PressureModel.PV(2), "pv(2gpa)"),
        (PressureModel.GOSTSHYP(1000, "bar"), "gostshyp(1000bar)"),
        (PressureModel.GOSTSHYP(2500000, "bar"), "gostshyp(2500000bar)"),
    ],
)
def test_moist_keywords(keyword, expected: str):
    assert keyword.format_orca() == expected


@pytest.mark.unit
@pytest.mark.input
@pytest.mark.parametrize(
    "args, error",
    [
        ((-1.0,), ValueError),
        ((1.0, "atm"), ValueError),
        (("1GPa",), TypeError),
        ((True,), TypeError),
    ],
)
def test_pressure_keyword_invalid(args: tuple, error: type[Exception]):
    with pytest.raises(error):
        PressureModel.PV(*args)
