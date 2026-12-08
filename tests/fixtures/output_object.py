import re
import shutil
from collections.abc import Callable
from pathlib import Path

import pytest

from opi.output.core import Output

_FALLBACK_OUT = Path(__file__).parent / "job_fallback.out"
_FALLBACK_FREQ_OUT = Path(__file__).parent / "job_fallback_freq.out"


@pytest.fixture
def output_object_factory(json_dir: Path, json_file_list: list[Path]) -> Callable[[str], Output]:
    # > Each ORCA run gives a property JSON "<run>.property.json" and maybe a gbw JSON "<run>.json"
    runs: dict[str, dict[str, Path]] = {}
    for path in json_file_list:
        if path.name.endswith(".property.json"):
            runs.setdefault(path.name.removesuffix(".property.json"), {})["property"] = path
        else:
            runs.setdefault(path.name.removesuffix(".json"), {})["gbw"] = path

    def _create_instance(identifier: str) -> Output:
        # > The identifier names a run exactly ("nmr" -> "test_exmp012_nmr_job"), and otherwise
        # > a part of the name that only one run contains
        exact = re.compile(rf"(test_exmp\d+_)?{re.escape(identifier)}(_job)?")
        matching_runs = [run for run in runs if exact.fullmatch(run)] or [
            run for run in runs if identifier in run
        ]
        if len(matching_runs) != 1:
            raise FileNotFoundError(
                f"Identifier {identifier!r} must match exactly one run in {json_dir}, "
                f"matches: {sorted(matching_runs)}"
            )
        files = runs[matching_runs[0]]
        prop_file = files.get("property")
        gbw_file = files.get("gbw")

        if prop_file is None:
            raise FileNotFoundError(f"No .property.json file found for identifier {identifier}")

        output_object = Output("test", version_check=False)
        output_object.property_json_file = prop_file
        # > Some fixtures come without a gbw JSON file
        if gbw_file is None:
            output_object.parse(read_gbw_json=False)
        else:
            output_object.gbw_json_files = [gbw_file]
            output_object.parse()
        return output_object

    return _create_instance


@pytest.fixture
def empty_output_object():
    return Output("empty", version_check=False)


@pytest.fixture
def output_no_json(tmp_path: Path) -> Output:
    """Output object with a .out file but no JSON — exercises the grepper fallback."""
    shutil.copy(_FALLBACK_OUT, tmp_path / "job.out")
    output = Output("job", version_check=False)
    output.working_dir = tmp_path
    return output


@pytest.fixture
def output_freq_no_json(tmp_path: Path) -> Output:
    """Output object with the .out file of a frequency calculation but no JSON."""
    shutil.copy(_FALLBACK_FREQ_OUT, tmp_path / "job.out")
    output = Output("job", version_check=False)
    output.working_dir = tmp_path
    return output
