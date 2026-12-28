# Can free radar see a burned village in rural Sudan?

This study asks whether free radar images from satellites can show that a village in
rural Sudan was burned. If they can, monitors could follow attacks even when cloud or
smoke hides the ground. If they cannot, monitors know not to spend effort on them.

Groups such as Yale's Humanitarian Research Lab (HRL) and the Centre for Information
Resilience (CIR) already document burned villages in Sudan. They use optical imagery
(ordinary pictures from space) and satellite heat detections. Both kinds of sensor go
blind under cloud and smoke, and Sudan's rainy season runs from June to September.
Radar sends out its own microwave signal and records the echo, so it sees through both.

We found no published test of whether free radar can detect burned mud and thatch
villages in rural Sudan (searched 15 December 2026). The two free radars
studied here are Sentinel-1, a European satellite that uses shorter C-band waves, and NISAR (a radar satellite built jointly by NASA and ISRO,
the US and Indian space agencies), which uses longer L-band waves. The open radar damage
tools that exist were checked on cities, not villages. This project
runs that test. See [the novelty check](../research/2026-12-15-sudan-radar-novelty-check.md)
for who does what today.

This is a **validation study, not a tracker.** It scores radar against burnings that
established monitors have already confirmed and published. It does not hunt for new
sites.

## The exact question

Take villages a monitor reported as burned, and comparison places (controls). In the runs
so far the controls are the same villages over the same dates in 2021 and 2020, before the
war, because an unreported village nearby may have burned too:

1. Does a radar change score tell the two groups apart? This is measured three ways:
   AUC (a score from 0 to 1, where 0.5 means no better than a coin flip and 1 means
   perfect), detection rate (the share of burned villages it flags) and false alarm
   rate (the share of undamaged villages it flags).
2. Does it still work in the rainy season, when optical and heat sensors see least?
3. Is L-band (NISAR) better or worse than C-band (Sentinel-1) on this ground?

A clear "no" is a useful result too. It tells the monitors not to spend effort here.

## Signals tested

| Signal | Sensor | Why it might work |
|---|---|---|
| Backscatter change (pixel-wise Welch t-test, after the open PWTT method) | Sentinel-1 GRD, NISAR GCOV | Burned roofs and collapsed walls change how radar scatters |
| Coherence drop between pairs spanning the event | Sentinel-1 InSAR, NISAR GUNW | Arid ground is coherent and stable; disturbance breaks coherence |

Both live in `src/sudan_radar/change.py` and take plain `(time, rows, cols)` arrays.

What the terms mean:

- **Backscatter** is how much of the radar signal bounces back to the satellite. A
  Welch t-test is a standard check of whether two sets of numbers (here, pixel values
  before and after) differ by more than chance. PWTT (pixel-wise t-test) is an open
  radar damage method built on that idea.
- **Coherence** measures how alike two radar images of the same ground are, taken at
  different times. Anything that disturbs the ground lowers it.
- GRD (ground range detected), GCOV (geocoded covariance), InSAR (interferometric
  radar, which compares pairs of images) and GUNW (geocoded unwrapped interferogram)
  are names of standard radar products.

## Data sources

| Data | Access | Notes |
|---|---|---|
| Sentinel-1 | Free (Copernicus Data Space, ASF) | Coverage of Sudan was patchy 2022 to 2025 after Sentinel-1B failed; check per event |
| NISAR L-band | Free via ASF, needs a NASA Earthdata login | Public data start with acquisitions from 17 June 2026, so only events after that can be tested |
| Ground truth | Published reports, listed in `data/sources.csv` | Report-level only; no coordinates in this repo |

ASF is the Alaska Satellite Facility, NASA's radar archive. "Ground truth" means the
burnings that monitors have already confirmed, which radar is scored against.

## Guardrails

These rules are enforced in code, not just written down.

