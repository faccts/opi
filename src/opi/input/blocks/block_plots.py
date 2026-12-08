from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, field_validator, model_validator

from opi.input.blocks import BlockABC
from opi.input.blocks.util import BLOCK_INDENT, NumList

__all__ = ("BlockPlots", "PlotCommand")


class PlotCommand(BaseModel):
    """
    Plot command of the `%plots` block, written as ``MO("file",orbital,operator);``,
    ``UNO("file",orbital);`` or ``ELDENS("file");``.
    """

    model_config = ConfigDict(use_attribute_docstrings=True)

    type: Literal[
        "mo",
        "uno",
        "uco",
        "eldens",
        "spindens",
        "eldensmdci",
        "spindensmdci",
        "eldensmp2re",
        "spindensmp2re",
        "eldensmp2ur",
        "spindensmp2ur",
        "eldensoo",
        "spindensoo",
        "eldensautocire",
        "spindensautocire",
        "eldensautociur",
        "spindensautociur",
    ]
    """
    Quantity to plot – ``mo`` – molecular orbital; ``uno`` – UHF natural orbital; ``uco`` – UHF
    corresponding orbital; ``eldens``/``spindens`` – total electron/spin density. Post-HF densities
    are selected by the method suffix – ``mdci`` – MDCI density; ``mp2re``/``mp2ur`` – MP2 relaxed/
    unrelaxed density; ``oo`` – OO-RI-MP2 density; ``autocire``/``autociur`` – AutoCI relaxed/
    unrelaxed density.
    """
    file: str
    """Name of the plot file to be created."""
    orbital: int | None = None
    """
    Number of the orbital to be drawn (counting starts at 0); only for ``mo``, ``uno`` and ``uco``.
    """
    operator: int | None = None
    """
    Operator the orbital belongs to; only for ``mo``. RHF/RKS and ROHF – always 0; UHF/UKS – 0 for
    spin-up and 1 for spin-down orbitals.
    """

    @model_validator(mode="after")
    def check_arguments(self) -> Self:
        """Check that orbital and operator are given exactly when the plot type needs them."""
        needs_orbital = self.type in ("mo", "uno", "uco")
        needs_operator = self.type == "mo"
        if needs_orbital != (self.orbital is not None):
            raise ValueError(
                f"Plot type '{self.type}' {'requires' if needs_orbital else 'takes no'} orbital."
            )
        if needs_operator != (self.operator is not None):
            raise ValueError(
                f"Plot type '{self.type}' {'requires' if needs_operator else 'takes no'} operator."
            )
        return self

    def __str__(self) -> str:
        args = [f'"{self.file}"'] + [
            str(arg) for arg in (self.orbital, self.operator) if arg is not None
        ]
        return f"{self.type.upper()}({','.join(args)});"


class BlockPlots(BlockABC):
    """
    Class to model %plots block in ORCA.

    Controls the generation of plots of orbitals, electron densities and spin densities.
    """

    _name: str = "plots"

    # > Cut plane of contour plots
    v1: NumList | None = None
    """Pointer to the origin of the cut plane (e.g. ``0,0,0``)."""
    v2: NumList | None = None
    """
    First direction of the cut plane (e.g. ``1,0,0``). ``v2`` and ``v3`` are Schmidt
    orthonormalized.
    """
    v3: NumList | None = None
    """Second direction of the cut plane (e.g. ``0,1,0``)."""
    at1: int | None = None
    """
    Atom whose coordinates define ``v1`` (alternative to ``v1``); -1 signals that it is not used.
    """
    at2: int | None = None
    """
    Atom whose coordinates define ``v2`` (alternative to ``v2``); -1 signals that it is not used.
    """
    at3: int | None = None
    """
    Atom whose coordinates define ``v3`` (alternative to ``v3``); -1 signals that it is not used.
    """
    # > Resolution and extent of the plot
    dim1: int | None = None
    """Resolution in v2-direction (contour plots) or x-direction (surface plots)."""
    dim2: int | None = None
    """Resolution in v3-direction (contour plots) or y-direction (surface plots)."""
    dim3: int | None = None
    """Resolution in z-direction (surface plots)."""
    min1: float | None = None
    """Min value along v2 (contour plots) or x (surface plots) in bohr."""
    max1: float | None = None
    """Max value along v2 (contour plots) or x (surface plots) in bohr."""
    min2: float | None = None
    """Min value along v3 (contour plots) or y (surface plots) in bohr."""
    max2: float | None = None
    """Max value along v3 (contour plots) or y (surface plots) in bohr."""
    min3: float | None = None
    """
    Z-min value in bohr (surface plots). If all min/max values are 0, the program chooses the cube
    size from the coordinates plus 7 bohr in each dimension.
    """
    max3: float | None = None
    """Z-max value in bohr (surface plots)."""
    # > Appearance of contour plots
    usecol: bool | None = None
    """Use color in the plot (blue=positive, red=negative)."""
    skeleton: bool | None = None
    """Draw skeleton of the molecule of those atoms that are in or close to the cut plane."""
    atoms: bool | None = None
    """Draw the atoms that are in the plane as circles."""
    ncont: int | None = None
    """Number of contour levels."""
    icont: Literal[0, 1] | None = None
    """
    Contour spacing – ``0`` – draw NCont equally spaced contours; ``1`` – start with 1/NCont and
    double the value for each additional contour.
    """
    # > Output
    format: (
        Literal["origin", "hpgl", "gopenmol_bin", "gopenmol_ascii", "gaussian_cube", "cube"] | None
    ) = None
    """
    Format of the output file. Options are ``origin`` – straight ASCII files (x, y, z values);
    ``hpgl`` – plotter language files; ``gopenmol_bin`` – binary ``*.plt`` file; ``gopenmol_ascii``
    – ASCII ``*.plt`` file; ``gaussian_cube``/``cube`` – Gaussian-cube format (an ASCII file).
    """
    commands: list[PlotCommand] | None = None
    """
    Quantities to plot, e.g. ``MO("MyOrbital-15.plt",15,0);``. They are written after all other
    options, so every plot uses the same settings.
    """

    @field_validator("v1", "v2", "v3", mode="before")
    @classmethod
    def numlist_from_list(cls, inp: NumList | list[int] | list[float]) -> NumList:
        """
        Parameters
        ----------
        inp : NumList | list[int] | list[float]
        """
        if isinstance(inp, list):
            return NumList(inp)
        return inp

    def format_orca(self) -> str:
        """
        Method to convert instance of BlockABC into a formatted string for the ORCA input file.
        The plot `commands` are written after all other options.

        Returns
        -------
        str
            Formatted string.
        """
        formatted_string = BlockABC.format_orca(self.model_copy(update={"commands": None}))
        if self.commands:
            lines = "".join(f"{BLOCK_INDENT}{command}\n" for command in self.commands)
            formatted_string = formatted_string.removesuffix("end") + lines + "end"
        return formatted_string
