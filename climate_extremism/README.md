# Climate and extremism: is the measuring stick broken where armed groups rule?

Many studies say drought helps armed groups grow. Most of them measure drought with
satellite rainfall records. This project checks whether those records still work in
places armed groups control, before anyone uses them to argue about causes.

Why they might not: satellite rainfall records are partly corrected with rain gauges
(simple instruments on the ground), and gauges need people to read them and send the
numbers in. So the project asks a measurement question first: **after armed groups take
hold of an area, do two independent open rainfall records agree less about how wet each
season was, and do the open gauge records thin out?**

A second part, with its own tests written in advance
([PREREGISTRATION_events.md](PREREGISTRATION_events.md)), adds conflict-event data from
the Uppsala Conflict Data Program (UCDP) and a third rainfall record, CHIRPS (Climate
Hazards Group InfraRed Precipitation with Station data). It asks two more questions: are
events recorded less well in dry seasons, and does the choice of rainfall record change
what a climate-and-conflict study finds?

It does not test whether climate causes extremism. Researchers disagree on that
(see [research/literature.md](research/literature.md)), and the event data a causal test
would need cannot be reached from this setup.

## Design (pre-registered)

"Pre-registered" means the tests were written down and committed in
[PREREGISTRATION.md](PREREGISTRATION.md) before any rainfall or gauge value was read, so
the results could not shape the tests.

- Five pairs of areas, each a group of first-level regions (the level just below a
  country, like a state or province). Each pair has an area where an armed group took
  hold in a given year, and a nearby area with a similar rainy season where none did
  (Lake Chad 2009, central and northern Mali 2012, the Liptako border 2015, southern
  Somalia 2007, the Euphrates and Tigris valleys 2014).
- Three measures:
  - **D**: how far apart the two records' season totals are, after putting both on the
    same scale, averaged over the area's 0.25 degree grid cells (small squares on a
    map grid).
  - **F**: the share of cells where one record calls a season dry and the other does not.
  - **G**: days of rain-gauge data in the open GHCN-Daily archive (Global Historical
    Climatology Network, daily).
- For each measure: how much the gap between the treated area and its control changed
  after the onset year, compared with before. This is called "difference in
  differences". The uncertainty range comes from a bootstrap (re-running the calculation
  many times on resampled data).

## Results

**All three tests failed: the two rainfall records did not drift apart after armed groups
took hold.** Disagreement D averages about 0.68 in the five areas, and its mean change was
zero. The test could catch a big change but not a small one: it would have passed about 9
times in 10 if D had risen by 0.15, and about 6 times in 10 for a rise of 0.10
(`climex detectable`, [results/detectable.json](results/detectable.json)). Both records
lean on rain gauges, so the test also cannot see them getting worse together. Run again on 26 December 2026 with a third record, CHIRPS v3, against each of the two, the test gave the same answer: no sign of drift.

Open rain-gauge days in central and northern Mali fell from about 165 a season to about 38,
starting in the onset year, 2012. Five of the area's six stations went silent. The rest of
Mali's stations did not. A second collection, the one behind CHIRPS v3, shows the same drop: from 7 gauges in 2011 to 2 in 2012. NOAA's other daily archive, GSOD, shows it too, but that is where nearly all of these GHCN-Daily readings come from, so it is not a separate check. The fall along the Euphrates and Tigris came in 2006,
eight years before the Islamic State took hold, so it is not evidence about that group.

See [results/tests.md](results/tests.md). Numbers for each area and season are in
[results/area_years.csv](results/area_years.csv). Sources and file sizes are in
[results/provenance.json](results/provenance.json). No coordinates or cell values are
published.

## Results, part 2

See [results/events/tests.md](results/events/tests.md).

- There was no sign that UCDP's events were located or sourced any worse in dry seasons.
  (Most events before 2013 have no source count, so the sourcing test says little about
  those years.)
- The pre-registered test of rainfall records passed: the answer changed with the record
  in all five areas. But a validation pass on Dec 17 found that this rests partly on
  uncertainty ranges that were too narrow.
- With season-years resampled too (a check not planned in advance), only the Euphrates
  and Tigris area shows a clear link, and there the record decides it: PERSIANN and
  CHIRPS find more fighting in drier seasons, CMORPH finds none.
