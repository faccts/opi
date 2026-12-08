from dataclasses import dataclass


@dataclass(frozen=True)
class CasState:
    """
    Energy of one state of a CAS calculation, labelled like ORCA labels the states of the
    CASSCF blocks.

    Attributes
    ----------
    block: int
        Index of the CASSCF block (multiplicity block), counting starts at 0.
    mult: int
        Multiplicity of the block.
    root: int
        Root within the block, counting starts at 0.
    energy: float
        Total energy of the state in Eh.
    """

    block: int
    mult: int
    root: int
    energy: float
