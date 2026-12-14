"""
Client `opi_ext_client` that ORCA calls to reach a `PythonMethodServer`.

ORCA starts the client for every calculation, so it must start fast. It imports only `os`, `sys`
and `socket` from the standard library and sends a minimal HTTP request by hand: `argparse`,
`json` and `urllib` would triple its start-up time. On POSIX, the server runs this file as a
script with `python -I -S`, which also skips the `site` module and the `opi` package. The
installed console script `opi_ext_client` is the fallback.

The token of the server is read from the environment variable `OPI_EXT_TOKEN_<port>`, which the
server sets in its process and ORCA inherits, so it never appears on a command line or in a file.

If a calculation fails, the client writes why to stderr and to the file `error_file(extinp)` next
to the job, which `Output.error_message()` reads. The file also reports that the Python process
of the server was killed, e.g. by the out-of-memory killer: ORCA's output passes through that
process and is lost with it, but the client runs on its own and sees the connection close.
"""

from __future__ import annotations

import os
import socket
import sys
from collections.abc import Sequence

__all__ = ("CLIENT_NAME", "error_file", "main", "token_variable")

CLIENT_NAME = "opi_ext_client"
"""Name of the script that ORCA calls to reach a `PythonMethodServer`."""

_USAGE = f"usage: {CLIENT_NAME} EXTINP --server HOST:PORT [--timeout SECONDS]"


def token_variable(port: int, /) -> str:
    """Name of the environment variable that holds the token of the server on `port`."""
    return f"OPI_EXT_TOKEN_{port}"


def error_file(extinp: str, /) -> str:
    """
    Path of the file to which the client writes why the calculation of `extinp` failed.

    `<folder>/<basename>_EXT.extinp.tmp` gives `<folder>/opi_ext_client.<basename>_EXT.err`. The
    name does not start with the basename, because ORCA removes the files of GOAT workers, which
    start with theirs.
    """
    folder, name = os.path.split(os.path.abspath(extinp))
    return os.path.join(folder, f"{CLIENT_NAME}.{name.removesuffix('.extinp.tmp')}.err")


class _ConnectionClosed(OSError):
    """The server closed the connection before it replied."""


def _report(extinp: str, summary: str, detail: str = "") -> int:
    """Write why the calculation failed to stderr and to `error_file(extinp)`; return 1."""
    text = f"{summary}\n{detail}" if detail else summary
    # > The file first: stderr is a pipe to the Python process of the server when OPI runs ORCA,
    # > and is broken if that process was killed
    try:
        with open(error_file(extinp), "w", encoding="utf-8", errors="replace") as file:
            file.write(text + "\n")
    except OSError:
        pass
    try:
        print(f"{CLIENT_NAME}: {text}", file=sys.stderr, flush=True)
    except OSError:
        # > Nobody reads stderr anymore. Send it to devnull, so the flush at exit does not fail.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stderr.fileno())
    return 1


def _exception_line(error: str, /) -> str:
    """The exception of a traceback, its last line that is not indented, e.g. `KeyError: 'x'`."""
    lines = [line for line in error.splitlines() if line.strip() and not line[0].isspace()]
    return lines[-1].strip() if lines else error.strip()


def _json_string(text: str, /) -> str:
    """Encode `text` as JSON string, like `json.dumps`, without importing `json`."""
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    # > Control characters and lone surrogates (undecodable file names) as \u escapes
    return (
        '"'
        + "".join(
            f"\\u{ord(char):04x}" if char < " " or "\ud800" <= char <= "\udfff" else char
            for char in escaped
        )
        + '"'
    )


def _parse_args(argv: Sequence[str]) -> tuple[str, str, float | None]:
    """Parse `EXTINP --server HOST:PORT [--timeout SECONDS]`."""
    extinp = server = None
    timeout: float | None = None
    args = iter(argv)
    for arg in args:
        if arg in ("-h", "--help"):
            print(_USAGE)
            raise SystemExit(0)
        if arg in ("--server", "--timeout"):
            value = next(args, None)
            if value is None:
                raise ValueError(f"{arg} needs a value")
            if arg == "--server":
                server = value
            else:
                timeout = float(value)
        elif extinp is None and not arg.startswith("--"):
            extinp = arg
        else:
            raise ValueError(f"unexpected argument {arg!r}")
    if extinp is None or server is None:
        raise ValueError("EXTINP and --server are required")
    return extinp, server, timeout


def _post(host: str, port: int, body: bytes, timeout: float | None) -> tuple[int, bytes]:
    """Send `body` to `/calculate` and return the status code and the body of the reply."""
    head = (
        f"POST /calculate HTTP/1.0\r\nHost: {host}:{port}\r\n"
        f"Content-Type: application/json\r\nContent-Length: {len(body)}\r\n\r\n"
    ).encode("ascii")
    # > The server binds a numeric IPv4 address. Connecting directly skips the name lookup of
    # > `socket.create_connection`, which loads the system resolver in every new process.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as connection:
        connection.settimeout(timeout)
        connection.connect((host, port))
        chunks = []
        try:
            connection.sendall(head + body)
            # > The server closes the connection after the reply (HTTP/1.0)
            while chunk := connection.recv(65536):
                chunks.append(chunk)
        except (ConnectionResetError, BrokenPipeError) as err:
            raise _ConnectionClosed(str(err)) from err
    reply = b"".join(chunks)
    status_line, separator, rest = reply.partition(b"\r\n")
    _, _, body = rest.partition(b"\r\n\r\n")
    parts = status_line.split()
    if not separator:
        # > Nothing or only part of the status line arrived: the server process ended
        raise _ConnectionClosed("no reply")
    if len(parts) < 2 or not parts[1].isdigit():
        raise OSError(f"invalid reply from the server: {status_line[:80]!r}")
    return int(parts[1]), body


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
        0 if the server wrote the result, 1 if the calculation failed, 2 for invalid arguments.
    """
    try:
        extinp, server, timeout = _parse_args(sys.argv[1:] if argv is None else argv)
    except ValueError as err:
        print(f"{_USAGE}\n{CLIENT_NAME}: error: {err}", file=sys.stderr)
        return 2

    host, _, port = server.rpartition(":")
    token = os.environ.get(token_variable(int(port))) if port.isdigit() else None
    if token is None:
        return _report(
            extinp,
            f"no token for the server at {server}. ORCA must be started from the Python process"
            " that runs the server.",
        )

    path = os.path.abspath(extinp)
    body = f'{{"token": {_json_string(token)}, "extinp": {_json_string(path)}}}'.encode()
    try:
        status, detail = _post(host, int(port), body, timeout)
    except _ConnectionClosed:
        return _report(
            extinp,
            "the Python process of the server ended during the calculation. It was probably"
            " killed, e.g. by the out-of-memory killer of the operating system.",
        )
    except TimeoutError:
        return _report(extinp, f"the server did not reply within {timeout} s")
    except OSError as err:
        return _report(
            extinp,
            f"could not reach the server at {server}: {err}. The server was stopped or its"
            " Python process ended, e.g. because ORCA ran after the `with` block of the server.",
        )
    if status != 200:
        # > Only needed on failure, so imported here
        import json

        message = detail.decode(errors="replace")
        try:
            message = json.loads(message)["error"]
        except (ValueError, KeyError, TypeError):
            pass
        return _report(extinp, _exception_line(message), f"the calculation failed:\n{message}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
