from typing import Literal

from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("PressureModel",)


class PressureModelAndPressure(ORCAKeyword):
    def __init__(self, model: str) -> None:
        super().__init__(model)

    def __call__(self, pressure: float, unit: Literal["GPa", "bar"] = "GPa", /) -> ORCAKeyword:
        """
        Parameters
        ----------
        pressure : float
            Pressure in `unit`.
        unit : Literal["GPa", "bar"], default: "GPa"
            Unit of the pressure.

        Returns
        -------
        ORCAKeyword
            Keyword with the pressure, e.g. `PV(1.5GPa)`.
        """
        if isinstance(pressure, bool) or not isinstance(pressure, int | float):
            raise TypeError(f"Pressure '{pressure}' is not a number!")
        if pressure < 0:
            raise ValueError(f"Pressure '{pressure}' must not be negative!")
        if unit not in ("GPa", "bar"):
            raise ValueError(f"Pressure unit '{unit}' is not one of 'GPa', 'bar'!")
        return ORCAKeyword(f"{self.keyword}({pressure:.10g}{unit})")


class PressureModel(SimpleKeywordBox):
    """Enum to store the simple keywords of the pressure models of the MOIST module."""

    GOSTSHYP = PressureModelAndPressure("GOSTSHYP")
    """ORCAKeyword: GOSTSHYP pressure model at the given pressure, e.g. `GOSTSHYP(1GPa)`."""
    PV = PressureModelAndPressure("PV")
    """ORCAKeyword: Pressure-volume work at the given pressure, e.g. `PV(1000bar)`."""
