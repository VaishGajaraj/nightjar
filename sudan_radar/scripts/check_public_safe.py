"""Scan files that git tracks or is about to track for anything that looks like a location.

Run before every commit:

    python sudan_radar/scripts/check_public_safe.py

Exits non-zero and lists masked findings if a tracked or staged file holds a
coordinate pair, a geometry or a map link. Code that defines the patterns, and the
tests that exercise them, are allowed to contain examples.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))

from sudan_radar.guardrails import scan_text  # noqa: E402

# Files that contain pattern examples on purpose.
ALLOWED = {
    "sudan_radar/src/sudan_radar/guardrails.py",
    "sudan_radar/tests/test_guardrails.py",
    "sudan_radar/tests/test_events_and_validate.py",
    "sudan_radar/tests/test_search.py",
    "sudan_radar/tests/test_plan_run.py",
    "sudan_radar/tests/test_loaders.py",  # synthetic squares in open ocean
    "sudan_radar/tests/test_score_run.py",  # synthetic squares in open ocean
    "sudan_radar/tests/test_pc_rtc.py",  # synthetic squares in open ocean
    "sudan_radar/tests/test_pc_site_coverage.py",  # synthetic square in open ocean
    "sudan_radar/tests/test_series.py",  # synthetic square in open ocean
    "sudan_radar/tests/test_archive_gap.py",  # synthetic swaths in open ocean
    "sudan_radar/tests/fixtures/fake_village_run.py",  # made-up squares in open ocean
    "sudan_radar/scripts/check_public_safe.py",
    "gapwatch/tests/conftest.py",  # synthetic squares in open ocean
    "gapwatch/tests/test_gapwatch.py",  # synthetic squares in open ocean
    "gapwatch/tests/test_latency.py",  # made-up squares in the open South Atlantic
    "gapwatch/ledger/latency/latency.csv",  # days and shares per country-year, no coordinates
    "gapwatch/tests/test_sea_ledger.py",  # made-up zones in the open South Atlantic
    "gapwatch/tests/test_fishing.py",  # made-up rectangles in the open Pacific, on the date line
    "geolocate/tests/test_search.py",  # hand-placed shapes in the open Atlantic
    "geolocate/results/rerun_17dec/coverage.csv",  # shares and counts per city, no coordinates
    "geolocate/results/rerun_17dec/narrowing.csv",  # shares and counts per city, no coordinates
    "geolocate/tests/test_names_text.py",  # made-up places in the open Atlantic
    "geolocate/scripts/evaluate.py",  # whole-city boxes (tens of km), no sites
    "gapwatch/data/sea_zones.csv",  # whole-degree sea boxes (hundreds of km), no sites
    "common/tests/test_periods_grid.py",  # a pattern example for the shared coordinate check
    "climate_extremism/tests/test_climex.py",  # a made-up station line, fixed-column format
}
TEXT_SUFFIXES = {".py", ".md", ".csv", ".tsv", ".json", ".jsonl", ".geojson", ".toml", ".txt", ".yaml", ".yml",
                 ".cfg", ".kml", ".gpx", ".xml", ".html", ".js", ".ipynb", ""}


def tracked_files(root: Path) -> list[str]:
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard"],
        check=True,
        capture_output=True,
        text=True,
    )
    return [line for line in result.stdout.splitlines() if line]


def main() -> int:
    root = Path(
        subprocess.run(
            ["git", "-C", str(HERE.parent), "rev-parse", "--show-toplevel"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    )
    problems = 0
    for relative in tracked_files(root):
        if relative in ALLOWED or Path(relative).suffix.lower() not in TEXT_SUFFIXES:
            continue
        path = root / relative
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for finding in scan_text(text):
            problems += 1
            print(f"{relative}:{finding.line}: {finding.kind}: {finding.excerpt}")
    if problems:
        print(f"\n{problems} possible location leak(s). Move precise areas to sudan_radar/local/.")
        return 1
    print("No location-like content found in tracked files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
