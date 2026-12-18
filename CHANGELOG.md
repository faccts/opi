# Changelog

## [Unreleased]

### Added
- `PythonMethodServer` to use a Python function, e.g. a machine-learned potential or an ASE calculator via `ase_method()`, as external method that ORCA calls for energies, gradients and Hessians. `ase_method()` takes several calculators to run parallel calculations, e.g. of GOAT workers, and returns analytic Hessians of calculators with `get_hessian()`, e.g. MACE and AIMNet2. The server runs as many calculations at once as `ase_method()` has calculators (#349).
- `Output.error_message()` reports failures of the external program of `ExtOpt`: the exception of a `PythonMethodServer` function, e.g. "The external method failed: RuntimeError: CUDA out of memory", a server that cannot be reached, and a server whose Python process was killed, e.g. by the out-of-memory killer. The client writes the cause to `opi_ext_client.<calculation>.err` next to the job, together with the job's name, which OPI passes to ORCA in `OPI_EXT_JOB` (#349).
- `BaseRunner.run()` takes `env`, additional environment variables for the started process (#349).

### Deprecated
- `CalcServer` in favor of `PythonMethodServer` (#349).

### Fixed
- `ExtoptInterface.read_extopt_input()` reads input files with a blank point charge line or tabs (#349).

## [3.0.0] - 2026-12-08

OPI 3.0 supports ORCA 7 and requires ORCA 7.0.0 or newer.

### Highlights

- Simple tasks (`SinglePointTask`, `OptTask`, `FreqTask`, `EngradTask`, `GoatTask`, `NebTask`) that run small common ORCA workflows in one call with validated settings.
- Updated simple keywords and `%block` options, with access to every simple keyword via `SimpleKeyword`.
- Support for the SURFF force field and QM/SURFF, with the topology given by mol or SDF files (e.g. created from RDKit molecules) and getters for the SURFF charges, topology and bonds.
- Merging of blocks and inputs, arbitrary blocks, and `Literal` block options that accept any casing.
- New structure capabilities: RMSD, rotational constants, rotor type, Molbar calculation, and conversion from and to ASE with `Structure.from_ase()` and the new `Structure.to_ase()`.
- Error messages of failed ORCA runs via `Output.error_message()` and `Output.error_messages()`, covering e.g. input, basis set, coupled-cluster, module and MPI failures.
- New output getters for spectra (UV/Vis, ECD, VCD, NMR), normal modes, timings, NEB, AUTOCI and CASSCF results, and many more fields of ORCA's JSON output.
- More robust output parsing: key getters such as the final energy, gradient, structure and thermochemistry fall back to the `.out` file if the JSON output is missing or incomplete, and fields that fail validation can be tolerated with `strict=False`.
- Interoperability: reading, constructing and writing FCIDUMP files, which ORCA can generate and read, conversion of gbw files to gbw JSON and back, and export and import of molecular orbitals to and from PySCF.

### Breaking Changes
- OPI requires ORCA 7.0.0 or newer, and `ORCA_MINIMAL_VERSION` is now `7.0.0` (#344).
- `Output` getters raise `OpiOutputNotParsedError`, `OpiOutputIndexError` or `TypeError` when used incorrectly instead of returning None. None still means the value is not in the output (#320).
- `Output.get_hl_gap()` returns the gaps within the alpha and the beta orbitals as a tuple, `(gap, None)` for restricted calculations, instead of one gap that could mix the HOMO of one spin with the LUMO of the other (#344).
- Blocks: the base class `Block` is now the abstract `BlockABC`, so custom block classes must inherit from `BlockABC`. `Block` itself now creates an arbitrary block (#276).
- `Input.add_blocks()` merges a block into an existing block of the same type instead of ignoring it, so adding a block type twice can change the written input (#274).
- `Literal` block options are stored and written in lowercase, and values assigned after construction are validated, e.g. `BlockScf().scfmode = "bogus"` raises a `ValidationError` (#325).
- Simple keywords: the class of a single keyword, previously `SimpleKeyword`, is now `ORCAKeyword`. `SimpleKeyword` is now the collection of all keyword groups (#218).
- Execution: `Runner.run_orca()` and `Runner.run_orca_plot()` take `stdout` and `stderr` instead of `silent`, and `BaseRunner.run()` returns a `RunResult` (#238).
- Renamed the keyword group `Solvation` to `SolvationOption` (module `solvation` to `solvation_option`), renamed `LibXC.B97M_d4` to `B97M_D4`, and removed the duplicates `Wft.HF` and `Wft.HF_3C` in favour of `Method.HF` and `Method.HF_3C` (#344).
- Moved keywords to the group they belong to: `POPDISP` from `DispersionCorrection` to `OutputControl` (#218), `NUMGRAD`, `SURFCROSSNUMFREQ`, `VPT2` and `NEARIR` from `Miscellaneous` to `Task`, the F12 CABS and OptRI basis sets from `BasisSet` to `AuxBasisSet`, `NBO` and `NONBO` from `Property` to `AtomicCharge`, and `DBOC` and `NODBOC` from `RelativisticCorrection` to `Property` (#344).
- Regrouped the reaction path keywords: `Neb.IRC` moved to the new group `Irc` and `Neb.SCANTS` to `ReactionPath`, which combines `Neb`, `Dhs` and `Irc`. The module `neb` is now `reaction_path` (#344).
- Renamed block options to their ORCA 7 names: `BlockFrag.xzyfraglib` to `xyzfraglib`, `BlockCis.saveunrnatorb` (also in `BlockTddft`) to `unrelaxednatorb`, and `BlockCasscf.printwf` moved into the CI sub-block as `CasscfCi.printwf` (#344).
- Output models follow the ORCA 7 JSON: `spin` of the Hirshfeld and MBIS populations is now `atomicspin`, `Cite` maps any reference key to its `Paper` (`cite["RN237"]`, `cite.papers`) instead of fixed attributes, and `get_free_solvation_energy_opencosmors()` reads `<basename>_opencosmors_out.json` (#344).
- `Structure.charge` and `Structure.multiplicity` are None if they are unknown (#307).
- The unit constants in `opi.utils.units` (e.g. `AU_TO_EV`, `AU_TO_KCAL`, `AU_TO_ANGST`) match the values of ORCA, which slightly changes converted results (#269).

### Added
- Keywords and block options: simple keywords and `%block` options with descriptions as docstrings, including new blocks such as `%casresp` (CASSCF linear response properties), `%dhs` (Dewar-Healy-Stewart transition state search), `%mcrpa` (MC-RPA excitation energies), `%rasci` (restricted active space CI) and `%surff` (SURFF force field) (#344).
- Solvation models and functionals: the MOIST solvation and pressure models (`%moist`), the `LibXC` functionals and `SolvationModel.ALPB` (#201, #326, #344).
- Block options: single options such as `scalmp2c`, `z_maxiter`, `dumpactints` and `printwf csf/det`, explicit basis shells in `NewBasis` and several rotations in `BlockScf.rotate` (#212, #222, #245, #311, #317, #319).
- Simple keyword groups: `SimpleKeyword` gives access to every keyword. All groups support `find_keyword()`, `from_string()`, `validate_keyword()`, membership tests (`"tightscf" in ScfThreshold`) and iteration, and large groups are split into subgroups such as `ScfThreshold`, `OptThreshold`, `Neb`, `Dhs` and `Irc` (#218, #344).
- Blocks and inputs: arbitrary blocks (`Block`), access by ORCA block name, merging of blocks and of `Input` objects with `|`, `Literal` options in any casing, `Input.add_arbitrary_string_from_file()` and type checks for `ncores`/`memory` (#261, #274, #276, #288, #325, #329).
- Simple tasks (`opi.simple_tasks`): validated one-call workflows `SinglePointTask`, `EngradTask`, `OptTask`, `FreqTask`, `GoatTask` and `NebTask` (#218).
- Structures: `MolFile` and `SdfFile`, copying structure files into the working directory, bonds (`Bond`, `BondType`) with mol-file and RDKit conversion, `Structure.rmsd()`/`rmsd_kabsch()`, rotational constants and rotor type, Molbar and `Structure.to_ase()` (#227, #230, #273, #344).
- Output getters for spectra and vibrations: `get_absorption_spectrum()`, `get_vcd()`, `get_chemical_shift()`, `get_spin_spin_coupling()`, `get_frequencies()`, `get_imaginary_frequencies()`, `get_normal_modes()`, `is_pes_minimum()` and `is_pes_transition_state()` (#247, #309, #313, #322, #327).
- Output getters for energies and analyses: `get_final_energy_components()`, `get_mcpdft_states()`, `get_casscf_orbital_entropies()`, `get_casscf_mutual_correlation()`, `get_polar_surface_area()`, `get_surff_charges()`, `get_surff_topology_file()`, `get_surff_bonds()`, `get_timings()`, `plot_nto()` and the SCF (spin-)density matrix (#204, #284, #290, #344).
- Output getters for convergence, integrals and structures: `neb_converged()` with `mode="neb"` for the MEP energies, `autoci_converged()`, `cc_converged()`, `casscf_converged()`, `get_int_kinetic()`, `get_int_nuc_attr()`, `get_int_hmo()`, `get_fcidump()` and `get_structure_from_gbw()` (#222, #243, #253, #280, #285, #318).
- Output models: new entries of the property JSON (e.g. `STEOM`, `D_Tensor`, `VPT2`, `Hyperpolarizability`, module timings) and the missing fields of existing models, plus `AbsorptionSpectrum`/`EcdSpectrum` column accessors (#211, #309, #313, #344).
- Robust parsing: a `.out`-file fallback for the final energy, gradient, structure (also charge/multiplicity and `<basename>.xyz`) and thermochemistry, and `strict=False` in `Output()` and `Output.parse()` to tolerate fields that fail validation (#237, #248, #307, #335, #338).
- Error reporting: `Output.error_message()` and `Output.error_messages()` return the most important or all error messages of a failed ORCA run, e.g. for input, basis set, coupled-cluster, ORCA module and Open MPI failures, also from the `.err` file (`Output.get_errfile()`) (#222, #303).
- Execution: `OrcaMmRunner` for `orca_mm`, a `version_check` attribute on `Calculator`, acceptance of pre-release ORCA versions, of feature backports such as `7.0.1-f.1.extra.1` and of versions with build metadata such as `7.0.0+f`, and `Output.cleanup_files()` and `Output.cleanup_temp_files()` to clean up job files (#224, #225, #262, #301).
- Exceptions: the base class `OpiError` with `OpiExecutionError` and `OrcaMmError`, and `OpiOutputNotParsedError` and `OpiOutputIndexError` for getters used incorrectly (#224, #320).
- Interfaces: export of gbw orbitals to PySCF and import from PySCF, `GbwResults.from_gbw_file()`/`to_gbw_file()`, `Fcidump.from_arrays()`/`to_file()` (#253, #267, #280, #289, #319).
- Optional dependencies for the interfaces: `orca-pi[ase]`, `orca-pi[molbar]` and `orca-pi[pyscf]` (#236, #273, #319).
- Examples and tutorials: new examples that highlight many new features of ORCA 7 (SURFF and QM/SURFF, DHS and IRC, PSA, COACH, TD-DFT Hessian, DeltaSCF, RPA/sigma-functional, DLPNO-CCSD(T) with C-PCM, AUTOCI, STEOM, X-ray, AVAS, orbital entropies, CAS-DFT, ICE-NEVPT2, RASCI, MC-RPA) and notebooks on UV/Vis, NMR and VCD spectra (#309, #313, #322, #344).

### Changed
- `Input` keys its blocks by ORCA block name, `Input.add_arbitrary_string()` accepts `ArbitraryString`, and `ORCAKeyword` compares case-insensitively (#274, #276, #288).
- Multi-line block options are indented consistently in the ORCA input (#337).
- The ORCA version check reads the version from the `.out` file if the property JSON has none, e.g. for SURFF calculations (#344).
- `Output.get_s2()` also covers RHF/RKS and ROHF/ROKS and reads UHF values from the ORCA 7 JSON (#241, #344).
- `Structure.from_ase()` falls back to `Atoms.info`, `Fcidump` rejects symmetry-equivalent keys, and redumped gbw JSON uses ORCA's keys (#267, #273, #289).
- RDKit 2026 is supported (#344).
- The source distribution only contains the package, the unit tests and project metadata (#336).

### Removed
- Removed the unused `ORCAKeyword.name` (previously `SimpleKeyword.name`) (#218).
- Removed `BlockGeom.frags`, which ORCA does not accept in the `%geom` block. Fragments are defined in the coordinates or with `BlockFrag(definition=...)` (#344).

### Fixed
- Output models accept ORCA 7 edge cases: state-averaged densities (multiplicity -1, in all per-density properties), state index 0 and -1 in spectra, nucleus index 0, a zero-point energy of 0, negative timings, and full TD-DFT (RPA) amplitudes (#284, #305, #309, #344).
- Input: `*xyzfile`/`*pdbfile`/`*gzmtfile` lines no longer break the input, `BlockIce()` no longer requires `integrals`, `Scan` and `ConnectFragments` produce valid input, LibXC exchange/correlation components are accepted in `BlockMethod`, `Input` block methods raise `TypeError` on wrong arguments, and `Structure.nelectrons` counts ghost atoms correctly (#218, #268, #276, #303, #308, #330, #344).
- Block options: `BlockCasscf.weights` takes the root weights per multiplicity block (e.g. `{0: [0.5, 0.5]}`) and writes them as `weights[0]=0.5,0.5`, the `%mdci` fragment pair options (e.g. `LoosePNOFragInter`) are written as pairs `{1 2}`, `AtomRadii` accepts atom index 0, list-like options such as constraints can be reset to None, and structure file paths with whitespace or `#` raise a `ValueError`, as ORCA cannot read them (#344).
- `%geom`: several biases are written as one `bias ... end` sub-block each (also in `%docker`), angle and dihedral constraints need all their atoms, Cartesian constraints can be read from strings, and TS mode 0 can be selected (#344).
- Execution: thread-safe runner environment, in-place `os.environ` updates, and helper binaries are found in `bin/`-style installations (#279, #293, #321).
- Output: `orca_plot` menu numbers adapted for the ORCA 7 `orca_plot`, xtb SCC convergence detection, and the spin-resolved electron numbers of `get_nelectrons()` for triplets and higher multiplicities (#328, #344).

### Security

- No empty entries in `PATH` and `LD_LIBRARY_PATH` of the ORCA environment. If `LD_LIBRARY_PATH` was unset, ORCA could load shared libraries from the working directory (#344).

## [2.0.0] - 2026-02-10

### Breaking Changes
- **Minimum required ORCA version is now 6.1.1**.
  Older ORCA versions are no longer supported. ORCA version 6.1.0 can still be used by setting up the `Calculator`
  without the version check and disabling it in the `Output`, but it is no longer supported.
- Remove redundant simple keywords. #48
- `Output.gbw_json_file` was replaced by `Output.gbw_json_files` (list of JSON files). #83
- `property_json_file` and `gbw_json_files` are now properties, allowing custom JSON file names to be set via setters. #116 #172

### Added
#### Input
- Added support for adding arbitrary options to blocks which will be printed in the block along with the other options. #61
- Added class methods to initialize `Structure` class: #96
  - `from_ase()` : from Atoms object of ASE
  - `from_list()`: from a list
  - `from_xyz_block()`: to directly read XYZ string
  - `from_trj_xyz()`: reads multi-XYZ files and returns list of Structure objects. #138
- Added property `Structure.nelectrons` to count number of electrons. #117
- Added `UserWarning` for if multiplicity in `Structure` and number of electrons are invalid. #127
- Added `Structure.set_ls_multiplicity()` which set the low-spin multiplicity on the `Structure`. #127
- Functions to check if multiplicity of given structure is physically reasonable. #127
- Added `Properties` class for reading (relative) energies from comment line of multi-XYZ files. #151
- Extension of DFT related keywords in `BlockMethod`. #173
- Addition of strict argument to `BaseStructureFile`. #189

##### Calculator
- Added `get_version()` and `check_version()` to get ORCA version from main binary and return or check it against minimum required version for OPI respectively. #112
- Added `Calculator.write_and_run()` to write the ORCA `.inp` file and execute the calculation in one go. #124

#### Output
- Added getter helper functions for easier access to various `Output` attributes such as:
  - `get_structure()` function to access the (optimized) structure. #10 #34
  - `get_final_energy()` and `get_energies()` for access to the final energy and contributions to it. #32 #49
  - `get_gradient()` for access to the nuclear gradient. #56
  - `get_mos()`, `get_homo()`, `get_lumo()`, for access to molecular orbitals. #56 #83
  - `get_s2()` for SCF S², and several getters for thermo corrections and atomic charges. #83
  - `get_ir()` for access to IR intensities which are stored in `IrMode`. #168
- Addition of functions in `Output` to check if geometry optimization and SCF have converged. #12
- Added `Output.print_graph()` that shows which fields in the output are populated. #84
- Initial support for `orca_plot`, which allows plotting of molecular orbitals, densities and spin-densities. #60
- Add parameters to `Output.parse()` function to control whether respective JSON file is parsed or not. #33
- Added support for parsing multiple GBW files. #83
- Added `Element.from_atomic_number()` to get corresponding `Element` from atomic number. #52
- Added `atomic_number` to `Element` class. #93
- Allow variable suffixes when creating gbw JSON files. #147
- `PropertyResults` and `GbwResults` objects can now be initialized from JSON files. #159

#### Tests
- Added example tests. These run the examples from the example folder using the local ORCA installation (not for CI). They are marked by the marker "examples". #137
- Introduction of OPI unit tests (For CI use). These tests are marked with marker "unit":
  - Input-side unit tests are marked with marker "input". #145
  - Output-side unit tests are marked with marker "output". #170

#### External Methods
- Enable use of ExtOPT wrappers. #30 #55

### Fixed
- Fixed the links on the tutorial start page. #2
- Fix to `fragproc` attribute in `BlockFrag`. #43
- Fixed bug where `%moinp` block was printed without quotation marks around the path. #50
- Fixed `nuc` attribute in nmr to include index 0. #89
- Change type annotation for fragments to `StrictNonNegativeInt` for the Solvator. #90
- Change type annotation for `MayerPopulationAnalysis.nbondordersprint` to `StrictNonNegativeInt`. #99
- Renamed `xyzfraglib` to `xzyfraglib` in `BlockFrag`. #98
- Solved error using CPCM with `epsilon=inf`. #101
- Fixed bug in `OrcaVersion` not recognizing '-f.x' tags in ORCA version string. #112
- Fixed `opi.__version__` which would previously always show '0.0.0'. #122
- Fixed lookup of ORCA binaries on Windows. #123
- Fixed several Windows compatibility issues. #134
- Fixed reading of structures from files with empty lines at the end. #138
- Fixed inconsistent indexing in `Structure.add_atom()`. #152
- Fixed inconsistency in return type of `_buffer` method in `Structure`. #151
- Fixed error in formatting of `QMMM` block attributes. #190
- Fixed values of block options being automatically converted to lowercase. #191
- Fixed header of documentation showing always OPI version 1.x. #194

## Changed
- Configuration of a path to Open MPI is now optional. #17
- `Element` enum is now case-insensitive. #52
- `Calculator` class now does ORCA binary version check by default, but it can be turned off. #112
- `Calculator.write_input()` now returns boolean that says whether an existing input has been overwritten. #124
  - Overwriting existing input can be controlled using `force` argument.
- `Calculator.run()` now returns boolean that indicates whether the ORCA calculation terminated normally. #124
- If Ruff alters source code then Nox exits with non-zero-status. #126
- Calculator.write_input() now delegates formatting to `Input.format_before_coords()` and `Input.format_after_coords()`. #155
