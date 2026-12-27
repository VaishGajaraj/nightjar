# planted_area

**Can free radar tell whether rain-fed fields in Darfur and Kordofan were planted?**

Farmers in Sudan decide whether to plant in June and July, months before a harvest
fails. So a drop in planted land is an early warning of famine. FAO (the UN Food and
Agriculture Organization) already estimates Sudan's cultivated area each summer. This
project tests whether radar from satellites, which sees through the rainy season's
cloud, can check those estimates in conflict areas. Background and sources:
[`../research/2026-12-16-planted-area-novelty.md`](../research/2026-12-16-planted-area-novelty.md).

Status: the first real test has run. On Sentinel-1 radar (Europe's free radar
satellite) over the five Darfur states, 2019 to 2021, the season-variation signal got
the direction of FAO's harvest change right in 7 of 10 state-years, the registered pass
mark. But land mapped as grass, shrub or bare ground in the same squares moved
the same way in all 10. So in Darfur this signal cannot show whether fields were sown. A
camera says the same: greenness on fields and other land moved together in 9 of 10. We used
to say the signal follows the weather. Checked against three rain records on 26 December
2026, that is in doubt. Full result:
[`results/h2/RESULT.md`](results/h2/RESULT.md). The test was pre-registered (fixed in
writing before any data was scored) in [`docs/preregistration.md`](docs/preregistration.md).

## The two signals

| Signal | What it measures | Known weakness |
|---|---|---|
| `season_cv` | How much VH backscatter varies over the season. The signal in NISAR's own cropland algorithm (Sharp and others, *Remote Sensing* 17, 1094, 2025) | Grass greens with the rains too; the paper found grassland the main source of false positives in semi-arid areas (confirmed). On real Darfur radar, land not mapped as cropland moved with cropland in 10 of 10 state-years (confirmed, `results/h2/`) |
| `sowing_dip` | A short, sharp drop in 12-day coherence early in the season, when soil is turned at sowing | Only works if the soil is disturbed. Darfur's fields are mostly sown by hand with a planting stick, so it is meant for Kordofan's and the east's tractor-farmed schemes (likely; critique entry 5) |

What the terms mean: backscatter is how much of the radar signal bounces back to the
satellite, and VH is one version of that echo (a polarisation). Coherence measures how
alike two radar images of the same ground are, taken 12 days apart here; turning the
soil lowers it. NISAR is a newer radar satellite built jointly by NASA and
ISRO, the US and Indian space agencies.

`combined_score` averages the two signals' ranks, so no weights are fit to data.

## How it is judged

Thresholds are set on a reference season at its known planted share (for real data:
a pre-war year, against FAO's estimate) and then frozen. The main test is whether the
estimated planted share in each area moves the way the true share moved in a later
season: direction agreement, correlation and error of the change. Pixel AUC is
reported beside it (AUC is a score from 0 to 1, where 0.5 means no better than a coin
flip at telling planted from unplanted pixels).

## Tests

`python -m pytest planted_area` checks the code. Its invented seasons live in
`tests/fixtures/` and never feed a result.

What the files in `results/h2/` came from (written down on 26 December 2026; it was not
recorded at the time):

- `result.json`: the scored run of `python planted_area/scripts/run_h2.py`, 16 December 2026.
- `control_exploratory.json`: the same command run again that day, after the comparison
  land was added to the script. The script always writes `result.json`, so this copy was
  renamed by hand. Give a new run its own folder with `--out`, or it overwrites `result.json`.
- the ranges in `RESULT.md`: `python planted_area/scripts/did_noise.py`, which needs the
  private squares left in `local/` by the run before it.
- `rerun_26dec/`: the whole radar test run again on 26 December 2026 (`run_h2.py --out ...`),
  the same digit for digit, with the names of the radar images it read.
- `second_signals.*`: greenness and rain for the same squares and states
  (`python planted_area/scripts/second_signals.py`), 26 December 2026.

Anyone can repeat this: the radar, the land map and FAO's reports are all public, and the
squares are drawn with a fixed random seed.

What was rechecked against the sources, and how, is in [`VALIDATION.md`](VALIDATION.md).

## Safety

Field-level maps show where people live and farm. Only totals by area and season are
ever published; per-pixel results stay in git-ignored `local/` folders, as in
`sudan_radar/`.

## Running

```
cd planted_area
python -m pip install -e ".[test]"
python -m pytest
```
