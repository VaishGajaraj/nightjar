# Free radar coverage ledger, 2019 to Q3 2026

This ledger records, for each crisis country and each quarter (three-month period), how
much of the country Europe's free Sentinel-1 radar satellites photographed. Radar works
through cloud and at night, so where it stops, the only free all-weather record stops too.
A square of ground counts as "dark" in a quarter when it got fewer than 3 radar passes.

Built on 16 December 2026 with `gapwatch ledger` over the 36 countries on the watchlist
(the INFORM Severity Index, a public rating of humanitarian crises, June 2026, High or Very
High). One archive: Microsoft Planetary Computer's list of Sentinel-1 GRD scenes (GRD,
"Ground Range Detected", is the standard processed radar image). Country level only.

## What it shows

Seven dark spells (runs of quarters with at least 25% of a country's squares below 3
radar passes):

| Country | Spell | Worst share dark | Reading |
|---|---|---|---|
| Sudan | 2022 Q1 to 2025 Q1 | 91% | The known gap. 82 to 85% dark after the first quarter. Median cell got 0 passes for 13 quarters. 92% weighed by land (19 Dec 2026). |
| Chad | 2022 Q1 to 2025 Q1 | 82% | 46 to 47% dark every quarter from 2022 Q2 to 2025 Q1. |
| Libya | 2022 Q1 to 2025 Q1 | 72% | The south. Median cell got 0 passes. |
| South Sudan | 2022 Q1 to 2025 Q1 | 40% | About 30% dark throughout. |
| Colombia | 2022 Q1 to 2024 Q2 | 59% | About 30% dark, then 14% until 2025 Q1. The east. |
| Central African Republic | 2022 Q1 only | 68% | Then about 20% dark until 2025 Q1, under the threshold. |
| Eritrea | 2019 Q1 only | 33% | Early in the catalogue; likely a plan change, not checked. |

Every long spell starts in 2022 Q1, the first quarter after the Sentinel-1B satellite
failed on 23 December 2021. Four of the five end with 2025 Q1; Colombia's ends earlier, in
2024 Q2. Data from the next satellite, Sentinel-1C, opened on 26 March 2025, and by the
following quarter all of them were under the 25% line.

In 2022 Q1 some countries were much darker than in the quarters after it: Chad, the Central
African Republic and Colombia here, and 15 of the 38 countries in both ledgers where the
gap showed at all. 17 of the 38 did not change and 6 were lighter. (An earlier version said
"nearly everywhere".) The likely reason is that the European Space Agency (ESA) was still
reworking the plan of the one satellite left, Sentinel-1A. ESA's weekly status reports say
a review was "on-going" in January and March 2022, to "fill some gaps" left by Sentinel-1B
"to some extent", and by early May that the plan was still being adjusted
([report 389](https://sentinels.copernicus.eu/documents/247904/4742744/Sentinel-1-Mission_Status_Report_389-Period-11-17_Jan_2022.pdf),
[report 403](https://sentinels.copernicus.eu/documents/247904/4742744/Sentinel-1-Mission_Status_Report_403-Period-26_Apr-2_May_2022.pdf)).
They name no countries. [likely]

## Spot checks in a second archive (NASA's ASF, every product type, raw included)

NASA's Alaska Satellite Facility (ASF) keeps its own copy of the Sentinel-1 archive.

- Sabha, southern Libya: 0 products from 2022 to 2024. Confirmed.
- Puerto Carreño, eastern Colombia: 0 products in 2022 and 2023. Coverage returned on 15
  August 2024 (Sentinel-1A, path 25). Confirmed. Mitú and Inírida, also in the east, had 0
  Planetary Computer images in 2023. Bogotá, Cúcuta and Leticia kept coverage.
- Khartoum, Wad Madani, El Obeid (Sudan): 0 in 2023 to 2024; see `../../RETRO.md`.

## Both archives, every quarter (16 December 2026)

The quarterly job counted all 36 countries in both Planetary Computer and NASA's ASF
(Actions run 49734474119, about 1 hour 45 minutes). Of 1,116 country-quarters, one
disagrees by more than 10 points: Eritrea in 2023 Q4 (16% dark in Planetary Computer, 0%
in ASF). Both archives give the same seven spells, with the same dates. The worst shares
differ by at most 10 points (South Sudan 40% against 30%). [confirmed] The table was read
back from the job's log and saved on 26 December 2026: `second_archive/crisis.csv`. The spells
were worked out again from it and are the same.

**Fewer than 3 passes, not none.** The copies agree on the line used here. On squares with
*no* pass at all they part in one quarter, 2025 Q1: Libya 36% in Microsoft's copy and 70% in
NASA's, Sudan 67% and 82%, Chad 36% and 46%. In Microsoft's copy, Sentinel-1C's first scenes
over Sudan are from 28 and 30 March 2025, just after its data opened. NASA's copy likely starts
later. [likely] So don't quote a "no image at all" share for 2025 Q1.

## How to read it

- `ledger.csv`: one row per country and finished quarter: grid squares (0.25 degrees,
  about 28 km), median separate passes per square, share of squares below the minimum,
  share with none, number of passes, satellites. The `passes` and `platforms` columns in the
  committed file count the whole rectangle searched around a country, neighbours included,
  so they run high (Sudan 2026 Q3: 167, of which 140 touched Sudan). Don't quote them as a
  country's passes. Runs after 23 December 2026 count only passes that touch the country.
  The shares and medians were never affected.
- `spells.csv`: the runs above.
- `provenance.json`: every catalogue search, without its search box.

## Limits

- The country shares are confirmed in a second archive for these 36 countries (above).
  For the rest of the world (`world/`) NASA's copy gives 25% to 28% of the land dark against 21% to
  25% here, because it leaves out the sea-ice mode; North Korea is in one archive only.
- The list is 36 crisis countries, so the edges of a gap stop at the list. The rest of the
  world is now in `world/`. The gap ran across about 20 countries and nearly a quarter of
  the world's land outside Antarctica, and eastern Colombia's piece continues into
  Venezuela, Guyana, Bolivia and Paraguay.
- A country share hides where inside the country the gap was. City spot checks are the
  only finer view here.
