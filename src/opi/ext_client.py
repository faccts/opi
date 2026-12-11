"""
Client `opi_ext_client` that ORCA calls to reach a `PythonMethodServer`.

ORCA starts the client for every calculation. To start fast, it imports only the standard library
and the small top-level `opi` package, not numpy or the input and output models. The token
of the server is read from the environment variable `OPI_EXT_TOKEN_<port>`, which the server sets
in its process and ORCA inherits, so it never appears on a command line or in a file.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from collections.abc import Sequence
from pathlib import Path

__all__ = ("CLIENT_NAME", "main", "token_variable")

CLIENT_NAME = "opi_ext_client"
"""Name of the script that ORCA calls to reach a `PythonMethodServer`."""


def token_variable(port: int, /) -> str:
    """Name of the environment variable that holds the token of the server on `port`."""
    return f"OPI_EXT_TOKEN_{port}"


def main(argv: Sequence[str] | None = None) -> int:
    """
    Send a calculation requested by ORCA to a `PythonMethodServer`.

    ORCA calls the client as `opi_ext_client <basename>.extinp.tmp --server host:port`.

    Parameters
    ----------
    argv : Sequence[str] | None, default: None
        Command line arguments. None uses `sys.argv`.

    Returns
    -------
    int
        0 if the server wrote the result, 1 otherwise.
    """
    parser = argparse.ArgumentParser(
        prog=CLIENT_NAME, description="Send an ORCA ExtOpt calculation to a PythonMethodServer."
    )
    parser.add_argument("extinp", type=Path, help="extinp file written by ORCA")
    parser.add_argument("--server", required=True, help="address of the server as host:port")
    parser.add_argument("--timeout", type=float, default=None, help="seconds to wait at most")
    args = parser.parse_args(argv)

    port = args.server.rpartition(":")[2]
    token = os.environ.get(token_variable(int(port))) if port.isdigit() else None
    if token is None:
        print(
            f"{CLIENT_NAME}: no token for the server at {args.server}. ORCA must be started from"
            " the Python process that runs the server.",
            file=sys.stderr,
        )
        return 1

    payload = json.dumps({"token": token, "extinp": str(args.extinp.resolve())}).encode()
    request = urllib.request.Request(
        f"http://{args.server}/calculate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    # > No proxy: the server runs on this machine.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(request, timeout=args.timeout) as response:
            response.read()
    except urllib.error.HTTPError as err:
        detail = err.read().decode(errors="replace")
        try:
            detail = json.loads(detail)["error"]
        except (ValueError, KeyError, TypeError):
            pass
        print(f"{CLIENT_NAME}: the calculation failed:\n{detail}", file=sys.stderr)
        return 1
    except (urllib.error.URLError, OSError) as err:
        print(f"{CLIENT_NAME}: could not reach the server at {args.server}: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
