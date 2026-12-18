"""Unit tests for adding an external program to an ORCA input."""

from __future__ import annotations

from pathlib import Path

import pytest

from opi.external_methods.method import ExternalMethod
from opi.input import Input
from opi.input.blocks import BlockMethod

pytestmark = pytest.mark.unit


def _method_block(inp: Input) -> BlockMethod:
    block = inp.get_blocks(BlockMethod)["method"]
    assert isinstance(block, BlockMethod)
    return block


def test_arguments_of_an_earlier_program_are_removed() -> None:
    inp = Input()
    inp.add_blocks(BlockMethod(Ext_Params='"--old value"'))
    ExternalMethod(Path("/opt/new_program")).add_to(inp)
    block = _method_block(inp)
    assert block.ProgExt.file == Path("/opt/new_program")
    assert block.Ext_Params is None


def test_arguments_replace_earlier_ones() -> None:
    inp = Input()
    ExternalMethod(Path("/opt/old"), ("--old",)).add_to(inp)
    ExternalMethod(Path("/opt/new"), ("--new", "1")).add_to(inp)
    assert _method_block(inp).Ext_Params == '"--new 1"'


@pytest.mark.parametrize("path", ["/home/u/My Projects/bin/program", '/opt/"x"/program'])
def test_program_paths_that_orca_cannot_call(path: str) -> None:
    with pytest.raises(ValueError, match="symbolic link"):
        ExternalMethod(Path(path))


@pytest.mark.parametrize("arg", ["", "two words", "it's"])
def test_arguments_that_orca_cannot_pass(arg: str) -> None:
    with pytest.raises(ValueError, match="is empty or contains whitespace or quotes"):
        ExternalMethod(Path("/opt/program"), (arg,))


def test_more_cores_than_the_program_accepts() -> None:
    inp = Input()
    inp.ncores = 8
    with pytest.raises(
        ValueError, match="requests 8 cores, but the external method accepts at most 4"
    ):
        ExternalMethod(Path("/opt/program"), max_ncores=4).add_to(inp)
