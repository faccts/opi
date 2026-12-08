import typing
import warnings
from typing import Any

from pydantic import ConfigDict, model_validator

from opi.input import Input
from opi.input.simple_keywords import (
    AuxBasisSet,
    BasisSet,
    Dft,
    DispersionCorrection,
    ForceField,
    Grid,
    Method,
    ORCAKeyword,
    SolvationModel,
    Solvent,
    Sqm,
)
from opi.input.simple_keywords.dlpno import Dlpno, PNOThresh
from opi.input.simple_keywords.scf import Scf, ScfConvergence, ScfSolver, ScfThreshold
from opi.input.simple_keywords.wft import DLPNOcc
from opi.output.core import Output
from opi.simple_tasks.settings import Settings


class MethodSettings(Settings):
    """
    Base settings class for all computational methods.

    Instantiating ``MethodSettings`` directly dispatches to the appropriate
    subclass (``DFTSettings``, ``SQMSettings``, etc.) based on the ``method``
    keyword via ``__new__``.  Subclasses set ``extra="forbid"`` so that
    unknown fields raise an error at construction time.
    """

    model_config = ConfigDict(arbitrary_types_allowed=True, validate_assignment=True, extra="allow")

    method: typing.Annotated[ORCAKeyword, Method] | None = None
    basis_set: typing.Annotated[ORCAKeyword, BasisSet] | None = None
    solvation_model: typing.Annotated[ORCAKeyword, SolvationModel] | None = None
    solvent: typing.Annotated[str, Solvent] | None = None

    def __new__(cls, /, **data: Any) -> "MethodSettings":
        """
        Dispatch to the correct ``MethodSettings`` subclass.

        When called as ``MethodSettings(method=..., ...)``, inspects ``method``
        and returns an instance of the matching subclass so callers never need
        to import the concrete type.
        """
        if cls is MethodSettings:
            method = data.get("method")
            if method is not None:
                resolved_cls = cls.resolve_method_settings_type(method)
                return super().__new__(resolved_cls)
        return super().__new__(cls)

    @model_validator(mode="before")
    @classmethod
    def _check_valid_fields(cls, data: Any) -> Any:
        """
        Reject unknown fields before Pydantic processes them.

        Subclasses use ``extra="forbid"``, but this pre-validator runs first
        and provides a clearer error message listing both the invalid fields
        and the valid ones.
        """
        if not isinstance(data, dict) or cls is MethodSettings:
            return data
        invalid_fields = set(data) - set(cls.model_fields)
        if invalid_fields:
            field_word = "field" if len(invalid_fields) == 1 else "fields"
            raise ValueError(
                f"Invalid {field_word} for {cls.__name__}: {', '.join(sorted(invalid_fields))}. "
                f"Valid fields: {', '.join(sorted(cls.model_fields))}"
            )
        return data

    @classmethod
    def resolve_method_settings_type(
        cls, method: str | ORCAKeyword
    ) -> typing.Type["MethodSettings"]:
        """
        Return the ``MethodSettings`` subclass that handles ``method``.

        Iterates over the known enum-to-settings mapping and returns the first
        match.

        Parameters
        ----------
        method : str or ORCAKeyword
            Method keyword to look up (e.g. ``"PBE"``, ``"XTB2"``).

        Returns
        -------
        type[MethodSettings]
            Concrete subclass responsible for the given method family.

        Raises
        ------
        ValueError
            If ``method`` is not found in any registered enum.
        """

        enum_to_settings = {
            ForceField: ForceFieldSettings,
            Dft: DftSettings,
            Sqm: SqmSettings,
            DLPNOcc: DlpnoCcSettings,
        }
        for enum_class, settings_type in enum_to_settings.items():
            try:
                if enum_class.find_keyword(method):
                    return typing.cast(typing.Type[MethodSettings], settings_type)
            except ValueError:
                if enum_class is Dft and DftSettings._split_dft_disp_keyword(method) is not None:
                    return typing.cast(typing.Type[MethodSettings], settings_type)

        raise ValueError(f"Keyword {method} not found in any of the valid groupings")

    @classmethod
    def check_convergence(cls, output: Output) -> bool:
        """
        Method-family-specific convergence check on top of ``Output.terminated_normally()``.

        Base implementation performs no additional check; subclasses override
        this for methods that need one (e.g. SCF-based methods check
        ``Output.scf_converged()``).

        Parameters
        ----------
        output : Output
            Parsed ORCA output of the completed calculation.

        Returns
        -------
        bool
            ``True`` if this method family's convergence criteria are met.
        """
        return True


