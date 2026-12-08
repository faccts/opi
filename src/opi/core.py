"""
Main module of OPI.
This module contains the `Calculator` class which combines job setup (i.e. input creation), execution and parsing of results.
"""

from os import PathLike
from pathlib import Path
from typing import Any, cast

from opi.execution.core import Runner
from opi.execution.text_stream import StreamTargetSpec
from opi.input.blocks.block_output import BlockOutput
from opi.input.core import Input
from opi.input.structures.structure import Structure
from opi.input.structures.structure_file import BaseStructureFile, StructureFileType
from opi.output.core import Output


class Calculator:
    """
    The Calculator class is a convenience class that combines job setup (i.e. input creation), execution and parsing of results.
    Each of these steps can also be performed individually using the respective `Input`, `Runner` and `Output` classes.
    Only for input creation the `Calculator` class and `Input` class are required. As the former
    contains the chemical structural information, while the latter contains all the other ORCA input parameters.
    This allows for an almost completely independent treatment of calculation and structural parameters.

    Attributes
    ----------
    _basename | basename: str
        Basename of the calculation.
    _working_dir | working_dir: Path | None
        Optional working directory.
    structure: Structure | BaseStructureFile
        Primary structure of the calculation. This can either be a `Structure` which is converted into ORCA's `*xyz`
         block or class derived from `BaseStructureFile` which is just passed onto ORCA.
    _inpfile | inpfile: Path | None
        Path to ORCA input file. Read-only property.
    json_via_input: bool, default: True
        Tell ORCA to automatically create the JSONs files automatically.
        Can only be disabled after initialization of a `Calculator` (not recommended!).
    _input | input: Input
        Contains all ORCA input parameters except for the primary structural information.
    version_check: bool, default: True
        Enable/disable ORCA binary version check as well as version check on the JSON output.
    """

    def __init__(
        self,
        basename: str,
        working_dir: Path | str | PathLike[str] | None = None,
        *,
        version_check: bool = True,
    ) -> None:
        """
        Parameters
        ----------
        basename : str
            Basename of the calculation. Each file created by ORCA starts with this prefix.
        working_dir : Path | str | None, default=None
            Optional working direction. Is passed on to `Runner` and `Output` classes.
        version_check : bool, default: True
            Check ORCA's binary version upon initialization.
            Important: May create significant computational overhead if many `Calculators` are initialized concurrently.
        """

        # -----------------------------
        # > Job Parameters
        # -----------------------------
        # > Basename of calculation
        self._basename: str = ""
        self.basename: str = basename
        # > Working dir. Must exist!
        self._working_dir: Path = Path.cwd()
        self.working_dir: Path = cast(Path, working_dir)

        # -----------------------------
        # > Primary Structure
        # -----------------------------
        self.structure: Structure | BaseStructureFile | None = None

        # -----------------------------
        # > Input File
        # -----------------------------
        self._inpfile: Path | None = None

        # -----------------------------
        # > HELPER VARIABLES
        # -----------------------------
        # // Force JSON write in ORCA output block
        self.json_via_input: bool = True

        # -----------------------------
        # > ORCA INPUT
        # -----------------------------
        self._input: Input = Input()

        # ----------------------------
        # > BINARY VERSION CHECK
        # ----------------------------

        self.version_check: bool = version_check

        if self.version_check:
            # > Raises RuntimeError if version is not compatible or cannot be determined.
            self.check_version()

    # &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
    # PROPERTIES
    # &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
    @property
    def basename(self) -> str:
        if not self._basename:
            raise ValueError("The basename cannot be empty!")
        return self._basename

    @basename.setter
    def basename(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError(f"`basename` must be a string, not {type(value)}.")
        # > Check if basename contains whitespaces
        if " " in value:
            raise ValueError("The basename cannot contain spaces.")
        # > Basename cannot be empty
        if not value:
            raise ValueError("The basename cannot contain be empty.")
        # > Assign new basename
        self._basename = value

    @property
    def input(self) -> Input:
        return self._input

    @input.setter
    def input(self, value: Input, /) -> None:
        """
        Parameters
        ----------
        value : Input
        """
        self._input = value

    @property
    def inpfile(self) -> Path | None:
        return self._inpfile

    @inpfile.setter
    def inpfile(self, value: Any, /) -> None:
        """
        Read-only property.

        Parameters
        ----------
        value : Any
        """
        raise AttributeError(f"{self.__class__.__name__}.inpfile: is a read-only property.")

    @property
    def working_dir(self) -> Path:
        return self._working_dir

    @working_dir.setter
    def working_dir(self, value: Path | str | PathLike[str] | None) -> None:
        """
        Parameters
        ----------
        value : Path | str | PathLike[str] | None
        """
        # > Unsetting working_dir by setting it to CWD.
        # > Thereby, working_dir is never "unset".
        if value is None:
            self._working_dir = Path.cwd()
        else:
            value = Path(value)
            if not value.is_dir():
                raise ValueError(
                    f"{self.__class__.__name__}.working_dir: {value} does is not a directory!"
                )
            # > Completely resolving path
            self._working_dir = value.expanduser().resolve()

    # &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
    # METHODS
    # &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
    def write_input(self, force: bool = True) -> bool:
        """
        Function to create the ORCA input file `.inp`.

        Parameters
        -----------
        force : bool, default: True
            Whether to overwrite the ORCA input file if it already exists.

        Raises
        ------
        RuntimeError
          * When `.inp` cannot be written.
          * When '.inp' file already exists and force is `False`.
        ValueError
          * When the `moinp` path is given, and it is not a subpath of the working directory.
          * When the path of a structure file written to the input contains whitespace or "#".
          * When a structure file in the working directory is named `<basename>.<type>` (e.g.
            `job.xyz` for the basename `job`), which ORCA overwrites with its own output.
        FileNotFoundError
          * When the structure file does not exist.
        FileExistsError
          * When a structure file is copied into the working directory, and a different file with
            its name already exists there.
        OSError
          * When a structure file cannot be copied into the working directory.

        Returns
        -------
        bool
            Whether an existing ORCA .inp file was overwritten.
        """

        assert self.working_dir
        self._inpfile = self.working_dir / f"{self.basename}.inp"

        exists = self._inpfile.exists()
        if exists and not force:
            raise RuntimeError(
                f"Input file {self._inpfile} already exists and cannot be overwritten."
            )
        input_overwritten = exists and force

        # add JSON generation to output blocks
        if self.json_via_input:
            self._set_json_output_block()

        # > Format the coordinates and copy the structure file before the input file is opened,
        # > so that a rejected structure file leaves no partial input file behind
        coords = ""
        if isinstance(self.structure, BaseStructureFile):
            self._check_structure_file(self.structure)
            coords = f"{self.structure.format_orca(self.working_dir)}\n"
            if self.structure.copy_to_working_dir and not (
                self.structure.file.is_relative_to(self.working_dir)
            ):
                self.structure.copy_to(self.working_dir)
        elif self.structure:
            coords = f"\n{self.structure.format_orca()}\n"

        try:
            input_param = self.input

            assert self.inpfile is not None
            with self.inpfile.open("w") as inp:
                # ---------------------------------
                # > Before coords block
                # ---------------------------------

                inp.write(input_param.format_before_coords(self.working_dir))

                # ---------------------------------
                # > Coords block
                # ---------------------------------
                inp.write(coords)

                # ---------------------------------
                # > After coords block
                # ---------------------------------

                inp.write(input_param.format_after_coords())

                return input_overwritten

        except IOError as err:
            raise RuntimeError(
                # Raises an error if the input file cannot be written
                f"Error writing input file {self.inpfile}: {err}"
            ) from err

    def _check_structure_file(self, structure: BaseStructureFile, /) -> None:
        """
        Check that the structure file exists and is not overwritten by the output of ORCA, which
        writes files such as `<basename>.xyz` or `<basename>.mol` into the working directory.

        Raises
        ------
        FileNotFoundError
            If the structure file does not exist.
        ValueError
            If the file is used as `<basename>.<type>` in the working directory.
        """
        assert self.working_dir
        if not structure.file.is_file():
            raise FileNotFoundError(f"Structure file {structure.file} does not exist.")

        # > Path under which ORCA reads the file, if it lies in the working directory
        if structure.file.is_relative_to(self.working_dir):
            used = structure.file
        elif structure.copy_to_working_dir:
            used = self.working_dir / structure.file.name
        else:
            return
        reserved = {self.working_dir / f"{self.basename}.{type_}" for type_ in StructureFileType}
        if used in reserved:
            raise ValueError(
                f"The structure file {used.name} would be overwritten by the output of ORCA, which"
                f" writes {self.basename}.<type> files. Rename the structure file or use another"
                " basename."
            )

    def _set_json_output_block(self) -> None:
        """
        Set

        %output
            jsongbwfile True

            jsonpropfile True
        end

        thereby telling ORCA to also create respective JSON files automatically.
        """
        output_block = self.input.get_block(BlockOutput, create_missing=True)
        # > assert correct type of block for mypy
        assert isinstance(output_block, BlockOutput)
        output_block.jsongbwfile = True
        output_block.jsonpropfile = True

    def _create_runner(self) -> "Runner":
        """Create a `Runner` object passing on `self.working_dir`."""
        return Runner(working_dir=self.working_dir)

    def run(
        self, *, stdout: StreamTargetSpec = (), stderr: StreamTargetSpec = (), timeout: int = -1
    ) -> bool:
        """
        Execute ORCA calculation.

        Parameters
        ----------
        timeout : int, default: = -1
            Timeout in seconds to wait for ORCA process.
            If value is smaller than zero, wait indefinitely.

        Returns
        -------
        bool
            Whether the ORCA calculation terminated normally.
        """
        runner = self._create_runner()
        assert self.inpfile
        runner.run_orca(self.inpfile, stdout=stdout, stderr=stderr, timeout=timeout)
        output = self.get_output()
        return output.terminated_normally()

    def create_jsons(self, *, force: bool = False) -> None:
        """
        Thin-wrapper around `Runner.create_jsons()`.
        Create the `<basename>.json` and the `<basename>.property.json` file.
        This function is by default not required.
        As ORCA is told to automatically create the JSON files.

        Parameters
        ----------
        force : bool, default: False
            Overwrite any existing ORCA JSON file.
        """
        runner = self._create_runner()
        runner.create_jsons(self.basename, force=force)

    def get_output(self, *, version_check: bool | None = None) -> "Output":
        """
        Get an instance of `Output` setup for the current job.
        Can be called before execution of job.

        Parameters
        ----------
        version_check : bool | None, default=None
            Whether to perform a version check on the output.
            If `None`, the value of `self.version_check` is used.
        """
        vc = self.version_check if version_check is None else version_check

        return Output(
            basename=self.basename,
            working_dir=self.working_dir,
            version_check=vc,
        )

    def check_version(self) -> None:
        """
        Check if the ORCA version of the binary is compatible with the current OPI version.
        Soft-wrapper around Runner.check_version().

        Raises
        ------
        RuntimeError: If version could not be determined or is not compatible.
        """
        runner = self._create_runner()
        # > Can raise RuntimeError
        try:
            runner.check_version(ignore_errors=False)
        except RuntimeError:
            raise

    def write_and_run(self, force: bool = True, timeout: int = -1) -> bool:
        """
        Write ORCA .inp file and execute the ORCA calculation.


        Parameters
        ----------
        force: bool, default:True
            Whether to overwrite the ORCA input file if it already exists.
        timeout: int, default: -1
            Timeout in seconds to wait for ORCA process.

        Returns
        --------
        bool
            Whether the ORCA calculation terminated normally.
        """
        self.write_input(force=force)
        return self.run(timeout=timeout)
