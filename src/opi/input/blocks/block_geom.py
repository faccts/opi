import re
from typing import Annotated, Literal, Sequence

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    conlist,
    field_validator,
    model_validator,
)

from opi.input.blocks import BlockABC
from opi.input.blocks.fragment import FragList
from opi.input.blocks.geom_wrapper import GeomWrapper, GeomWrapperBox
from opi.input.blocks.util import (
    CaseInsensitiveLiteralModel,
    InputFilePath,
    NumList,
    format_sub_block,
)
from opi.models import IntGroupEnd
from opi.utils.element import Element
from opi.utils.misc import FLOAT_REGEX

__all__ = (
    "Bias",
    "Biases",
    "BlockGeom",
    "ConnectFragments",
    "Constraint",
    "Constraints",
    "FragConstraint",
    "Modify",
    "ModifyInternal",
    "Potential",
    "Scan",
    "TSMode",
)


class Potential(GeomWrapper):
    """
    Class to model `potential` attribute in `BlockGeom`

    Attributes
    ----------
    mode: "c"

    atom1: int
        Specify first atom
    atom2: int
        Specify second atom
    value: float
        Define value
    """

    mode: Literal["c"] = "c"
    atom1: Annotated[int, Field(ge=0)]
    atom2: Annotated[int, Field(ge=0)]
    value: float


class Constraint(GeomWrapper):
    """
    Class to model a singular constraint for the `constraints` attribute in `BlockGeom`

    Attributes
    ----------
    mode: {"a","b","c","d"}
        Define mode of constraint
    atom1: int | "*"
        Specify the first atom ( can also be *)
    atom2: int | "*"
        Specify the second atom ( can also be *)
    atom3: int | "*"
        Specify the third atom ( can also be *)
    atom4: int | "*"
        Specify the fourth atom ( can also be *)
    value: float
        Specify value of the constraint
    """

    mode: Literal["a", "b", "c", "d"]
    atom1: Annotated[int, Field(ge=0)] | Literal["*"]
    atom2: Annotated[int, Field(ge=0)] | Literal["*"] | None = None
    atom3: Annotated[int, Field(ge=0)] | Literal["*"] | None = None
    atom4: Annotated[int, Field(ge=0)] | Literal["*"] | None = None
    value: float | None = None

    @model_validator(mode="after")
    def validate_attributes(self) -> "Constraint":
        super().validate_mode(self)
        # Mode C should only have atom1, all others must be None
        if self.mode == "c":
            if any(x is not None for x in [self.atom2, self.atom3, self.atom4, self.value]):
                raise ValueError("Wrong format for mode C")

        return self

    @classmethod
    def from_string(cls, string: str) -> "Constraint":
        """
        Parameters
        ----------
        string : str
        """
        re_constraint = re.compile(
            rf"""
                ({{)?\s*                           # Optional opening brace with optional whitespace
                (?P<mode>[ABCD])\s+                # Mode: A, B, C or D (case insensitive)
                (?P<atom1>\d+|\*)\s+               # atom1: digit or *
                ((?P<atom2>\d+|\*)\s+)?          # Optional atom2 (not for mode C)
                ((?P<atom3>\d+|\*)\s+)?          # Optional atom3
                ((?P<atom4>\d+|\*)\s+)?          # Optional atom4
                (?P<value>{FLOAT_REGEX})?         # Optional float value (must include decimal)
                \s*[C]\s*                          # Ending C or c
                (}})?                               # Optional closing brace
                """,
            re.VERBOSE,
        )
        match = re_constraint.match(string.upper().strip())
        if not match:
            raise ValueError("String not valid")

        groups = match.groupdict()
        return cls(**groups)

    def __str__(self) -> str:
        return (
            f"{{ {' '.join(str(val) for key, val in self.__dict__.items() if val is not None)} c }}"
        )


class Constraints(GeomWrapperBox):
    """
    Class to model the `constraints` attribute in `BlockGeom`

    Attributes
    -----------
    constraints: list[`Constraint`]
        list of constraints of type `Constraint`
    """

    constraints: conlist(Constraint)  # type:ignore

    def __str__(self) -> str:
        s = format_sub_block(self.constraints)

        return s


