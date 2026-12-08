#!/usr/bin/env python3

import sys
from pathlib import Path

from opi.core import Calculator
from opi.output.core import Output


def run_exmp045() -> Output:
    # > Get output of existing calculation and parse it
    example_folder = Path(__file__).parent
    working_dir = example_folder / "RUN"

    # > same basename as existing calculation in the 'RUN' directory
    calc = Calculator(basename="job", working_dir=working_dir)
    output = calc.get_output()

    # > Parse the stored property JSON file of the calculation
    output.parse(read_gbw_json=False)

    # > check whether ORCA terminated normally, as recorded in the property JSON file
    status = output.results_properties.calculation_status
    if status is None or status.status != "NORMAL TERMINATION":
        print("ORCA calculation did not terminate normally")
        sys.exit(1)

    # check for convergence of the SCF
    if output.results_properties.geometries[0].single_point_data.converged:
        print("SCF CONVERGED")
    else:
        print("SCF DID NOT CONVERGE")
        sys.exit(1)

    print("FINAL SINGLE POINT ENERGY")
    print(output.get_final_energy())
    return output


if __name__ == "__main__":
    run_exmp045()
