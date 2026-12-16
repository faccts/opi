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
to the job, which `Output.error_message()` reads. The file names the job in its second line, taken
from the environment variable `OPI_EXT_JOB` that OPI sets when it runs ORCA, because the names of
the calculations do not tell the jobs apart, e.g. `conf_D00001_EXT` of NumFreq of job `conf` and
`conf_1_EXT` of job `conf_1`. The file also reports that the Python process of the server was
killed, e.g. by the out-of-memory killer: ORCA's output passes through that process and is lost
with it, but the client runs on its own and sees the connection close.
"""

from __future__ import annotations

import os
import socket
import sys
from collections.abc import Iterator, Sequence

__all__ = (
    "CLIENT_NAME",
    "EXTINP_SUFFIX",
    "JOB_VARIABLE",
    "error_file",
    "job_error_files",
    "main",
    "read_error_file",
    "token_variable",
)

CLIENT_NAME = "opi_ext_client"
"""Name of the script that ORCA calls to reach a `PythonMethodServer`."""

JOB_VARIABLE = "OPI_EXT_JOB"
"""Environment variable with the base name of the ORCA job, which OPI sets when it runs ORCA."""

EXTINP_SUFFIX = ".extinp.tmp"
"""Suffix of the input file that ORCA writes for every calculation, `<basename>.extinp.tmp`."""

_TOKEN_VARIABLE_PREFIX = "OPI_EXT_TOKEN_"
_ERROR_FILE_PREFIX = f"{CLIENT_NAME}."
_JOB_LINE = "job: "

_USAGE = f"usage: {CLIENT_NAME} EXTINP --server HOST:PORT [--timeout SECONDS]"


def token_variable(port: int, /) -> str:
    """Name of the environment variable that holds the token of the server on `port`."""
    return f"{_TOKEN_VARIABLE_PREFIX}{port}"


def error_file(extinp: str, /) -> str:
    """
    Path of the file to which the client writes why the calculation of `extinp` failed.

    `<folder>/<basename>_EXT.extinp.tmp` gives `<folder>/opi_ext_client.<basename>_EXT.err`. The
    name does not start with the basename, because ORCA removes the files of GOAT workers, which
    start with theirs.
    """
    folder, name = os.path.split(os.path.abspath(extinp))
    return os.path.join(folder, f"{_ERROR_FILE_PREFIX}{name.removesuffix(EXTINP_SUFFIX)}.err")


def read_error_file(path: str, /) -> tuple[str, str | None]:
    """
    Read an error file of the client.

    Returns
    -------
    tuple[str, str | None]
        Why the calculation failed, and the base name of the job if the file names it.
    """
    with open(path, encoding="utf-8", errors="replace") as file:
        lines = file.read().splitlines()
    summary = lines[0].strip() if lines else ""
    job = lines[1][len(_JOB_LINE) :] if len(lines) > 1 and lines[1].startswith(_JOB_LINE) else None
    return summary, job


def job_error_files(folder: str, job: str, /) -> list[str]:
    """
    Error files of the client in `folder` that belong to the ORCA job with base name `job`.

    A file belongs to the job if it names the job, or, if it names none, because ORCA was not run
    by OPI, if it belongs to the calculation `<job>_EXT` of the job itself.
    """
    found: list[str] = []
    try:
        names = os.listdir(folder)
    except OSError:
        return found
    for name in names:
        if not (name.startswith(_ERROR_FILE_PREFIX) and name.endswith(".err")):
            continue
        path = os.path.join(folder, name)
        try:
            _, file_job = read_error_file(path)
        except OSError:
            # > Removed in the meantime, e.g. by the server for a new calculation
            continue
        if file_job == job or (file_job is None and name == f"{_ERROR_FILE_PREFIX}{job}_EXT.err"):
            found.append(path)
    return found


class _ConnectionClosed(OSError):
    """The server closed the connection before it replied."""


def _report(extinp: str, summary: str, detail: str = "") -> int:
    """Write why the calculation failed to stderr and to `error_file(extinp)`; return 1."""
    text = f"{summary}\n{detail}" if detail else summary
    job = os.environ.get(JOB_VARIABLE)
    # > The job in the second line, see `read_error_file`
    content = f"{summary}\n{_JOB_LINE}{job}\n{detail}" if job else text
    # > The file first: stderr is a pipe to the Python process of the server when OPI runs ORCA,
    # > and is broken if that process was killed
    try:
        with open(error_file(extinp), "w", encoding="utf-8", errors="replace") as file:
            file.write(content.rstrip("\n") + "\n")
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


def _option_value(args: Iterator[str], option: str, /) -> str:
    """The value that follows `option` on the command line."""
    value = next(args, None)
    if value is None:
        raise ValueError(f"{option} needs a value")
    return value


def _parse_args(argv: Sequence[str]) -> tuple[str, str, int, float | None]:
    """
    Parse `EXTINP --server HOST:PORT [--timeout SECONDS]`.

    Returns
    -------
    tuple[str, str, int, float | None]
        EXTINP, the host and the port of the server, and the timeout if given.
    """
    extinp: str | None = None
    address: tuple[str, int] | None = None
    timeout: float | None = None
    args = iter(argv)
    for arg in args:
        if arg in ("-h", "--help"):
            print(_USAGE)
            raise SystemExit(0)
        if arg == "--server":
            value = _option_value(args, arg)
            host, _, port_text = value.rpartition(":")
            if not host.isascii() or not port_text.isdigit() or not 0 < int(port_text) < 65536:
                raise ValueError(
                    f"--server needs HOST:PORT with a port from 1 to 65535, got {value!r}"
                )
            address = (host, int(port_text))
        elif arg == "--timeout":
            value = _option_value(args, arg)
            timeout = float(value)
            # > Also rejects nan. A timeout of 0 would make the socket non-blocking.
            if not timeout > 0:
                raise ValueError(f"--timeout needs a positive number of seconds, got {value!r}")
        elif extinp is None and not arg.startswith("--"):
            extinp = arg
        else:
            raise ValueError(f"unexpected argument {arg!r}")
    if extinp is None or address is None:
        raise ValueError("EXTINP and --server are required")
    host, port = address
    return extinp, host, port, timeout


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
    if not separator:
        # > Nothing or only part of the status line arrived: the server process ended
        raise _ConnectionClosed("no reply")
    parts = status_line.split()
    if len(parts) < 2 or not parts[1].isdigit():
        raise OSError(f"invalid reply from the server: {status_line[:80]!r}")
    _, _, reply_body = rest.partition(b"\r\n\r\n")
    return int(parts[1]), reply_body


def main(argv: Sequence[str] | None = None) -> int:
    """
    Send a calculation requested by ORCA to a `PythonMethodServer`.

    ORCA calls the client once per calculation with the input file it wrote, followed by the
    arguments of `Ext_Params`, which `PythonMethodServer.method()` sets to `--server host:port`.
    The client only forwards the path of the input file: the server reads the input, calls the
    Python method and writes the results for ORCA. Failures are written to stderr and to
    `error_file(extinp)`.

    Parameters
    ----------
    argv : Sequence[str] | None, default: None
        Command line arguments without the program name. None uses `sys.argv[1:]`. They are
        `EXTINP --server HOST:PORT [--timeout SECONDS]`:

        - EXTINP: the input file `<basename>_EXT.extinp.tmp` that ORCA wrote for the
          calculation, relative to the working directory of ORCA or absolute.
        - --server HOST:PORT: address of the server, which listens on 127.0.0.1.
        - --timeout SECONDS: optional limit for the reply of the server. Without it the client
          waits as long as the calculation takes.

    Returns
    -------
    int
        0 if the server wrote the result, 1 if the calculation failed, 2 for invalid arguments.

    Examples
    --------
    For the job `job` with a server on port 40123, ORCA runs the client (the fast launcher or
    `opi_ext_client`) as `<client> job_EXT.extinp.tmp --server 127.0.0.1:40123`. The same call
    from Python, e.g. in a test:

    >>> main(["job_EXT.extinp.tmp", "--server", "127.0.0.1:40123"])
    0
    """
    try:
        extinp, host, port, timeout = _parse_args(sys.argv[1:] if argv is None else argv)
    except ValueError as err:
        print(f"{_USAGE}\n{CLIENT_NAME}: error: {err}", file=sys.stderr)
        return 2
    server = f"{host}:{port}"

    # > The token is in the environment, which ORCA inherited from the Python process of the
    # > server. Its name contains the port, so that several servers can run in one process.
    token = os.environ.get(token_variable(port))
    if token is None:
        return _report(
            extinp,
            f"no token for the server at {server}. ORCA must be started from the Python process"
            " that runs the server.",
        )

    # > Send only the token and the absolute path of the input file. The server reads the input
    # > and writes the results itself, so no coordinates or results pass through the client.
    path = os.path.abspath(extinp)
    body = f'{{"token": {_json_string(token)}, "extinp": {_json_string(path)}}}'.encode()
    # > Wait for the reply. The errors are ordered from specific to general, because both
    # > `_ConnectionClosed` and `TimeoutError` are subclasses of `OSError`.
    try:
        status, detail = _post(host, port, body, timeout)
    except _ConnectionClosed:
        # > The server accepted the request, but closed the connection without a reply
        return _report(
            extinp,
            "the Python process of the server ended during the calculation. It was probably"
            " killed, e.g. by the out-of-memory killer of the operating system.",
        )
    except TimeoutError:
        return _report(extinp, f"the server did not reply within {timeout} s")
    except OSError as err:
        # > Connection refused or similar: no server listens at this address
        return _report(
            extinp,
            f"could not reach the server at {server}: {err}. The server was stopped or its"
            " Python process ended, e.g. because ORCA ran after the `with` block of the server.",
        )
    except Exception as err:
        # > Anything unexpected still ends up in the error file, which `error_message()` reads
        return _report(extinp, f"the request to the server at {server} failed: {err!r}")
    # > The server replies 200 if it wrote the results. Otherwise the JSON body has the traceback
    # > of the Python method ("error") and its first line ("summary").
    if status != 200:
        # > Only needed on failure, so imported here
        import json

        message = detail.decode(errors="replace")
        summary = ""
        try:
            reply = json.loads(message)
            message = reply["error"]
            summary = reply.get("summary", "")
        except (ValueError, KeyError, TypeError, AttributeError):
            # > Not the JSON of the server, e.g. a truncated reply: report the body as it is
            pass
        return _report(
            extinp,
            summary or _exception_line(message),
            f"the calculation failed:\n{message}",
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