- **No precise locations in the repository.** Public tables name a state or locality
  only. The village outlines ("footprints") used for scoring live in
  `local/aois.geojson`, which git ignores, and `load_local_aois` refuses to read
  footprints from anywhere else.
- **Check before every commit:** `python sudan_radar/scripts/check_public_safe.py`
  scans tracked files for coordinate pairs, shapes and map links.
- **Every claim is labelled** confirmed, likely or unverified (`ClaimLabel`).
- **Radar shows change, not cause.** Public wording is "radar change consistent with
  destruction detected; cause not determined". Seasonal and farm fires look similar.
- **Only totals are shared.** `public_summary` gives counts and rates, drops event ids,
  and holds back any group with fewer than five sites per class.
- **No new detections are published.** If a run flags a site no monitor has reported,
  it goes privately to an established monitor first, never to a public post.

## Layout

```
data/sources.csv          published reports used as ground truth (no coordinates)
data/events_yale_hrl_2024.csv
                          41 communities Yale HRL's Mar 2026 report found burned
                          31 Mar to 12 Jun 2024 (burned structures), by id only
src/sudan_radar/
  guardrails.py           location scanner, claim labels, safe wording
  events.py               ground-truth event schema; private footprint loader
  change.py               backscatter t-test, coherence drop, footprint scores
  validate.py             AUC and rates, split by season; public summary
  search.py               ASF SearchAPI client (shared retries in hcommon), per-track stack planning
  pc_rtc.py               Sentinel-1 RTC search on Planetary Computer (no account needed)
  loaders.py              GeoTIFF, NISAR GCOV and GSLC-pair readers onto one grid per footprint
                          (NISAR reading itself comes from understory-core, the Understory repo)
docs/preregistration.md   hypotheses and settings fixed before any real data
scripts/check_public_safe.py
scripts/coverage_probe.py scenes per region and month, from private outlines
scripts/plan_run.py       which events have usable before/after stacks
scripts/fetch_pc_rtc.py   fetch Sentinel-1 RTC clips and write a manifest, no account
scripts/score_run.py      scores downloaded scenes; prints only the public summary
scripts/fetch_series.py   dated per-site series for the step test (amendment 5)
scripts/score_series.py   step and shift scores; prints only the public summary
scripts/archive_gap.py    how much of a region Sentinel-1 imaged each year
scripts/build_aois.py     rebuilds the private outlines from Yale's public report
scripts/date_by_date.py   what each radar date looked like, and which dates drive the AUC
scripts/fire_check.py     fire satellite flags at confirmed burned villages (VIIRS)
scripts/fire_villages.py  the same at other villages nearby, for a false alarm rate
scripts/fire_modis.py     the same for the older MODIS sensor
results/fire/             flag counts per group, written by fire_check.py; clear_looks.csv
                          is typed from what the two summary commands print
results/radar_test/       totals of the radar tests, written by scripts/radar_totals.py
VALIDATION.md             what was rechecked, when and how
docs/critique.md          running critique of this study, newest first
tests/                    tests for every module; invented inputs only in tests/fixtures/
local/                    (git-ignored) footprints, downloads, per-site results
```

A pre-registration is a dated file that fixes the tests and pass marks before any real
data is looked at, so the results cannot steer the test. RTC (radiometrically terrain
corrected) images are radar images adjusted for hills and slopes.

## Checking your own confirmed burnings against fire satellites

