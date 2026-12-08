"""
This module contains the main class for output handling.
It's mostly based on the ORCA's two JSONs files.
"""

import json
import operator
from collections.abc import Callable, Iterable, Sequence
from pathlib import Path
from typing import Any, ClassVar, cast
from warnings import warn

import numpy as np
import numpy.typing as npt
from pydantic import StrictInt, StrictStr

from opi.exceptions import OpiOutputIndexError, OpiOutputNotParsedError
from opi.execution.core import Runner
from opi.input.structures import Atom, Bond, Coordinates, MolFile, Structure
from opi.output.cas_state import CasState
from opi.output.cube import CubeOutput
from opi.output.fcidump import Fcidump
from opi.output.gbw_suffix import GbwSuffix
from opi.output.grepper.patterns import (
    FINAL_ENERGY,
    GEOMETRY_BLOCK,
    GRADIENT_BLOCK,
    S2_EXPECTATION_VALUE,
    S2_IDEAL_VALUE,
    THERMO_EL_ENERGY,
    THERMO_ENTHALPY,
    THERMO_ENTROPY,
    THERMO_FREE_ENERGY,
    THERMO_INNER_ENERGY,
    THERMO_ZPE,
)
from opi.output.grepper.recipes import (
    get_charge_and_mult_from_input,
    get_error_message,
    get_error_messages,
    get_float_from_line,
    get_lines_from_block,
    get_lines_with_strings,
    get_surff_charges,
    has_autoci_converged,
    has_casscf_converged,
    has_cc_converged,
    has_geometry_optimization_converged,
    has_neb_converged,
    has_scf_converged,
    has_terminated_normally,
)
from opi.output.hftyp import Hftyp
from opi.output.ir_mode import IrMode
from opi.output.mo_data import MOData
from opi.output.models.base.strict_types import (
    StrictFiniteFloat,
    StrictNonNegativeFloat,
    StrictNonNegativeInt,
    StrictPositiveInt,
)
from opi.output.models.json.gbw.gbw_results import GbwResults
from opi.output.models.json.gbw.properties.mo import MO
from opi.output.models.json.property.properties.calc_time import CalculationTiming
from opi.output.models.json.property.properties.chem_shift import ChemicalShift
from opi.output.models.json.property.properties.ci_psi import CiPsi
from opi.output.models.json.property.properties.dipole_moment import DipoleMoment
from opi.output.models.json.property.properties.energy import Energy
from opi.output.models.json.property.properties.energy_list import EnergyList
from opi.output.models.json.property.properties.gcp_energy import GcpEnergy
from opi.output.models.json.property.properties.hirshfeld_population_analysis import (
    HirshfeldPopulationAnalysis,
)
from opi.output.models.json.property.properties.mayer_population_analysis import (
    MayerPopulationAnalysis,
)
from opi.output.models.json.property.properties.mbis_population_analysis import (
    MbisPopulationAnalysis,
)
from opi.output.models.json.property.properties.polarizability import Polarizability
from opi.output.models.json.property.properties.population_analysis import (
    ChelpgPopulationAnalysis,
    LoewdinPopulationAnalysis,
    MullikenPopulationAnalysis,
)
from opi.output.models.json.property.properties.quadrupole_moment import QuadrupoleMoment
from opi.output.models.json.property.properties.roci_en import RoCisEnergy
from opi.output.models.json.property.properties.spectrum import AbsorptionSpectrum
from opi.output.models.json.property.properties.spin_coupling import SpinSpinCoupling
from opi.output.models.json.property.properties.van_der_waals_correction import (
    VdwCorrection,
)
from opi.output.models.json.property.property_results import (
    PropertyResults,
)
from opi.output.vcd_mode import VcdMode
from opi.utils.misc import check_minimal_version, lowercase
from opi.utils.orca_version import OrcaVersion
from opi.utils.units import AU_TO_ANGST, AU_TO_EV


