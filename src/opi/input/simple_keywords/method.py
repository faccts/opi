from opi.input.simple_keywords.base import (
    ORCAKeyword,
    SimpleKeywordBox,
)

__all__ = ("Method",)


class Method(SimpleKeywordBox):
    """Enum to store all simple keywords of type Method."""

    HF = ORCAKeyword("hf")
    """ORCAKeyword: Hartree-Fock; ``RHF``, ``UHF``, and ``ROHF`` also set the wavefunction type."""
    HF_3C = ORCAKeyword("hf-3c")
    """ORCAKeyword: Invokes the HF-3c method."""
    DFT = ORCAKeyword("dft")
    """
    ORCAKeyword: Density functional theory; ``RKS``, ``UKS``, and ``ROKS`` also set the wavefunction
    type.
    """
