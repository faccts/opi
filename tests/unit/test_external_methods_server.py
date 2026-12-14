"""Unit tests for the deprecated `CalcServer`."""

from __future__ import annotations

import pytest

from opi.external_methods import CalcServer

pytestmark = pytest.mark.unit


def test_calc_server_is_deprecated() -> None:
    with pytest.warns(DeprecationWarning, match="PythonMethodServer"):
        CalcServer(serverpath="server.py")
