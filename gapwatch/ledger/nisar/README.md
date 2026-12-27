# Does NISAR see the crisis countries? (16 December 2026)

NISAR is a radar satellite that NASA and ISRO (India's space agency) launched in 2025. It
uses L-band radar, a longer wavelength than the C-band of Europe's Sentinel-1, so it sees
through more leaves and plants. NASA's archive at the Alaska Satellite Facility (ASF) has
offered its processed images free since mid-2026. This folder counts, for the 36 countries
on the crisis watchlist, how much of each country got at least three NISAR looks a quarter
(three-month period) in 2026. That is the same test the Sentinel-1 ledger uses.

## What it shows

**From July to September 2026, NISAR looked at every one of the 36 crisis countries
almost everywhere.** No country had more than 0.2% of its land below three looks.
[confirmed in the ASF catalogue]

| Quarter of 2026 | Land below three NISAR looks (36 countries, by grid cell) | Why |
|---|---|---|
| January to March | 84% | only a test subset was released (BETA products) |
| April to June | 44% | the public release (20 July) holds pictures taken from 17 June on |
| July to September | under 0.2% in every country | full public coverage, despite a two-week instrument gap |

Sentinel-1 covered the same countries fully in the same quarter (`countries.csv` puts the
two side by side). So by late 2026 the crisis countries are watched by at least two free
radars. The hole that opened in 2022 had closed in April 2025, when Sentinel-1C began
work (`../world/README.md`). NISAR adds a second, longer wavelength on top.
[confirmed for the catalogue counts]

## What it means for the Sudan work

Sentinel-1's C-band failed to pick out the villages burned in North Darfur in 2024
(`../../../sudan_radar/`). L-band is the obvious next test, because it changes less with
leaves and wet soil. The catalogue says NISAR now covers Darfur every few weeks. The test
itself needs the images, and downloading NISAR needs a free NASA Earthdata account, which
this work does not have yet.
[the coverage is confirmed; whether L-band can see a burned village in Darfur is untested]

## How it was made

- `gapwatch ledger --archive asf-nisar --from-year 2026 --to-year 2026`, run by the
  workflow's `nisar` job in six parts running at the same time (run 49867451588). It
  searches ASF for NISAR GCOV products, a standard processed NISAR image
  (`dataset=NISAR`, `processingLevel=GCOV`). It puts each image outline on the ledger's
  0.25-degree grid (squares about 28 km across) and counts looks per square per quarter.
- The last finished quarter is July to September. October to December is not counted.
- Sentinel-1 columns are from the crisis ledger (`../ledger.csv`, Planetary Computer).

## Limits

- **The pass counts are not per country (corrected 23 December 2026).** The two `passes`
  columns count every pass in the rectangle that was searched around the country, so they
  include passes that only crossed a neighbour. An earlier version of this page said "Sudan
  had 143 passes"; that is the rectangle's number and has been taken out. For Sentinel-1,
  where the search could be rerun, the rectangle around Sudan held 167 passes from July to
  September 2026 and 140 of them touched Sudan. The shares are not affected: they test each
  grid square on its own.
- These are catalogue entries. No image was downloaded or checked for quality.
- One archive only. This count uses NASA's catalogue, which can't be reached from the
  machine this work is written on, so the count runs on GitHub's machines. On 26 December
  2026 all 108 rows of `countries.csv` were compared with the log GitHub kept of that run,
  and all 108 are the same. GitHub deletes such logs after a while, so the lasting check is
  to run it again.
- A NISAR "pass" is grouped the same way as Sentinel-1's (day, satellite, track), but
  NISAR images are cut into pieces differently, so pass counts cannot be compared between
  the two satellites. Shares below three looks can.
- Three looks a quarter is a low bar. It says a place was seen, not that there are enough
  repeat pairs of images for every kind of change detection.
- NISAR's published plan is to cover land globally on a fixed schedule, so full coverage
  was expected. This checks that the archive holds it. ASF's notes list a permanent
  instrument gap from 27 July to 10 August 2026, and a reprocessing of data before 21
  October 2026 planned for 2027.
- Country outlines are Natural Earth 1:110m (simplified borders), as everywhere in the
  ledger.

## Files

- `countries.csv`: country, quarter, NISAR share below three looks and passes in the
  search rectangle, and Sentinel-1's for the same quarter. Country-quarter rows only.