class Scan(GeomWrapper):
    """
    Class to model the `scan` attribute in `BlockGeom`

    Attributes
    ----------
    mode: {"a","b","d"}
        Defines mode for modification
    atom1: int
        Specify first atom
    atom2: int
        Specify second atom
    atom3: int
        Specify optional third atom
    atom4: int
        Specify optional fourth atom
    startvalue: float
        Define start value
    endvalue: float
        Define end value
    steps: int
        Define number of steps
    valuelist: list[float]
        Define the values

    """

    mode: Literal["a", "b", "d"]
    atom1: Annotated[int, Field(ge=0)]
    atom2: Annotated[int, Field(ge=0)]
    atom3: Annotated[int, Field(ge=0)] | None = None
    atom4: Annotated[int, Field(ge=0)] | None = None
    startvalue: float | None = None
    endvalue: float | None = None
    steps: Annotated[int, Field(ge=0)] | None = None
    valuelist: conlist(float) | None = None  # type:ignore

    @model_validator(mode="after")
    def validate_attributes(self) -> "Scan":
        super().validate_mode(self)

        if (
            not all(x is not None for x in [self.startvalue, self.endvalue, self.steps])
            and not self.valuelist
        ):
            raise ValueError("Data missing")

        return self

    @classmethod
    def from_string(cls, string: str) -> "Scan":
        """
        Parameters
        ----------
        string : str
        """
        re_scan = re.compile(
            rf"""
           (?P<mode>[ABD])                                                        # Mode
           \s+(?P<atom1>\d+)                                                      # atom1
           \s+(?P<atom2>\d+)                                                      # atom2
           (\s+(?P<atom3>\d+))?                                                   # optional atom3
           (\s+(?P<atom4>\d+))?                                                   # optional atom4
           ((                                                                     # optional block
              \s*=\s*(?P<startvalue>{FLOAT_REGEX})\s*,                           # startvalue (must be float)
              \s*(?P<endvalue>{FLOAT_REGEX})\s*,                                 # endvalue (must be float)
              \s*(?P<steps>\d+)                                                   # steps
           )|                   
           \s*(?P<valuelist>\[\s*({FLOAT_REGEX})(\s+{FLOAT_REGEX})*\s*]))      # optional valuelist
           (\s+END)?                                                              # optional end
           """,
            re.VERBOSE,
        )
        match = re_scan.fullmatch(string.upper().strip())
        if not match:
            raise ValueError(
                f"Invalid scan string {string!r}. Expected '<mode> <atoms> = <start>, <end>, <steps>'"
                " (e.g. 'B 0 1 = 1.0, 2.0, 5') or '<mode> <atoms> [<v1> <v2> ...]'"
                " (e.g. 'B 0 1 [1.0 1.5 2.0]'), with mode one of A, B, D."
            )

        groups = match.groupdict()
        if groups["valuelist"] is not None:
            groups["valuelist"] = groups["valuelist"].strip("[]").split()
        return cls(**groups)

    def __str__(self) -> str:
        atoms = " ".join(
            str(getattr(self, field))
            for field in ["mode", "atom1", "atom2", "atom3", "atom4"]
            if getattr(self, field) is not None
        )
        if all(x is not None for x in [self.startvalue, self.endvalue, self.steps]):
            values = f"= {self.startvalue}, {self.endvalue}, {self.steps}"
        else:
            values = f"[{' '.join(str(v) for v in self.valuelist or [])}]"
        # > ORCA requires every scan definition to be terminated with `end`
        return f"{atoms} {values} end"


class TSMode(GeomWrapper):
    """
    Class to model the `tsmode` attribute in `BlockGeom`.

    Attributes
    ----------
    mode: {"a","b","d","m"}
        Defines mode for modification
    x: int
        choose mode to follow uphill in TS optimization
    atom1: int
        Specify first atom
    atom2: int
        Specify second atom
    atom3: int
        Specify third atom
    atom4: int
        Specify fourth atom
    """

    mode: Literal["a", "b", "d", "m"] = "m"
    x: Annotated[int, Field(ge=0)] | None = None  # choose mode to follow uphill in TS optimization
    atom1: Annotated[int, Field(ge=0)] | None = None
    atom2: Annotated[int, Field(ge=0)] | None = None
    atom3: Annotated[int, Field(ge=0)] | None = None
    atom4: Annotated[int, Field(ge=0)] | None = None

    @model_validator(mode="after")
    def validate_attributes(self) -> "TSMode":
        super().validate_mode(self)

        if self.mode == "m":
            if self.x is None:
                raise ValueError("Wrong format for mode M")

        return self

    def __str__(self) -> str:
        if self.mode == "m":
            return f"{{ {self.mode} {self.x} }}"
        else:
            atoms = [str(self.atom1), str(self.atom2)]
            if self.atom3 is not None:
                atoms.append(str(self.atom3))
            if self.atom4 is not None:
                atoms.append(str(self.atom4))

            return f"{{ {self.mode} {' '.join(atoms)} }} end"

    @classmethod
    def from_string(cls, string: str) -> "TSMode":
        """
        Creates an object of `TSMode` from a string

        Parameters
        ----------
        string : str
        """
        re_tsmode1 = re.compile(
            r"""
                \{?\s*                               # Optional opening brace with optional whitespace
                (?P<mode>[ABD])\s+                   # Mode: A, B, or D (case insensitive)
                (?P<atom1>\d+)\s+                    # atom1: digit 
                (?P<atom2>\d+)\s+                    # atom2: digit     
                (\s+(?P<atom3>\d+))?                 # Optional atom3
                (\s+(?P<atom4>\d+))?                 # Optional atom4
                }?                                  # Optional closing brace
                """,
            re.VERBOSE,
        )
        re_tsmode2 = re.compile(
            r"""
                \{?\s*                             # Optional opening brace with optional whitespace
                (?P<mode>[Mm])\s+                  # Mode: M (case insensitive)
                (?P<x>\d+)?\s+                     # x: digit
                }?                                 # Optional closing brace
                """,
            re.VERBOSE,
        )
        match = re_tsmode1.match(string.upper().strip())
        if not match:
            match = re_tsmode2.match(string)
            if not match:
                raise ValueError("String not valid")

        groups = match.groupdict()
        return cls(**groups)


