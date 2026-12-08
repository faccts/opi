# Tests

This directory contains the test suite for **OPI**.\
This project uses the Pytest framework.

------------------------------------------------------------------------

## Overview

OPI distinguishes between two main kinds of tests:

1.  **Unit tests (CI-safe)**\
    These tests do **not** require ORCA and are run by default.
    -   Input-side tests (OPI → ORCA input generation)
    -   Output-side tests (JSON → Pydantic models → getters)
    -   General unit tests but no input formatting tests
2.  **Example tests (local-only)**\
    These tests execute the examples using ORCA.
    -   Used for end-to-end validation
    -   Also used to generate/update JSON files for output unit tests in the CI

Example code lives in the top-level `examples/` directory while
the corresponding tests are defined in `tests/examples`.

Besides these, two folders hold tests that run ORCA directly, without an example
(local-only, marker `orca`):

-   `tests/failure_examples`: error handling for failed ORCA runs
-   `tests/pyscf_conversion`: conversion of molecular orbitals between ORCA and PySCF
    (requires PySCF), e.g., reading PySCF's orbitals in ORCA

------------------------------------------------------------------------

## Running tests

Tests are run via **nox**. A typical invocation is:

    uv run nox -s tests

This executes all tests.

Running

    uv run nox -s unit_tests

will execute only the unit tests.
This is the mode typically used in CI.

------------------------------------------------------------------------

## Updating JSON output fixtures (requires ORCA)

Some unit output tests rely on JSON files derived from real ORCA
calculations.\
These JSON files are committed to the repository and stored under:

    tests/json_files/property

and 

    tests/json_files/gbw

Other JSON files written by ORCA (e.g. the openCOSMO-RS output) are stored under:

    tests/json_files/other

The files `tests/json_files/property/probe_*.property.json` do not come from
examples but from small standalone ORCA runs that cover properties no example
writes. Their inputs are listed in `tests/unit/test_output_probe_fixtures.py`;
`json_gen` does not update them.

To update the example JSON fixtures, run:

    uv run nox -s json_gen

This will:

1.  Run selected example tests locally (with ORCA),
2.  Export and copy JSON output files,
3.  Update the committed JSON files used by output-side unit tests.

This step is only needed when the ORCA version or example
calculations change.

------------------------------------------------------------------------

## Updating the plain-text `.out` fixture (requires ORCA)

Some unit tests for the `Grepper` fallback rely on a minimal plain-text
ORCA output file committed at:

    tests/fixtures/job_fallback.out

This file is generated from `test_exmp003_opt` by extracting only the
blocks relevant to the `Grepper` (charge, multiplicity, Cartesian
coordinates, final single-point energy, Cartesian gradient). All
system-specific information (file paths, hostnames, timings) is
discarded automatically.

To regenerate this fixture, run:

    uv run nox -s out_gen

This step is only needed when the ORCA output format for these blocks
changes.

------------------------------------------------------------------------

## Output-side unit tests

Output tests verify OPI's parsing and API behavior without running ORCA.

Given JSON files from real ORCA runs, they check that:

-   Pydantic output models load successfully,
-   expected fields are populated (with a small set of
    exceptions),
-   output getter methods behave correctly.

Because these tests rely only on committed JSON fixtures, they are
CI-safe.

------------------------------------------------------------------------

## The documentation notebooks

The notebooks in `docs/contents/notebooks/` are **not** pytest tests:
they require ORCA and network access (for `uv sync`), and take hours. They have their own nox sessions:

    uv run nox -s notebooks -- --list       # what a sweep would run
    uv run nox -s notebooks -- how_to_opi   # one notebook, by name or glob
    uv run nox -s all_notebooks             # the whole whitelist

See `scripts/README.md` for the whitelist, the timeouts and the summary
format.

------------------------------------------------------------------------

## Test markers

The following pytest markers are used:

-   `ase`\
    Tests that require **ASE**

-   `examples`\
    Tests that execute examples from the top level `examples/` directory.

-   `orca`\
    Tests that require **ORCA**

-   `slow`\
    Tests that take longer to run

-   `input`\
    Input-side unit tests (OPI → ORCA input)

-   `output`\
    Output-side unit tests (JSON → models → getters)

-   `unit`\
    General unit tests

-   `json_files`\
    Tests related to exporting/updating JSON files using
    `--update-json-files`

-   `out_files`\
    Tests related to exporting/updating the plain-text `.out` fixture
    using `--update-out-files`

Markers can be combined using standard pytest syntax, for example:

    uv run nox -s tests -- -m "orca and not slow"

------------------------------------------------------------------------

## CI policy (summary)

-   CI typically runs unit tests only
-   CI does not run ORCA by default
-   JSON fixtures ensure output parsing is fully tested in CI
