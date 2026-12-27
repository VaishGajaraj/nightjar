"""Does the radar signal follow the weather? Ask a camera and three rain records.

    python planted_area/scripts/run_h2.py --out planted_area/results/h2/rerun_26dec   # leaves the squares in local/
    climex rain; python climate_extremism/scripts/third_record.py                     # leaves the rain in local/
    python planted_area/scripts/second_signals.py --out planted_area/results/h2/second_signals.csv

The radar test ended with a reading: the signal follows the season's weather, because land
that is not sown moved with the fields. That reading had no rain data and no second
instrument behind it. This adds both, for the same five states, squares, years and FAO
changes:

- Greenness from Sentinel-2, a camera. For each 10 m spot, the middle value of its greenness
  (NDVI) on clear days from 15 August to 15 October. A spot needs 3 clear days in every
  year. Then the same sum as for radar: the share of a state's spots above their 2019 middle.
- Rain: each state's total from May to October in PERSIANN-CDR, CMORPH-CDR and CHIRPS v3.

Written on 26 December 2026, before any greenness or state rain total was computed. Ten
changes: five states, 2019 to 2020 and 2020 to 2021.

- The weather reading holds if greenness on fields and on other land moves the same way in at
  least 8 of 10, and rain moves the same way as the radar on fields in at least 8 of 10, in
  two of the three rain records.
- It is in doubt if fields and other land part ways in 4 or more of 10, or if rain matches
  the radar in 5 or fewer of 10 in two of the three.
- Anything else is mixed, and is reported as mixed.

The ten are not ten separate tests: a wet year is wet in all five states. State totals only.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_h2  # noqa: E402
from planted_area import realdata  # noqa: E402

WINDOW = ((8, 15), (10, 15))
MIN_CLEAR = 3
MAX_CLOUD = 60
MONTHS = (5, 6, 7, 8, 9, 10)
FIELDS = ["state", "change_into", "fao", "radar_fields", "radar_other", "green_fields", "green_other",
          "rain_persiann", "rain_cmorph", "rain_chirps"]


def middle_greenness(red: np.ndarray, nir: np.ndarray, scene_class: np.ndarray) -> np.ndarray:
    """Per spot, the median NDVI over the days ESA's own mask calls plants or bare ground
    (classes 4 and 5). Blank where there are fewer than MIN_CLEAR such days."""

    red, nir = red.astype("float32"), nir.astype("float32")
    clear = np.isin(scene_class, (4, 5)) & (red + nir > 0)
    ndvi = np.where(clear, (nir - red) / np.where(red + nir > 0, red + nir, 1), np.nan)
    out = np.full(red.shape[1:], np.nan, dtype="float32")
    enough = clear.sum(axis=0) >= MIN_CLEAR
    if enough.any():
        out[enough] = np.nanmedian(ndvi[:, enough], axis=0)
    return out


def greenness(square: dict, token) -> dict:
    """{(kind of land, year): values} on spots with a value in all three years."""

    from hcommon import s2ndvi

    lon, lat = square["lon"], square["lat"]
    grid = run_h2.square_grid(lon, lat)
    classes = run_h2.land_classes(lon, lat, grid)
    (m0, d0), (m1, d1) = WINDOW
    by_year, scenes = {}, []
    for year in realdata.H2_YEARS:
        found = {}
        for item in s2ndvi.search(lon, lat, date(year, m0, d0), date(year, m1, d1), pad_deg=0.005):
            props = item["properties"]
            if props.get("eo:cloud_cover", 100) <= MAX_CLOUD:
                found.setdefault((props["datetime"], props.get("s2:mgrs_tile")), item)  # one copy of each picture
        stack = {band: [] for band in ("B04", "B08", "SCL")}
        for item in found.values():
            for band in stack:
                href = item["assets"][band]["href"] + "?" + token.get()
                stack[band].append(run_h2.read_geotiff(href, grid, resampling="nearest"))
            scenes.append((year, item["id"]))
        blank = np.full((1, *grid.shape), np.nan)
        by_year[year] = middle_greenness(*(np.stack(v) if v else blank for v in stack.values()))
    seen = np.all([np.isfinite(v) for v in by_year.values()], axis=0)
    kinds = {"fields": classes == run_h2.CROPLAND_CLASS, "other": np.isin(classes, run_h2.CONTROL_CLASSES)}
    return {"scenes": scenes, **{(k, y): v[mask & seen] for k, mask in kinds.items() for y, v in by_year.items()}}


def state_rain(outlines: dict, rain_dir: Path) -> dict[tuple[str, str, int], float]:
    """(record, state, year) to the mean rain in mm from May to October over the state's cells."""

    from climex import agreement
    from climex.rain import STUDY_BOX

    out = {}
    for record in ("persiann", "cmorph", "chirps"):
        for year in realdata.H2_YEARS:
            with np.load(rain_dir / record / f"{year}.npz") as saved:
                total = saved["sums"][[m - 1 for m in MONTHS]].sum(axis=0)
            for state, outline in outlines.items():
                rows, cols = agreement.area_cells(outline, STUDY_BOX)
                out[(record, state, year)] = float(np.nanmean(total[rows, cols]))
    return out