class Modify(GeomWrapper):
    """
    Class to model individual modifications for `ModifyInternal` class.

    Attributes
    ----------
    mode: {"a","b","d"}
        Defines mode for modification
    atom1: int
        Specify first atom
    atom2: int
        Specify second atom
    atom3: int
        Specify third atom
    atom4: int
        Specify fourth atom

    """

    mode: Literal["a", "b", "d"]
    atom1: Annotated[int, Field(ge=0)]
    atom2: Annotated[int, Field(ge=0)]
    atom3: Annotated[int, Field(ge=0)] | None = None
    atom4: Annotated[int, Field(ge=0)] | None = None
    action: Literal["a", "r"]

    @model_validator(mode="after")
    def validate_attributes(self) -> "Modify":
        super().validate_mode(self)

        return self

    @classmethod
    def from_string(cls, string: str) -> "Modify":
        """
        Parameters
        ----------
        string : str
        """
        re_modify = re.compile(
            r"""
                \{?\s*                             # Optional opening brace with optional whitespace
                (?P<mode>[ABD])\s+              # Mode: A, B, or D (case insensitive)
                (?P<atom1>\d+)\s+                  # atom1: digit 
                (?P<atom2>\d+)\s*                  # atom2: digit     
                (?P<atom3>\d+)?\s*                 # Optional atom3
                (?P<atom4>\d+)?\s*                 # Optional atom4
                (?P<action>[AR])                 # Action 
                }?                                 # Optional closing brace
                """,
            re.VERBOSE,
        )

        match = re_modify.match(string.upper().strip())

        if not match:
            raise ValueError("String not valid")

        groups = match.groupdict()
        return cls(**groups)

    def __str__(self) -> str:
        return (
            f"{{ {' '.join(str(val) for key, val in self.__dict__.items() if val is not None)} }}"
        )


class ModifyInternal(GeomWrapperBox):
    """
    Class used to model the `modify_internal` attribute in `BlockGeom`

    Attributes
    ----------
    modifications: list[`Modify`]
        List of modifications of type `Modify`
    """

    modifications: conlist(Modify)  # type:ignore

    def __str__(self) -> str:
        s = format_sub_block(self.modifications)

        return s


