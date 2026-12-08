"""
Modules that hold Python objects representing the most common block options.
"""

from opi.input.blocks.base import BlockABC
from opi.input.blocks.block import Block
from opi.input.blocks.block_autoci import BlockAutoCI
from opi.input.blocks.block_basis import (
    BasisShell,
    BlockBasis,
    FragAux,
    FragAuxC,
    FragAuxJ,
    FragAuxJK,
    FragBasis,
    FragCabs,
    FragEcp,
    NewBasis,
)
from opi.input.blocks.block_casresp import BlockCasresp
from opi.input.blocks.block_casscf import (
    BlockCasscf,
    CasscfAilft,
    CasscfAugHess,
    CasscfCi,
    CasscfDmrg,
    CasscfPtSettings,
    CasscfRefs,
)
from opi.input.blocks.block_chelpg import BlockChelpg
from opi.input.blocks.block_cim import BlockCim
from opi.input.blocks.block_cis import BlockCis
from opi.input.blocks.block_conical import BlockConical
from opi.input.blocks.block_cosmors import BlockCosmors
from opi.input.blocks.block_cpcm import AtomRadii, BlockCpcm, Radius
from opi.input.blocks.block_dhs import BlockDhs
from opi.input.blocks.block_docker import BlockDocker
from opi.input.blocks.block_eda import BlockEda
from opi.input.blocks.block_elprop import BlockElprop
from opi.input.blocks.block_eprnmr import (
    BlockEprnmr,
    NmrEquiv,
    NmrGroup,
    Nuclei,
    NucleiFlag,
    SpinSpinPairs,
)
from opi.input.blocks.block_esd import BlockEsd
from opi.input.blocks.block_frag import BlockFrag, FragDefinition
from opi.input.blocks.block_freq import BlockFreq, HessList
from opi.input.blocks.block_geom import (
    Bias,
    Biases,
    BlockGeom,
    ConnectFragments,
    Constraint,
    Constraints,
    FragConstraint,
    Modify,
    ModifyInternal,
    Potential,
    Scan,
    TSMode,
)
from opi.input.blocks.block_goat import AtomList, BlockGoat
from opi.input.blocks.block_ice import BlockIce, IceRefs
from opi.input.blocks.block_irc import BlockIrc
from opi.input.blocks.block_lft import BlockLft, LftFunctions, LftParameters
from opi.input.blocks.block_loc import BlockLoc
from opi.input.blocks.block_magrelax import BlockMagrelax
from opi.input.blocks.block_mcrpa import BlockMcrpa
from opi.input.blocks.block_mdci import BlockMdci, FragPairs
from opi.input.blocks.block_mecp import BlockMecp
from opi.input.blocks.block_method import (
    BlockMethod,
    ElementParam,
    MethodCasDft,
    MethodPsa,
    NewNCore,
)
from opi.input.blocks.block_mm import BlockMm
from opi.input.blocks.block_moist import (
    BlockMoist,
    MoistDrop,
    MoistIswig,
    MoistLpb,
    MoistModel,
    MoistMt,
    MoistNonlocal,
    MoistPcm,
    MoistSlic,
    MoistSolvent,
)
from opi.input.blocks.block_mp2 import BlockMp2, Mp2CustomFragInter
from opi.input.blocks.block_mrcc import BlockMrcc
from opi.input.blocks.block_mrci import BlockMrci, MrciNewBlock, MrciRefs, QdptRel
from opi.input.blocks.block_mtr import BlockMtr
from opi.input.blocks.block_nbo import BlockNbo
from opi.input.blocks.block_ndoparas import BlockNdoparas, NdoParameter
from opi.input.blocks.block_neb import BlockNeb
from opi.input.blocks.block_numgrad import BlockNumgrad
from opi.input.blocks.block_output import BlockOutput
from opi.input.blocks.block_plots import BlockPlots, PlotCommand
from opi.input.blocks.block_propderi import BlockPropderi
from opi.input.blocks.block_qgprop import BlockQgprop
from opi.input.blocks.block_qmmm import BlockQmmm, QmmmFrag
from opi.input.blocks.block_rasci import BlockRasci, RasciRefs
from opi.input.blocks.block_rel import BlockRel
from opi.input.blocks.block_rocis import BlockRocis, RocisRel
from opi.input.blocks.block_scf import (
    DIIS,
    SOSCF,
    Avas,
    AvasSystem,
    BlockScf,
    Damp,
    RohfRef,
    Rotate,
    Shift,
    Stab,
    Trah,
)
from opi.input.blocks.block_shark import BlockShark
from opi.input.blocks.block_solvator import BlockSolvator
from opi.input.blocks.block_surff import BlockSurff
from opi.input.blocks.block_symmetry import BlockSymmetry
from opi.input.blocks.block_tddft import BlockTddft
from opi.input.blocks.block_vpt2 import BlockVpt2
from opi.input.blocks.block_xtb import BlockXtb
from opi.input.blocks.fragment import FragList, Fragment, Frags
from opi.input.blocks.geom_wrapper import Internal, Internals
from opi.input.blocks.util import IndexedNumList, InputFilePath, InputString, NumList