def score(rows: list[dict]) -> dict:
    """How many of the changes go the same way, for the pairs of signals named above."""

    same = lambda a, b: int(sum(np.sign(float(r[a])) == np.sign(float(r[b])) for r in rows))  # noqa: E731
    rain = {k: same("radar_fields", f"rain_{k}") for k in ("persiann", "cmorph", "chirps")}
    together = same("green_fields", "green_other")
    n = len(rows)
    if together >= 8 and sum(v >= 8 for v in rain.values()) >= 2:
        verdict = "holds"
    elif n - together >= 4 or sum(v <= 5 for v in rain.values()) >= 2:
        verdict = "in doubt"
    else:
        verdict = "mixed"
    return {"changes": n, "green_fields_with_other_land": together, "radar_with_greenness": same("radar_fields", "green_fields"),
            "radar_with_rain": rain, "greenness_with_harvest": same("green_fields", "fao"), "weather_reading": verdict}


class Token:
    """A read token for Sentinel-2 pictures, renewed every 30 minutes."""

    def __init__(self) -> None:
        import threading

        self._lock, self._value, self._at = threading.Lock(), "", 0.0

    def get(self) -> str:
        import time

        from hcommon import s2ndvi

        with self._lock:
            if time.time() - self._at > 1800:
                self._value, self._at = s2ndvi.token(), time.time()
            return self._value


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--radar", type=Path, default=run_h2.RESULTS / "rerun_26dec" / "result.json")
    ap.add_argument("--rain", type=Path, default=run_h2.ROOT.parent / "climate_extremism" / "local" / "rain")
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    outlines = run_h2.outlines(run_h2.ROOT / "local" / "ne_10m_admin1.geojson")
    truth = realdata.truth_changes(realdata.load_truth(run_h2.ROOT / "data" / "cfsam_harvested_area.csv"),
                                   realdata.H2_STATES, realdata.H2_YEARS)
    token, green, notes, read = Token(), {}, {}, set()
    for state in realdata.H2_STATES:
        squares = json.loads((run_h2.LOCAL / f"squares_{state.replace(' ', '_')}.json").read_text())["squares"]
        with ThreadPoolExecutor(a.workers) as pool:
            got = [g for g in pool.map(lambda s: run_h2._safe(greenness, s, token, print), squares) if g]
        read |= {(state, year, name) for g in got for year, name in g["scenes"]}
        for kind in ("fields", "other"):
            pooled = {y: np.concatenate([g[(kind, y)] for g in got]) for y in realdata.H2_YEARS}
            green[(state, kind)] = realdata.state_shares(pooled, realdata.H2_YEARS[0])
            notes[f"{state}, {kind}"] = {"squares": len(got), "spots": int(pooled[2019].size)}
        print(state, green[(state, "fields")], green[(state, "other")], notes[f"{state}, fields"], flush=True)
    radar = json.loads(a.radar.read_text())["states"]
    rain = state_rain(outlines, a.rain)
    rows = []
    for state in realdata.H2_STATES:
        for before, after in ((2019, 2020), (2020, 2021)):
            step = lambda shares: round(shares[str(after)] - shares[str(before)], 3)  # noqa: E731, B023
            gain = lambda kind: round(green[(state, kind)][after] - green[(state, kind)][before], 3)  # noqa: E731, B023
            rows.append({"state": state, "change_into": after, "fao": round(truth[(state, after)], 3),
                         "radar_fields": step(radar[state]["shares"]), "radar_other": step(radar[state]["control_shares"]),
                         "green_fields": gain("fields"), "green_other": gain("other"),
                         **{f"rain_{k}": round(rain[(k, state, after)] / rain[(k, state, before)] - 1, 3)
                            for k in ("persiann", "cmorph", "chirps")}})
    with open(a.out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    a.out.with_suffix(".json").write_text(json.dumps({**score(rows), "used": notes}, indent=1) + "\n")
    (a.out.parent / (a.out.stem + "_images.csv")).write_text(
        "state,year,image\n" + "".join(f"{s},{y},{n}\n" for s, y, n in sorted(read)))
    print(json.dumps(score(rows), indent=1))


if __name__ == "__main__":
    main()