class FragConstraint(CaseInsensitiveLiteralModel):
    """
    Class to model individual constraints for the `ConnectFragment` class

    Attributes
    ----------
    fragment1: int
        Define first fragment
    fragment2: int
        Define second fragment
    action: {"c", "o"}
        Define action
    atom1: int | None, default: None
        First atom of the pair that connects the fragments; give it together with `atom2`
    atom2: int | None, default: None
        Second atom of the pair that connects the fragments; give it together with `atom1`
    """

    # > The atoms depend on each other, so they are only validated on construction
    model_config = ConfigDict(validate_assignment=False)

    fragment1: Annotated[int, Field(gt=0)]
    fragment2: Annotated[int, Field(gt=0)]
    action: Literal["c", "o"]
    atom1: Annotated[int, Field(ge=0)] | None = None
    atom2: Annotated[int, Field(ge=0)] | None = None

    @model_validator(mode="after")
    def check_atom_pair(self) -> "FragConstraint":
        """The fragments are connected via a pair of atoms, so give both atoms or none."""
        if (self.atom1 is None) != (self.atom2 is None):
            raise ValueError("Give both `atom1` and `atom2`, or neither")
        return self

    def __str__(self) -> str:
        return (
            f"{{ {' '.join(str(val) for key, val in self.__dict__.items() if val is not None)} }}"
        )

    @classmethod
    def from_string(cls, string: str) -> "FragConstraint":
        """
        Parameters
        ----------
        string : str
        """
        re_modify = re.compile(
            r"""
                \{?\s*                             # Optional opening brace with optional whitespace
                (?P<fragment1>\d+)\s+              # Fragment1: int
                (?P<fragment2>\d+)\s+              # Fragment2: int 
                (?P<action>[CO])\s*              # action: "c" or "o"   
                (?P<atom1>\d+)?\s*                 # atom1: int
                (?P<atom2>\d+)?\s*                 # atom2: int
                }?                                 # Optional closing brace
                """,
            re.VERBOSE,
        )

        match = re_modify.match(string.upper().strip())

        if not match:
            raise ValueError("String not valid")

        groups = match.groupdict()
        return cls(**groups)


class ConnectFragments(GeomWrapperBox):
    """
    Class used to model the `connectfragments` attribute in `BlockGeom`

    Attributes
    ----------
    constraints: list[FragConstraint]
        list of constraints of type `FragConstraint`
    """

    constraints: conlist(FragConstraint)  # type:ignore

    def __str__(self) -> str:
        s = format_sub_block(self.constraints)

        return s


class Bias(BaseModel):
    """
    Class to model a single bond bias ``{ B atom1 atom2 [rmin [eab [alpha]]] }`` for `Biases`.

    Creates a fictitious bond between two atoms using a symmetric Morse-like potential.
    Parameters that are not given (or given as ``"*"``) are taken from the defaults.

    Attributes
    ----------
    atom1: int
        First atom
    atom2: int
        Second atom
    rmin: float | "*"
        Equilibrium distance in Å (default: sum of van der Waals radii)
    eab: float | "*"
        Depth of the well in kcal/mol (default: 25); a negative value creates a repulsive potential
    alpha: float | "*"
        Decay parameter (default: chosen to give 50% intensity at 2 x rmin)
    """

    atom1: Annotated[int, Field(ge=0)]
    atom2: Annotated[int, Field(ge=0)]
    rmin: float | Literal["*"] | None = None
    eab: float | Literal["*"] | None = None
    alpha: float | Literal["*"] | None = None

    def __str__(self) -> str:
        params: list[float | str | None] = [self.rmin, self.eab, self.alpha]
        # > Drop trailing unset parameters, replace unset ones in between by the default marker "*"
        while params and params[-1] is None:
            params.pop()
        parts = [str(p) if p is not None else "*" for p in params]
        return f"{{ B {self.atom1} {self.atom2}{''.join(' ' + p for p in parts)} }}"


class Biases(BaseModel):
    """
    Class to model the `bias` attribute in `BlockGeom` and `BlockDocker`.

    Attributes
    ----------
    biases: list[`Bias`]
        List of bond biases of type `Bias`
    """

    biases: list[Bias]

    def __str__(self) -> str:
        # > ORCA reads one bias per `bias ... end` sub-block, so the option is repeated per bias
        return "\nbias".join(format_sub_block([bias]) for bias in self.biases)

    @classmethod
    def init(cls, inp: "Bias | list[Bias] | Biases") -> "Biases":
        """
        Parameters
        ----------
        inp : Bias | list[Bias] | Biases
        """
        if isinstance(inp, Biases):
            return inp
        if isinstance(inp, Bias):
            return cls(biases=[inp])
        return cls(biases=inp)