class DftSettings(MethodSettings):
    """
    Method settings for DFT calculations.

    Accepts DFT functionals with an optional ``-`` separated dispersion
    correction (e.g. ``"PBE-D3BJ"``), which is split into ``method`` and
    ``disp_correction`` on construction.  Composite "3c" methods silently drop
    ``basis_set`` because they carry their own basis internally.

    Attributes
    -----------
    method: Dft | None, default: None
        Dft method to use. E.g., wb97m-v or r2SCAN-3c.
    basis_set: BasisSet | None, default: None
        One-electron basis set used.
    solvation_model: SolvationModel | None, default: None
        Solvation model to use. ALPB is only available for xTB methods, GFN-FF and SURFF.
    solvent: Solvent | None, default: None
        Solvent to model via implicit solvation, requires a solvent model.
    grid: Grid | None, default: None
        Grid for numerical integration to use (XC and COSX),e.g., "1", "2", "3" for the respective defgrids.
    scf_maxiter: int | None, default: None
        Maximum number of SCF iterations. a simple integer
    scf_threshold: ScfThreshold | None, default: None
        SCF convergence settings: "sloppy", "loose", "normal", "tight", "verytight", extreme
    scf_solver: ScfSolver | None, default: None
        Which solver to use for the SCF: "diis", "kdiis", "soscf", "trah".
    scf_stab: bool, default: False
        Whether to perform an SCF stability analysis to check for saddle points in the SCF solution.
    scf_conv: ScfConvergence | None, default: None
        SCF convergence difficulty/strategy: "easy", "normal", "slow", "veryslow".
    disp_correction: DispersionCorrection] | None, default: None
        Dispersion correction to use: e.g. D3BJ, D4, NL, SCNL
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True, validate_assignment=True, extra="forbid"
    )
    _name: str = "dft"
    method: typing.Annotated[ORCAKeyword, Dft] | None = None
    grid: typing.Annotated[ORCAKeyword, Grid] | None = None
    scf_maxiter: typing.Annotated[int, "scf", "maxiter"] | None = None
    scf_threshold: typing.Annotated[ORCAKeyword, ScfThreshold] | None = None
    scf_solver: typing.Annotated[ORCAKeyword, ScfSolver] | None = None
    scf_stab: bool = False
    scf_conv: typing.Annotated[ORCAKeyword, ScfConvergence] | None = None
    disp_correction: typing.Annotated[ORCAKeyword, DispersionCorrection] | None = None

    @model_validator(mode="before")
    @classmethod
    def _split_compound_method(cls, data: Any) -> Any:
        """
        Split a compound ``"Functional-Dispersion"`` ``method`` string into
        separate ``method`` and ``disp_correction`` fields.

        Runs before validation, so by the time ``method`` and
        ``disp_correction`` are validated individually they are already
        single-purpose values. Left untouched if ``method`` is already a valid
        standalone ``Dft`` keyword, since several functionals carry their own
        dispersion correction (or a dash) in their registered name, e.g.
        ``"wb97x-d3bj"`` or ``"r2scan-3c"``.
        """
        if not isinstance(data, dict):
            return data
        method = data.get("method")
        if method is None:
            return data

        method_str = method.keyword if isinstance(method, ORCAKeyword) else method
        if not isinstance(method_str, str):
            return data

        try:
            Dft.find_keyword(method_str)
            return data
        except ValueError:
            pass

        split = cls._split_dft_disp_keyword(method_str)
        if split is None:
            return data

        functional, dispersion = split
        if data.get("disp_correction") is not None:
            raise ValueError(
                f"Conflicting dispersion correction: method {method_str!r} already specifies "
                f"{dispersion!r}, but disp_correction={data['disp_correction']!r} was also given."
            )

        data = dict(data)
        data["method"] = functional
        data["disp_correction"] = dispersion
        return data

    @model_validator(mode="after")
    def cross_validate(self) -> "DftSettings":
        """
        Cross-validation for `DftSettings`.
        If the method keyword contains '3c', the `basis_set` attribute will be set to `None`.

        The `DftSettings` object is then returned.

        Returns
        -------
        DFTSettings
            Cross-validated `DFTSettings` object.

        """
        if (self.method and "3c" in self.method.keyword) and self.basis_set:
            warnings.warn("Basis Set will be ignored due to selection of Method", UserWarning)
            self.basis_set = None

        return self

    def map_to_input(self) -> Input:
        """
        Extend the base mapping with SCF stability analysis.

        Calls the parent ``map_to_input`` for all annotated fields, then
        appends ``SCFSTAB`` when ``scf_stab=True``.

        Returns
        -------
        Input
            Modified ``Input`` object.
        """
        input_object = super().map_to_input()

        if self.scf_stab:
            input_object.add_simple_keywords(Scf.SCFSTAB)

        return input_object

    @classmethod
    def check_convergence(cls, output: Output) -> bool:
        """``True`` if the SCF converged."""
        return output.scf_converged()

    @classmethod
    def _split_dft_disp_keyword(cls, value: str | ORCAKeyword) -> tuple[str, str] | None:
        """
        Split a compound ``"Functional-Dispersion"`` string into its parts.

        Splits on the last ``-`` so functional names that themselves contain a
        dash (e.g. ``"cam-b3lyp"``) are handled correctly.

        Parameters
        ----------
        value: str | ORCAKeyword
            The value to search for.

        Returns
        -------
        tuple[str, str] | None
            ``(functional, dispersion)`` if ``value`` is a valid compound of a
            ``Dft`` keyword and a ``DispersionCorrection`` keyword, ``None``
            otherwise.
        """
        if isinstance(value, ORCAKeyword):
            value = value.keyword

        if "-" not in value:
            return None

        functional, _, dispersion = value.rpartition("-")
        try:
            Dft.find_keyword(functional)
            DispersionCorrection.find_keyword(dispersion)
        except ValueError:
            return None

        return functional, dispersion


class SqmSettings(MethodSettings):
    """
    Method settings for semi-empirical (SQM) calculations.

    Supports the same SCF control knobs as ``DFTSettings`` (``scf_maxiter``,
    ``scf_threshold``, ``scf_solver``, ``scf_stab``, ``scf_conv``).
    No basis set field — SQM methods carry their own parametrisation.

    Attributes
    -----------
    method: Sqm
        Sqm method to use. E.g., "native-gfn2-xtb"
    basis_set: BasisSet | None, default: None
        One-electron basis set used.
    solvation_model: SolvationModel | None, default: None
        Solvation model to use. ALPB is only available for xTB methods, GFN-FF and SURFF.
    solvent: Solvent | None, default: None
        Solvent to model via implicit solvation, requires a solvent model.
    scf_maxiter: int | None, default: None
        Maximum number of SCF iterations. a simple integer
    scf_threshold: ScfThreshold | None, default: None
        SCF convergence settings: "sloppy", "loose", "normal", "tight", "verytight", extreme
    scf_solver: ScfSolver | None, default: None
        Which solver to use for the SCF: "diis", "kdiis", "soscf", "trah".
    scf_stab: bool, default: False
        Whether to perform an SCF stability analysis to check for saddle points in the SCF solution.
    scf_conv: ScfConvergence | None, default: None
        SCF convergence difficulty/strategy: "easy", "normal", "slow", "veryslow".
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True, validate_assignment=True, extra="forbid"
    )
    _name: str = "sqm"
    method: typing.Annotated[ORCAKeyword, Sqm]
    scf_maxiter: typing.Annotated[int, "scf", "maxiter"] | None = None
    scf_threshold: typing.Annotated[ORCAKeyword, ScfThreshold] | None = None
    scf_solver: typing.Annotated[ORCAKeyword, ScfSolver] | None = None
    scf_stab: bool = False
    scf_conv: typing.Annotated[ORCAKeyword, ScfConvergence] | None = None

    def map_to_input(self) -> Input:
        """
        Extend the base mapping with SCF stability analysis.

        Returns
        -------
        Input
            Modified ``Input`` object.
        """
        input_object = super().map_to_input()

        if self.scf_stab:
            input_object.add_simple_keywords(Scf.SCFSTAB)

        return input_object

    @classmethod
    def check_convergence(cls, output: Output) -> bool:
        """``True`` if the SCF converged."""
        return output.scf_converged()


