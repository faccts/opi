import math
import re
from pathlib import Path
from typing import Any

from semantic_version import Version  # type: ignore[import-untyped]

# > Number of lines at the top of an ORCA output file that contain the program header
OUTPUT_HEADER_LINES = 200


class OrcaVersion(Version):  # type: ignore
    """
    Class to hold an ORCA version tag: X.Y[.Z[-f.(T.A|A[.extra.E])][+B]]
    The "[...]" parts are optional. X, Y, Z, A and E are integers.
    T is a pre-release tag, e.g. "beta" in "7.1.0-f.beta.1".
    E numbers the feature backports to a bugfix release, e.g. "1" in "7.0.1-f.1.extra.1".
    B is build metadata, e.g. "f" in "7.0.0+f", which is ignored when comparing versions.
    """

    RGX_VERSION = re.compile(
        # major version
        r"(?P<major>\d+)"
        # minor version
        r"\.(?P<minor>\d+)"
        r"("
        # micro version [optional]
        r"\.(?P<micro>\d+|x)"
        # bugfix version [optional]
        r"(-(?P<bugfix>f(\.[a-z]+\.\d+|\.\d+(\.extra\.\d+)?)))?"
        # build metadata [optional]
        r"(\+(?P<build>[0-9a-z]+(\.[0-9a-z]+)*))?"
        r")?",
        re.VERBOSE,
    )
    # > The whole version token is taken from the output and parsed by `from_str()`, so that an
    # > unknown form is rejected instead of being cut to a valid prefix
    RGX_OUTPUT_VERSION = re.compile(r"^\s*Program Version\s+(\S+)", re.MULTILINE)

    def _orca_key(self) -> tuple[int, int, int, int, str, float, int]:
        """
        Sort key, in which pre-release versions (e.g. "f.beta.4") sort before the final release
        ("f.0") of the same version. A feature backport ("f.1.extra.1") sorts after its bugfix
        release ("f.1") and before the next one ("f.2"). A version without bugfix part sorts after
        all its bugfix releases.
        """
        match self.prerelease:
            case ("f", num, "extra", extra):
                return (self.major, self.minor, self.patch, 1, "", int(num), int(extra))
            case ("f", tag, num):
                return (self.major, self.minor, self.patch, 0, tag.lower(), int(num), 0)
            case ("f", num):
                return (self.major, self.minor, self.patch, 1, "", int(num), 0)
            case ():
                return (self.major, self.minor, self.patch, 1, "", math.inf, 0)
            case _:
                raise ValueError(f"Invalid ORCA version: {self}")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, OrcaVersion):
            return NotImplemented
        return self._orca_key() == other._orca_key()

    def __ne__(self, other: object) -> bool:
        if not isinstance(other, OrcaVersion):
            return NotImplemented
        return self._orca_key() != other._orca_key()

    def __hash__(self) -> int:
        return hash(self._orca_key())

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, OrcaVersion):
            return NotImplemented
        return self._orca_key() < other._orca_key()

    def __le__(self, other: object) -> bool:
        if not isinstance(other, OrcaVersion):
            return NotImplemented
        return self._orca_key() <= other._orca_key()

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, OrcaVersion):
            return NotImplemented
        return self._orca_key() > other._orca_key()

    def __ge__(self, other: object) -> bool:
        if not isinstance(other, OrcaVersion):
            return NotImplemented
        return self._orca_key() >= other._orca_key()

    @classmethod
    def from_str(cls, version_str: str, /) -> "OrcaVersion":
        """
        Create OrcaVersion from classical version string.

        Parameters
        ----------
        version_str : str
        """
        mmatch = cls.RGX_VERSION.fullmatch(version_str)

        try:
            assert isinstance(mmatch, re.Match)

            # > Parts of version string
            major = int(mmatch.group("major"))
            minor = int(mmatch.group("minor"))
            # > Patch level has to be a number. Cannot be None or "x".
            if g := mmatch.group("micro"):
                patch = 9 if g.lower() == "x" else int(g)
            else:
                patch = 0
            prerelease = g.split(".") if (g := mmatch.group("bugfix")) else None
            build = g.split(".") if (g := mmatch.group("build")) else None

            return cls(
                major=major,
                minor=minor,
                patch=patch,
                prerelease=prerelease,
                build=build,
            )
        except (AssertionError, AttributeError, ValueError) as err:
            raise ValueError(f"Invalid ORCA version string: {version_str}") from err

    @classmethod
    def from_output(cls, output: str | bytes, /) -> "OrcaVersion":
        """
        Create OrcaVersion from ORCA output.

        Parameters
        ----------
        output : str | bytes

        Raises
        ------
        ValueError
            If the output contains no version or the version is not a valid ORCA version.
        """
        if isinstance(output, bytes):
            output = output.decode()
        version_str = cls.RGX_OUTPUT_VERSION.search(output)
        try:
            assert isinstance(version_str, re.Match)
            return cls.from_str(version_str.group(1))

        except (AssertionError, AttributeError):
            raise ValueError("Could not determine ORCA version from output")

    @classmethod
    def from_output_file(cls, path: Path, /) -> "OrcaVersion":
        """
        Create OrcaVersion from the program header at the top of an ORCA output file.

        Parameters
        ----------
        path : Path
            Path to the ".out" file.

        Raises
        ------
        ValueError
            If the file does not exist or its header contains no ORCA version.
        """
        if not path.is_file():
            raise ValueError(f"Could not determine ORCA version, as {path} does not exist")
        with path.open(errors="replace") as f:
            header = "".join(line for _, line in zip(range(OUTPUT_HEADER_LINES), f))
        return cls.from_output(header)

    @classmethod
    def from_json(cls, json_data: dict[str, Any], /) -> "OrcaVersion":
        """
        Create OrcaVersion from the version in the calculation status of the JSON-property file.

        Parameters
        ----------
        json_data : dict[str | Any]

        Raises
        ------
        ValueError
            If the JSON-property file contains no version, or the version is null or not a valid
            ORCA version.
        """
        try:
            version = json_data["calculation_status"]["version"]
            return OrcaVersion.from_str(version)

        except (AttributeError, KeyError, TypeError, ValueError) as err:
            raise ValueError("Could not determine ORCA version from JSON-property file.") from err