class BlockGeom(BlockABC):
    """
    Class to model %geom block in ORCA.

    Controls geometry optimizations, e.g. constraints, scans and transition state searches.
    """

    _name: str = "geom"
    maxiter: int | None = None
    """Maximum number of geometry iterations (default max(3N, 50))."""
    projecttr: bool | None = None
    """Disable translation and rotation projection (must be false for internals)."""
    maxstep: float | None = None
    """Maximum step length in internal coordinates (default 0.3 au)."""
    trust: float | None = None
    """
    Initial trust radius in au (default ``-0.3``). A negative value uses a fixed trust radius of
    size -Trust, a positive value starts with this trust radius and updates it after each step.
    """
    bmatderiv: bool | None = None
    updatefromcart: bool | None = None
    cartfallback: bool | None = None
    """Use Cartesian step if internal coordinate step fails."""
    maxnsteptrial: int | None = None
    largeinternals: bool | None = None
    interpolate: bool | None = None
    shake: int | None = None
    shakermsd: float | None = None
    coordsys: Literal["cartesian", "redundant"] | None = None
    """
    Coordinate type. Options are ``redundant`` – Use redundant internal coordinates; ``cartesian`` –
    Use Cartesian coordinates.
    """
    update: (
        Literal[
            "noupdate",
            "bfgs",
            "dfp",
            "bofill",
            "powell",
            "sr1",
            "fs",
            "flowpsb",
            "lbfgs",
            "l-bfgs",
        ]
        | None
    ) = None
    """
    Hessian update procedure. Options are ``powell`` – Use Powell update; ``bofill`` – Use Bofill
    update (default for TS optimization); ``bfgs`` – Use BFGS update (default for geometry
    optimization).
    """
    nstepsinresethess: int | None = None
    """Number of previous steps used to inform new model Hessian."""
    nresethess: int | None = None
    """Rebuild model Hessian after 20 steps (BFGS only)."""
    resethessmethod: int | None = None
    maxrmsdresethess: float | None = None
    printinternals: bool | None = None
    step: Literal["qn", "rfo", "gmf", "prfo"] | None = None
    """
    Step type. Options are ``qn`` – Use quasi-Newton step; ``rfo`` – Use Rational Function
    Optimization step (default for ``!Opt``); ``prfo`` – Use partitioned RFO step (default for
    ``!OptTS``).
    """
    inhess: (
        Literal[
            "unit",
            "lindh",
            "model",
            "almloef",
            "schlegel",
            "swart",
            "read",
            "xtb0",
            "xtb1",
            "xtb2",
            "gfnff",
            "gfn-ff",
        ]
        | None
    ) = None
    """
    Initial Hessian. Options are ``unit`` – Start optimization with a unit matrix Hessian; ``read``
    – Read Hessian from external file, requires ``InHessName``; ``lindh`` – Use Lindh's model
    Hessian (only for redundant coordinates); ``almloef`` – Use Almloef's model Hessian;
    ``schlegel`` – Use Schlegel's model Hessian; ``swart`` – Use Swart and Bickelhaupt's model
    Hessian; ``xtb0`` – Use GFN0-xTB Hessian; ``xtb1`` – Use GFN1-xTB Hessian; ``xtb2`` – Use
    GFN2-xTB Hessian; ``gfnff`` – Use GFN-FF Hessian.
    """
    setcartinhess: bool | None = None
    """Assign diagonal elements for Cartesian components in the model Hessian?"""
    dcartinhess: float | None = None
    """Diagonal elements of Cartesian components in the model Hessian."""
    tole: float | None = None
    """Convergence threshold for energy change (a.u.)."""
    tolrmsg: float | None = None
    """Convergence threshold for RMS gradient (a.u.)."""
    tolmaxg: float | None = None
    """Convergence threshold for max gradient component (a.u.)."""
    tolrmsd: float | None = None
    """Convergence threshold for RMS displacement (a.u.)."""
    tolmaxd: float | None = None
    """Convergence threshold for max displacement (a.u.)."""
    tolesc: float | None = None
    enforcestrictconvergence: bool | None = None
    usesoscf: bool | None = None
    """Use SOSCF after first point. May converge better than DIIS."""
    reduceprint: bool | None = None
    """Reduces printout after first point."""
    optguess: Literal["patom", "pmodel", "hueckel", "oneelec", "moread"] | None = None
    """
    Initial guess control after the first point. Options are ``oneelec`` – Use the one-electron
    matrix guess; ``hueckel`` – Use the extended Hückel guess; ``patom`` – Use the PAtom guess;
    ``pmodel`` – Use the PModel guess; ``moread`` – Use MOs of the previous point (default).
    """
    convergence: Literal["crude", "sloppy", "loose", "normal", "tight", "verytight"] | None = None
    """
    Frequently used sets of convergence thresholds. Options are ``crude`` – Very crude convergence
    thresholds; ``sloppy`` – Sloppy convergence thresholds; ``loose`` – Loose convergence
    thresholds; ``normal`` – Default convergence thresholds; ``tight`` – Tight convergence
    thresholds; ``verytight`` – Very tight convergence thresholds.
    """
    fullscan: bool | None = None
    """Forces full surface scan before TS optimization (``!ScanTS``)."""
    refinetsguess: bool | None = None
    simul_scan: bool | None = None
    """Enable simultaneous multidimensional scans (up to 3 coordinates)."""
    optimizehydrogens: bool | None = None
    """Optimize coordinates involving H atoms while constraining others."""
    freezehydrogens: bool | None = None
    """Freeze H positions relative to heteroatoms."""
    invertconstraints: bool | None = None
    """Invert the defined constraints (only for redundant internals)."""
    ts_search: Literal["ef"] | None = None
    """Enable TS search using Eigenvector Following."""
    numhess: bool | None = None
    """Request numerical Hessian."""
    numhess_centraldiff: bool | None = None
    calc_hess: bool | None = None
    """Calculate numerical Hessian at beginning of optimization."""
    recalc_hess: int | None = None
    """Recalculate Hessian every 5 cycles."""
    read_temp_hess: bool | None = None
    """
    In a TS optimization with microiterations (QM/MM interfaces), read the updated Hessian of the
    previous TS optimization run instead of calculating a new one.
    """
    reconvcharge: int | None = None
    """Redo charge convergence scheme every N steps (default ``1``)."""
    ts_active_atoms_factor: float | None = None
    """
    Factor by which the cutoff for bonds is increased for the above defined atoms (default ``1.5``,
    i.e. increased by 50%).
    """
    hess_modification: Literal["shift_diag", "ev_reverse"] | None = None
    """
    Shift diagonal elements of Hessian (default). Options are ``ev_reverse`` – Reverse sign of
    diagonal elements.
    """
    hess_minev: float | None = None
    """Minimum allowed Hessian eigenvalue."""
    scalepcdamp: float | None = None
    scalepccenter: float | None = None
    doscaleembeddingcharges: bool | None = None
    scaleembeddingpc: int | None = None
    scaleembeddingpc_a: float | None = None
    scaleembeddingpc_b: float | None = None
    addextrabonds: bool | None = None
    """Enable extra bonds between close atom pairs."""
    addextrabonds_maxlength: int | None = None
    """Max number of bonds connecting two atoms for extra bonding."""
    addextrabonds_maxdist: float | None = None
    """Max distance (Å) for considering extra bonding."""
    reduceredints: bool | None = None
    """Generates the internal coordinates of the constrains atoms."""
    printinternalhess: bool | None = None
    """Print the available Hessian in redundant internal coordinates."""
    printtsactiveatoms: bool | None = None
    thr_printtsactiveatoms: float | None = None
    hess2projectint: bool | None = None
    hess2projectintbonds: bool | None = None
    hess2projectintangles: bool | None = None
    hess2projectintdihedrals: bool | None = None
    hess2projectintimpropers: bool | None = None
    usespherepot: bool | None = None
    useboxpot: bool | None = None
    useellipsepot: bool | None = None
    boxpot: float | NumList | None = None
    """
    Set origin (first three values) and x_max, x_min, y_max, y_min, z_max, z_min for a box wall
    potential, e.g. ``0,0,0,4,-4,3,-3,6,-6``. Giving only one value will build a minimum wall
    centered on the centroid that encloses the molecule and add the value in Å on top of it. A
    negative value will fix the extents to the positive of this value.
    """
    spherepot: float | NumList | None = None
    """
    Set origin (first three values) and radius for an spherical wall potential, e.g. ``0,0,0,5``.
    Giving only one value will build a minimum wall centered on the centroid that encloses the
    molecule and add the value in Å on top of it. A negative value will fix the extent to the
    positive of this value.
    """
    ellipsepot: float | NumList | None = None
    """
    Set origin (first three values) and extent (next three values) for an ellipsoid wall potential,
    e.g. ``0,0,0,5,3,4``.
    """
    walltype: Literal["smooth", "reflect"] | None = None
    """
    Wall potential type. Options are ``smooth`` – Use smooth wall potential type (default);
    ``reflect`` – Use reflective wall potential type.
    """
    wallexponent: float | None = None
    """Set wall exponent α (default = 30)."""
    wallforcek: float | None = None
    """Set wall force constant k (default = 25). Only influences ``WallType Reflect``."""
    bias: Biases | None = None
    """
    Bond bias potentials – fictitious bonds between two atoms for a Morse-like potential, e.g. ``{ B
    0 1 }``. Up to three further parameters can be given – R_min in Å, E_AB in kcal/mol and α.
    """
    followmode: int | None = None
    fmkeepref: bool | None = None
    fmminoverlap: float | None = None
    rigidbody: bool | None = None
    check_topo: bool | None = None
    inhessname: InputFilePath | None = None
    """File containing the Hessian (``.hess``, ``.opt``, ``.carthess``), for ``inhess read``."""
    inhessname2: InputFilePath | None = None
    optelement: Element | None = None
    """Optimize element "N" atoms only (requires L-OptH; not for internals)."""
    hybrid_hess: IntGroupEnd | None = None
    """Calculate exact Hessian for specified atoms, model for rest."""
    activeatoms: IntGroupEnd | None = None
    """
    Optimize only the specified atoms, e.g. ``{0 2 5:8} end``; all other atoms are held at their
    starting Cartesian positions, while energy and gradient are computed for the full system. A
    frequency calculation in the same job is then done as Partial Hessian Vibrational Analysis
    (PHVA). For multiscale simulations and molecular dynamics, define the active region in the
    ``%qmmm`` block instead.
    """
    ts_active_atoms: IntGroupEnd | None = None
    """
    Atoms that are involved in TS, e.g. for proton transfer the proton, its acceptor and its donor.
    """
    ts_active_atoms2: IntGroupEnd | None = None
    constraints: Constraints | None = None
    """
    Constrain internal coordinates, e.g. ``{B 1 2 value C}`` – bond between atoms 1 and 2; ``{A 1 2
    3 value C}`` – angle defined by atoms 1, 2, and 3; ``{D 1 2 3 4 value C}`` – dihedral defined by
    atoms 1-4; ``{C 1 C}`` – Cartesian position of atom 1. ``*`` may be used as a wildcard, e.g.
    ``{B 1 * C}`` – all bonds involving atom 1.
    """
    potentials: Potential | None = None
    """
    Apply a constant external force (EFEI formalism, mechanochemistry) by pulling on two atoms,
    ``{C atom1 atom2 value}``.
    """
    scan: Scan | None = None
    """
    Relaxed surface scan of an internal coordinate (use ``!ScanTS`` for a transition state scan),
    e.g. ``B 1 2 = v1, v2, N end``: scan atom 1 to atom 2 bond distance from v1 to v2 in N steps;
    ``B 1 2 [v1 v2 ...] end``: scan with custom step values. Works as well for angles (``A 1 2 3``)
    and dihedrals (``D 1 2 3 4``).
    """
    ts_mode: TSMode | None = None
    """
    Mode to follow uphill in the TS optimization. Options are ``{M 0} end`` – Follow eigenvector 0
    (lowest mode, default); ``{B 0 1} end`` – Follow bond between atoms 0 and 1; ``{A 2 1 0} end`` –
    Follow angle between atoms 2, 1, and 0; ``{D 3 2 1 0} end`` – Follow dihedral between atoms 3,
    2, 1, and 0.
    """
    modify_internal: ModifyInternal | None = None
    """
    Add or remove internal coordinates from the automatically generated set of redundant internal
    coordinates, e.g. ``{B 10 0 A}``: add the bond between atoms 0 and 10; ``{A 8 9 10 R}``: remove
    the angle defined by atoms 8-9-10; ``{D 7 8 9 10 R}``: remove the dihedral angle defined by
    atoms 7-8-9-10; ``{C 7 A}``: add the X, Y, and Z Cartesian coordinates of atom 7. ``*`` may be
    used as a wildcard.
    """
    connectfragments: ConnectFragments | None = None
    """
    Connect fragments in a fragment optimization, e.g. ``{1 3 O}`` – optimize the internal
    coordinates connecting fragments 1 and 3; ``{1 2 C}`` – constrain them; ``{1 3 O N1 N2}`` –
    fragments 1 and 3 are connected via atoms N1 and N2.
    """
    constrainfragments: FragList | None = None
    """Constrain all internal coordinates within fragment 1."""
    rigidfrags: FragList | None = None
    """Treat fragment(s) as rigid bodies, but relax position/orientation."""
    relaxfrags: FragList | None = None
    """Relax all atoms of the specified fragment(s). Default if !L-Opt is defined."""
    relaxhfrags: FragList | None = None
    """Relax hydrogen atoms of the specified fragment(s). Default if !L-OptH is defined."""
    ghostfrags: FragList | None = None
    autofrag: bool | None = None
    """Automatically select fragments based on topology."""
    fixfrags: FragList | None = None
    """Freeze coordinates of all atoms in specified fragment(s)."""

    @field_validator("constraints", mode="before")
    @classmethod
    def constraint_init(cls, inp: list[str] | str | Constraints | None) -> Constraints | None:
        """
        Creates Constraints object by parsing a given string or list of strings

        Parameters
        ----------
        inp : list[str] | str | Constraints | None
        """
        if inp is None:
            return None
        if isinstance(inp, Constraints):
            return inp
        else:
            try:
                if isinstance(inp, list):
                    constraints = [Constraint.from_string(s) for s in inp]
                else:
                    constraints = [Constraint.from_string(inp)]
            except Exception as e:
                raise ValueError(f"Failed to parse constraints: {e}")

            return Constraints(constraints=constraints)

    @field_validator("scan", mode="before")
    @classmethod
    def scan_init(cls, inp: str | Scan | None) -> Scan | None:
        """
        Creates Scan object by parsing given string

        Parameters
        ----------
        inp : str | Scan | None
        """
        if inp is None:
            return None
        if isinstance(inp, Scan):
            return inp
        else:
            return Scan.from_string(inp)

    @field_validator("ts_mode", mode="before")
    @classmethod
    def tsmode_init(cls, inp: str | TSMode | None) -> TSMode | None:
        """
        Creates TSMode object by parsing given string

        Parameters
        ----------
        inp : str | TSMode | None
        """
        if inp is None:
            return None
        if isinstance(inp, TSMode):
            return inp
        else:
            return TSMode.from_string(inp)

    @field_validator("modify_internal", mode="before")
    @classmethod
    def modify_init(cls, inp: list[str] | str | ModifyInternal | None) -> ModifyInternal | None:
        """
        Creates ModifyInternal object by parsing given string or list of strings

        Parameters
        ----------
        inp : list[str] | str | ModifyInternal | None
        """
        if inp is None:
            return None
        if isinstance(inp, ModifyInternal):
            return inp
        else:
            try:
                if isinstance(inp, list):
                    modifications = [Modify.from_string(s) for s in inp]
                else:
                    modifications = [Modify.from_string(inp)]
            except Exception as e:
                raise ValueError(f"Failed to parse modifications: {e}")

            return ModifyInternal(modifications=modifications)

    @field_validator("connectfragments", mode="before")
    @classmethod
    def fragment_init(
        cls, inp: list[str] | str | ConnectFragments | None
    ) -> ConnectFragments | None:
        """
        Creates ConnectFragments object by parsing given string or list of strings

        Parameters
        ----------
        inp : list[str] | str | ConnectFragments | None
        """
        if inp is None:
            return None
        if isinstance(inp, ConnectFragments):
            return inp
        else:
            try:
                if isinstance(inp, list):
                    fragconstraints = [FragConstraint.from_string(s) for s in inp]
                else:
                    fragconstraints = [FragConstraint.from_string(inp)]
            except Exception as e:
                raise ValueError(f"Failed to parse constraints: {e}")

            return ConnectFragments(constraints=fragconstraints)

    @field_validator(
        "activeatoms", "ts_active_atoms", "ts_active_atoms2", "hybrid_hess", mode="before"
    )
    @classmethod
    def ts_active_atoms_init(cls, inp: Sequence[int] | IntGroupEnd | None) -> IntGroupEnd | None:
        """
        Creates IntGroupEnd object by parsing given list of integers

        Parameters
        ----------
        inp : Sequence[int] | IntGroupEnd | None

        Returns
        -------
        IntGroupEnd
            IntGroupEnd object

        """
        if inp is None:
            return None
        if isinstance(inp, IntGroupEnd):
            return inp
        else:
            return IntGroupEnd(values=inp)

    @field_validator(
        "rigidfrags",
        "relaxfrags",
        "relaxhfrags",
        "ghostfrags",
        "constrainfragments",
        "fixfrags",
        mode="before",
    )
    @classmethod
    def frags_from_list(cls, frags: list[int] | FragList | None) -> FragList | None:
        """
        Initializes FragList object given a list of integers

        Parameters
        ----------
        frags : list[int] | FragList | None
        """
        if frags is None:
            return None
        if isinstance(frags, FragList):
            return frags
        else:
            return FragList.init(frags)

    @field_validator("boxpot", "spherepot", "ellipsepot", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: float | NumList | list[int] | list[float]) -> float | NumList:
        """
        Parameters
        ----------
        inp : float | NumList | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp

    @field_validator("bias", mode="before")
    @classmethod
    def bias_init(cls, inp: Bias | list[Bias] | Biases | None) -> Biases | None:
        """
        Parameters
        ----------
        inp : Bias | list[Bias] | Biases | None
        """
        if inp is None:
            return None
        return Biases.init(inp)

    @field_validator("inhessname", "inhessname2", mode="before")
    @classmethod
    def path_from_string(cls, path: str | InputFilePath) -> InputFilePath:
        """
        Parameters
        ----------
        path : str | InputFilePath
        """
        if isinstance(path, str):
            return InputFilePath.from_string(path)
        else:
            return path