__all__ = [
    "BlockABC",
    "NumList",
    "IndexedNumList",
    "InputFilePath",
    "InputString",
    "BlockAutoCI",
    "NewBasis",
    "BasisShell",
    "FragBasis",
    "FragAux",
    "FragEcp",
    "FragCabs",
    "FragAuxJ",
    "FragAuxJK",
    "FragAuxC",
    "BlockBasis",
    "BlockCasscf",
    "CasscfAilft",
    "CasscfAugHess",
    "CasscfCi",
    "CasscfDmrg",
    "CasscfPtSettings",
    "CasscfRefs",
    "BlockCis",
    "BlockCosmors",
    "AtomRadii",
    "Radius",
    "BlockCpcm",
    "BlockDhs",
    "BlockDocker",
    "BlockEda",
    "BlockElprop",
    "NucleiFlag",
    "Nuclei",
    "NmrGroup",
    "NmrEquiv",
    "BlockEprnmr",
    "SpinSpinPairs",
    "FragDefinition",
    "BlockFrag",
    "HessList",
    "BlockFreq",
    "BlockGeom",
    "Bias",
    "Biases",
    "ConnectFragments",
    "Constraint",
    "Constraints",
    "FragConstraint",
    "Modify",
    "ModifyInternal",
    "Potential",
    "Scan",
    "TSMode",
    "AtomList",
    "BlockGoat",
    "BlockIce",
    "IceRefs",
    "BlockIrc",
    "BlockLoc",
    "BlockMdci",
    "FragPairs",
    "BlockMethod",
    "ElementParam",
    "MethodCasDft",
    "MethodPsa",
    "NewNCore",
    "BlockMp2",
    "Mp2CustomFragInter",
    "BlockNeb",
    "BlockOutput",
    "BlockQmmm",
    "QmmmFrag",
    "BlockRasci",
    "BlockRel",
    "BlockRocis",
    "RasciRefs",
    "RocisRel",
    "DIIS",
    "Shift",
    "Damp",
    "SOSCF",
    "Trah",
    "Stab",
    "Rotate",
    "BlockScf",
    "Avas",
    "AvasSystem",
    "RohfRef",
    "BlockSolvator",
    "BlockTddft",
    "BlockXtb",
    "BlockNdoparas",
    "NdoParameter",
    "BlockMm",
    "BlockShark",
    "BlockSurff",
    "BlockSymmetry",
    "BlockPlots",
    "PlotCommand",
    "BlockChelpg",
    "BlockConical",
    "BlockMecp",
    "BlockNumgrad",
    "BlockNbo",
    "BlockEsd",
    "BlockVpt2",
    "BlockMtr",
    "BlockCasresp",
    "BlockMcrpa",
    "BlockMrci",
    "MrciNewBlock",
    "MrciRefs",
    "QdptRel",
    "BlockLft",
    "LftParameters",
    "LftFunctions",
    "BlockMrcc",
    "BlockMoist",
    "MoistDrop",
    "MoistIswig",
    "MoistLpb",
    "MoistModel",
    "MoistMt",
    "MoistNonlocal",
    "MoistPcm",
    "MoistSlic",
    "MoistSolvent",
    "BlockCim",
    "BlockMagrelax",
    "BlockQgprop",
    "BlockPropderi",
    "Fragment",
    "FragList",
    "Frags",
    "Internal",
    "Internals",
    "Block",
]
