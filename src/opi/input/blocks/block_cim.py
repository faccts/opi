from opi.input.blocks import BlockABC

__all__ = ("BlockCim",)


class BlockCim(BlockABC):
    """
    Class to model %cim block in ORCA.

    Controls the cluster-in-molecule (CIM) approach, a linear scaling local correlation method.
    """

    _name: str = "cim"

    cimthresh: float | None = None
    """
    Threshold on the differential overlap integral (DOI) controlling the construction of the CIM
    subsystems: if the DOI between LMO i and LMO j is larger than CIMThresh, LMO j is included into
    the MO domain of i (default: ``0.001``). If accurate results are needed, a tighter value must be
    used.
    """