- That link survived three tougher checks fixed in advance (Amendment 1: whole one-degree
  blocks of cells resampled, previous season's rain, event counts).
- It then failed a placebo fixed in advance (Amendment 2). A placebo is a test that
  should find nothing if the effect is real. Here, next season's rain showed the same
  link, so it is not an effect of rain on fighting.
- One decisive retest fixed in advance (Amendment 3: this, last and next season's rain
  together, plus a separate trend for every cell) then found no link in any record. So
  the link is **retired**. It came from slow cell-by-cell rainfall trends lining up with
  where fighting was recorded.

The study now reports no rain-fighting link that survives in any of the five areas. That
is not proof of no link: the ranges are wide enough to hide an effect of the size other
studies report on average ([research/claim_origins.md](research/claim_origins.md)). What
still stands is that the choice of rainfall record changes what a simple study finds.

## Results, part 3

See [results/gdelt/tests.md](results/gdelt/tests.md). The tests were pre-registered in
[PREREGISTRATION_gdelt.md](PREREGISTRATION_gdelt.md) before any GDELT event was read.
GDELT (Global Database of Events, Language, and Tone) is an automated record that
software codes from news reports.

- GDELT follows UCDP month to month in three of the five areas (Lake Chad, Liptako,
  Euphrates and Tigris) and not at all in southern Somalia, so the tracking test failed
  (4 of 5 needed).
- In Mali, GDELT piles events onto one place far more than UCDP does.
- With the decisive model from Amendment 3, GDELT shows no rain link in any area either:
  0 of 45 uncertainty ranges exclude zero. These ranges are cautious, so chance alone
  would give about 1 or 2.

Neither event record shows a season-to-season rain-fighting link here. Together they rule
out a large one, not a small one.

`python scripts/validate.py` downloads a sample of every input again from the original
publishers and checks the committed results against it (see RETRO.md, Dec 17).

## Data (all open, all fetched from the original publishers' open buckets)

- PERSIANN-CDR daily (Precipitation Estimation from Remotely Sensed Information using
  Artificial Neural Networks, Climate Data Record), from the US National Oceanic and
  Atmospheric Administration (NOAA) (AWS bucket `noaa-cdr-precip-persiann-pds`).
- CMORPH-CDR daily 0.25 degree (the Climate Prediction Center's morphing method, Climate
  Data Record), NOAA (`noaa-cdr-precip-cmorph-pds`).
- GHCN-Daily station records, NOAA's National Centers for Environmental Information
  (NCEI) (`noaa-ghcn-pds`).
- Natural Earth admin-1 outlines, the borders of first-level regions (public domain).
- UCDP Georeferenced Event Dataset 26.1 (ucdp.uu.se, CC BY 4.0, as stated on UCDP's
  download page).
- CHIRPS v3.0 monthly (Climate Hazards Center, UC Santa Barbara).
- GDELT 1.0 Event Database, daily exports (the GDELT Project, https://www.gdeltproject.org/;
  "available for unlimited and unrestricted use", citing the GDELT Project with a link).

## Running it

```
pip install -e ../common -e ".[test]"
climex rain            # about 17 GB of daily files, summed by month into local/ (git-ignored)
climex run             # gauges, measures, tests; writes results/
python scripts/rain_file_list.py         # list every rainfall file with its size and fingerprint
python scripts/third_record.py           # part 1's main test with CHIRPS in place of each record
python scripts/gauges_other_archives.py  # Mali's gauges in GSOD and in the collection behind CHIRPS
climex detectable      # how big a change the main test could have seen (no download needed)
climex events          # part 2: UCDP events and CHIRPS; writes results/events/
                       #   (--question4-only reruns just Question 4, with no rainfall download)
python scripts/fetch_gdelt.py   # part 3: GDELT daily files, filtered, into local/gdelt/
climex gdelt           # part 3: GDELT against UCDP; writes results/gdelt/
pytest
```

Shared pieces (time periods, grids, regions, S3 listing, gridded file reading, safety
checks, ledger writing, statistics) live in [../common](../common) and are used by
gapwatch too.