`scripts/fire_check.py` asks whether a fire-spotting satellite product flagged places
that a monitor has already confirmed as burned. The product comes from VIIRS (Visible
Infrared Imaging Radiometer Suite), a heat sensor flown by NOAA (the US National Oceanic
and Atmospheric Administration). The script compares the burned places with the same
places shifted 5 km and the same places a year later. It reads the open NOAA buckets on
AWS (Amazon's cloud) and needs no login.

```
python scripts/fire_check.py scan --events my_events.csv --aois local/my_aois.geojson --out local/fire_mine
python scripts/fire_check.py summary --events my_events.csv --aois local/my_aois.geojson --out local/fire_mine
```

The events CSV uses this repo's event schema. Only rows of kind `burned` are checked,
and each file is one group in the summary. Footprints and every output stay under a
`local/` folder, which git ignores; the script refuses any other output folder. The
defaults (1 km radius, 5 km shift, flags 7 to 9) are the ones fixed in
`docs/preregistration_fire.md`. Change them only before you look at results. The summary
prints counts and one-sided Fisher p values per group (a standard test of how likely a
difference in counts is to be chance), never positions. A flag is a lead, not proof of
arson: farm and bush fires look the same from orbit.

A full scan reads the ground position of every pixel and takes hours. For the flag counts
alone, `fires` then `totals` take under an hour: they use the list of fire pixels that
NOAA puts in each file. They do not count clear and cloudy looks.

First ask how your sites were found. If fire flags helped find or date them, the hit
rate is not independent of the product and reads high. Pass `--source-thermal` a CSV
(`event_id`, `thermal`: 1 if your own fire check found a detection at the site) and the
summary adds a pooled table of your check against this run, as in `docs/fire_flags.md`.

## Running the tests

```
cd sudan_radar
python -m pip install -e ../common -e ".[test,raster,nisar]"
python -m pytest
```

## Status

**In short: the first radar test failed.** Sentinel-1's change score did not pick out the
burned villages (AUC 0.21; none of the 39 that could be scored passed the threshold). The
score fell below 0.5 because of the weather: the ground darkens in June, then brightens
sharply when the rains arrive in late July, and that swing is bigger than anything seen at
the villages. So 0.21 does not mean that burned villages change less, and rain has not
been ruled out. See the 23 December entry in `docs/critique.md`. What was rechecked, and
how, is in [`VALIDATION.md`](VALIDATION.md).

Fire flags (17 December 2026, recounted 23 December): NOAA's VIIRS fire product flagged 56 to 57% of the 55
confirmed burned villages within 1 km. Of other villages 2 to 10 km away, it flagged 1 of
135 in North Darfur and none of 26 around Kutum (28 December; not confirmed unburned).
The ground was clear on most passes, so cloud
does not explain the misses. Yale's own check, on NASA's data and in places at twice the
distance, found a fire at 39 of the 55 (71%). The villages were partly found with fire data, so read the
rate as an upper bound. See `docs/fire_flags.md`.

- [x] Novelty check
- [x] Guardrails, event schema, change detection, scoring, with tests
- [x] Scene search for Sentinel-1 and NISAR per event window
- [x] Event table for the 41 communities in Yale HRL's razing report (ids only)
- [x] Footprints for those communities in `local/aois.geojson` (200 m discs from the report's appendix; never committed)
- [x] Controls: the same sites in 2021 and 2020 over the same dates (amendment 3)
- [ ] Coverage probe and run plan on a machine that can reach ASF
- [x] Raster loading (GeoTIFF for Sentinel-1 RTC and coherence, NISAR GCOV) and an end-to-end scoring script
- [x] First real scores (16 December 2026): Sentinel-1 backscatter does not detect the 2024 burnings; AUC 0.21 on the primary comparison, no site above threshold. See `docs/critique.md`.
- [x] Amendment 7 (18 December 2026): village size explains part of the reversed result (largest third AUC 0.36, smallest 0.12, all below 0.5) [likely]; matching on vegetation (19 December) fails its mark (AUC 0.34). See `docs/critique.md`.
- [x] Amendment 9 (22 December 2026): matching on rain fails its mark (AUC 0.23), but could not answer the question, because the 2024 images were wetter in 38 of 39 pairs. See `docs/critique.md`.
- [x] The 2003-04 Darfur burnings against MODIS (amendment 8): 25% of 1,484 confirmed burnings flagged. See `docs/darfur_2003_fire.md`.
- [x] A dry-season table (Yale's 14 Kutum communities, October 2024), pre-registered: could not run, because Sentinel-1 did not image those sites in 2022 or 2023 and imaged them once in 2024. See `docs/critique.md`.
- [x] Per-site coverage counter (`scripts/pc_site_coverage.py`)
- [x] Dry-months step test (amendment 5): fails; an exploratory hint that burned villages got darker in VH (one of the two radar polarisations) is pre-registered as amendment 6. See `docs/critique.md`.
- [x] The radar blind spot: Sentinel-1 took almost no images of central Sudan from 2022 to April 2025. See `docs/radar_blind_spot.md` and `scripts/archive_gap.py`.
- [ ] A dry-season test on events from 2025 or later, and coherence
- [ ] Events after June 2026 for a NISAR run

### First real run, on your own machine

Planetary Computer, Microsoft's free copy of the Sentinel-1 archive, serves Sentinel-1
backscatter and is reachable from the cloud machine this was built on. ASF, which NISAR
and Sentinel-1 coherence need, is not, so those runs happen on your own machine.
Nothing in these steps puts a location in the repository; run
`python sudan_radar/scripts/check_public_safe.py` before every commit anyway.

**The shortest path needs no account at all.** For the Sentinel-1 half of the study
(the 2024 Yale events), do steps 1, 5 and 6 below. Then fetch terrain-corrected
backscatter from Planetary Computer, which gives read access without a login, and
score it:

```
python sudan_radar/scripts/fetch_pc_rtc.py \
    --events sudan_radar/data/events_yale_hrl_2024.csv sudan_radar/data/<controls>.csv \
    --aois sudan_radar/local/aois.geojson \
    --scenes sudan_radar/local/scenes_s1 \
    --manifest sudan_radar/local/manifest_s1.json
```

It sends the catalogue a box about a kilometre around each settlement, never the
footprint. It reads only that box from each scene, and prints only how many events
have two scenes before and two after. Then run step 10 with that manifest. (The first
real run used this path on 16 December 2026 and it worked end to end. Add
`--relative-orbit 138` to match amendment 3.)

The full path, including NISAR, needs an Earthdata login:

1. **Set up and test.**
   ```
   git clone https://github.com/VaishGajaraj/nightjar && cd nightjar
   python -m venv .venv && source .venv/bin/activate
   python -m pip install -e ./common -e "./sudan_radar[test,raster,nisar]"
   python -m pytest sudan_radar
   ```
2. **Get a NASA Earthdata Login** and store it in `~/.netrc` (never in the repo).
   Searching is open. Downloading NISAR and ordering Sentinel-1 terrain-corrected
   products through ASF both need it.
3. **Write rough region outlines** to `sudan_radar/local/regions.json`, as
   `{"North Darfur": "<WKT polygon>", ...}` (WKT is a plain-text way to write a shape).
   State-level boxes are enough; this step only counts scenes.
4. **Check coverage first.** This answers the biggest open question: does radar see
   these areas often enough?
   ```
   python sudan_radar/scripts/coverage_probe.py --regions sudan_radar/local/regions.json \
       --start 2023-04-01 --end 2026-12-31 --out sudan_radar/results/coverage.csv
   ```
   The output holds region names and monthly counts only, so it is safe to commit.
   Watch for months with zero Sentinel-1 scenes (the 2022 to 2025 gap) and for when
   NISAR scenes start.
5. **Build private footprints** in `sudan_radar/local/aois.geojson`: one polygon per
   community, with `properties.event_id` set to the matching `yhrl24-NN` id.
   `scripts/build_aois.py` does this from the text of the Yale report, whose appendix
   lists the communities in the same order as the event table.
6. **Pick controls.** `data/controls_placebo_2021.csv` and `controls_placebo_2020.csv`
   hold the ones used so far (the same villages, earlier years), and step 5 writes their
   footprints. For your own, make a table under `data/` with `kind` set to `control` and
   no names, and add the footprints to `aois.geojson`.
7. **Plan the stacks** (a stack is the series of images of one place).
   ```
   python sudan_radar/scripts/plan_run.py \
       --events sudan_radar/data/events_yale_hrl_2024.csv sudan_radar/data/<controls>.csv \
       --aois sudan_radar/local/aois.geojson --out sudan_radar/local/results/plans.json
   ```
   It prints how many events have at least two scenes before and two after on one
   track (one repeated flight path), per sensor and season.
8. **Download the scenes it names** into `sudan_radar/local/` (git-ignored):
   Sentinel-1 terrain-corrected backscatter through ASF HyP3, and NISAR with
   `earthaccess` using the short names `NISAR_L2_GCOV_V1` (backscatter) and
   `NISAR_L2_GSLC_V1` (for coherence).
9. **Write a manifest** at `sudan_radar/local/manifest_<run>.json` listing, per event
   id, the scene files before and after its window (one track per event, from step 7's
   plans).
10. **Score the run.** Use the thresholds fixed in `docs/preregistration.md`.
   ```
   python sudan_radar/scripts/score_run.py \
       --events sudan_radar/data/events_yale_hrl_2024.csv sudan_radar/data/<controls>.csv \
       --aois sudan_radar/local/aois.geojson \
       --manifest sudan_radar/local/manifest_s1.json \
       --signal backscatter --reader geotiff --sensor "Sentinel-1 RTC (C-band)" \
       --threshold 3.0 --out sudan_radar/local/results/scores_s1.json
   ```
   Per-event scores stay in `local/`. `scripts/radar_totals.py` turns them into the
   totals in `results/radar_test/totals.csv`. What it prints (AUC, detection and false alarm
   rates by season, small groups held back) is the only part meant to be shared.
   For NISAR backscatter use `--reader nisar_gcov`; for L-band coherence use
   `--signal coherence --reader nisar_gslc_pair`. Their internal dataset paths are
   unverified until a real Sudan granule (one downloaded file) is opened.

Notes:
- Invented inputs (`tests/fixtures/`) only check that the code runs end to end. No
  result in this study comes from them; every reported score is from real Sentinel-1.
- **NISAR coherence resolution.** NISAR's ready-made interferogram product (GUNW)
  carries coherence at 20 m in its wrapped-interferogram layer and 80 m in its
  unwrapped layer (label: likely, from the product layout the Understory repo
  reads). At 20 m a village of a few hundred metres is still around a hundred
  pixels, so GUNW's 20 m coherence may be enough for village-level change, and it
  needs no interferogram processing of our own. Single huts stay far below either
  pixel size. For finer coherence, form it from NISAR GSLC (geocoded single-look
  complex images, 5 m to 10 m):
  `--reader nisar_gslc_pair` with manifest items that are pairs of granules, e.g.
  `"pre": [["a.h5", "b.h5"], ["b.h5", "c.h5"]]`. Coherence is estimated on GSLC's own
  pixels with a 5 by 5 window, then averaged onto the 10 m grid. This assumes the
  GSLCs of one track share a grid with topographic phase (the part of the signal caused
  by terrain height) already removed (label: likely; to be confirmed on a real pair).
  The NISAR file reading and coherence come from `understory-core` in the Understory
  repo, which owns NISAR code; the `nisar` extra installs it.
- **NISAR does look at Sudan.** From July to September 2026 almost no land in Sudan got
  fewer than three NISAR passes (`../gapwatch/ledger/nisar/`, counted from NASA's
  catalogue). An earlier version of this page said this was not confirmed. No NISAR image
  of Sudan has been opened yet.
- The 2024 Yale events came before NISAR's public data (passes from 17 June 2026,
  released from 20 July 2026), so they can only test Sentinel-1. Most windows are the
  report's overall 31 March to 12 June 2024.
- Blocked on: a NASA Earthdata account for NISAR downloads. The cloud machine this was
  built on can reach Planetary Computer but not ASF.
