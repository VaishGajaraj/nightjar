# gapwatch: where free satellites stopped looking

Some satellites photograph the whole Earth and give the pictures away for free.
Researchers, reporters and aid groups who cannot pay for commercial pictures depend on
them. `gapwatch` counts how often those free satellites actually photographed each
country, so we can see where and when they stopped looking.

The main one it counts is Sentinel-1, Europe's free radar satellites. Radar sends out its
own signal and records the echo, so it works through cloud, smoke and at night, when a
normal camera cannot. That is why a gap in free radar matters: it removes the one free
record that works in any weather.

For every country on a crisis watchlist, `gapwatch` asks: in the last 90 days, how much of
it did free satellites see, compared with the same weeks in earlier years? It flags areas
that went dark, ranks them by how bad the crisis there is, and lists what can still be used
instead.

It was built because of a finding in this repository. Europe's free Sentinel-1 radar took
no images of central Sudan from early 2022 until April 2025, through the first two years
of the war (`sudan_radar/docs/radar_blind_spot.md`, re-checked in `RETRO.md`). Nobody was
counting. This tool counts.

## What it measures

- **Areas.** The watchlist (`data/watchlist.csv`) is every country rated High or Very High
  in the INFORM Severity Index, June 2026 release (36 countries). INFORM is a public rating
  of how severe each humanitarian crisis is. Its score is the "stake". Country level only.
- **Sources.** Sentinel-1 radar (works in all weather) and Sentinel-2, Europe's free
  camera ("optical") satellites, counting only scenes under 30% cloud. Both come from
  Microsoft's Planetary Computer catalogue, a free online list of satellite scenes that
  needs no account. Landsat can be added with `--sources sentinel-1,sentinel-2,landsat`.
- **Looks.** Each country is covered with a grid of 0.25 degree squares (about 28 km
  across). A square gets one look for each separate radar pass, or each separate day with
  a clear camera picture, whose outline covers the square's centre. Using the centre stops
  a picture that only grazes a square's edge from counting.
- **Minimum.** One look a month: 3 in a 90-day window.
- **Flags.**
  - `RADAR_DARK` / `OPTICAL_DARK`: at least 25% of the country had fewer looks than the
    minimum.
  - `RADAR_DROP` / `OPTICAL_DROP`: the median looks per square (the middle value) fell to
    half or less of the median in the same weeks of earlier years.
  - `NO_FREE_VIEW`: at least 25% of the country was below the minimum on radar and camera
    at the same time.
- **Priority.** The stake times the share of the country with no usable free view, plus a
  quarter weight for radar-only gaps (the camera still sees there, but not through cloud,
  smoke or at night).