class Output:
    """
    Class that handles of ORCA output, especially `<basename>.json` and `<basename>.property.json`

    Attributes
    ----------
    basename: str
        Basename of the job.
    working_dir: Path
        Optional path to the working directory.
    gbw_json_files: tuple[Path, ...]
        Tuple of paths to gbw json files that can be created from available gbw files.
        Files may or may not exist in the working directory.
    property_json_file: Path
        Path to property json file. File may or may not exist in the working directory.
    results_properties: PropertyResults
        Properties parsed from `property.json`.
        Should be preferred over `property_json_data`.
    results_gbw: list[GbwResults | None]
        Data parsed from the gbw JSON files, one entry per file in `gbw_json_files`. The entry of
        a file that could not be read is None.
        Should be preferred over `gbw_json_data`.
    property_json_data: dict[str, Any]
        JSON tree read from `<basename>.property.json`.
    gbw_json_data: list[dict[str, Any] | None]
        JSON trees read from the gbw JSON files, one entry per file in `gbw_json_files`. The
        entry of a file that could not be read is None.
    do_redump_jsons: bool, default: False
        Redump JSONs files after parsing. This is mostly meant for debugging.
    config_dict : dict[str, Any] | None, default: None
        Config dict class used in getter functions for creating json files with desired integrals.

    Notes
    -----
    The methods of `Output` read their results from different sources:

    - Status checks (e.g. `terminated_normally()`) read only the `.out` file. They never need
      `Output.parse()` and are meant to be called before it, e.g. to decide whether parsing
      makes sense.
    - Getters with a `.out` file fallback (e.g. `get_final_energy()` or `get_structure()`) read
      the property JSON and use the `.out` file only if the JSON is unavailable or lacks the
      requested value. The JSON is unavailable if the file does not exist, `Output.parse()`
      failed, or it was called with `read_prop_json=False`. A property JSON that exists but was
      not parsed is not replaced by the `.out` file, as the `.out` file can lack values of the
      JSON (e.g. depending on the print level). To use the fallback after a failed
      `Output.parse()`, catch its error and call the getters afterwards.
    - All other getters read only the parsed JSON files, except for the getters that read other
      files (e.g. `get_ir()` or `get_fcidump()`), which do not need parsed JSON files.

    Make sure that no JSON files of a previous run are left in the working directory, as
    `Output.parse()` reads them if the new run fails before writing its own. If desired, remove
    the files of a previous run with `cleanup_files()`.

    The getters return None if a value is not in the output, e.g. because it was not
    calculated. Empty containers (e.g. no imaginary frequencies) are returned as such. The
    getters raise an error if they are used incorrectly:

    - `OpiOutputNotParsedError`: The JSON files that the getter needs were not parsed, see above.
      Getters with a `.out` file fallback raise only if the property JSON exists but was not
      parsed, or if the `.out` file does not exist either.
    - `OpiOutputIndexError`: The requested geometry or gbw index does not exist. This includes
      gbw indices if no gbw results were found at all. Geometry indices are checked against the
      property JSON, which is authoritative. If it contains no geometries at all (e.g. for
      GFN-FF), the getters without `.out` file fallback return None for any index. Getters with
      a `.out` file fallback then check the index against the geometries in the `.out` file, as
      they do if the property JSON is unavailable.
      A gbw index refers to the file in `gbw_json_files`. If that file could not be read, the
      getters return None.
    - `TypeError`: The geometry or gbw index is not an integer.

    If a getter uses the `.out` file fallback, the value is taken from the section of the `.out`
    file that belongs to the requested geometry, i.e., from its
    "CARTESIAN COORDINATES (ANGSTROEM)" block to the next one. If the number of these blocks does
    not match the geometries of the property JSON, only the final geometry is assigned to the last
    section, and None is returned for the other geometries. If the `.out` file contains no such
    blocks at all, the values are counted in the order in which they appear.
    """

    # > Results that have to be loaded with `Output.parse()`, mapped to their error message
    _PARSED_RESULTS_MISSING_ERRORS: ClassVar[dict[str, str]] = {
        "results_properties": "No property results of '{basename}' are loaded."
        " Call `Output.parse()` first.",
        "results_gbw": "No gbw results of '{basename}' are loaded."
        " Call `Output.parse()` with `read_gbw_json=True` first.",
    }

    def __init__(
        self,
        basename: str,
        *,
        working_dir: Path | None = None,
        version_check: bool = True,
        parse: bool = False,
        strict: bool = True,
    ):
        """
        ORCA output parser that is mainly based on the JSON-property and JSON-GBW file.
        It can also read strings from the output file (if present).
        All files are determined based on the job basename given at initialization.

        Arguments
        ---------
        basename: str
            Basename of the job.
        working_dir: Path
            Optional path to the working directory.
        version_check: bool, default: True
            If True, check if the ORCA version of the calculation is compliant with the minimal
            supported ORCA version of this interface. The version is read from the JSON-property
            file or, if it has none, from the ".out" file. A RuntimeError is raised for an
            unsupported version, and a warning is printed if the version cannot be determined.
        parse: bool, default: False
            True: Create (if turned on by `create_gbw_json/create_property_json`) and parse JSONs files at the end of the initialization.
            False: Only return an Output object. In order to use the object to access the JSON data,
                   `Output.parse()` has to be called first.
        strict: bool, default: True
            If `True`, a `ValidationError` is raised when any field in the parsed output cannot be validated.
            If `False`, fields that fail validation are silently set to `None` and a `UserWarning` is emitted.
            Only takes effect when `parse=True`; otherwise pass `strict` directly to `Output.parse()`.

        Raises
        ----------
        FileExistsError
            If multi-gbw files from different multi-gbw runs exist (e.g., scan and neb).
        """
        self.basename = basename
        self.do_version_check = version_check

        self.working_dir = working_dir.expanduser().resolve() if working_dir else Path.cwd()
        if not self.working_dir.is_dir():
            raise FileNotFoundError(f"Working dir does not exist: {working_dir}")

        # // INITIALIZE EMPTY JSON PATHS
        self._gbw_json_files: tuple[Path, ...] = ()
        self._property_json_file: Path | None = None

        # > // REDUMP JSON AFTER PARSING
        self.do_redump_jsons: bool = False

        # > // RAW JSON TREES
        self.gbw_json_data: list[dict[str, Any] | None] | None = None
        self.property_json_data: dict[str, Any] | None = None

        # > // PARSED JSON TREES
        self.results_properties: PropertyResults | None = None
        self.results_gbw: list[GbwResults | None] | None = None
        self._property_parse_attempted: bool = False

        # > // CONFIG DICT
        self.config_dict: dict[str, Any] | None = None

        # // CREATE AND PARSE JSONS FILES
        if parse:
            self.parse(strict=strict)

    def parse(
        self,
        do_create_property_json: bool | None = None,
        do_create_gbw_json: bool | None = None,
        read_prop_json: bool = True,
        read_gbw_json: bool = True,
        strict: bool = True,
    ) -> None:
        """
        Create and read property- and gbw-JSON file(s) (according to `do_create_property_json` and `do_create_gbw_json`).
        Creates the required files with the default `None` without overwriting any JSON files.

        Parameters
        ----------
        do_create_property_json: bool | None, default: None
            Whether to create the property JSON file. If None, the file is only created if it is missing. If True,
            the existing file will be overwritten. If False, the file will not be created. Default is None.
        do_create_gbw_json: bool | None, default: None
            Whether to create the gbw JSON files. If None, the files are only created if they are missing. If True,
            the existing files will be overwritten. If False, the files will not be created. Default is None.
        read_prop_json: bool, default: True
            Whether to read the property JSON file. If True, the file will be read. If False, the file will not
            be read and the getters with a `.out` file fallback use the `.out` file. If the file should be read
            but is not present, a FileNotFoundError is raised.
        read_gbw_json: bool, default: True
            Whether to read the gbw JSON files. If True, the base gbw JSON file and any gbw JSON files from multi gbw
            runs (e.g., scan or neb) will be read. If False, none of these files will be read.
            If any of the JSON files that should be read are not present, a FileNotFoundError is raised.
        strict: bool, default: True
            If `True`, a `ValidationError` is raised when any field in the parsed output cannot be validated.
            If `False`, fields that fail validation are silently set to `None` and a `UserWarning` is emitted.

        Raises
        ----------
        FileNotFoundError
            If any JSON file should be read that is not present.
        """
        if read_prop_json:
            self.parse_property(do_create_property_json=do_create_property_json, strict=strict)
        else:
            # > The property JSON is unavailable on purpose, so the getters with a `.out` file
            # > fallback use it. Results of an earlier `parse()` are dropped, as they might belong
            # > to a previous run.
            self._property_parse_attempted = True
            self.property_json_data = None
            self.results_properties = None
            if self.do_version_check:
                self.check_version()

        if read_gbw_json:
            self.parse_gbw(do_create_gbw_json=do_create_gbw_json, strict=strict)

        # > Redump JSON files
        if self.do_redump_jsons:
            self._redump_jsons()

    def parse_property(
        self, do_create_property_json: bool | None = None, strict: bool = True
    ) -> None:
        """
        Create and read property-JSON file.

        Parameters
        ----------
        do_create_property_json: bool | None, default: None
            Whether to create the property JSON file. If None, the file is only created if it is missing. If True,
            the existing file will be overwritten. If False, the file will not be created. Default is None.
        strict: bool, default: True
            If `True`, a `ValidationError` is raised when any field cannot be validated.
            If `False`, fields that fail validation are set to `None` and a `UserWarning` is emitted.
        """
        self._property_parse_attempted = True
        # // Use default name if None was supplied
        if not self.property_json_file:
            self.property_json_file = self.get_file(".property.json")
        # // Create missing property JSON files
        if do_create_property_json is None:
            self.create_missing_property_json()
        elif do_create_property_json:
            self.create_property_json(force=True)

        # // Parse JSON
        self.property_json_data = self._process_json_file(self.property_json_file)
        # > Check in property JSON whether version fits:
        if self.do_version_check:
            self.check_version()
        self.results_properties = PropertyResults.model_validate(
            self.property_json_data, context={"strict": strict}
        )

    def parse_gbw(self, do_create_gbw_json: bool | None = None, strict: bool = True) -> None:
        """
        Create and read gbw-JSON file(s).

        Parameters
        ----------
        do_create_gbw_json: bool | None, default: None
            Whether to create the gbw JSON files. If None, the files are only created if they are missing. If True,
            the existing files will be overwritten. If False, the files will not be created. Default is None.
        strict: bool, default: True

            If `True`, a `ValidationError` is raised when any field cannot be validated.
            If `False`, fields that fail validation are set to `None` and a `UserWarning` is emitted.
        """
        # // Use default names if None was supplied
        if not self.gbw_json_files:
            self.collect_gbw_json_files()
        # // Create missing GBW JSON files
        if do_create_gbw_json is None:
            self.create_missing_gbw_json(config=self.config_dict)
        elif do_create_gbw_json:
            self.create_gbw_json(force=True, config=self.config_dict)

        # // read the GBW files
        self.gbw_json_data = self._process_json_files(self.gbw_json_files, continue_on_error=True)
        # > Files that could not be read keep a None placeholder, so that the indices of
        # > `results_gbw` match the ones of `gbw_json_files`
        self.results_gbw = [
            None if data is None else GbwResults.model_validate(data, context={"strict": strict})
            for data in self.gbw_json_data
        ]

    @property
    def gbw_json_files(self) -> tuple[Path, ...]:
        return self._gbw_json_files

    @gbw_json_files.setter
    def gbw_json_files(self, value: Sequence[str | Path] | None) -> None:
        if value is None:
            self._gbw_json_files = ()
            return

        out: list[Path] = []
        for i, p in enumerate(value):
            try:
                pp = Path(p)
            except TypeError as e:
                raise TypeError(f"gbw_json_files[{i}] is not path-like: {p!r}") from e

            out.append(pp)
        self._gbw_json_files = tuple(out)

    @property
    def property_json_file(self) -> Path | None:
        return self._property_json_file

    @property_json_file.setter
    def property_json_file(self, value: str | Path | None) -> None:
        if not value:
            self._property_json_file = None
        else:
            try:
                pp = Path(value)
            except TypeError as e:
                raise TypeError(f"property_json_file is not path-like: {value!r}") from e
            self._property_json_file = pp

    @property
    def num_gbw_json_files(self) -> int:
        return len(self.gbw_json_files) if self.gbw_json_files else 0

    @property
    def num_gbw_json_data(self) -> int:
        return len(self.gbw_json_data) if self.gbw_json_data else 0

    @property
    def num_results_gbw(self) -> int:
        return len(self.results_gbw) if self.results_gbw else 0

    def _read_json(self, json_file: Path, /) -> dict[str, Any]:
        """
        Read a JSON file and return its JSON tree.

        Parameters
        ---------
        json_file: Path
            Path to the JSON file to be read.

        Returns
        -------
        dict[str, Any]
            The JSON tree.

        Raises
        ------
        FileNotFoundError
            If the Path leads to no file
        json.JSONDecodeError
            If the file contains invalid JSON.
        OSError
            If the file cannot be opened.
        """

        if not json_file.is_file():
            raise FileNotFoundError(f"JSON file does not exist: {json_file}")

        with json_file.open(encoding="utf-8") as f_json:
            json_data: dict[str, Any] = json.load(f_json)
            return json_data

    def _process_json_file(self, json_file: Path, /) -> dict[str, Any]:
        """
        Read the JSON file and convert all keys to lowercase.

        Parameters
        ----------
        json_file : Path
            Path to JSON file to be read.
        """

        json_data: dict[str, Any] = self._read_json(json_file)
        # > Convert all keys to lowercase.
        lowercase(json_data)
        return json_data

    def _process_json_files(
        self,
        files: Sequence[Path],
        *,
        continue_on_error: bool = False,
    ) -> list[dict[str, Any] | None]:
        """
        Process multiple JSON files.

        Parameters
        ----------
        files: Sequence[Path]
            Paths to JSON files to be processed.
        continue_on_error: bool
            Whether to continue processing when an error occurs. A file that cannot be read is
            then represented by None, so that the result still has one entry per file. A warning
            is emitted, unless the file does not exist (e.g. no gbw JSON can be created for GFN-FF).

        Returns
        ----------
        list[dict[str, Any] | None]
            The JSON trees of the files, in the order of `files`.
        """
        results: list[dict[str, Any] | None] = []

        for path in files:
            try:
                results.append(self._process_json_file(path))
            except (FileNotFoundError, OSError, json.JSONDecodeError) as error:
                if not continue_on_error:
                    raise
                if not isinstance(error, FileNotFoundError):
                    warn(f"Could not read JSON file {path}: {error}")
                results.append(None)
        return results

    def _redump_jsons(self) -> None:
        """Redump both JSON files as read and parse by `PropertyResults` and `GbwResults`."""

        assert self.gbw_json_files
        assert self.results_gbw
        for gbw_json_file, result_gbw in zip(self.gbw_json_files, self.results_gbw):
            # > Files that could not be read have no results
            if result_gbw is None:
                continue
            redumped_gbw_json_file = gbw_json_file.with_suffix(".interface.json")
            # > Keeping the empty fields, as they show what could not be parsed
            result_gbw.to_json_file(redumped_gbw_json_file, exclude_none=False)

        assert self.property_json_file
        assert self.results_properties
        redumped_property_json_file = self.property_json_file.with_suffix(".interface.json")
        self.results_properties.to_json_file(redumped_property_json_file, exclude_none=False)

    def collect_gbw_json_files(self) -> None:
        """
        Set default gbw json file names by checking available gbw files in working directory.
        """
        self.gbw_json_files = [gbw_file.with_suffix(".json") for gbw_file in self.get_gbw_files()]

    def collect_gbw_files(
        self,
        pattern: str | Callable[[int], str],
        *,
        start: int = 0,
        end: int = 1_000,
        step: int = 1,
    ) -> list[Path]:
        """
        Searches for available gbw files according to a pattern in `working_dir` and returns these as list.

        Parameters
        ----------
        pattern: str | Callable[[int], str]
            Search pattern. If a string is provided, only a single file is checked. If a callable is provided,
            files are searched based on the generated pattern over a specified range.
        start: int, default = 0
            Start of the range. Only used if `pattern` is a callable.
        end: int, default = 1_000
            End of the range. Only used if `pattern` is a callable.
        step: int, default = 1
            Step size of the range. Only used if `pattern` is a callable.

        Returns
        ----------
        list[Path]
            Paths to the `.json` files corresponding to the `.gbw` files found.
        """
        files = []
        if isinstance(pattern, str):
            gbw_file = self.get_file(pattern)
            if gbw_file.is_file():
                files.append(gbw_file)
            return files
        else:
            for i in range(start, end, step):
                gbw_file = self.get_file(pattern(i))
                if gbw_file.is_file():
                    files.append(gbw_file)
                else:
                    break
        return files

    def get_gbw_files(self, suffix: str = ".gbw", /) -> list[Path]:
        """
        Returns list of paths to existing gbw files including gbw files with indexes from scans or neb runs.
        Naming of gbw files from scan and neb is different. There should never be both so we first check for scan
        and then neb.

        Parameters
        ----------
        suffix : str
            Suffix of file. Must include the leading dot.

        Returns
        ----------
        list[Path]
            Returns list of indexed gbw files, e.g., from relaxed surface scan or neb calculation

        Raises
        ----------
        FileExistsError
            If multi-gbw files from scan and neb calculations exist.
        """

        # // Get path to main gbw file
        gbw_list = self.collect_gbw_files(suffix)

        # // Check for scan files
        scan_list = self.collect_gbw_files(lambda i: f".{i:03}{suffix}", start=1)

        # // Check for neb files
        neb_list = self.collect_gbw_files(lambda i: f"_im{i}{suffix}")

        if neb_list and scan_list:
            raise FileExistsError(
                "Both Scan and NEB type .gbw files found! Only one type should be present."
            )

        gbw_list.extend(scan_list or neb_list)

        return gbw_list

    def get_file(self, suffix: str, /, *, basename: str = "") -> Path:
        """
        Get path to file, by specifying file suffix (including the leading dot).
        Fullpath will be inferred from `self.working_dir` and `self.basename`.

        Parameters
        ----------
        suffix : str
            Suffix of file. Must include the leading dot.
        basename : str, default = ""
            Optional alternative basename to use instead of `self.basename`.
        """
        if not basename:
            basename = self.basename
        return self.working_dir / (basename + suffix)

    def _delete_files(
        self,
        basename: str | None = None,
        *,
        suffixes: Sequence[str] = (),
        keep: Iterable[Path] = (),
    ) -> None:
        """
        Delete files in `working_dir` belonging to the job with the given basename, i.e. files
        named `<basename>.*` or `<basename>_*`. Files of another job whose basename starts with
        `<basename>_` and that has its own input file (e.g. `job_restart.inp` for the basename
        `job`) are kept.

        Parameters
        ----------
        basename : str | None, default: None
            Basename of the job whose files should be deleted.
            If not given, `self.basename` is used.
        suffixes : Sequence[str], default: ()
            If given, treated as glob patterns that the file names must end with;
            only matching files are deleted.
            If empty, all files of the job are deleted.
        keep : Iterable[Path], default: ()
            Files that are not deleted, even if they belong to the job.

        Raises
        ------
        ValueError
            If no basename is available or if the basename contains path separators.
        """
        basename = basename if basename else self.basename
        # > Check whether there is a basename native to the `Output` instance if no basename given
        if not basename:
            raise ValueError("No basename specified")

        # > Check to ensure `basename` is not a file path
        if len(Path(basename).parts) > 1:
            raise ValueError(f"Basename must not contain path separators: {basename!r}")

        # > Files of the job are named "<basename>.*" or "<basename>_*", so that other files
        # > starting with the basename (e.g. "job2.xyz" for basename "job") are not touched
        patterns = (
            [f"{basename}.*", f"{basename}_*"]
            if not suffixes
            else [
                pattern
                for suffix in suffixes
                for pattern in (
                    f"{basename}{suffix}",
                    f"{basename}.*{suffix}",
                    f"{basename}_*{suffix}",
                )
            ]
        )
        files = {file for pattern in patterns for file in self.working_dir.glob(pattern)}
        kept = {Path(file).expanduser().resolve() for file in keep}

        # > Other jobs whose basename starts with "<basename>_" (e.g. "job_restart" for basename
        # > "job") are recognized by their own input file, and their files are not touched
        other_jobs = [
            file.stem for file in self.working_dir.glob(f"{basename}_*.inp") if file.is_file()
        ]

        def belongs_to_other_job(name: str) -> bool:
            return any(name.startswith((f"{other}.", f"{other}_")) for other in other_jobs)

        # > Delete all collected files
        for file in files:
            if (
                file.is_file()
                and file.resolve() not in kept
                and not belongs_to_other_job(file.name)
            ):
                file.unlink(missing_ok=True)

    def cleanup_files(self, basename: str | None = None, *, keep: Iterable[Path] = ()) -> None:
        """
        Delete all files in `working_dir` belonging to the job with the given basename, i.e.
        files named `<basename>.*` or `<basename>_*`. This includes files of the same basename
        with additional labels, for example `job_1.gbw` for the basename `job`, but not files
        such as `job2.xyz`. Files of another job whose basename starts with `<basename>_` and
        that has its own input file are kept, for example `job_restart.gbw` if
        `job_restart.inp` exists.

        Parameters
        ----------
        basename : str | None, default: None
            Basename of the job whose files should be deleted.
            If not given, `self.basename` is used.
        keep : Iterable[Path], default: ()
            Files that are not deleted, even if they belong to the job, e.g. input files.
        """
        self._delete_files(basename, keep=keep)

    def cleanup_temp_files(self, basename: str | None = None) -> None:
        """
        Delete temporary files in `working_dir` belonging to the job with the given basename.
        This includes files of the same basename with additional labels, for example
        `job_1.tmp` for the basename `job`.

        Parameters
        ----------
        basename : str | None, default: None
            Basename of the job whose temporary files should be deleted.
            If not given, `self.basename` is used.
        """
        temp_file_suffixes: tuple[str, ...] = (".tmp", ".proc", ".tmp.*", ".proc.*")
        self._delete_files(basename, suffixes=temp_file_suffixes)

    def _get_version(self) -> "OrcaVersion":
        """
        Gets the ORCA version from the property-JSON file or, if it has no version entry (e.g. for
        SURFF calculations), from the header of the ".out" file. A version entry in the
        property-JSON file is authoritative, so a null or invalid entry is not replaced by the
        version of the ".out" file.

        Raises
        ------
        ValueError
            If the version cannot be determined.
        """
        if self.property_json_data:
            status = self.property_json_data.get("calculation_status")
            if isinstance(status, dict) and "version" in status:
                return OrcaVersion.from_json(self.property_json_data)
        return OrcaVersion.from_output_file(self.get_outfile())

    def check_version(self) -> None:
        """
        Check if the ORCA version of the calculation fits to the minimally supported ORCA version
        of the current OPI version. The version is read from the property-JSON file or, if it has
        none, from the ".out" file.
        """
        try:
            version = self._get_version()
        except ValueError:
            warn("Could not determine ORCA version. Subsequent error might occur.")
        else:
            if not check_minimal_version(version):
                raise RuntimeError(f"Calculation was run with unsupported ORCA version: {version}")

    def _create_runner(self) -> "Runner":
        """Create a `Runner` object passing on `self.working_dir`."""
        return Runner(working_dir=self.working_dir)

    def create_missing_gbw_json(self, *, config: dict[str, Any] | None = None) -> bool:
        """
        Check if gbw JSON files are available and try to create missing files

        Parameters
        ----------
        config : dict[str | Any] | None, default = None
            Determine contents of gbw-json file.
            For details about the configuration refer to the ORCA manual "9.3.2 Configuration file"

        Returns
        ----------
        was_create : bool
            A boolean indicating if any file was created.
        """
        # // loop over files, check if present and create if missing
        was_created = False
        for index, file in enumerate(self.gbw_json_files):
            if not file.is_file():
                self.create_gbw_json(config=config, gbw_index=index)
                was_created = True
        return was_created

    def create_gbw_json(
        self,
        *,
        force: bool = False,
        config: dict[str, Any] | None = None,
        gbw_index: int | None = None,
        suffix: str = ".gbw",
    ) -> None:
        """
        Thin-wrapper around `Runner.create_jsons()`.
        Creates all `<basename>.json` file(s).

        Parameters
        ----------
        force : bool, default = False
            Overwrite any existing ORCA GBW JSON file.
        config : dict[str | Any] | None, default = None
            Determine contents of gbw-json file.
            For details about the configuration refer to the ORCA manual "9.3.2 Configuration file"
        gbw_index: int | None, default = None
            Index of gbw file in `self.gbw_json_files` for which json files will be generated.
            Negative indices count from the end. If it is None, all files will be generated. If the
            index is out of range, silently nothing is done.
        suffix: str, default: ".gbw"
            Suffix of the gbw file that will be used for json creation.
        """
        files_to_process: tuple[Path, ...]

        if gbw_index is not None:
            try:
                # single entry tuple to satisfy mypy
                files_to_process = (self.gbw_json_files[gbw_index],)
            except IndexError:
                return
        else:
            files_to_process = self.gbw_json_files

        for file in files_to_process:
            basename = file.stem
            runner = self._create_runner()
            runner.create_gbw_json(basename, config=config, force=force, suffix=suffix)

    def create_missing_property_json(self) -> bool:
        """
        Check if the property json file is available and try to create it if it is missing.

        Returns
        ----------
        was_create : bool
            A boolean indicating if the file was created.
        """
        if self.property_json_file and not self.property_json_file.is_file():
            self.create_property_json()
            return True
        return False

    def create_property_json(self, *, force: bool = False) -> None:
        """
        Wrapper around `Runner.create_property_json()`.
        Create the `.property.json` file based on self.property_json_file or if not present self.basename

        Parameters
        ----------
        force : bool, default = None
            Overwrite any existing ORCA property JSON file.
        """
        basename: str
        if self.property_json_file:
            basename = self.property_json_file.stem.split(".")[0]
        else:
            basename = self.basename
        runner = self._create_runner()
        runner.create_property_json(basename, force=force)

    def create_jsons(self, *, force: bool = False) -> None:
        """
        Thin-wrapper around `Runner.create_jsons()`.
        Create the `<basename>.json` and the `<basename>.property.json` file

        Parameters
        ----------
        force : bool, default: None
            Overwrite any existing ORCA property and GBW JSON files.
        """
        runner = self._create_runner()
        runner.create_jsons(self.basename, force=force)

    def get_outfile(self) -> Path:
        """
        The full path to the ".out" file.
        """
        return self.get_file(".out")

    def get_errfile(self) -> Path:
        """
        The full path to the ".err" file.
        The file only exists if ORCA or one of its helper programs wrote to stderr.
        """
        return self.get_file(".err")

    def terminated_normally(self) -> bool:
        """
        Determine if ORCA terminated normally, by looking for "ORCA TERMINATED NORMALLY" in the ".out" file.
        If the ".out" file does not exist, also return False.

        Returns
        -------
        bool
            True if "ORCA TERMINATED NORMALLY" is found in ".out" file else False
        """
        return self._has(has_terminated_normally)

    def _has(self, has_func: Callable[[Path], bool]) -> bool:
        outfile = self.get_outfile()
        try:
            return has_func(outfile)
        except FileNotFoundError:
            return False

    def error_messages(self) -> list[str]:
        """
        Return all known error messages found in the ORCA output file.
        Messages that ORCA and its helper programs write to stderr, e.g. of the MPI launcher,
        are looked up in the ".err" file, if it exists.
        Scanning stops early when a critical pattern is matched. Critical patterns are patterns that directly terminate ORCA.
        If the output file does not exist a corresponding error message is returned.

        Returns
        -------
        list[str]
            List of error message strings if any errors were detected, else an empty list.
        """
        outfile = self.get_outfile()
        try:
            return get_error_messages(outfile, self.get_errfile())
        except FileNotFoundError:
            return [f"Could not find output file: {outfile}"]

    def error_message(self) -> str:
        """
        Return the most important error message found in the ORCA output file or an empty string if no known error was detected.
        Messages that ORCA and its helper programs write to stderr, e.g. of the MPI launcher,
        are looked up in the ".err" file, if it exists.
        If the output file does not exist a corresponding error message is returned.

        Returns
        -------
        str
            Error message string if an error was detected, else an empty string.
        """
        outfile = self.get_outfile()
        try:
            return get_error_message(outfile, self.get_errfile())
        except FileNotFoundError:
            return f"Could not find output file: {outfile}"

    def scf_converged(self) -> bool:
        """
        Determine if ORCA SCF converged, by looking for "SUCCESS" in the ".out" file,
        or for the convergence message of the external xtb program.
        Check only if ORCA SCF was actually requested.
        If the ".out" file does not exist, also return False.

        Returns
        -------
        bool
            True if either message is found in ".out" file else False
        """
        return self._has(has_scf_converged)

    def casscf_converged(self) -> bool:
        """
        Determine if ORCA CAS-SCF converged, by looking for "THE CAS-SCF GRADIENT HAS CONVERGED" in the ".out" file.
        Check only if ORCA CAS-SCF was actually requested.
        If the ".out" file does not exist, also return False.

        Returns
        -------
        bool
            True if string is found in ".out" file else False
        """
        return self._has(has_casscf_converged)

    def cc_converged(self) -> bool:
        """
        Determine if ORCA coupled-cluster iterations converged, by looking for "The Coupled-Cluster iterations have converged" in the ".out" file.
        Check only if CC was actually requested.
        If the ".out" file does not exist, also return False.

        Returns
        -------
        bool
            True if string is found in ".out" file else False
        """
        return self._has(has_cc_converged)

    def autoci_converged(self) -> bool:
        """
        Determine if ORCA AUTOCI iterations (e.g. CCSD, CCSD(T)) converged, by looking for "Calculation CONVERGED in X iterations" in the ".out" file.
        If the ".out" file does not exist, also return False.

        Returns
        -------
        bool
            True if string is found in ".out" file else False
        """
        return self._has(has_autoci_converged)

    def geometry_optimization_converged(self) -> bool:
        """
        Determine if ORCA geometry optimization converged, by looking for "HURRAY" in the ".out" file.
        Check only if ORCA geometry optimization was actually requested.
        If the ".out" file does not exist, also return False.

        Returns
        -------
        bool
            True if "HURRAY" is found in ".out" file else False
        """
        return self._has(has_geometry_optimization_converged)

    def neb_converged(self) -> bool:
        """
        Determine if an ORCA NEB optimization converged, by looking for "H U R R A Y" in the ".out" file.
        Check only if an ORCA NEB optimization was actually requested.
        If the ".out" file does not exist, also return False.

        Returns
        -------
        bool
            True if "H U R R A Y" is found in ".out" file else False
        """
        return self._has(has_neb_converged)

    def print_graph(self, *, max_length: int = 3, depth: int = -1) -> None:
        """
        Prints a graph of the available properties in the output

        Parameters
        -------
        max_length : int, default = 3
            Maximum length of lists displayed in the graph printout
        depth : int, default = -1
            Maximum depth of the output tree that is printed. With the default -1 everything is printed.

        """
        print("Printing graph of property results:")
        if self.results_properties is not None:
            print(self.results_properties.graph(depth, max_list_length=max_length))
        else:
            print("No property results are available!")

        print("Printing graph of gbw results:")
        if self.results_gbw is not None:
            for i, result_gbw in enumerate(self.results_gbw):
                print(f"gbw results [{i}]:")
                if result_gbw is None:
                    print("Could not be read!")
                else:
                    print(result_gbw.graph(depth, max_list_length=max_length))
        else:
            print("No gbw results are available!")

    def run_orca_plot(
        self, stdin_list: list[str], *, gbw_file: Path | None = None, timeout: int = -1
    ) -> None:
        """
        Executes orca_plot and passes it an input list stdin_list that specifies what to plot.

        Parameters
        ----------
        stdin_list : list[str]
            Input list for interactive orca_plot session
        gbw_file : Path | None, default: None
            Gbw file used for plotting, if None is given {basename}.gbw in working_dir will be used.
        timeout : int, default: = -1
            Timeout in seconds to wait for ORCA process.
            If value is smaller than zero, wait indefinitely.

        Raises
        ----------
        ValueError
            If the input string is empty a ValueError is raised.
        FileNotFoundError
            If the gbwfile {basename}{suffix} is not found.
        """
        runner = self._create_runner()
        if gbw_file is None:
            gbw_file = self.get_file(".gbw")

        if not gbw_file.is_file():
            raise FileNotFoundError(f"The requested .gbw file is not available: ({gbw_file})")

        # if no input for orca_plot is given
        if not stdin_list:
            raise ValueError("No input (stdin_list) supplied for orca_plot, but input is required!")

        runner.run_orca_plot(gbw_file, stdin_list, timeout=timeout)

    def plot_mo(
        self,
        index: StrictNonNegativeInt,
        /,
        *,
        operator: StrictNonNegativeInt = 0,
        resolution: StrictNonNegativeInt = 40,
        timeout: int = 300,
        gbw_type: str | GbwSuffix = GbwSuffix.GBW,
        gbw_index: int = 0,
    ) -> CubeOutput | None:
        """
        Generates and returns the cube file for a molecular orbital by running the orca_plot binary.
        **Attention:** will terminate orca_plot after 300 seconds by default. If you plot something large you will have
        to adapt this threshold or set it to -1 for waiting indefinitely!

        Parameters
        ----------
        index: StrictNonNegativeInt
            Index of the MO to plot.
        operator : StrictNonNegativeInt, default = 0
            Operator of the MO, alpha MOs are indicated by 0 and beta MOs by 1.
        resolution: StrictNonNegativeInt, default = 40
            Resolution of the generated cube file. Higher numbers result in smoother plots, but also in longer orca_plot
            run time and a larger cube file.
        timeout: int, default = 300
            Time after which orca_plot will be stopped. 300 seconds should be sufficient for most MOs but when something
            large is plotted set this to a larger value or to -1 for waiting indefinitely long.
        gbw_type: str | GbwSuffix, default = GbwSuffix.GBW
            Type of the gbw file from which orbitals should be plotted.
        gbw_index: int, default = 0
            Non-negative index of gbw file in `self.gbw_json_files` that is used for plotting. Default 0 refers to the main gbw file.

        Returns
        -------
        CubeOutput | None
            Returns the cube output object or returns None if the cube file cannot be retrieved.
        """

        if isinstance(gbw_type, str):
            gbw_type = GbwSuffix(gbw_type)

        # > determine which gbw file to plot
        suffix = gbw_type.value
        gbw_file = self.gbw_json_files[gbw_index].with_suffix(suffix)

        return self._plot_orbital(
            gbw_file, index, operator=operator, resolution=resolution, timeout=timeout
        )

    def plot_nto(
        self,
        index: StrictNonNegativeInt,
        /,
        *,
        state: StrictPositiveInt,
        resolution: StrictNonNegativeInt = 40,
        timeout: int = 300,
    ) -> CubeOutput | None:
        """
        Generates and returns the cube file for a natural transition orbital (NTO) of an excited
        state by running the orca_plot binary.
        Requires a calculation of excited states (e.g. TD-DFT or CIS) in which the NTOs were
        requested with `donto` in the `%tddft`/`%cis` block. ORCA then saves the NTOs of the singlet
        state `state` in the file `<basename>.s<state>.nto`.
        **Attention:** will terminate orca_plot after 300 seconds by default. If you plot something large you will have
        to adapt this threshold or set it to -1 for waiting indefinitely!

        Parameters
        ----------
        index: StrictNonNegativeInt
            Index of the NTO to plot. The NTO pairs are listed in the ORCA output, e.g. `20a -> 21a`
            for the hole NTO 20 and the particle NTO 21.
        state: StrictPositiveInt
            Excited state whose NTOs are plotted, counting from 1 as in the ORCA output.
        resolution: StrictNonNegativeInt, default = 40
            Resolution of the generated cube file. Higher numbers result in smoother plots, but also in longer orca_plot
            run time and a larger cube file.
        timeout: int, default = 300
            Time after which orca_plot will be stopped. 300 seconds should be sufficient for most NTOs but when
            something large is plotted set this to a larger value or to -1 for waiting indefinitely long.

        Returns
        -------
        CubeOutput | None
            Returns the cube output object or returns None if the cube file cannot be retrieved.

        Raises
        ------
        FileNotFoundError
            If the NTO file of the requested state does not exist.
        """
        nto_file = self.get_file(f".s{state}.nto")
        return self._plot_orbital(nto_file, index, resolution=resolution, timeout=timeout)

    def _plot_orbital(
        self,
        orbital_file: Path,
        index: StrictNonNegativeInt,
        /,
        *,
        operator: StrictNonNegativeInt = 0,
        resolution: StrictNonNegativeInt = 40,
        timeout: int = 300,
    ) -> CubeOutput | None:
        """
        Runs orca_plot to generate the cube file of an orbital stored in `orbital_file`.

        Parameters
        ----------
        orbital_file: Path
            File holding the orbitals, e.g. a .gbw, .loc or .nto file.
        index: StrictNonNegativeInt
            Index of the orbital to plot.
        operator : StrictNonNegativeInt, default = 0
            Operator of the orbital, alpha orbitals are indicated by 0 and beta orbitals by 1.
        resolution: StrictNonNegativeInt, default = 40
            Resolution of the generated cube file.
        timeout: int, default = 300
            Time after which orca_plot will be stopped, -1 for waiting indefinitely long.

        Returns
        -------
        CubeOutput | None
            Returns the cube output object or returns None if the cube file cannot be retrieved.
        """
        operator_list = ["a", "b"]

        # > Define input string for orca_plot.
        # > If anything goes wrong orca_plot should exit.
        stdin_list = [
            "1",  # Select type of plot
            "1",  # Enter MO plot
            "2",  # Select index of orbital
            str(index),  # Enter index
            "3",  # Select alpha/beta operator
            str(operator),  # Enter alpha/beta (0/1)
            "4",  # Select the resolution (grid size) settings
            str(resolution),  # Enter resolution
            "6",  # Select the output format
            "7",  # Request cube file format
            "12",  # Perform the plotting
            "13",  # Exit the program
        ]

        self.run_orca_plot(stdin_list, timeout=timeout, gbw_file=orbital_file)

        # > orca_plot names the cube file after the orbital file, e.g. `job.s3.mo20a.cube`
        # > for the orbital file `job.s3.nto`
        cube_file = self.get_file(
            f".mo{index}{operator_list[operator]}.cube", basename=orbital_file.stem
        )

        if not cube_file.is_file():
            return None

        return CubeOutput(cube_file)

    def plot_density(
        self,
        /,
        *,
        resolution: StrictNonNegativeInt = 40,
        timeout: int = 600,
        suffix: str = ".scfp",
        gbw_index: int = 0,
    ) -> CubeOutput | None:
        """
        Generates and returns the cube file for the density by running the orca_plot binary.
        **Attention:** will terminate orca_plot after 600 seconds by default. If you plot something large you will have
        to adapt this threshold or set it to -1 for waiting indefinitely!

        Parameters
        ----------
        resolution: StrictNonNegativeInt, default=40
            Resolution of the generated cube file. Higher numbers result in smoother plots, but also in longer orca_plot
            run time and a larger cube file.
        timeout: int, default: 600
            Time after which orca_plot will be stopped. 600 seconds should be sufficient for most MOs but when something
            large is plotted set this to a larger value or to -1 for waiting indefinitely long.
        suffix: str, default: ".scfp"
            suffix for selecting different densities, e.g., FOD via ".scfp_fod".
        gbw_index: int, default = 0
            Non-negative index of gbw file in `self.gbw_json_files` that is used for plotting. Default 0 refers to the main gbw file.

        Returns
        -------
        CubeOutput | None
            Returns the cube output object or returns None if the cube file cannot be retrieved.
        """
        gbw_file = self.gbw_json_files[gbw_index].with_suffix(".gbw")

        # > Define input string for orca_plot.
        # > If anything goes wrong orca_plot should exit.
        stdin_list = [
            "1",  # Select type of plot
            "2",  # Enter density plot
            "n",  # Do not use the default density
            f"{self.basename}{suffix}",  # Select density name
            "4",  # Select the resolution (grid size) settings
            str(resolution),  # Enter resolution
            "6",  # Select the output format
            "7",  # Request cube file format
            "12",  # Perform the plotting
            "13",  # Exit the program
        ]
        self.run_orca_plot(stdin_list, timeout=timeout, gbw_file=gbw_file)

        # > get the resulting cube file as string
        cube_file = self.get_file(".eldens.cube", basename=gbw_file.stem)

        if not cube_file.is_file():
            return None

        return CubeOutput(cube_file)

    def plot_spin_density(
        self,
        /,
        *,
        resolution: StrictNonNegativeInt = 40,
        timeout: int = 600,
        suffix: str = ".scfp",
        gbw_index: int = 0,
    ) -> CubeOutput | None:
        """
        Generates and returns the cube file for the spin-density by running the orca_plot binary. Note that for RHF/RKS
        calculations the density will be returned.
        **Attention:** will terminate orca_plot after 600 seconds by default. If you plot something large you will have
        to adapt this threshold or set it to -1 for waiting indefinitely!

        Parameters
        ----------
        resolution: StrictNonNegativeInt, default=40
            Resolution of the generated cube file. Higher numbers result in smoother plots, but also in longer orca_plot
            run time and a larger cube file.
        timeout: int, default = 600
            Time after which orca_plot will be stopped. 600 seconds should be sufficient for most MOs but when something
            large is plotted set this to a larger value or to -1 for waiting indefinitely long.
        suffix: str, default: ".scfp"
            suffix for selecting different densities, e.g., FOD via ".scfp_fod".
        gbw_index: int, default = 0
            Non-negative index of gbw file in `self.gbw_json_files` that is used for plotting. Default 0 refers to the main gbw file.

        Returns
        -------
        CubeOutput | None
            Returns the cube output object or returns None if the cube file cannot be retrieved.
        """
        gbw_file = self.gbw_json_files[gbw_index].with_suffix(".gbw")
        # > Define input string for orca_plot.
        # > If anything goes wrong orca_plot should exit.
        stdin_list = [
            "1",  # Select type of plot
            "3",  # Enter spin density plot
            "n",  # Do not use the default density
            f"{self.basename}{suffix}",  # Select density name
            "4",  # Select the resolution (grid size) settings
            str(resolution),  # Enter resolution
            "6",  # Select the output format
            "7",  # Request cube file format
            "12",  # Perform the plotting
            "13",  # Exit the program
        ]
        self.run_orca_plot(stdin_list, timeout=timeout, gbw_file=gbw_file)

        # > get the resulting cube file as string
        cube_file = self.get_file(".spindens.cube", basename=gbw_file.stem)

        if not cube_file.is_file():
            return None

        return CubeOutput(cube_file)

    def _safe_get(self, *attrs: str | int, fallback: bool = False) -> Any | None:
        """
        Safely access a nested chain of attributes or list indices on the output object.

        This method walks through a sequence of attributes (str) or indices (int),
        returning the nested value if all lookups succeed and none of the intermediate
        objects are None. If any step fails—due to a missing attribute, invalid index,
        or None encountered in the chain—it returns None.

        If the chain starts with results (`results_properties` or `results_gbw`) that were not
        parsed, `OpiOutputNotParsedError` is raised instead, as this is a usage error. Getters with
        a `.out` file fallback get None instead if the property JSON is unavailable and the `.out`
        file exists, see `_can_use_outfile_fallback()`.
        Indices chosen by the user (geometry or gbw index) are not validated here, please use
        `_get_geometry_data()` or `_get_gbw_data()` for them.

        Parameters
        ----------
        *attrs : str | int
            A sequence of strings (attribute names) and/or integers (list or indexable
            container indices) that define the path to follow.
        fallback : bool, default: False
            Whether the getter uses the `.out` file fallback.

        Returns
        -------
        Any | None
            The resolved value at the end of the access path if all steps succeed;
            otherwise, None. Should be cast into the correct type for usage.

        Raises
        ------
        OpiOutputNotParsedError
            If the requested results were not parsed and the `.out` file fallback cannot be used.

        Examples
        --------
            self._safe_get("results_properties", "calculation_info", "charge")
            is equivalent to:
            self.results_properties.calculation_info.charge
            but returns None if any part of the chain is missing or None, in a mypy-friendly way.
        """
        if (
            attrs
            and attrs[0] in self._PARSED_RESULTS_MISSING_ERRORS
            and getattr(self, str(attrs[0])) is None
        ):
            if fallback and self._can_use_outfile_fallback():
                return None
            raise OpiOutputNotParsedError(
                self._PARSED_RESULTS_MISSING_ERRORS[str(attrs[0])].format(basename=self.basename)
            )
        return self._walk(self, *attrs)

    def _can_use_outfile_fallback(self) -> bool:
        """
        Whether getters with a `.out` file fallback may use it instead of the unparsed
        property JSON. This requires the `.out` file to exist and the property JSON to be
        unavailable, i.e., parsing it failed, was skipped with `read_prop_json=False`, or the file
        does not exist. A property JSON that exists, but was never parsed, means that
        `Output.parse()` was not called.

        Returns
        -------
        bool
            True if the `.out` file fallback may be used.
        """
        if not self.get_outfile().is_file():
            return False
        if self._property_parse_attempted:
            return True
        property_json_file = self.property_json_file or self.get_file(".property.json")
        return not property_json_file.is_file()

    @staticmethod
    def _walk(current: Any, /, *attrs: str | int) -> Any | None:
        """
        Follow a chain of attributes (str) or list indices (int) starting at `current`.
        Returns None if any step fails or None is encountered in the chain.

        Parameters
        ----------
        current : Any
            Object to start from.
        *attrs : str | int
            Path to follow.

        Returns
        -------
        Any | None
            The resolved value or None.
        """
        for attr in attrs:
            if current is None:
                return None
            try:
                if isinstance(attr, int) and isinstance(current, list):
                    current = current[attr]
                elif isinstance(attr, str):
                    current = getattr(current, attr)
                else:
                    return None
            except (AttributeError, IndexError, TypeError):
                return None
        return current

    def _select_by_index(self, items: Sequence[Any], index: int, name: str, /) -> Any:
        """
        Select the item with a user-chosen index from a list.

        Parameters
        ----------
        items : Sequence[Any]
            List to select from.
        index : int
            Index of the item, negative indices count from the end.
        name : str
            Name of the items for the error message.

        Returns
        -------
        Any
            The selected item.

        Raises
        ------
        OpiOutputIndexError
            If `index` is out of range.
        """
        if not -len(items) <= index < len(items):
            raise OpiOutputIndexError(
                f"Index {index} is out of range: the output of '{self.basename}' contains"
                f" {len(items)} {name}."
            )
        return items[index]

    @staticmethod
    def _check_index(index: Any, name: str, /) -> int:
        """
        Check that a user-chosen index is an integer. Everything Python accepts as an index
        (e.g. `numpy.int64`) is accepted and converted to `int`.

        Parameters
        ----------
        index : Any
            Index to check.
        name : str
            Name of the indexed list for the error message.

        Returns
        -------
        int
            The index as `int`.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        """
        try:
            return operator.index(index)
        except TypeError:
            raise TypeError(f"Index into the {name} has to be an integer, got {index!r}.") from None

    def _get_geometry_data(
        self, index: int, /, *attrs: str | int, fallback: bool = False
    ) -> Any | None:
        """
        Safely access `self.results_properties.geometries[index].<attrs>`.
        If the property JSON contains no geometries (e.g. GFN-FF), None is returned without
        checking the index; getters with `.out` file fallback check it in `_find_in_outfile()`.

        Parameters
        ----------
        index : int
            User-chosen index of the geometry.
        *attrs : str | int
            Path to follow within the geometry, see `_safe_get()`.
        fallback : bool, default: False
            Whether the getter uses the `.out` file fallback, see `_safe_get()`. The index is
            then checked by `_find_in_outfile()`, if the property JSON is unavailable.

        Returns
        -------
        Any | None
            The resolved value or None.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        # > Check the index type first, so that a wrong type is reported in any case
        index = self._check_index(index, "geometries")
        geometries = self._safe_get("results_properties", "geometries", fallback=fallback)
        if not geometries:
            return None
        # > The index is checked against the geometries and raises if it is out of range, whereas
        # > the path within the geometry returns None if a value is missing (e.g. not calculated)
        geometry = self._select_by_index(geometries, index, "geometries")
        return self._walk(geometry, *attrs)

    def _get_gbw_data(self, index: int, /, *attrs: str | int) -> Any | None:
        """
        Safely access `self.results_gbw[index].<attrs>`.

        Parameters
        ----------
        index : int
            User-chosen index of the gbw results, which is the index of the file in
            `self.gbw_json_files`.
        *attrs : str | int
            Path to follow within the gbw results, see `_safe_get()`.

        Returns
        -------
        Any | None
            The resolved value or None, which includes that the gbw JSON file could not be read.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `index` is out of range, which includes that no gbw results were found.
        """
        # > Check the index type first, so that a wrong type is reported in any case
        index = self._check_index(index, "gbw results")
        results_gbw = cast(list[GbwResults | None], self._safe_get("results_gbw"))
        # > The index is checked against the gbw results and raises if it is out of range, whereas
        # > the path within the gbw results returns None if a value is missing
        result_gbw = self._select_by_index(results_gbw, index, "gbw results")
        return self._walk(result_gbw, *attrs)

    def _get_float_with_outfile_fallback(
        self,
        index: int,
        attrs: tuple[str | int, ...],
        search_for: str,
        field: int,
        /,
        *,
        fallback: bool,
        last_if_missing: bool = False,
    ) -> float | None:
        """
        Get a float of the geometry with `index` from the property JSON or, if `fallback` is True
        and the JSON is unavailable or lacks it, from the `.out` file.

        Parameters
        ----------
        index : int
            User-chosen index of the geometry.
        attrs : tuple[str | int, ...]
            Path to the value within the geometry of the property JSON, see `_get_geometry_data()`.
        search_for : str
            String marking the line of the value in the `.out` file.
        field : int
            Field of the value in that line, see `Grepper.search()`.
        fallback : bool
            Whether the `.out` file fallback is used.
        last_if_missing : bool, default: False
            See `_find_in_outfile()`.

        Returns
        -------
        float | None
            The value, or None if it is not found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        value = self._get_geometry_data(index, *attrs, fallback=fallback)
        if value is not None:
            return cast(float, value)
        if not fallback:
            return None

        (occurrence,) = self._find_in_outfile(index, search_for, last_if_missing=last_if_missing)
        if occurrence is None:
            return None
        return get_float_from_line(self.get_outfile(), search_for, occurrence, field, strict=False)

    def _find_in_outfile(
        self, index: int, /, *search_for: str, last_if_missing: bool = False
    ) -> list[int | None]:
        """
        Find the occurrences of strings in the `.out` file that belong to the geometry with `index`.

        ORCA usually prints a "CARTESIAN COORDINATES (ANGSTROEM)" block for every geometry, so the
        section of a geometry reaches from its coordinates block to the next one. Values that ORCA
        prints only for some geometries (e.g. the gradients of an ExtOpt run) are thereby assigned
        to the correct geometry. If a section contains a string several times, the last occurrence
        is used. If the number of sections does not match the geometries of the property JSON,
        only the final geometry is assigned, to the last section. If the `.out` file contains no
        coordinates blocks at all (e.g. for some xTB jobs), `index` counts the occurrences instead.

        Parameters
        ----------
        index : int
            User-chosen index of the geometry.
        *search_for : str
            Strings marking the values in the `.out` file.
        last_if_missing : bool, default: False
            Use the last occurrence in the file if the section of the final geometry contains none,
            e.g. for the energy of an optimization that was aborted.

        Returns
        -------
        list[int | None]
            For each string, its occurrence (counting from 0) or None if the geometry has none.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If neither the property results were parsed nor the `.out` file exists.
        OpiOutputIndexError
            If `index` is out of range of the geometries in the property JSON or, if it contains
            none, in the `.out` file.
        """
        index = self._check_index(index, "geometries")
        geometries = self._safe_get("results_properties", "geometries", fallback=True)

        # > Assign every occurrence to the geometry of the preceding coordinates block, counting
        # > from 0 (-1 before the first block)
        num_blocks: int = 0
        occurrences: list[list[int]] = [[] for _ in search_for]
        for line in get_lines_with_strings(self.get_outfile(), GEOMETRY_BLOCK, *search_for) or []:
            num_blocks += GEOMETRY_BLOCK in line
            for found, string in zip(occurrences, search_for):
                if string in line:
                    found.append(num_blocks - 1)

        # > Check the index against the geometries of the property JSON or of the `.out` file
        if geometries:
            num_geometries = len(geometries)
            self._select_by_index(geometries, index, "geometries")
        else:
            num_geometries = num_blocks or max(map(len, occurrences))
            name = "geometries" if num_blocks else "values"
            if num_geometries and not -num_geometries <= index < num_geometries:
                raise OpiOutputIndexError(
                    f"Index {index} is out of range: the output file of '{self.basename}'"
                    f" contains {num_geometries} {name}."
                )
        if not num_geometries:
            return [None] * len(search_for)
        index %= num_geometries
        is_final = index == num_geometries - 1

        # > Without any geometries, the index counts the occurrences
        if not num_blocks and not geometries:
            return [index if index < len(found) else None for found in occurrences]

        # > Geometry of the `.out` file that belongs to the requested one
        if num_blocks == num_geometries:
            geometry = index
        elif is_final:
            geometry = num_blocks - 1
        else:
            return [None] * len(search_for)

        result: list[int | None] = []
        for found in occurrences:
            in_geometry = [
                i for i, found_geometry in enumerate(found) if found_geometry == geometry
            ]
            if in_geometry:
                result.append(in_geometry[-1])
            elif last_if_missing and is_final and found:
                result.append(len(found) - 1)
            else:
                result.append(None)
        return result

    def get_hftype(self, index: int = 0) -> Hftyp | None:
        """
        Get the HFType from GBW json file.

        Parameters
        -------
        index: int, default: 0
            Index of the gbw file in `self.gbw_json_files` for which the hftype should be retrieved.
            Negative indices count from the end. Default 0 refers to the main gbw file.

        Returns
        -------
        hftype : Hftyp | None
            The HFType or None if it is not available.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """
        hftype = self._get_gbw_data(index, "molecule", "hftyp")
        if hftype is not None:
            hftype = cast(str, hftype)
            try:
                hftype = Hftyp(hftype)
                return hftype
            except ValueError:
                return None
        else:
            return None

    def get_charge(self, *, fallback: bool = True) -> StrictInt | None:
        """
        Get the molecular charge.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        fallback : bool, default: True
            If True and the JSON output is unavailable, attempt to parse the charge from the
            plain-text `.out` file by grepping for "Total Charge           Charge".
            This line is present in standard ORCA output but not for external methods
            such as GFN-FF or runs that failed early. In that case the charge is taken from the
            coordinate line of the input file echoed in the `.out` file (e.g. "* xyz 0 1").
            None is returned if this fails as well.

        Returns
        -------
        charge : StrictInt | None

        Raises
        ------
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        """
        charge = self._safe_get(
            "results_properties", "calculation_info", "charge", fallback=fallback
        )

        if charge is not None:
            return cast(StrictInt, charge)

        if not fallback:
            return None

        raw = get_float_from_line(
            self.get_outfile(), "Total Charge           Charge", 0, -1, strict=False
        )
        if raw is not None:
            return int(raw)

        charge_mult = get_charge_and_mult_from_input(self.get_outfile())
        if charge_mult is None:
            return None
        return charge_mult[0]

    def get_mult(self, *, fallback: bool = True) -> StrictPositiveInt | None:
        """
        Get the molecular electron multiplicity.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        fallback : bool, default: True
            If True and the JSON output is unavailable, attempt to parse the multiplicity
            from the plain-text `.out` file by grepping for "Multiplicity           Mult".
            This line is present in standard ORCA output but not for external methods
            such as GFN-FF or runs that failed early. In that case the multiplicity is taken from
            the coordinate line of the input file echoed in the `.out` file (e.g. "* xyz 0 1").
            None is returned if this fails as well.

        Returns
        -------
        mult : StrictPositiveInt | None

        Raises
        ------
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        """
        mult = self._safe_get("results_properties", "calculation_info", "mult", fallback=fallback)

        if mult is not None:
            return cast(StrictPositiveInt, mult)

        if not fallback:
            return None

        raw = get_float_from_line(
            self.get_outfile(), "Multiplicity           Mult", 0, -1, strict=False
        )
        if raw is not None:
            return int(raw)

        charge_mult = get_charge_and_mult_from_input(self.get_outfile())
        if charge_mult is None:
            return None
        return charge_mult[1]

    def get_nelectrons(
        self, *, spin_resolved: bool = False
    ) -> tuple[int, int | None] | tuple[None, None]:
        """
        Get the number of electrons from property results. If requested separated into alpha and beta.

        Parameters
        -------
        spin_resolved: bool, default=False
            If True, the numbers of electrons are returned as alpha and beta electrons separately, if False,
            the total number of electrons is returned.

        Returns
        -------
        nalpha : int | None
            * None: if no electrons could be retrieved, or no multiplicity for spin resolution is available.
            * int:
                * if `spin_resolved == False`, the total number of electrons
                * if `spin_resolved == True`, the number of alpha electrons.
        nbeta : int | None
            * None:
                * if no electrons could be retrieved, or no multiplicity for spin resolution is available.
                * if `spin_resolved == False`
            * int : number of beta electrons (requires `spin_resolved == True`)

        Raises
        ------
        OpiOutputNotParsedError
            If the property results were not parsed.
        """
        nel = self._safe_get("results_properties", "calculation_info", "numofelectrons")

        if nel is not None:
            nel = cast(int, nel)
        else:
            return None, None

        # > Return total number of electrons
        if not spin_resolved:
            return nel, None

        # > Get the electron spin multiplicity
        mult = self.get_mult()
        if mult is None:
            return None, None

        # > Calculate amount of alpha and beta electrons, which differ by mult - 1
        nalpha = (nel + mult - 1) // 2
        nbeta = nel - nalpha

        # > Return spin resolved number of electrons
        return nalpha, nbeta

    def get_nbf(self) -> StrictNonNegativeInt | None:
        """
        Get the number of basis functions (nbf) from the json properties file.

        Returns
        -------
        nbf : StrictNonNegativeInt | None

        Raises
        ------
        OpiOutputNotParsedError
            If the property results were not parsed.
        """
        nbf = self._safe_get("results_properties", "calculation_info", "numofbasisfuncts")

        if nbf is not None:
            nbf = cast(StrictNonNegativeInt, nbf)

        return nbf

    def get_timings(self) -> CalculationTiming | None:
        """
        Get the timings (in seconds) of the individual calculation steps and their total.

        Returns
        -------
        timings : CalculationTiming | None
            Timings of the calculation or None if the output contains none.

        Raises
        ------
        OpiOutputNotParsedError
            If the property results were not parsed.
        """
        timings = self._safe_get("results_properties", "calculation_timings")

        if timings is not None:
            timings = cast(CalculationTiming, timings)

        return timings

    def get_final_energy(
        self, *, index: int = -1, fallback: bool = True
    ) -> StrictFiniteFloat | None:
        """
        Easy access to the final single point energy.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the energy should be returned. The default -1 refers to the final geometry.
        fallback : bool, default: True
            If True and the JSON output is unavailable or lacks the energy, attempt to parse the energy
            from the plain-text `.out` file by grepping for "FINAL SINGLE POINT ENERGY" in the section of the
            requested geometry. If a geometry optimization was aborted before the energy of its last geometry
            was calculated, the last calculated energy is returned for the final geometry.

        Returns
        ----------
        final_energy: StrictFiniteFloat | None
            Returns the final energy of the ORCA calculation or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """

        return self._get_float_with_outfile_fallback(
            index,
            ("single_point_data", "finalenergy"),
            FINAL_ENERGY,
            -1,
            fallback=fallback,
            last_if_missing=True,
        )

    def get_energies(self, *, index: int = -1) -> dict[str, Energy] | None:
        """
        Return a dictionary with different energy types for the geometry at a given index.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the energy should be returned. The default -1 refers to the final geometry.

        Returns
        -------
        energy_dict : dict[str, Energy] | None
            Dictionary where keys identify the energy type. If multiple energies of the same type are present, an index is
            appended after the first one, e.g., SCF, SCF_1, SCF_2, etc. If no energy for the requested index is available None is returned.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.

        Notes
        -----
        Common keys include:
            - **Unknown**     : No information about the energy is provided.
            - **SCF**         : SCF energy from HF, DFT, or SQM methods.
            - **MDCI(SD)**    : Typically the (DLPNO-)CCSD energy.
            - **MDCI(SD(T))** : Typically the (DLPNO-)CCSD(T) energy.
            - **CASSCF**      : CASSCF energy.
            - **MP2**         : MP2 energy.
            - **TDA/CIS**     : TDA-TD-DFT or CIS energy.

        The keys are the names that ORCA gives the energy types, so plain strings are the natural
        way to look an energy up. For reference, `EnergyType` enumerates and documents the known
        names; as its members are plain strings, they can be used for the lookup as well, e.g.
        `output.get_energies()[EnergyType.MDCI_SD_T]`.

        Only the energies of ORCA's energy list are reported here. The corrections that ORCA adds on
        top of them, e.g. the dispersion correction, are included by
        `Output.get_final_energy_components()`.
        """

        # > Energy dict to populate & return
        energy_dict: dict[str, Energy] = {}

        # > Get the list of energies to be converted to a dictionary
        energy_list = self._get_geometry_data(index, "energy")

        if energy_list is not None:
            energy_list = cast(EnergyList, energy_list)
        else:
            return None

        for energy in energy_list:
            base_key = energy.method if energy.method else "Unknown"
            key = base_key
            # > Add index at the end if multiple energies of the same type are present
            counter = 1
            while key in energy_dict:
                key = f"{base_key}_{counter}"
                counter += 1
            energy_dict[key] = energy

        return energy_dict

    def get_final_energy_components(self, *, index: int = -1) -> dict[str, Energy] | None:
        """
        Return a dictionary with all energy components that contribute to the final energy of the
        geometry at a given index, i.e. the energies of `Output.get_energies()` plus the corrections
        that ORCA adds on top of the total energy of the electronic structure method.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the energy components should be returned. The default -1 refers
            to the final geometry.

        Returns
        -------
        dict[str, Energy] | None
            Dictionary where the keys identify the energy component, following the conventions of
            `Output.get_energies()`. None if the output contains no energy component for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.

        Notes
        -----
        On top of the keys of `Output.get_energies()`, the corrections that ORCA reports outside of
        its energy list are included:
            - **VdW** : Dispersion correction (e.g. D3 or D4).
            - **gCP** : Geometrical counterpoise correction. ORCA reports the plain gCP correction
              (e.g. r2SCAN-3c), the combined gCP+basis set correction (e.g. HF-3c) and the
              short-range basis (SRB) correction (e.g. B97-3c) in the same field, so all of them
              show up under this key.

        The corrections are wrapped into `Energy` objects carrying only the method and the energy
        itself, so their value is accessed the same way as for the other entries, i.e. via the
        `Energy.energy` property. Everything else that ORCA reports about them is available from
        `Output.get_vdw_correction()` and `Output.get_gcp_correction()`.

        Adding the corrections to the total energy of the highest-level method present yields
        `Output.get_final_energy()`. Mind that the energies of the lower-level methods are listed as
        well (e.g. `SCF` next to `MP2`), hence summing up all entries generally does not give the
        final energy. For excited-state methods like EOM-CCSD, ORCA reports the first excited
        state as the final energy, no matter how many roots were calculated, while the components
        refer to the ground state, so they add up to the ground state and the excitation energy of
        the first root is missing from them.

        Not every energy that ORCA can report shows up here: methods whose results are not modelled
        as an `Energy` have their own getters, namely `Output.get_rocis_energies()` and
        `Output.get_cipsi_energies()`.
        """

        # > Energies of ORCA's energy list, the corrections are added on top of them
        energy_components: dict[str, Energy] = self.get_energies(index=index) or {}

        # > Add the corrections that ORCA reports outside of the energy list. Only the correction
        # > itself is carried over, the full models are returned by their own getters.
        vdw_correction = self.get_vdw_correction(index=index)
        gcp_correction = self.get_gcp_correction(index=index)
        corrections: tuple[tuple[str, StrictFiniteFloat | None], ...] = (
            ("VdW", vdw_correction.vdw if vdw_correction is not None else None),
            ("gCP", gcp_correction.gcp_energy if gcp_correction is not None else None),
        )
        for key, correction in corrections:
            if correction is None:
                continue
            energy_components[key] = Energy(method=key, totalenergy=[[correction]])

        return energy_components or None

    def get_vdw_correction(self, *, index: int = -1) -> VdwCorrection | None:
        """
        Easy access to the dispersion correction (in Eh).
        Requires a method with a dispersion correction (e.g. D3, D4 or a composite method).

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the correction should be returned. The default -1 refers to
            the final geometry.

        Returns
        -------
        VdwCorrection | None
            Returns the dispersion correction, which contains the correction itself and, if requested,
            its atomic decomposition (ADLD), or None if the ORCA output does not contain it for the
            requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """
        vdw_correction = self._get_geometry_data(index, "vdw_correction")

        if vdw_correction is not None:
            vdw_correction = cast(VdwCorrection, vdw_correction)

        return vdw_correction

    def get_gcp_correction(self, *, index: int = -1) -> GcpEnergy | None:
        """
        Easy access to the geometrical counterpoise correction (in Eh).
        Requires a method with a gCP correction (e.g. a composite method like r2SCAN-3c).

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the correction should be returned. The default -1 refers to
            the final geometry.

        Returns
        -------
        GcpEnergy | None
            Returns the gCP correction, which also covers the gCP+basis set correction of HF-3c and the
            SRB correction of B97-3c, or None if the ORCA output does not contain it for the requested
            index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """
        gcp_correction = self._get_geometry_data(index, "gcp_energy")

        if gcp_correction is not None:
            gcp_correction = cast(GcpEnergy, gcp_correction)

        return gcp_correction

    def get_rocis_energies(self, *, index: int = -1) -> RoCisEnergy | None:
        """
        Easy access to the energies (in Eh) of a restricted open-shell CI calculation.
        Requires a ROCIS calculation.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the energies should be returned. The default -1 refers to
            the final geometry.

        Returns
        -------
        RoCisEnergy | None
            Returns the ROCIS energies, which contain the total energy of the lowest root, the
            reference and correlation energy and the energies of all roots, or None if the ORCA
            output does not contain them for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """
        rocis_energies = self._get_geometry_data(index, "rocis_energies")

        if rocis_energies is not None:
            rocis_energies = cast(RoCisEnergy, rocis_energies)

        return rocis_energies

    def get_cipsi_energies(self, *, index: int = -1) -> CiPsi | None:
        """
        Easy access to the energies (in Eh) of an iterative CI calculation.
        Requires an ICE-CI/CIPSI calculation (`%ice` block).

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the energies should be returned. The default -1 refers to
            the final geometry.

        Returns
        -------
        CiPsi | None
            Returns the CIPSI energies, which contain the final energy and the energies of all
            roots, or None if the ORCA output does not contain them for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """
        cipsi_energies = self._get_geometry_data(index, "cipsi_energies")

        if cipsi_energies is not None:
            cipsi_energies = cast(CiPsi, cipsi_energies)

        return cipsi_energies

    def get_gradient(
        self, *, index: int = -1, fallback: bool = True
    ) -> list[StrictFiniteFloat] | None:
        """
        Easy access to the nuclear gradient

        This getter has a `.out` file fallback.

        Parameters
        ----------
        index : int, default: -1
            index of geometry for which the gradient is to be returned. The default -1 refers to the final geometry.
            **Attention:** In a normal geometry optimization ORCA does not calculate the gradient for the final
            geometry, so the default index will return None. You can request the gradient for the structure one step
            before the final one with the index -2. For most intents and purposes, the last and second to last
            geometries, energies and gradients are the same within the given tolerances. This also applies if the
            gradient is taken from the `.out` file.
        fallback : bool, default: True
            If True and the JSON output is unavailable or lacks the gradient, attempt to parse the gradient
            from the plain-text `.out` file by grepping for "CARTESIAN GRADIENT" in the section of the
            requested geometry.

        Returns
        ----------
        list[StrictFiniteFloat] | None
            Returns nuclear gradient (packed in order x1, y1, z1, x2 y2, z2, ... in Eh/Bohr) for the given index
            or None if it cannot be obtained.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        # > Safely get the gradient
        gradient = self._get_geometry_data(index, "nuclear_gradient", 0, "grad", fallback=fallback)

        # > Cast them into the correct type
        if gradient is not None:
            gradient = cast(list[list[StrictFiniteFloat]], gradient)
            return [inner[0] for inner in gradient]

        if not fallback:
            return None

        return self._grep_gradient(index)

    def get_structure(
        self, *, index: int = -1, with_fragments: bool = True, fallback: bool = True
    ) -> Structure | None:
        """
        Returns structure from ORCA job as Structure object (by default the final structure).
        Returns None if no structure is available.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        index : int, default: -1
            index of geometry to return. The default -1 refers to the final geometry.
        with_fragments : bool, default: True
            whether the fragment IDs should be added as well to the structure (if available)
        fallback : bool, default: True
            If True and the JSON output is unavailable or lacks the structure, attempt to parse the structure
            from the plain-text `.out` file by grepping for "CARTESIAN COORDINATES (ANGSTROEM)". This is useful for recovering
            structures from failed or incomplete geometry optimisations where no JSON was written.
            If the `.out` file holds no coordinates, the final
            structure is read from the `<basename>.xyz` file written by ORCA.

        Returns
        ----------
        structure: Structure | None
            Returns structure object generated from the output for the given index or None if no structure is available.
            Its charge and multiplicity are None if they cannot be determined from the output.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """

        atoms: list[Atom] = []
        # > Get Cartesian coordinates
        cartesians = self._get_cartesians(index, fallback=fallback)

        if cartesians is None:
            if not fallback:
                return None
            structure = self._grep_structure(index)
            if structure is None and index == -1:
                # > The `.xyz` file only holds the final structure
                structure = self._read_xyz_structure()
            return structure

        for line in cartesians:
            elem, x_au, y_au, z_au = line
            # > Get coordinates and convert to angstrom
            x = x_au * AU_TO_ANGST
            y = y_au * AU_TO_ANGST
            z = z_au * AU_TO_ANGST
            # > Generate atom and append to list
            atom = Atom(element=elem, coordinates=Coordinates((x, y, z)))
            atoms.append(atom)

        if with_fragments:
            # > Get fragment IDs
            fragments = self._get_fragments(index)

            if fragments:
                for atom, frag in zip(atoms, fragments):
                    atom.fragment_id = frag[0]

        # > Charge and multiplicity stay None if they cannot be determined, instead of
        # > silently falling back to the `Structure` defaults
        return Structure(atoms, charge=self.get_charge(), multiplicity=self.get_mult())

    def get_structure_from_gbw(self, *, index: int = 0) -> Structure | None:
        """
        Returns the structure stored in a gbw file as `Structure` object.
        Returns None if no structure is available.

        In contrast to `get_structure()`, which reads the geometry from the property JSON, this
        getter uses the gbw JSON. It therefore offers no fragment IDs and no `.out` file fallback,
        but it does distinguish ghost atoms from real ones.

        Parameters
        ----------
        index : int, default: 0
            Index of the gbw file in `self.results_gbw`. Negative indices count from the end. The
            default 0 refers to the main gbw file.

        Returns
        ----------
        structure: Structure | None
            Structure generated from the gbw data or None if no structure is available.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """
        results_gbw = self._get_gbw_data(index)
        if results_gbw is None:
            return None

        try:
            return cast(GbwResults, results_gbw).get_structure()
        except ValueError:
            # > `GbwResults.get_structure()` raises on malformed atom data
            return None

    def _get_cartesians(
        self, index: int, /, *, fallback: bool
    ) -> list[tuple[StrictStr, StrictFiniteFloat, StrictFiniteFloat, StrictFiniteFloat]] | None:
        """
        Returns cartesian coordinates from the output object for a specified index.

        Parameters
        ----------
        index : int
            index of geometry to return.
        fallback : bool
            Whether the caller uses the `.out` file fallback, see `_get_geometry_data()`.

        Returns
        ----------
        cartesians: list[tuple[StrictStr, StrictFiniteFloat, StrictFiniteFloat, StrictFiniteFloat]] | None
            List containing the cartesian coordinates or None.
        """
        # > Safely get the cartesian coordinates
        cartesians = self._get_geometry_data(
            index, "geometry", "coordinates", "cartesians", fallback=fallback
        )
        # > Cast them into the correct type
        if cartesians is not None:
            cartesians = cast(
                list[tuple[StrictStr, StrictFiniteFloat, StrictFiniteFloat, StrictFiniteFloat]],
                cartesians,
            )

        return cartesians

    def _get_fragments(self, index: int, /) -> list[list[StrictPositiveInt]] | None:
        """
        Returns fragment ids from the output object for a specified geometry index.

        Parameters
        ----------
        index : int
            index of geometry to return.

        Returns
        ----------
        fragments: list[tuple[StrictStr, StrictFiniteFloat, StrictFiniteFloat, StrictFiniteFloat]] | None
            List containing the cartesian coordinates or None.
        """
        # > Safely get the fragment IDs
        fragments = self._get_geometry_data(index, "geometry", "fragments")
        # > Cast them into the correct type
        if fragments:
            fragments = cast(
                list[list[StrictPositiveInt]],
                fragments,
            )

        return fragments

    def _grep_structure(self, index: int, /) -> Structure | None:
        """Parse structure from "CARTESIAN COORDINATES (ANGSTROEM)" block of geometry `index` in the .out file."""
        (occurrence,) = self._find_in_outfile(index, GEOMETRY_BLOCK)
        if occurrence is None:
            return None
        # > Get geometry block in the output file
        lines = get_lines_from_block(self.get_outfile(), GEOMETRY_BLOCK, index=occurrence, offset=2)

        # > If we found nothing we return None
        if not lines:
            return None

        # > Collect the atoms from the block
        atoms: list[Atom] = []
        for line in lines:
            parts = line.split()
            if len(parts) != 4:
                continue
            try:
                elem = parts[0]
                x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
            except ValueError:
                continue
            atoms.append(Atom(element=elem, coordinates=Coordinates((x, y, z))))

        # > If no atoms were collected return None
        if not atoms:
            return None

        # > Assemble the structure, charge and multiplicity stay None if they cannot be determined
        return Structure(atoms, charge=self.get_charge(), multiplicity=self.get_mult())

    def _read_xyz_structure(self) -> Structure | None:
        """
        Read the final structure from the `<basename>.xyz` file that ORCA writes, e.g., at the end of a
        geometry optimization.
        """
        xyz_file = self.get_file(".xyz")
        if not xyz_file.is_file():
            return None

        try:
            structure = Structure.from_xyz(xyz_file)
        except ValueError:
            return None

        # > Charge and multiplicity stay None if they cannot be determined
        return Structure(structure.atoms, charge=self.get_charge(), multiplicity=self.get_mult())

    def _grep_gradient(self, index: int, /) -> list[StrictFiniteFloat] | None:
        """Parse gradient from "CARTESIAN GRADIENT" block of geometry `index` in the .out file (Eh/Bohr)."""
        (occurrence,) = self._find_in_outfile(index, GRADIENT_BLOCK)
        if occurrence is None:
            return None
        # > Get gradient block from the output file
        lines = get_lines_from_block(self.get_outfile(), GRADIENT_BLOCK, index=occurrence, offset=3)

        # > Return None if no block was found
        if not lines:
            return None

        # > Collect gradient line by line
        gradient: list[StrictFiniteFloat] = []
        for line in lines:
            parts = line.split()
            # format: "1  O  :  x  y  z"
            if len(parts) < 6 or parts[2] != ":":
                continue
            try:
                x, y, z = float(parts[3]), float(parts[4]), float(parts[5])
            except ValueError:
                continue
            gradient.extend(cast(list[StrictFiniteFloat], [x, y, z]))

        # > Return gradient or None
        return gradient if gradient else None

    def get_mos(self, gbw_index: int = 0) -> dict[str, list[MO]] | None:
        """
        Returns a dictionary with list(s) of molecular orbitals.

        Parameters
        -------
        gbw_index: int, default = 0
            Index of gbw file in `self.gbw_json_files` for which the mos are returned. Negative indices count from the end. Default 0 refers to the main gbw file.

        Returns
        -------
        dict[str, list[MO]] | None
            Dictionary containing the molecular orbitals as lists.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.

        Notes
        -----
        The keys are:
           - **mo**      : RHF/ROHF orbitals
           - **alpha**   : UHF alpha orbitals
           - **beta**    : UHF beta orbitals
        """
        molecular_orbitals = self._get_gbw_data(gbw_index, "molecule", "molecularorbitals", "mos")
        if molecular_orbitals is not None:
            mos = {}
            cast(list[MO], molecular_orbitals)
            # > Get the hftype (e.g. rhf / uhf)
            hftype = self.get_hftype(gbw_index)
            # > Sort for UHF
            if hftype == Hftyp.UHF:
                offset = len(molecular_orbitals) // 2
                mos["alpha"] = molecular_orbitals[:offset]
                mos["beta"] = molecular_orbitals[offset:]
            else:
                mos["mo"] = molecular_orbitals
            return mos
        else:
            return None

    @staticmethod
    def _find_homo(mo_list: list[MO]) -> int | None:
        """
        Find and return the index of the highest occupied molecular orbital HOMO in energy ordered list of MOs.

        Parameter
        -------
        mo_list: list[MO]

        Returns
        -------
        int | None
            index of HOMO, or None, if the HOMO could not be found.
        """

        # > Search for the index of the LUMO
        index = next((i for i, mo in enumerate(mo_list) if mo.occupancy == 0), None)
        if index is not None and index >= 1:
            # > HOMO is LUMO-1
            index -= 1
            return index

        return None

    def get_homo(self, gbw_index: int = 0) -> MOData | None:
        """
        Returns the highest occupied molecular orbital (HOMO, or SOMO for UHF).

        Parameters
        -------
        gbw_index: int, default = 0
            Index of gbw file in `self.gbw_json_files` for which the homo is returned. Negative indices count from the end. Default 0 refers to the main gbw file.

        Returns
        -------
        MOData | None
            Returns MO data of HOMO/SOMO or None, if the HOMO could not be found.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """
        homo_id: int | None = None
        homo_type: str | None = None
        homo: MO | None = None
        mos = self.get_mos(gbw_index)

        if mos is not None:
            for channel in mos:
                # > find homo for spin channel
                mo_id = self._find_homo(mos[channel])
                if mo_id is not None:
                    channel_homo = mos[channel][mo_id]
                    if channel_homo.orbitalenergy is not None:
                        # > Check if spin channel homo is the actual homo
                        if homo is None:
                            homo = channel_homo
                            homo_id = mo_id
                            homo_type = channel
                        else:
                            # > Compare energies and pick highest
                            if (
                                homo.orbitalenergy is not None
                                and channel_homo.orbitalenergy > homo.orbitalenergy
                            ):
                                homo = channel_homo
                                homo_id = mo_id
                                homo_type = channel
        if homo_id is not None and homo_type is not None and homo is not None:
            return MOData(homo_id, homo_type, homo)
        else:
            return None

    @staticmethod
    def _find_lumo(mo_list: list[MO]) -> int | None:
        """
        Find and return the index of the lowest unoccupied molecular orbital LUMO in energy ordered list of MOs.

        Parameter
        -------
        mo_list: list[MO]

        Returns
        -------
        int | None
            index of LUMO, or None, if the LUMO could not be found.
        """
        index = next((i for i, mo in enumerate(mo_list) if mo.occupancy == 0), None)
        if index is not None:
            return index

        return None

    def get_lumo(self, gbw_index: int = 0) -> MOData | None:
        """
        Returns the lowest unoccupied molecular orbital (LUMO).

        Parameters
        -------
        gbw_index: int, default = 0
            Index of gbw file in `self.gbw_json_files` for which the lumo is returned. Negative indices count from the end. Default 0 refers to the main gbw file.

        Returns
        -------
        MOData | None
            Returns MO data of LUMO, or None, if the LUMO could not be found.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """
        lumo_id: int | None = None
        lumo_type: str | None = None
        lumo: MO | None = None
        mos = self.get_mos(gbw_index)

        if mos is not None:
            for channel in mos:
                # > find lumo for spin channel
                mo_id = self._find_lumo(mos[channel])
                if mo_id is not None:
                    channel_lumo = mos[channel][mo_id]
                    if channel_lumo.orbitalenergy is not None:
                        # > Check if spin channel lumo is the actual lumo
                        if lumo is None:
                            lumo_id = mo_id
                            lumo_type = channel
                            lumo = channel_lumo
                        else:
                            # > pick lowest lumo
                            if (
                                lumo.orbitalenergy is not None
                                and channel_lumo.orbitalenergy < lumo.orbitalenergy
                            ):
                                lumo = channel_lumo
                                lumo_id = mo_id
                                lumo_type = channel
        if lumo_id is not None and lumo_type is not None and lumo is not None:
            return MOData(lumo_id, lumo_type, lumo)
        else:
            return None

    def get_hl_gap(self, gbw_index: int = 0) -> tuple[float, float | None] | None:
        """
        Returns the HOMO-LUMO gap in eV within each set of orbitals.

        Parameters
        -------
        gbw_index: int, default = 0
            Index of gbw file in `self.gbw_json_files` for which the gap is returned. Negative indices count from the end. Default 0 refers to the main gbw file.

        Returns
        -------
        tuple[float, float | None] | None
            For RHF/ROHF the gap of the orbitals and None, for UHF the gaps of the alpha and the
            beta orbitals. The beta gap is None if there are no occupied beta orbitals. None if
            the gap could not be obtained.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """
        mos = self.get_mos(gbw_index)
        if mos is None:
            return None

        gaps = [self._find_hl_gap(mo_list) for mo_list in mos.values()]
        if gaps[0] is None:
            return None
        return gaps[0], gaps[1] if len(gaps) > 1 else None

    def _find_hl_gap(self, mo_list: list[MO]) -> float | None:
        """Gap in eV between the HOMO and the LUMO of one set of orbitals, if both exist."""
        homo_id = self._find_homo(mo_list)
        lumo_id = self._find_lumo(mo_list)
        if homo_id is None or lumo_id is None:
            return None
        homo_energy = mo_list[homo_id].orbitalenergy
        lumo_energy = mo_list[lumo_id].orbitalenergy
        if homo_energy is None or lumo_energy is None:
            return None
        return (lumo_energy - homo_energy) * AU_TO_EV

    def get_mulliken(self, *, index: int = -1) -> list[MullikenPopulationAnalysis] | None:
        """
        Easy access to the Mulliken population(s) from the properties results.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the population should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        mulliken : list[PopulationAnalysis] | None
            Returns the population(s) or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        # > Get the Mulliken population
        mulliken = self._get_geometry_data(index, "mulliken_population_analysis")

        if mulliken is not None:
            mulliken = cast(list[MullikenPopulationAnalysis], mulliken)

        return mulliken

    def get_loewdin(self, *, index: int = -1) -> list[LoewdinPopulationAnalysis] | None:
        """
        Easy access to the Loewdin population(s) from the properties results.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the population should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        loewdin : list[PopulationAnalysis] | None
            Returns the population(s) or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        # > Get the Loewdin population
        loewdin = self._get_geometry_data(index, "loewdin_population_analysis")

        if loewdin is not None:
            loewdin = cast(list[LoewdinPopulationAnalysis], loewdin)

        return loewdin

    def get_chelpg(self, *, index: int = -1) -> list[ChelpgPopulationAnalysis] | None:
        """
        Easy access to the CHarges from ELectrostatic Potentials using a Grid-based method (CHELPG) from the properties
        results. Note that the RESP charges are basically CHELPG charges with some restraint and are obtained as well
        with this function.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the population should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        chelpg : list[PopulationAnalysis] | None
            Returns the population(s) or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        # > Get the CHELPG population
        chelpg = self._get_geometry_data(index, "chelpg_population_analysis")

        if chelpg is not None:
            chelpg = cast(list[ChelpgPopulationAnalysis], chelpg)

        return chelpg

    def get_mayer(self, *, index: int = -1) -> list[MayerPopulationAnalysis] | None:
        """
        Easy access to the Mayer population(s) from the properties results.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the population should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        mayer : list[MayerPopulationAnalysis] | None
            Returns the population(s) or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        # > Get the Mayer population
        mayer = self._get_geometry_data(index, "mayer_population_analysis")

        if mayer is not None:
            mayer = cast(list[MayerPopulationAnalysis], mayer)

        return mayer

    def get_hirshfeld(self, *, index: int = -1) -> list[HirshfeldPopulationAnalysis] | None:
        """
        Easy access to the Hirshfeld population(s) from the properties results.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the population should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        mbis : list[HirshfeldPopulationAnalysis] | None
            Returns the population(s) or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        # > Get the Hirshfeld population
        hirshfeld = self._get_geometry_data(index, "hirshfeld_population_analysis")

        if hirshfeld is not None:
            hirshfeld = cast(list[HirshfeldPopulationAnalysis], hirshfeld)

        return hirshfeld

    def get_mbis(self, *, index: int = -1) -> list[MbisPopulationAnalysis] | None:
        """
        Easy access to the MBIS population(s) from the properties results.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the population should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        mbis : list[MbisPopulationAnalysis] | None
            Returns the population(s) or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        # > Get the MBIS population
        mbis = self._get_geometry_data(index, "mbis_population_analysis")

        if mbis is not None:
            mbis = cast(list[MbisPopulationAnalysis], mbis)

        return mbis

    def get_dipole(self, *, index: int = -1) -> list[DipoleMoment] | None:
        """
        Get a list of the dipole moments from property results.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the dipole moments should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        dipole : list[DipoleMoment] | None
            Returns the dipole moment(s) or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        dipole = self._get_geometry_data(index, "dipole_moment")

        if dipole is not None:
            dipole = cast(list[DipoleMoment], dipole)

        return dipole

    def get_quadrupole(self, *, index: int = -1) -> list[QuadrupoleMoment] | None:
        """
        Get a list of the quadrupole moments from property results.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the quadrupole moments should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        quadrupole : list[QuadrupoleMoment] | None
            Returns the quadrupole moment(s) or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        quadrupole = self._get_geometry_data(index, "quadrupole_moment")

        if quadrupole is not None:
            quadrupole = cast(list[QuadrupoleMoment], quadrupole)

        return quadrupole

    def get_polarizability(self, *, index: int = -1) -> list[Polarizability] | None:
        """
        Get a list of the polarizabilities from property results.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the polarizabilies should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        pol : list[Polarizability] | None
            Returns the polarizabilities or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        pol = self._get_geometry_data(index, "polarizability")

        if pol is not None:
            pol = cast(list[Polarizability], pol)

        return pol

    def get_absorption_spectrum(self, *, index: int = -1) -> list[AbsorptionSpectrum] | None:
        """
        Easy access to the electronic absorption (UV/Vis) spectrum from the properties results.
        Requires a calculation of electronic excitations (e.g. TD-DFT, CIS, ROCIS or EOM-CCSD).
        ORCA usually reports the spectrum for the electric dipole operator in both the length and
        the velocity representation, hence one entry per representation is returned.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the spectrum should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        absorption_spectrum : list[AbsorptionSpectrum] | None
            Returns the spectra or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        absorption_spectrum = self._get_geometry_data(index, "absorption_spectrum")

        if absorption_spectrum is not None:
            absorption_spectrum = cast(list[AbsorptionSpectrum], absorption_spectrum)

        return absorption_spectrum

    def get_chemical_shift(self, *, index: int = -1) -> list[ChemicalShift] | None:
        """
        Easy access to the NMR chemical shielding tensors from the properties results.
        Requires an NMR calculation (`Property.NMR` or `%eprnmr` with the `shift` flag).
        ORCA reports one entry per method and density type, so the entry of interest has to be
        selected via `method` and `level`. The following combinations occur:

        - HF and DFT: `("SCF", "Relaxed density")`
        - MP2 and double hybrids: additionally `("MP2", "Unrelaxed density")` and
          `("MP2", "Relaxed density")`. The SCF entry contains only the SCF part, e.g. without
          the perturbative correction of a double hybrid, so the relaxed MP2 entry is usually
          the one of interest.
        - AUTOCI (e.g. `AUTOCI-CCSD(T)` with `%autoci density relaxed end`): additionally
          `("AUTOCI", "Relaxed density")`, next to the SCF entry of the reference.

        Note that these are shielding constants, not shifts relative to a reference compound.
        A chemical shift is obtained as the difference to the shielding of a reference calculated
        at the same level of theory.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the shieldings should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        chemical_shift : list[ChemicalShift] | None
            Returns the shieldings or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        chemical_shift = self._get_geometry_data(index, "chemical_shift")

        if chemical_shift is not None:
            chemical_shift = cast(list[ChemicalShift], chemical_shift)

        return chemical_shift

    def get_spin_spin_coupling(self, *, index: int = -1) -> list[SpinSpinCoupling] | None:
        """
        Easy access to the NMR spin-spin coupling constants from the properties results.
        Requires an NMR calculation with the coupling flags enabled, e.g. `ssall` on the `nuclei`
        option of `BlockEprnmr`. As for the shieldings, ORCA reports one entry per method and
        density type, selected via `method` and `level`. For HF, DFT, MP2 and double hybrids
        there is a single `("SCF", "Relaxed density")` entry, as ORCA computes the couplings at
        the SCF level only, e.g. without the perturbative correction of a double hybrid.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the couplings should be returned. The default -1 refers to the final geometry.

        Returns
        ----------
        spin_spin_coupling : list[SpinSpinCoupling] | None
            Returns the couplings or None if there is none in the output for the requested index.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """

        spin_spin_coupling = self._get_geometry_data(index, "spin_spin_coupling")

        if spin_spin_coupling is not None:
            spin_spin_coupling = cast(list[SpinSpinCoupling], spin_spin_coupling)

        return spin_spin_coupling

    def get_s2(
        self, *, index: int = -1
    ) -> tuple[StrictFiniteFloat, StrictFiniteFloat] | tuple[None, None]:
        """
        Get the S² expectation value and the ideal S² value. For UHF, the expectation value is taken
        from the SCF energy entry of the property JSON and the ideal value is computed from the
        multiplicity of that entry; if the property JSON contains no S², both are grepped from the
        output file following the rules of the `.out` file fallback. For RHF and ROHF the ideal
        values are returned. The ideal value for ROHF requires the multiplicity which is obtained
        via `self.get_mult()`.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which S² should be returned. The default -1 refers to the final geometry.
            For RHF/ROHF the index is not relevant since the ideal values are returned. For UHF the value
            is taken from the property JSON entry of the requested geometry, or grepped from the section
            of the output file that belongs to it if the property JSON contains no S².

        Returns
        ----------
        tuple[StrictFiniteFloat, StrictFiniteFloat] | tuple[None, None]
            Return the expectation value and the ideal value or None if nothing is found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            For UHF, if the property results were not parsed and the `.out` file fallback cannot
            be used.
        OpiOutputIndexError
            For UHF, if `index` is out of range.
        """
        # > Check the index type first, so that a wrong type is reported for any HF type
        index = self._check_index(index, "geometries")
        expec_s2: StrictFiniteFloat | None = None
        ideal_s2: StrictFiniteFloat | None = None
        # > Get HFType, without gbw results S² can still be grepped from the output file
        try:
            hftype = self.get_hftype()
        except (OpiOutputNotParsedError, OpiOutputIndexError):
            hftype = None
        match hftype:
            # > RHF/RKS just returns the ideal value zero
            case Hftyp.RHF:
                return 0.0, 0.0
            # > ROHF/ROKS - ideal S2 value by construction
            case Hftyp.ROHF:
                mult = self.get_mult()
                # > Cannot determine S2 without multiplicity
                if mult:
                    ideal_s2 = (mult**2 - 1) / 4
                    expec_s2 = ideal_s2
            # > For UHF or None, the S2 of the SCF energy entry in the property JSON is used
            case Hftyp.UHF | _:
                # > Without parsed property results, only the `.out` file is left
                try:
                    expec_s2, ideal_s2 = self._get_s2_from_energies(index)
                except OpiOutputNotParsedError:
                    expec_s2, ideal_s2 = None, None
                if expec_s2 is not None and ideal_s2 is not None:
                    return expec_s2, ideal_s2
                # > Grep from output file, which checks the index and raises if neither the
                # > property JSON nor the `.out` file is available
                expec_occurrence, ideal_occurrence = self._find_in_outfile(
                    index, S2_EXPECTATION_VALUE, S2_IDEAL_VALUE
                )
                outfile = self.get_outfile()
                if expec_occurrence is not None and ideal_occurrence is not None:
                    expec_s2 = get_float_from_line(
                        outfile, S2_EXPECTATION_VALUE, expec_occurrence, strict=False
                    )
                    ideal_s2 = get_float_from_line(
                        outfile, S2_IDEAL_VALUE, ideal_occurrence, strict=False
                    )

        if expec_s2 is not None and ideal_s2 is not None:
            return expec_s2, ideal_s2
        else:
            return None, None

    def _get_s2_from_energies(
        self, index: int, /
    ) -> tuple[StrictFiniteFloat, StrictFiniteFloat] | tuple[None, None]:
        """
        S² expectation value of the SCF energy entry of the property JSON and the ideal value computed from its
        multiplicity, or `(None, None)` if the property JSON contains no S².
        """
        energies = self.get_energies(index=index)
        if not energies:
            return None, None
        scf = next(
            (energy for energy in energies.values() if energy.method == "SCF" and energy.s2), None
        )
        if scf is None or scf.s2 is None or not scf.mult:
            return None, None
        mult = scf.mult[0][0]
        return scf.s2[0][0], (mult**2 - 1) / 4

    def get_zpe(self, *, index: int = -1, fallback: bool = True) -> StrictNonNegativeFloat | None:
        """
        Returns the zero-point energy (in a.u.) from the thermochemistry key in properties results.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the value should be returned. The default -1 refers to the final geometry.
            Note that in typical ORCA jobs thermochemical properties are only available for the
            final geometry.
        fallback : bool, default: True
            If True and the JSON output is unavailable or lacks the value, attempt to parse it from the
            thermochemistry section of the plain-text `.out` file (line "Zero point energy").

        Returns
        ----------
        zpe : StrictFiniteFloat | None
            Returns the zero-point energy in a.u., or None if nothing is found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        # > "thermochemistry_energies" contains a list, but there should always be only one index
        return self._get_float_with_outfile_fallback(
            index,
            ("thermochemistry_energies", 0, "zpe"),
            THERMO_ZPE,
            4,
            fallback=fallback,
        )

    def get_inner_energy(
        self, *, index: int = -1, fallback: bool = True
    ) -> StrictFiniteFloat | None:
        """
        Returns the inner energy (in a.u.) from the thermochemistry key in properties results.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the value should be returned. The default -1 refers to the final geometry.
            Note that in typical ORCA jobs thermochemical properties are only available for the
            final geometry.
        fallback : bool, default: True
            If True and the JSON output is unavailable or lacks the value, attempt to parse it from the
            thermochemistry section of the plain-text `.out` file (line "Total thermal energy").

        Returns
        ----------
        inner_energy : StrictFiniteFloat | None
            Returns the inner energy (U) in a.u., or None if nothing is found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        # > "thermochemistry_energies" contains a list, but there should always be only one index
        return self._get_float_with_outfile_fallback(
            index,
            ("thermochemistry_energies", 0, "innerenergyu"),
            THERMO_INNER_ENERGY,
            4,
            fallback=fallback,
        )

    def get_enthalpy(self, *, index: int = -1, fallback: bool = True) -> StrictFiniteFloat | None:
        """
        Returns the enthalpy (in a.u.) from the thermochemistry key in properties results.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the value should be returned. The default -1 refers to the final geometry.
            Note that in typical ORCA jobs thermochemical properties are only available for the
            final geometry.
        fallback : bool, default: True
            If True and the JSON output is unavailable or lacks the value, attempt to parse it from the
            thermochemistry section of the plain-text `.out` file (line "Total Enthalpy").

        Returns
        ----------
        enthalpy : StrictFiniteFloat | None
            Returns the enthalpy (H) in a.u., or None if nothing is found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        # > "thermochemistry_energies" contains a list, but there should always be only one index
        return self._get_float_with_outfile_fallback(
            index,
            ("thermochemistry_energies", 0, "enthalpyh"),
            THERMO_ENTHALPY,
            3,
            fallback=fallback,
        )

    def get_entropy(self, *, index: int = -1, fallback: bool = True) -> StrictFiniteFloat | None:
        """
        Returns the entropy term T*S (in a.u.) from the thermochemistry key in properties results.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the value should be returned. The default -1 refers to the final geometry.
            Note that in typical ORCA jobs thermochemical properties are only available for the
            final geometry.
        fallback : bool, default: True
            If True and the JSON output is unavailable or lacks the value, attempt to parse it from the
            thermochemistry section of the plain-text `.out` file (line "Final entropy term").

        Returns
        ----------
        entropy : StrictFiniteFloat | None
            Returns the entropy term (T*S) in a.u., or None if nothing is found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        # > "thermochemistry_energies" contains a list, but there should always be only one index
        return self._get_float_with_outfile_fallback(
            index,
            ("thermochemistry_energies", 0, "entropys"),
            THERMO_ENTROPY,
            4,
            fallback=fallback,
        )

    def get_free_energy(
        self, *, index: int = -1, fallback: bool = True
    ) -> StrictFiniteFloat | None:
        """
        Returns the free energy (in a.u.) from the thermochemistry key in properties results.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the value should be returned. The default -1 refers to the final geometry.
            Note that in typical ORCA jobs thermochemical properties are only available for the
            final geometry.
        fallback : bool, default: True
            If True and the JSON output is unavailable or lacks the value, attempt to parse it from the
            thermochemistry section of the plain-text `.out` file (line "Final Gibbs free energy").

        Returns
        ----------
        free_energy : StrictFiniteFloat | None
            Returns the free energy (G) in a.u., or None if nothing is found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        # > "thermochemistry_energies" contains a list, but there should always be only one index
        return self._get_float_with_outfile_fallback(
            index,
            ("thermochemistry_energies", 0, "freeenergyg"),
            THERMO_FREE_ENERGY,
            5,
            fallback=fallback,
        )

    def get_el_energy(self, *, index: int = -1, fallback: bool = True) -> StrictFiniteFloat | None:
        """
        Returns the electronic energy (in a.u.) from the thermochemistry key in properties results.

        This getter has a `.out` file fallback.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the value should be returned. The default -1 refers to the final geometry.
            Note that in typical ORCA jobs thermochemical properties are only available for the
            final geometry.
        fallback : bool, default: True
            If True and the JSON output is unavailable or lacks the value, attempt to parse it from the
            thermochemistry section of the plain-text `.out` file (line "Electronic energy").

        Returns
        ----------
        el_energy : StrictFiniteFloat | None
            Returns electronic energy in a.u., or None if nothing is found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        # > "thermochemistry_energies" contains a list, but there should always be only one index
        return self._get_float_with_outfile_fallback(
            index,
            ("thermochemistry_energies", 0, "elenergy"),
            THERMO_EL_ENERGY,
            3,
            fallback=fallback,
        )

    def get_free_energy_delta(
        self, *, index: int = -1, fallback: bool = True
    ) -> StrictFiniteFloat | None:
        """
        Returns the thermostatistical contributions to the free energy by subtracting the electronic energy from the
        free energy.

        This getter has a `.out` file fallback, see `Output.get_free_energy()`.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the value should be returned. The default -1 refers to the final geometry.
            Note that in typical ORCA jobs thermochemical properties are only available for the
            final geometry.
        fallback : bool, default: True
            Whether the free energy and the electronic energy may be read from the `.out` file.

        Returns
        ----------
        free_energy_thermo : StrictFiniteFloat | None
            Free energy contributions from thermostatistical corrections (G_thermo) in a.u., or None if one of the
            components is missing.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed and the `.out` file fallback cannot be used.
        OpiOutputIndexError
            If `index` is out of range.
        """
        free_energy = self.get_free_energy(index=index, fallback=fallback)
        el_energy = self.get_el_energy(index=index, fallback=fallback)
        if free_energy is not None and el_energy is not None:
            return free_energy - el_energy
        else:
            return None

    def get_frequencies(
        self, *, index: int = -1, threshold: float | None = None
    ) -> dict[int, float] | None:
        """
        Returns all vibrational frequencies (in cm⁻¹). Requires a frequency calculation (FREQ or NUMFREQ).

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the frequencies should be returned. The default -1 refers to the final geometry.
            Note that in typical ORCA jobs frequencies are only available for the final geometry.
        threshold : float | None, default: None
            Frequencies more negative than ``-threshold`` (in cm⁻¹) are returned.
            If threshold is None no frequencies will be sorted out.

        Returns
        ----------
        frequencies : dict[int, float] | None
            Dictionary mapping 1-based mode index to vibrational frequency in cm⁻¹, or None if no frequency
            data is found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """
        # > "thermochemistry_energies" contains a list, but there should always be only one index
        freq_list = self._get_geometry_data(index, "thermochemistry_energies", 0, "freq")

        if freq_list is None:
            return None

        freq_list = cast(list[list[float]], freq_list)

        return {
            i + 1: inner[0]
            for i, inner in enumerate(freq_list)
            if threshold is None or inner[0] < -threshold
        }

    def get_normal_modes(
        self, *, index: int = -1
    ) -> dict[int, list[tuple[float, float, float]]] | None:
        """
        Returns the normal modes as Cartesian displacements of each atom. Requires a frequency
        calculation (FREQ or NUMFREQ).

        The modes are given as written by ORCA: the mass-weighted normal modes are orthonormal,
        so the Cartesian displacements of each mode satisfy sum_i m_i * |d_i|^2 = 1, with the
        atomic masses m_i in amu. The six (five for linear molecules) translational and
        rotational modes are included as zero displacements.

        Parameters
        ----------
        index : int, default: -1
            Index of the geometry for which the normal modes should be returned. The default -1
            refers to the final geometry. Note that in typical ORCA jobs normal modes are only
            available for the final geometry.

        Returns
        -------
        normal_modes : dict[int, list[tuple[float, float, float]]] | None
            Dictionary mapping the 1-based mode index, as in `get_frequencies()`, to the
            (x, y, z) displacement of every atom, in the order of the atoms in the structure.
            None if no normal modes are found.

        Raises
        ------
        TypeError
            If `index` is not an integer.
        OpiOutputNotParsedError
            If the property results were not parsed.
        OpiOutputIndexError
            If `index` is out of range.
        """
        modes = self._get_geometry_data(index, "hessian", "modes")

        if not modes:
            return None

        modes = cast(list[list[float]], modes)

        # > ORCA stores one mode per column, the rows being x1, y1, z1, x2, y2, z2, ...
        normal_modes = {}
        # > Transpose so that each entry holds the displacement vector of one mode
        for mode_index, displacement in enumerate(zip(*modes), start=1):
            x, y, z = displacement[0::3], displacement[1::3], displacement[2::3]
            normal_modes[mode_index] = list(zip(x, y, z))
        return normal_modes

    def get_imaginary_frequencies(self, *, threshold: float = 0.0) -> dict[int, float] | None:
        """
        Returns only the imaginary (negative) vibrational frequencies (in cm⁻¹). Requires a frequency
        calculation (FREQ or NUMFREQ).

        threshold : float, default: 0.0
            Frequencies more negative than ``-threshold`` (in cm⁻¹) are considered imaginary.
            A positive threshold ignores small negative frequencies that may arise from numerical
            noise, e.g. a threshold of 50.0 treats any frequency above -50.0 cm⁻¹ as real.

        Returns
        ----------
        imaginary_frequencies : dict[int, float] | None
            Dictionary mapping 1-based mode index to imaginary frequency in cm⁻¹. Returns None if no frequency
            data is present, and an empty dict if all frequencies are real.

        Raises
        ------
        OpiOutputNotParsedError
            If the property results were not parsed.
        """
        return self.get_frequencies(threshold=threshold)

    def is_pes_minimum(self, *, threshold: float = 0.0) -> bool | None:
        """
        Returns True if the structure is a PES minimum, i.e. all vibrational frequencies are real
        within the given threshold. Requires a frequency calculation (FREQ or NUMFREQ).

        Parameters
        ----------
        threshold : float, default: 0.0
            Frequencies more negative than ``-threshold`` (in cm⁻¹) are considered imaginary.
            A positive threshold ignores small negative frequencies that may arise from numerical
            noise, e.g. a threshold of 50.0 treats any frequency above -50.0 cm⁻¹ as real.

        Returns
        ----------
        is_minimum : bool | None
            True if no frequency lies below ``-threshold``, False if at least one does, or None
            if no frequency data is available.

        Raises
        ------
        OpiOutputNotParsedError
            If the property results were not parsed.
        """
        imaginary_frequencies = self.get_imaginary_frequencies(threshold=threshold)

        if imaginary_frequencies is None:
            return None

        # > Minimum if no imaginary_frequency is present
        return not bool(imaginary_frequencies)

    def is_pes_transition_state(self, *, threshold: float = 0.0) -> bool | None:
        """
        Returns True if the structure is a first-order saddle point (transition state), i.e.
        exactly one vibrational frequency lies below ``-threshold``. Requires a frequency calculation
        (FREQ or NUMFREQ).

        Parameters
        ----------
        threshold : float, default: 0.0
            Frequencies more negative than ``-threshold`` (in cm⁻¹) are considered imaginary.
            A positive threshold ignores small negative frequencies that may arise from numerical
            noise, e.g. a threshold of 50.0 treats any frequency above -50.0 cm⁻¹ as real.

        Returns
        ----------
        is_transition_state : bool | None
            True if exactly one frequency lies below ``-threshold``, False otherwise, or None
            if no frequency data is available.

        Raises
        ------
        OpiOutputNotParsedError
            If the property results were not parsed.
        """
        imaginary_frequencies = self.get_imaginary_frequencies(threshold=threshold)

        if imaginary_frequencies is None:
            return None

        # > Transition state if only one imaginary mode is present
        return len(imaginary_frequencies) == 1

    def recreate_gbw_results(self, config_dict: dict[str, Any], gbw_index: int = 0, /) -> None:
        """
        Function for recreating a specific gbw-JSON file with a config dict. Silently does nothing if `gbw_index` is
        out of range.

        Parameters
        ----------
        gbw_index: int, default = 0
            Index of the gbw file in `self.gbw_json_files` for which the json file should be created.
            Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        """
        gbw_index = self._check_index(gbw_index, "gbw results")
        # > Normalize negative indices, so that they refer to the same file in all lists below
        if not -self.num_gbw_json_files <= gbw_index < self.num_gbw_json_files:
            return
        gbw_index %= self.num_gbw_json_files
        self.create_gbw_json(force=True, config=config_dict, gbw_index=gbw_index)
        # > Reload the parsed data, which has one entry per gbw JSON file
        if self.gbw_json_data is None or self.results_gbw is None:
            return
        if not len(self.gbw_json_data) == len(self.results_gbw) == self.num_gbw_json_files:
            # > `gbw_json_files` changed after parsing, so all files are read again
            self.parse_gbw(do_create_gbw_json=False)
            return
        gbw_json_data = self._process_json_file(self.gbw_json_files[gbw_index])
        self.gbw_json_data[gbw_index] = gbw_json_data
        self.results_gbw[gbw_index] = GbwResults.model_validate(gbw_json_data)

    def get_int_overlap(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the overlap integral matrix as numpy array.

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request the overlap integrals to be included.
            The request for these integrals will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which integrals are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """

        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // 1elIntegrals
            if "1elIntegrals" not in self.config_dict:
                self.config_dict["1elIntegrals"] = []
            # // S Integrals
            if "S" not in self.config_dict["1elIntegrals"]:
                self.config_dict["1elIntegrals"].append("S")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        # > get overlap from gbw json files
        overlap_list = self._get_gbw_data(gbw_index, "molecule", "s_matrix")

        if overlap_list is not None:
            overlap = np.array(overlap_list)
            return overlap
        else:
            return None

    def get_int_hcore(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the core hamiltonian integral matrix as numpy array.

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request the hcore integrals to be included.
            The request for these integrals will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which integrals are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """

        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // 1elIntegrals
            if "1elIntegrals" not in self.config_dict:
                self.config_dict["1elIntegrals"] = []
            # // H Integrals
            if "H" not in self.config_dict["1elIntegrals"]:
                self.config_dict["1elIntegrals"].append("H")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        # > get hcore from gbw json files
        hcore_list = self._get_gbw_data(gbw_index, "molecule", "h_matrix")

        if hcore_list is not None:
            return np.array(hcore_list)
        else:
            return None

    def get_int_kinetic(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the kinetic energy integral matrix as numpy array.

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request the kinetic energy integrals to be included.
            The request for these integrals will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which integrals are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """

        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // 1elIntegrals
            if "1elIntegrals" not in self.config_dict:
                self.config_dict["1elIntegrals"] = []
            # // T Integrals
            if "T" not in self.config_dict["1elIntegrals"]:
                self.config_dict["1elIntegrals"].append("T")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        # > get kinetic integrals from gbw json files
        kinetic_list = self._get_gbw_data(gbw_index, "molecule", "t_matrix")

        if kinetic_list is not None:
            return np.array(kinetic_list)
        else:
            return None

    def get_int_nuc_attr(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the nuclear attraction integral matrix as numpy array.

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request the nuclear attraction integrals to be included.
            The request for these integrals will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which integrals are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """

        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // 1elIntegrals
            if "1elIntegrals" not in self.config_dict:
                self.config_dict["1elIntegrals"] = []
            # // V Integrals
            if "V" not in self.config_dict["1elIntegrals"]:
                self.config_dict["1elIntegrals"].append("V")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        # > get nuclear attraction integrals from gbw json files
        nuclear_list = self._get_gbw_data(gbw_index, "molecule", "v_matrix")

        if nuclear_list is not None:
            return np.array(nuclear_list)
        else:
            return None

    def get_int_hmo(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the core hamiltonian integral matrix in MO basis as numpy array.

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request the hmo integrals to be included.
            The request for these integrals will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which integrals are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """

        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // 1elIntegrals
            if "1elIntegrals" not in self.config_dict:
                self.config_dict["1elIntegrals"] = []
            # // HMO Integrals
            if "HMO" not in self.config_dict["1elIntegrals"]:
                self.config_dict["1elIntegrals"].append("HMO")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        # > get hmo from gbw json files
        hmo_list = self._get_gbw_data(gbw_index, "molecule", "hmo")

        if hmo_list is not None:
            return np.array(hmo_list)
        else:
            return None

    def get_int_f(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the two-electron interaction matrix F (often termed G).

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request the fock correction integrals to be included.
            The request for these integrals will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which integrals are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """

        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // FockMatrix
            if "FockMatrix" not in self.config_dict:
                self.config_dict["FockMatrix"] = []
            # // F (full Fock matrix)
            if "F" not in self.config_dict["FockMatrix"]:
                self.config_dict["FockMatrix"].append("F")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        fock_list = self._get_gbw_data(gbw_index, "molecule", "f_matrix")

        if fock_list is not None:
            return np.array(fock_list[0])
        else:
            return None

    def get_int_j(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the Coulomb matrix J.

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request J to be included.
            The request for these integrals will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which integrals are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """

        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // FockMatrix
            if "FockMatrix" not in self.config_dict:
                self.config_dict["FockMatrix"] = []
            # // J contribution to Fock matrix
            if "J" not in self.config_dict["FockMatrix"]:
                self.config_dict["FockMatrix"].append("J")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        j_list = self._get_gbw_data(gbw_index, "molecule", "j_matrix")

        if j_list is not None:
            return np.array(j_list[0])
        else:
            return None

    def get_int_k(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the Exchange matrix K.

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request K to be included.
            The request for these integrals will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which integrals are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """

        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // FockMatrix
            if "FockMatrix" not in self.config_dict:
                self.config_dict["FockMatrix"] = []
            # // K contribution to Fock matrix
            if "K" not in self.config_dict["FockMatrix"]:
                self.config_dict["FockMatrix"].append("K")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        k_list = self._get_gbw_data(gbw_index, "molecule", "k_matrix")

        if k_list is not None:
            return np.array(k_list[0])
        else:
            return None

    def get_scf_density(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the SCF density matrix.

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request scfp to be included.
            The request for the density will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which densities are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """
        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // Densities
            if "Densities" not in self.config_dict:
                self.config_dict["Densities"] = []
            # // scfp - SCF density matrix P
            if "scfp" not in self.config_dict["Densities"]:
                self.config_dict["Densities"].append("scfp")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        scfp_list = self._get_gbw_data(gbw_index, "molecule", "densities", "scfp")

        if scfp_list is not None:
            return np.array(scfp_list, dtype=np.float64)
        else:
            return None

    def get_scf_spin_density(
        self, recreate_json: bool = False, gbw_index: int = 0
    ) -> npt.NDArray[np.float64] | None:
        """
        Returns the SCF spin-density matrix.

        Parameters
        ----------
        recreate_json : bool, default = False
            If True, recreate the gbw json file and request scfr to be included.
            The request for the density will be added to the `config_dict` attribute.
        gbw_index: int, default = 0
                Index of the gbw file in `self.gbw_json_files` for which densities are requested.
                Negative indices count from the end. Default 0 refers to the main gbw file.

        Raises
        ------
        TypeError
            If `gbw_index` is not an integer.
        OpiOutputNotParsedError
            If the gbw results were not parsed.
        OpiOutputIndexError
            If `gbw_index` is out of range.
        """
        if recreate_json:
            if self.config_dict is None:
                self.config_dict = {}
            # // Densities
            if "Densities" not in self.config_dict:
                self.config_dict["Densities"] = []
            # // scfr - SCF spin-density matrix
            if "scfr" not in self.config_dict["Densities"]:
                self.config_dict["Densities"].append("scfr")
            self.recreate_gbw_results(self.config_dict, gbw_index)

        scfr_list = self._get_gbw_data(gbw_index, "molecule", "densities", "scfr")

        if scfr_list is not None:
            return np.array(scfr_list, dtype=np.float64)
        else:
            return None

    def get_ir(self) -> dict[int, IrMode] | None:
        """
        Returns the IR Spectrum from the ORCA output file

        Returns
        ----------
        dict[int, IrMode] | None
            Dictionary where the key indicates the number of the mode and `IrMode` contains the IR data of the mode and
            None if the IR spectrum could not be grepped from the ORCA output.
        """
        outfile = self.get_outfile()
        # // String for finding the IR spectrum block
        ir_string = "IR SPECTRUM"
        # // Grep the IR spectrum block
        ir_data = get_lines_from_block(outfile, ir_string, index=-1, offset=6)

        ir_dict = {}
        for ir_line in ir_data:
            try:
                ir_mode = IrMode.from_string(ir_line)
                ir_dict[ir_mode.mode] = ir_mode
            except (ValueError, IndexError):
                break

        return ir_dict or None

    def get_vcd(self) -> dict[int, VcdMode] | None:
        """
        Easy access to the vibrational circular dichroism (VCD) spectrum from the ORCA output file.
        Requires a frequency calculation with `dovcd` enabled in the `%freq` block.
        Note that VCD cannot be calculated with `NUMFREQ`.

        Returns
        ----------
        vcd_spectrum : dict[int, VcdMode] | None
            Returns the VCD data of each mode, keyed by the mode number,
            or None if there is no VCD spectrum in the output.
        """

        outfile = self.get_outfile()
        # > The header line is searched instead of the block title,
        # > as the title is separated from the table by empty lines
        vcd_string = "VCD-Intensity"
        vcd_data = get_lines_from_block(outfile, vcd_string, index=-1, offset=3)

        vcd_spectrum = {}
        for vcd_line in vcd_data:
            try:
                vcd_mode = VcdMode.from_string(vcd_line)
                vcd_spectrum[vcd_mode.mode] = vcd_mode
            # > The table ends at the first line that is not a mode
            except ValueError:
                break

        return vcd_spectrum or None

    def _casscf_orbital_analysis_lines(self, title: str, /) -> list[str] | None:
        """Lines after the last `title` block of the CASSCF orbital correlation analysis."""
        lines = self.get_outfile().read_text(errors="replace").splitlines()
        starts = [i for i, line in enumerate(lines) if line.strip() == title]
        if not starts:
            return None
        # > Skip the title and the line of "=" below it
        return lines[starts[-1] + 2 :]

    def get_casscf_orbital_entropies(self) -> dict[int, float] | None:
        """
        Returns the single-orbital entropies of the active orbitals of the final CASSCF
        wavefunction, which ORCA prints to the output file after every CASSCF calculation.
        Orbitals with a large entropy are strongly entangled with the rest of the active space and
        are relevant for static correlation, orbitals with an entropy close to zero can be removed
        from the active space.

        Returns
        -------
        dict[int, float] | None
            Single-orbital entropy per active orbital, keyed by the index of the orbital within the
            active space (starting at 0). None if the output contains no orbital entropies.
        """
        lines = self._casscf_orbital_analysis_lines("CAS-SCF Single Orbital Entropy")
        if lines is None:
            return None

        entropies: dict[int, float] = {}
        for line in lines:
            parts = line.split()
            if len(parts) != 2:
                break
            try:
                entropies[int(parts[0])] = float(parts[1])
            except ValueError:
                break
        return entropies or None

    def get_casscf_mutual_correlation(self) -> npt.NDArray[np.float64] | None:
        """
        Returns the mutual correlation of all pairs of active orbitals of the final CASSCF
        wavefunction, which ORCA prints to the output file after every CASSCF calculation.
        Pairs of orbitals with a large mutual correlation are strongly correlated with each other
        and should both be included in the active space.

        Returns
        -------
        npt.NDArray[np.float64] | None
            Symmetric matrix of the mutual correlations, indexed by the active orbitals (starting at
            0). None if the output contains no mutual correlation.
        """
        lines = self._casscf_orbital_analysis_lines("CAS-SCF Mutual Correlation analysis")
        if lines is None:
            return None

        # > The matrix is printed in blocks of columns, each with a header of column indices
        rows: dict[int, dict[int, float]] = {}
        columns: list[int] = []
        for line in lines:
            parts = line.split()
            if not parts:
                if rows:
                    continue
                return None
            if parts[0] == "contribution":
                break
            try:
                if all("." not in part for part in parts):
                    columns = [int(part) for part in parts]
                    continue
                row = rows.setdefault(int(parts[0]), {})
                for column, value in zip(columns, parts[1:]):
                    row[column] = float(value)
            except ValueError:
                break

        if not rows:
            return None
        size = len(rows)
        matrix = np.zeros((size, size), dtype=np.float64)
        for i, row in rows.items():
            for j, element in row.items():
                matrix[i, j] = element
        return matrix

    def get_mcpdft_states(self) -> list[CasState] | None:
        """
        Returns the MC-PDFT energies of all states of a CAS-DFT calculation (e.g. ``! TRAH ctPBE``
        with ``%casscf``), which ORCA prints only to the output file as ``MCPDFT STATES``.
        The final energy of such a calculation (`Output.get_final_energy()`) is the CASSCF energy.

        Returns
        -------
        list[CasState] | None
            One entry per state with its CASSCF block, multiplicity, root and MC-PDFT energy in Eh,
            in the order of the output. None if the output contains no MC-PDFT energies.
        """
        lines = self.get_outfile().read_text(errors="replace").splitlines()
        states: list[CasState] = []
        block: int | None = None
        mult: int | None = None
        for line in lines:
            parts = line.split()
            if line.startswith("MCPDFT STATES FOR BLOCK") and "MULT=" in parts:
                block = int(parts[4])
                mult = int(parts[parts.index("MULT=") + 1])
            elif block is not None and mult is not None and parts[:1] == ["ROOT"] and "E=" in parts:
                root = int(parts[1].rstrip(":"))
                energy = float(parts[parts.index("E=") + 1])
                states.append(CasState(block=block, mult=mult, root=root, energy=energy))
        return states or None

    def get_polar_surface_area(self, *, nonpolar: bool = False) -> dict[int, float] | None:
        """
        Returns the polar surface area (PSA) per atom from the ORCA output file. The PSA is computed
        on the C-PCM cavity when requested via `BlockMethod(psa=MethodPsa(dopsa=True))`.
        ORCA prints it only to the output file.

        Parameters
        ----------
        nonpolar : bool, default: False
            Return the non-polar surface area instead, which ORCA prints if
            `MethodPsa(printnonpsa=True)` is set.

        Returns
        -------
        dict[int, float] | None
            Surface area in Angstrom^2 per atom, keyed by the atom index (starting at 0). The total
            area is the sum of the values. None if the output contains no surface area.
        """
        title = (
            "NON-POLAR SURFACE AREA CALCULATION" if nonpolar else "POLAR SURFACE AREA CALCULATION"
        )
        lines = self.get_outfile().read_text(errors="replace").splitlines()
        starts = [i for i, line in enumerate(lines) if line.strip() == title]
        if not starts:
            return None

        surface_area: dict[int, float] = {}
        # > The block starts with a dashed line, an empty line and a header after the title
        for line in lines[starts[-1] + 4 :]:
            parts = line.split()
            if len(parts) != 3:
                break
            try:
                surface_area[int(parts[0])] = float(parts[2])
            except ValueError:
                break
        return surface_area or None

    def get_free_solvation_energy_opencosmors(self) -> float | None:
        """
        Returns the free solvation energy of an openCOSMO-RS calculation (`! COSMORS(solvent)`), read
        from the file `<basename>_opencosmors_out.json`.

        Returns
        -------
        free_solvation_energy: float | None
            Free solvation energy in kcal/mol, or None if the file contains no free solvation energy.

        Raises
        ------
        FileNotFoundError
            If the file `<basename>_opencosmors_out.json` does not exist.
        """
        out_jsonfile = self.get_file("_opencosmors_out.json")
        if not out_jsonfile.is_file():
            raise FileNotFoundError("No openCOSMO-RS out json file found")

        with open(out_jsonfile, "r") as f:
            out_dict = json.load(f)

        try:
            free_solv_energy = out_dict["dGsolv"][0][0][0]
        except (KeyError, IndexError):
            return None
        return float(free_solv_energy)

    def get_fcidump(self) -> Fcidump | None:
        """
        Parse the FCIDUMP file generated by ORCA and return its data in the `Fcidump` data class.
        The FCIDUMP file has to be generated by the ORCA job and cannot be generated on-the-fly after the calculation.
        To generate FCIDUMP files, set the following options:
        ```
        %output
           dumpactints true
        end
        ```
        See `BlockOutput` for the related block option.

        Returns
        -------
        fcidump_data: Fcidump | None
            The parsed FCIDUMP data or None if the file is not present or could not be parsed.
        """

        # > Get path to the FCIDUMP file
        fci_path = self.get_file(".fcidump")

        # > If there is no file we return None
        if not fci_path.is_file():
            return None

        try:
            return Fcidump.from_file(fci_path)
        except ValueError:
            return None

    def get_surff_charges(self) -> list[float] | None:
        """
        Get the atomic charges of the SURFF force field.
        SURFF prints its charges only at the highest print level, which is set with
        `BlockSurff(printlevel="high")`. The charges are printed for every energy
        evaluation, so in a geometry optimization the output file grows quickly. For large
        systems, a single point calculation on the final geometry is recommended instead.

        Returns
        -------
        list[float] | None
            Atomic charges in the order of the atoms, taken from the last printout, or None if no
            SURFF charges are printed in the output file.
        """
        return get_surff_charges(self.get_outfile())

    def get_surff_topology_file(self) -> Path | None:
        """
        Get the path to the topology file written by SURFF.
        The file is in the MDL mol format and contains the connectivity that SURFF determined.
        It can be given as topology to later SURFF calculations (see `BlockSurff`).

        Returns
        -------
        Path | None
            Path to the topology file, or None if the file does not exist.
        """
        topology_file = self.get_file(".topo.mol")
        return topology_file if topology_file.is_file() else None

    def get_surff_bonds(self) -> list[Bond] | None:
        """
        Get the bonds of the topology that SURFF determined, read from its topology file.
        Every bond is listed once with the 0-based indices of its two atoms and its type, so an
        atom with several bonds appears in several entries. The indices follow the order of the
        atoms in the structure. The bond types are the ones SURFF assigns for its force field and
        do not have to match the chemical bond orders (e.g. bonds to metals).

        Returns
        -------
        list[Bond] | None
            List of bonds, or None if there is no topology file.

        Raises
        ------
        ValueError
            If the topology file cannot be read as a V3000 mol file.
        """
        topology_file = self.get_surff_topology_file()
        if topology_file is None:
            return None
        return MolFile(topology_file).read_bonds()
