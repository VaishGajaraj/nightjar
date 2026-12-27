# common: shared parts for every project in this repository (`hcommon`)

This folder is a small Python package, `hcommon`, that every research project here
shares. It holds the pieces more than one project needs (time periods, map grids,
downloads, safety checks, statistics), so each is written and tested once.

Each module takes its network access as an argument. So tests run offline, and the
calling code chooses how to fetch.

```
pip install -e ./common            # standard library only
pip install -e "./common[geo]"     # shapely, for outlines and grid cells
pip install -e "./common[gridded]" # numpy and h5py, for gridded climate files
pip install -e "./common[vision]"  # torch, transformers, pillow, for text in photos
```

| Module | What it does |
|---|---|
| `hcommon.periods` | Quarters, quarter keys ("2022 Q1"), and seasons that cross New Year, named by their last month's year. |
| `hcommon.grid` | Global regular grid: the cell holding a point, cell bounds and true area, cells centred in an outline. |
| `hcommon.regions` | Natural Earth country and first-level region outlines, cached; union of named regions into a study area. |
| `hcommon.http` | Download with retries (no retry on a refusal) and a cache written atomically. |
| `hcommon.s3` | List any public S3 bucket (AWS open data) by prefix, following continuation pages. |
| `hcommon.gridded` | Read a box of a global 0.25 degree netCDF4 file into an array on the shared grid, whichever way the file stores rows; average a finer monthly grid (CHIRPS) into the same cells. |
| `hcommon.imagetext` | Read the text lines in a photo (signs, street plates) with Florence-2 base, MIT licence; model libraries load only when a reader is made (`[vision]` extra). |
| `hcommon.ucdp` | Download UCDP's Georeferenced Event Dataset once and read typed rows (date, point, location precision, source count, deaths). |
| `hcommon.gdelt` | Download GDELT 1.0 daily event files, keep chosen event codes in a box, and count each event once. A folder holds one choice of codes and box; asking it for another is refused. |
| `hcommon.chirps_pentad` | Rain at given points in five-day blocks, from CHIRPS v3. |
| `hcommon.s2ndvi` | Median greenness (NDVI) in a small circle from Sentinel-2 satellite images, clear pixels only. |
| `hcommon.buildings` | Number of buildings and the ground they cover near points, from Google's Open Buildings v3. |
| `hcommon.mdtable` | Read a table out of a Markdown page, so its numbers are not copied by hand. |
| `hcommon.events` | Read any CSV of dated, located items (date, latitude, longitude, weight) and place them in areas. |
| `hcommon.fishing` | Open fishing records in a box anywhere: tracked fishing hours and boats (Global Fishing Watch), probable tracker switch-offs (Welch and others 2022), and tuna catch and fishing days reported to the commissions (FIRMS, IRD). |
| `hcommon.ledger_io` | Write tables and provenance (sources, settings, code version) atomically, refusing shapes and coordinates. |
| `hcommon.safety` | Refuse records that carry a shape or coordinate, and text that holds a coordinate pair. |
| `hcommon.compare` | Join two country-by-quarter ledgers and mark where both were dark (free radar and flight tracking, coverage and events). |
| `hcommon.stats` | Treated-minus-control gaps, difference in differences, a year-resampling bootstrap (with an option for pairs that share a comparison area), rank correlation, within-group slopes with a permutation test, two-way fixed-effect slopes with a unit bootstrap, and a within-unit permutation test of treated days against a unit's own control days. |

Words in the table: S3 is Amazon's file storage, where AWS (Amazon Web Services) hosts
free public datasets. netCDF4 is a common file format for gridded climate data. CHIRPS is
an open rainfall record (Climate Hazards Group InfraRed Precipitation with Station data).
UCDP is the Uppsala Conflict Data Program, which keeps a hand-checked record of armed
conflict events. "Atomically" means a file is either fully written or not written at
all, never left half-done. A ledger here is a table by country and quarter; "dark"
means a place and quarter that a source did not cover.

Used by [`gapwatch/`](../gapwatch/), [`climate_extremism/`](../climate_extremism/),
[`adsb_ledger/`](../adsb_ledger/), [`sudan_radar/`](../sudan_radar/),
[`geolocate/`](../geolocate/), [`ontology/`](../ontology/) and [`site/`](../site/).
Checks of this code are logged in [VALIDATION.md](VALIDATION.md).

A note for anyone adding a project: do not list `hcommon` as a dependency in a
`pyproject.toml`. It is not on PyPI (the public Python package index), and naming it
there would let pip look for a package of that name on the public index. Install it
from this folder instead.