class ForceFieldSettings(MethodSettings):
    """
    Method settings for force-field calculations.

    ``basis_set`` is silently dropped because force fields do not use them.

    Attributes
    -----------
    method: ForceField
        Force field method to use, e.g., GFN-FF.
    solvation_model: SolvationModel | None, default: None
        Solvation model to use. ALPB is only available for GFN-FF and SURFF.
    solvent: Solvent | None, default: None
        Solvent to model via implicit solvation, requires a solvent model.
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True, validate_assignment=True, extra="forbid"
    )
    _name: str = "forcefield"
    method: typing.Annotated[ORCAKeyword, ForceField]

    @model_validator(mode="after")
    def cross_validate(self) -> "ForceFieldSettings":
        if self.basis_set:
            warnings.warn(
                "Basis Set will be ignored due to selection of Force Field method", UserWarning
            )
            self.basis_set = None

        return self


class DlpnoCcSettings(MethodSettings):
    """
    Method settings for DLPNO coupled-cluster calculations.

    Exposes DLPNO-specific thresholds (``pno_thresh``, ``dlpno_t_cut_do``,
    ``dlono_t_cut_pno``) and enables LED analysis via ``dlpno_led=True``.
    SCF control knobs are also available.

    Attributes
    -----------
    method: DLPNOcc
        DLPNO-CC method to use, e.g., DLPNO-CCSD(T).
    basis_set: BasisSet | None, default: None
        One-electron basis set used.
    solvation_model: SolvationModel | None, default: None
        Solvation model to use. ALPB is only available for xTB methods, GFN-FF and SURFF.
    solvent: Solvent | None, default: None
        Solvent to model via implicit solvation, requires a solvent model.
    aux_basis:  AuxBasisSet
        Auxiliary basis set used for DLPNO.
    pno_thresh: PNOThresh
        Threshold for PNO settings: "loosepno", "normalpno", "tightpno"
    dlpno_led: bool
        Whether to perform a local energy decomposition.
    dlpno_t_cut_do: float
        Advanced DLPNO settings.
    dlono_t_cut_pno: float
        Advanced DLPNO settings.
    scf_maxiter: int | None, default: None
        Maximum number of SCF iterations. a simple integer
    scf_threshold: ScfThreshold | None, default: None
        SCF convergence settings: "sloppy", "loose", "normal", "tight", "verytight", extreme
    scf_solver: ScfSolver | None, default: None
        Which solver to use for the SCF: "diis", "kdiis", "soscf", "trah".
    scf_stab: bool, default: False
        Whether to perform an SCF stability analysis to check for saddle points in the SCF solution.
    scf_conv: ScfConvergence | None, default: None
        SCF convergence difficulty/strategy: "easy", "normal", "slow", "veryslow".
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True, validate_assignment=True, extra="forbid"
    )
    _name: str = "dlpnocc"
    method: typing.Annotated[ORCAKeyword, DLPNOcc] | None = None
    aux_basis: typing.Annotated[ORCAKeyword, AuxBasisSet] | None = None
    pno_thresh: typing.Annotated[ORCAKeyword, PNOThresh] | None = None
    dlpno_led: bool | None = None
    dlpno_t_cut_do: typing.Annotated[float, "mdci", "tcutdo"] | None = None
    dlpno_t_cut_pno: typing.Annotated[float, "mdci", "tcutpno"] | None = None
    scf_maxiter: typing.Annotated[int, "scf", "maxiter"] | None = None
    scf_threshold: typing.Annotated[ORCAKeyword, ScfThreshold] | None = None
    scf_solver: typing.Annotated[ORCAKeyword, ScfSolver] | None = None
    scf_stab: bool = False
    scf_conv: typing.Annotated[ORCAKeyword, ScfConvergence] | None = None

    def map_to_input(self) -> Input:
        """
        Extend the base mapping with DLPNO-specific keywords.

        Appends ``SCFSTAB`` when ``scf_stab=True`` and ``LED`` when
        ``dlpno_led=True``, in addition to the standard field-annotation
        mapping performed by the parent.

        Returns
        -------
        Input
            Modified ``Input`` object.
        """
        input_object = super().map_to_input()

        if self.scf_stab:
            input_object.add_simple_keywords(Scf.SCFSTAB)

        if self.dlpno_led:
            input_object.add_simple_keywords(Dlpno.LED)

        return input_object

    @classmethod
    def check_convergence(cls, output: Output) -> bool:
        """``True`` if the SCF and the coupled-cluster iterations both converged."""
        return output.scf_converged() and output.cc_converged()
