from collections.abc import Callable
from typing import Any, Literal

from pydantic import BaseModel, Field

from opi.input.blocks import BlockABC
from opi.input.blocks.util import BLOCK_INDENT, format_option
from opi.input.simple_keywords import Solvent

__all__ = ("AtomRadii", "Radius", "BlockCpcm")


class AtomRadii(BaseModel):
    """
    Class to model `atomradii` attribute in `BlockCpcm`.

    Attributes
    -----------
    n: int
        Index of the atom (counting from 0) for which the radius is defined.
    radius: float
        Radius (in Angstrom).
    """

    n: int = Field(ge=0)
    radius: float = Field(gt=0.0)

    def __str__(self) -> str:
        return f"AtomRadii({str(self.n)}, {str(self.radius)})"


class Radius(BaseModel):
    """
    Class to model `radius` and `radii` attributes in `BlockCpcm`.

    Attributes
    ----------
    n: int
        Atomic number for which radius is to be defined.
    value: float
        Atomic radius(in Angstrom)

    """

    n: int = Field(gt=0, le=118)
    value: float = Field(gt=0.0)

    def __str__(self) -> str:
        return f"[{self.n}] {str(self.value)}"


class BlockCpcm(BlockABC):
    """
    Class to model %cpcm block in ORCA.

    Controls the conductor-like polarizable continuum model (CPCM) and the SMD solvation model,
    e.g. the dielectric constant, the refractive index and the SMD descriptors.
    """

    _name: str = "cpcm"
    epsilon: float | None = None
    """Dielectric constant."""
    xfeps: float | None = None
    """X parameter for the feps scaling function."""
    num_leb: int | None = None
    """Lebedev points for the Gaussian charge scheme."""
    scale_gauss: float | None = None
    """Scaling factor for the atomic radii in the Gaussian charge scheme."""
    refrac: float | None = None
    """Refractive index."""
    rsolv: float | None = None
    """Solvent probe radius in Angstroem (for SES-type cavities, default ``1.3``)."""
    radii: Radius | None = None  # radius [n], give a vector of radii
    radius: Radius | None = None
    """Atomic radius for atomic number N in Angstroem, written as ``radius[N] value``."""
    rmin: float | None = None
    """Minimal GEPOL sphere radius in Angstroem."""
    pmin: float | None = None
    """Minimal distance between two surface points in Angstroem."""
    rsolv_sas: float | None = None  # Solvent probe radius for sas
    ndiv: int | None = None
    """Maximum depth for recursive sphere generation."""
    cds_cpcm: int | None = None
    """Use of the GVDW_nel or GSES_nel scheme (default = 0)."""
    cpcmccm: int | None = None
    """Coupled-cluster/C-PCM scheme (default = 2)."""
    cut_swf: float | None = None
    """Cutoff for the switching function. Only valid for the Gaussian charge scheme."""
    cut_area: float | None = None
    """
    Cutoff for the area of a surface segment in a.u. Only valid for the Gaussian charge scheme.
    """
    thresh_h: float | None = None
    """
    Threshold for the charge density on a hydrogen atom in charges/Å^2 (isodensity scheme).
    """
    thresh_noth: float | None = None
    """
    Threshold for the charge density on non-hydrogen atoms in charges/Å^2 (isodensity scheme).
    """
    draco: bool | None = None
    """Turn on DRACO (default = false)."""
    dracoisodens: bool | None = None
    """Use isodensity scheme for DRACO (default = false)."""
    dracogridfollow: bool | None = (
        None  # Adapt grid to the new radii in geometry optimizations within the DRACO scheme
    )
    cavityfile: bool | None = (
        None  # read the coordinates of the C-PCM charges from an external file
    )
    fepstype: Literal["cpcm", "cosmo"] | None = None
    """Epsilon function type – ``cpcm``, ``cosmo``."""
    surfacetype: Literal["gepol_ses", "gepol_sas", "vdw_gaussian", "gepol_ses_gaussian"] | None = (
        None
    )
    """Cavity surface – ``gepol_ses``, ``gepol_sas``, ``vdw_gaussian``, ``gepol_ses_gaussian``."""
    draco_charges: Literal["eeq", "ceh"] | None = None
    """Charges used within DRACO (default = eeq)."""
    newradii: bool | None = None  # Use new atomic radii
    smd: bool | None = None
    """Turn on SMD."""
    smdold: bool | None = None  # Use the old SMD
    smd18: bool | None = None
    """Turn on SMD18 (updated radii for some elements, default = false)."""
    aqueous: bool | None = None  # SMD: Is the solvent aqueous?
    soln: float | None = None
    """SMD – Index of refraction at optical frequencies at 293 K."""
    soln25: float | None = None
    """SMD – Index of refraction at optical frequencies at 298 K."""
    sola: float | None = None
    """SMD – Abraham's hydrogen bond acidity."""
    solb: float | None = None
    """SMD – Abraham's hydrogen bond basicity."""
    solg: float | None = None
    """SMD – Relative macroscopic surface tension."""
    solc: float | None = None
    """
    SMD – Aromaticity, fraction of non-hydrogenic solvent atoms that are aromatic carbon atoms.
    """
    solh: float | None = None
    """
    SMD – Electronegative halogenicity, fraction of non-hydrogenic solvent atoms that are F, Cl, or
    Br.
    """
    cosmorscalc: bool | None = None  # COSMORS keyword
    useriifpossible: bool | None = None  # Use RI when possible?
    useanalyticonrebuild: bool | None = None
    """
    If true, full Fock matrix builds upon restart of the direct SCF method are done with analytic
    integrals (strongly recommended).
    """
    vpottype: int | None = None  # Special potential options
    vpotopt: int | None = None  # Special potential options
    vopt: Literal["v_analytic", "v_numeric", "v_multipole", "v_ri"] | None = None
    """
    Method to calculate the ESP at the position of the charges. Options are ``v_analytic`` (default)
    – via analytic ESP integrals; ``v_numeric`` – via numerical integration; ``v_ri`` – via the
    RI-density; ``v_multipole`` – via BUPO.
    """
    pcfocktype: int | None = None  # Special potential options
    pffockopt: int | None = None  # Special potential options
    fockopt: int | None = None  # Special potential options
    fopt: Literal["f_analytic", "f_numeric", "f_multipole", "f_ri"] | None = None
    """
    Method to calculate the C-PCM contribution to the Fock or Kohn-Sham matrix. Options are
    ``f_analytic`` (default) – via the ESP integrals; ``f_numeric`` – via numerical integration;
    ``f_ri`` – via the RI-density; ``f_multipole`` – via BUPO.
    """
    atomradii: AtomRadii | None = None
    """Atomic radius for the Nth atom in Angstroem, written as ``AtomRadii(N, value)``."""
    solvent: Solvent | None = None
    """Solvent name (for C-PCM)."""
    smdsolvent: Solvent | None = None
    """Solvent name for SMD."""

    def format_orca(self) -> str:
        special_handlers: dict[str, Callable[[Any], str | None]] = {
            "aftercoord": lambda v: None,  # Skip this field
            "radii": lambda v: f"radii{str(v)}",
            "radius": lambda v: f"radius{str(v)}",
            "atomradii": lambda v: str(v),
            "smdsolvent": lambda v: f'smdsolvent "{str(v).lower()}"',
            "solvent": lambda v: f'solvent "{str(v).lower()}"',
        }
        s = f"%{self.name}\n"
        for key, value in self.__dict__.items():
            if value is not None:
                if key in special_handlers:
                    line = special_handlers[key](value)
                    if line:
                        s += f"{BLOCK_INDENT}{line}\n"
                else:
                    s += format_option(key, str(value).lower())
        s += "end"

        return s