- **What may still be used.** For each flag, a short list: NISAR (a newer radar satellite
  from NASA and India's space agency), the EU's Copernicus Emergency Management Service
  (EMS) and the UN satellite centre UNOSAT through authorised users, the International
  Charter (natural disasters only), commercial open-data programmes, and coarse daily fire
  and night-light data. These are pointers to check, not promises.

## Run it

```bash
python -m pip install -e "./gapwatch[test]"
gapwatch run --watchlist gapwatch/data/watchlist.csv \
    --local gapwatch/local --out gapwatch/local/reports
```

Options: `--areas SDN,TCD` to run a few countries, `--end 2023-06-30` to look back,
`--days 90`, `--baseline-years 2`, `--also-year 2021` to add a fixed comparison year.
The report is saved as `gapwatch_<end>.json` and `.md`. Each run also lists flags that
appeared or cleared since the previous report in the same folder.

A full run of 36 countries makes a few hundred catalogue searches and takes on the order
of two hours. The scheduled workflow (`.github/workflows/gapwatch.yml`) runs it monthly
and keeps the report as a file you can download.

### The ledger: every past quarter

```bash
gapwatch ledger --watchlist gapwatch/data/watchlist.csv --from-year 2019 \
    --local gapwatch/local --out gapwatch/local/ledger
```

`run` only flags the latest window, so a gap that has already closed never raises a flag.
`ledger` goes back through every finished quarter (three-month period), radar only, and
writes three files:

- `ledger.csv`: one row per country and quarter, with the number of squares, median
  passes per square, share of squares below 3 passes, number of passes, and which
  satellites.
- `spells.csv`: runs of quarters in a row in which at least 25% of a country's squares
  were dark.
- `LEDGER.md`: a readable summary.

Each country is searched once per year and split into quarters on this machine, about two
minutes per country for 2019 to now. A quarter that has not ended is left out, because a
part-quarter would look like a gap. Each country is saved in `<out>/areas/` as soon as it
is counted, so a stopped run that is started again skips the countries already done.

`--archive asf` counts the catalogue of NASA's Alaska Satellite Facility (ASF) instead of
Planetary Computer. It holds the same satellites, listed separately (GRD_HD, IW mode: the
standard processed image in the usual land mode). Then
`gapwatch compare a/ledger.csv b/ledger.csv` lists the quarters where the two archives
disagree by more than 10 points, or where one calls a quarter dark and the other does not.
The quarterly workflow job runs both archives and the comparison. ASF cannot be reached
from every machine, so it runs there.

To check one place instead of a country, run `scripts/city_check.py`, or the workflow's
`city-check` job for ASF. It takes any town in Natural Earth, or any place listed in
[`data/named_places.csv`](data/named_places.csv), such as a reef. Add a row there for a new
one, with its position rounded to a tenth of a degree. At sea, use `--archive asf-all`,
which counts every radar mode and not only the usual land mode.

The published ledger is in [`ledger/`](ledger/). It holds only country codes, counts,
shares and satellite names.

`--source sentinel-2` (or `landsat`) counts days with a mostly cloud-free camera picture
instead of radar passes. Big countries can return more scenes than one search allows, so
long searches are split in half until they fit.

`--shard 2/6` runs every sixth country starting with the second, so a long list can be
split across jobs running at the same time. The workflow's `world` job does this for
[`data/world_watchlist.csv`](data/world_watchlist.csv) (the 140 countries not on the
crisis list) in both archives, then joins the parts and lists the quarters where the
archives disagree.

### Blind spots: where neither radar nor clear photos looked three times

```bash
gapwatch blind --watchlist gapwatch/data/watchlist.csv --from-year 2022 --to-year 2024 \
    --local gapwatch/local --out gapwatch/local/blind
```

A radar gap matters less where cloud-free camera pictures still come in, as they did over
Sudan's deserts. `blind` counts, per country and quarter, the share of squares radar
missed, the share the camera missed and the share both missed. "Missed" means fewer than
three looks in the quarter, not none. It writes `blind.csv` and `BLIND.md`. Cloud cover is given for a whole scene,
not per square, so the camera side is approximate in both directions.

### Events in the dark

```bash
gapwatch exposure --events gapwatch/local/events.csv --from-year 2022 --to-year 2024 \
    --local gapwatch/local --out gapwatch/local/exposure
```

`exposure` takes a file kept on this machine that lists events, each with a date and a
place. One example is the Georeferenced Event Dataset of the Uppsala Conflict Data Program
(UCDP), a public record of conflict events, with the columns `date_start`, `latitude`,
`longitude`, `best`, `where_prec`. For each country and year it counts how many events,
and how many deaths, fell in a square that got fewer radar looks than the ledger's minimum
in the event's own quarter. Events with a vague location are counted and left out. The
events file must sit in `local/`. Only `exposure.csv`, `totals.csv`, `meta.json` and
`EXPOSURE.md` are written, with no event or place in them. A plain `weight` column is read
too: `scripts/city_quarters.py` turns Natural Earth's public list of populated places into
city-quarters weighted by population. That is how `ledger/people/` counts city-dwellers in
the dark.


## Reusable parts

Each module works on its own and takes its network access as an input, so other projects
in this repository can import it (`pip install -e ./gapwatch`) instead of copying it.

| Module | What it does |
|---|---|
| `gapwatch.catalogue` | Search Sentinel-1 scenes in Microsoft Planetary Computer or NASA ASF for any outline and dates, with retries. |
| `gapwatch.boundaries` | Natural Earth country outlines, cached in a local folder. |
| `gapwatch.coverage` | Count passes over grid cells or points from scene outlines, with a swath-edge margin. |
| `gapwatch.ledger` | Build a country-by-quarter coverage table; quarter helpers. |
| `gapwatch.exposure` | Count dated, located items (any CSV of date, latitude, longitude, weight) that fell where the sensor was dark, by country and year. Counts only. `--minimum 1` asks for places with no pass at all. |
| `gapwatch.weigh` | Read ledger tables and average any column over any quarters, by country or weighted by land area. |
| `gapwatch.plans` | Read ESA's published Sentinel-1 acquisition plans (KML), combine overlapping files, and count planned passes per country on the ledger's grid; `gapwatch plan --check` sets them beside the archive. See `ledger/plans/`. |
| `gapwatch.chart` | One-page SVG of a share by quarter. |

A "swath" is the strip of ground one satellite pass covers. ESA is the European Space
Agency. KML is a common map file format.

Parts that are not about radar coverage (quarters and seasons, grid squares, outlines,
downloading, S3 listing, reading gridded files, event CSVs, ledger writing, safety checks
and statistics) now live in the shared package [`common/`](../common/) (`hcommon`), which
gapwatch and [`climate_extremism/`](../climate_extremism/) both import.

## Safety

- Country level only. The report holds country codes, counts, shares, flags and
  provenance (where each number came from). It refuses to write anything named like a
  shape or a coordinate.
- Country outlines (Natural Earth, public) are cached in the `local/` folder, which git
  ignores, and are never committed.
- Satellite acquisition plans are public, and these counts say only where free satellites
  did not look, not what happened there. They locate no person, village, camp or facility.

## Provenance

Every row of the report records, for each source and window, the catalogue, the search
(minus its search box) and how many items came back. The stake records its source. Counts
are **confirmed** for the catalogue named. Why a gap exists is not part of the report.

## Limits (honest)

- The monthly `run` reads one catalogue. If Planetary Computer is missing scenes that ESA
  holds, it will call a covered area dark. The ledgers were counted in NASA's ASF copy too,
  and the two agree closely (`ledger/README.md`, `ledger/world/README.md`).
- Country-wide shares hide smaller gaps. A dark strip covering 15% of a large country
  raises no flag. Lower `--cell` and the thresholds for a closer look.
- Cloud is judged per Sentinel-2 tile (about 110 km across), not per square. So a tile at
  29% cloud counts as a clear look at every square it covers, including the cloudy ones.
  Camera coverage is overstated, most of all in the rainy season.
- A look is not a usable image. Radar viewing angles, haze under the cloud limit, and snow
  are not checked.
- The INFORM score measures how severe a humanitarian crisis is, not how much satellites
  matter for it. It is a reasonable default, not a law.
- Coverage is not evidence. The tool shows where we are blind, never what happened.

## Design notes

The shape of the report borrows from company-research products such as WireScreen
(`research/2026-12-16-wirescreen-teardown.md`): one profile per area, flags with written
reasons instead of unexplained scores, a source on every number, a watchlist, and changes
since the last run.

Choices made without asking, and why:

| Choice | Default | Why |
|---|---|---|
| Watchlist | INFORM Severity June 2026, High and Very High | Public, maintained by the EU JRC, covers conflict and disaster |
| Window | 90 days | About seven 12-day Sentinel-1 repeat cycles, so one missed pass does not flag a country |
| Minimum | 1 look per 30 days | Below that, "before and after" stops working for most uses |
| Dark threshold | 25% of the country | Sudan was 83% dark in 2023; Chad, at 46%, should also flag |
| Optical | Sentinel-2 under 30% cloud | Usable for most mapping; stricter limits would flag the tropics all the time |
| Baselines | same weeks, 1 and 2 years earlier | Seasonal cloud and acquisition plans repeat by season |

(JRC is the European Commission's Joint Research Centre, which runs INFORM.)
