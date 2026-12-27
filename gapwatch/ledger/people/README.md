# People in the dark, 2021 to 2025

From 2022 to early 2025, Europe's free Sentinel-1 radar satellites stopped photographing
large parts of the world (`../world/`). Radar sees through cloud and at night, so it is the
only free picture record that works in any weather. This page counts how many people lived
in the places the free radar stopped looking at. A place is "dark" in a quarter
(three-month period) when it got fewer than three radar passes.

## Everyone, from the EU's population grids (19 December 2026)

**From 2022 to 2024, 4.5% to 4.9% of the world's people lived where free radar went dark:
352 million to 383 million people in an average quarter. In the first quarter of 2025 it was
still 3.9% (308 million); by the second half of 2025 it was 0.5%, most of it in China.**
[confirmed for this archive]

This replaces the city count below as the headline. That count rests on Natural Earth's
list of populated places, whose own description says its populations are old, of mixed
dates and meant to size map labels. This one counts people in every country on a
population grid: the Global Human Settlement Layer (GHSL) population grid from the European
Commission's Joint Research Centre (GHS-POP R2023A, 30 arc-seconds, about 1 km squares, CC
BY 4.0). Its people were added up into 0.25 degree squares (about 28 km across).

The grid gives people every five years, scaled to match the UN World Population Prospects
2022. The 2025 figures are a projection from those. Years between 2020 and 2025 are a
straight line between the two for each square, which is this repository's step, not
GHSL's. Each square is judged at its population-weighted centre (the middle of where its
people live), with the same rule as the city count: dark when it got fewer than three
Sentinel-1 passes in a quarter (Microsoft Planetary Computer).

| Year | People counted, average quarter | People dark, average quarter | Share dark |
|---|---|---|---|
| 2022 | 7.81 billion | 383 million | 4.9% |
| 2023 | 7.88 billion | 352 million | 4.5% |
| 2024 | 7.95 billion | 370 million | 4.7% |
| 2025 | 8.01 billion | 121 million | 1.5% |

The 2025 row averages a dark first quarter with three mostly covered ones, so it is split
by quarter here (`ghsl_2025_quarters.csv`, each quarter counted on its own):

| Quarter | People dark | Share dark | Largest number |
|---|---|---|---|
| 2025 Q1 | 308 million | 3.9% | China, 84 million (5.9%) |
| 2025 Q2 | 100 million | 1.2% | China, 77 million (5.4%) |
| 2025 Q3 | 38 million | 0.5% | China, 33 million (2.3%) |
| 2025 Q4 | 38 million | 0.5% | China, 31 million (2.2%) |

The four quarters average to the 2025 row exactly (121 million).
[confirmed for this archive] In the second half of 2025, China held more than four fifths of the people still
in the dark.

The share is lower than the 6 to 7% of listed city-dwellers below, and the number is more
than twice as large. The city list held 2.3 billion people, the grid about 7.9 billion.
[confirmed for this archive] Why the share differs is not tested here: the city list is a
different mix of places, not only a smaller one. The largest numbers in 2023, by country
(people dark in an average quarter, and share of the country's people):

- **China:** 79 million, 5.6%. It is the largest number in every year and every quarter of
  2025. Over 2025 it averaged 56 million (4.0%), more than three times any other country,
  after Sentinel-1C restored coverage elsewhere.
- **Russia:** 55 million, 38%.
- **Brazil:** 51 million, 24%.
- **Sudan:** 35 million, 74%.
- **Angola:** 32 million, 90%.
- **North Korea:** 15 million, 58%.
- **Zimbabwe:** 14 million, 85%.

Limits of this count:

- GHSL places people where census and UN estimates put them. It follows no movement of
  people after its 2022 UN baseline, including Sudan's war from April 2023, so Sudan's
  figure is where its people lived before the war moved them.
- About 2% of the grid's people (174 million in 2022) sit in squares whose weighted centre
  falls outside the coarse country outlines used to assign countries (coasts, islands, and
  some small countries the outlines miss). They are not counted.
- One archive only. The city count below was checked in NASA's archive too and agreed.
- The EU's site and download server could not be opened on 23 or 26 December 2026, so the count has not been run again
  with the EU's map since 19 December. A second map stands in for it (next).

**A second population map gives the same answer (23 December 2026).** Kontur's free map
(June 2022, 7.67 billion people in hexagons a few km across, from the UN's Humanitarian Data
Exchange) was laid over all 195,932 Sentinel-1 scenes of 2023, with each hexagon judged at
its own centre and new code written for the check. It gives 4.5% of people dark in an
average quarter of 2023, or 344 million, against 4.5% and 352 million here.
[confirmed for this archive]

**All of 2022 to 2025, counted again on the second map (26 December 2026).** Every scene of every quarter was
searched again, worldwide, and Kontur's people were laid over it (`second_map.csv`, `scripts/world_recount.py`). Here each
person is judged at the centre of their map square. [confirmed for this archive]

| Year | World, EU's map | World, Kontur's map | China, EU's map | China, Kontur's map |
|---|---|---|---|---|
| 2022 | 383 million, 4.9% | 382 million, 5.0% | 70 million | 71 million |
| 2023 | 352 million, 4.5% | 346 million, 4.5% | 79 million | 79 million |
| 2024 | 370 million, 4.7% | 359 million, 4.7% | 96 million | 97 million |
| 2025 | 121 million, 1.5% | 119 million, 1.6% | 56 million | 57 million |

China has the largest number on both maps in every year. North Korea reads 48%, 55%, 34% on Kontur's map in 2022, 2023 and 2024,
against 48%, 58%, 40% here.

Files: `ghsl_global.csv` (per year), `ghsl_countries.csv` (per country and year: squares,
people per quarter, people dark per quarter, share), and `ghsl_2025_quarters.csv` and
`ghsl_2025_quarter_countries.csv` (2025 by quarter). Made with
`scripts/ghsl_cells.py local/ghsl 2022,2023,2024,2025`, then `gapwatch exposure --events
local/ghsl/quarters.csv --from-year 2022 --to-year 2025 --at point --part N/6` and
`gapwatch exposure-merge`. The 2025 quarters ran the same way on one events file per
quarter (19 December 2026, with the grid's first and last columns wrapped around the globe;
before that fix, two squares of about 19 people beyond 180 degrees were left out of the
yearly run). Country and year totals only: no square's position is published.

The last step, laying out these four tables, was not saved as code at the time. It was written on 26 December 2026
(`scripts/ghsl_tables.py`) from the tables themselves. `ghsl_tables.py check` adds the country rows up again: they match the world rows to
within 3 people in every year and exactly in every quarter of 2025, and the four quarters of 2025 match the year in all 175 countries. That
shows the tables agree with each other. It does not show that the count was right, because the EU's server is still down and the
map could not be read again.

## Listed city-dwellers (Natural Earth), 2021 to 2023

Built on 16 December 2026 with `gapwatch exposure`, run on Natural Earth's public list of
7,342 populated places, each weighted by its population and counted once a quarter. A city
counts as dark in a quarter when the 0.25 degree square around its centre got fewer than
three Sentinel-1 passes. Counted in Microsoft Planetary Computer, and checked in NASA's
archive (ASF, the Alaska Satellite Facility) for all 175 countries (see "The second
archive" below). Country and year totals only: no city's position is published.

## What it shows

**In 2022 and 2023, about 6 to 7% of the world's listed city-dwellers lived where free
radar went dark: about 140 to 160 million people in an average quarter, against under
1% (5 million) in 2021.** [confirmed for this archive] Those figures judge each city at
its own position (below). The table that follows judges it by the centre of its grid
square, which reads about half a point higher.

| Year | Share of city population dark | People dark, average quarter | Countries with any |
|---|---|---|---|
| 2021 | 0.2% | 5 million | 11 |
| 2022 | 7.3% | 167 million | 40 |
| 2023 | 6.5% | 147 million | 39 |

About 9 million of the 2022 figure is Chicago, counted dark all year because the centre of
its grid square is in Lake Michigan. It was not dark in 2023 (see "The second archive"
below). [confirmed] Judged at each city's own position, the figures are 6.9% (156 million)
in 2022 and 6.2% (141 million) in 2023; see "Judged at each city's own position" below.

That is far less than the share of land that went dark (nearly a quarter, `../world/`),
because the hole lay mostly over desert, steppe and Siberia. But where it covered cities,
it covered whole ones. In 2023, by share of each country's listed city population:

- **Zimbabwe:** 98% dark.
- **Angola:** 97%.
- **Mongolia:** 96%.
- **Sudan:** 89%, about 10 million people.
- **North Korea:** 67%.
- **Kazakhstan:** 50%.
- **Zambia:** 49%.
- **Russia:** 42%, about 34 million people, the largest number anywhere.
- **Brazil:** 25%, about 31 million people.

Single cities checked directly (the square around the centre, Sentinel-1 passes in each
quarter of 2023): Rio de Janeiro 0, 0, 0, 0; Pyongyang 0, 0, 0, 0; Luanda 0, 0, 0, 0;
Harare 0, 0, 0, 0; Novosibirsk 0, 0, 0, 0. For contrast, São Paulo 21, 22, 18, 15; Los
Angeles 14, 16, 18, 20; Shanghai 8, 7, 7, 8. [confirmed for this archive] Rio's area had 7
or 8 passes a quarter in 2021, 2 in each of the first two quarters of 2022, and then none until October
2024: no pass at all from 14 April 2022 to 10 October 2024, two and a half years. Pyongyang got none from
12 December 2021 to 23 July 2025. [confirmed for this archive; in NASA's copy too, to the end of 2023]
Counts per quarter are in `city_passes.csv`. (Corrected 26 December 2026: this said 13 to 16 passes a quarter for Rio in
2021, "back in 2024", and 22, 24, 17 and 20 for Los Angeles.)

The big disasters of those years were not in the hole. The quarters of the Turkey and Syria
earthquakes (2023 Q1), Pakistan's floods (2022 Q3), Morocco's earthquake (2023 Q3) and
Afghanistan's (2023 Q4) were all about 0% dark at country level. Derna, hit by Libya's
floods in September 2023, had about 30 scenes a quarter that year while most of Libya's
south was dark. [confirmed for this archive] So the gap mostly missed the places that made
the news. Whether that was luck or emergency ordering (the Copernicus emergency service can
ask for extra pictures over a disaster) is not something the archive says. [unverified]

## The second archive (NASA's ASF), 16 December 2026

The same cities, the same squares and the same three-pass rule, searched in NASA's copy of
the Sentinel-1 archive. Every city-quarter was counted in both, for all 175 countries (2.3
billion listed people a quarter):

| Year | Planetary Computer | NASA ASF |
|---|---|---|
| 2021 | 0.23% (5.1 million) | 0.10% (2.4 million) |
| 2022 | 7.3% (167 million) | 6.6% (149 million) |
| 2023 | 6.5% (147 million) | 6.0% (137 million) |

**The two archives agree that about 7% of listed city-dwellers lost free radar in 2022
and 2023, against almost none in 2021.** [confirmed in two archives] In 164 of the 175
countries the two shares are within one point, in each of the two years. Kazakhstan reads
55% and 51% in 2022, 50% and 48% in 2023. The worst-hit countries read the same in both:
Zimbabwe 98% in 2023 in each, Angola 97%, Mongolia 96% and 95%, Sudan 89% and 87%, North
Korea 67% and 66%, Russia 42% and 43%, Brazil 25% and 24%. [confirmed in two archives]

Where they differ by more than five points, NASA's archive is the less dark one: Venezuela
(30% against 17% in 2022, 24% against 16% in 2023), Argentina (29% against 21% in 2022),
South Sudan (47% against 41% in 2022) and the United States (4.2% against 0.9% in 2022,
2.6% against 0.8% in 2023). Antarctica's few research stations also differ, but they hold
about 500 people.

**The United States gap is one city whose square's centre is in a lake.** [confirmed]
Chicago (about 9 million in Natural Earth's metro figure) is dark in all four quarters of
2022 in Microsoft's copy. Zero passes cover the centre of its 0.25 degree square, which
lies in Lake Michigan, where the radar does not image. The same year, 29 passes cover the
city itself in Microsoft's copy. NASA draws each picture's outline with just four corners,
and those outlines reach across the water, so its count for the same square is 6 to 8
passes a quarter in 2022 in the standard land mode. Rerunning the US count reproduces the
ledger exactly (51 dark city-quarters), and the other dark US places are small Midwest and
Northwest towns. So in Microsoft's count about 9 million of the US's 10 million dark in
2022 are an artefact of where the square's centre falls, not a gap in coverage. Any
coastal city can have the same problem. The recount below judges each city at its own
position.

**The difference is how each archive draws a scene's outline at the edge of a swath,
not missing scenes.** [confirmed] (A swath is the strip of ground one satellite pass
covers.) Every 2022 pass over five cities was listed in both archives
(`scripts/city_check.py --passes`). Caracas has the same 53 passes in each. Valencia,
Maracay, Córdoba and Rosario each gain exactly one orbit track in NASA's copy, every 12
days (27, 22, 25 and 12 extra passes). Microsoft's copy holds those same scenes, but its
outlines, traced from the image with 20 to 26 corners, stop 3 to 15 km short of the city's
square. NASA's four-corner outlines reach it. Reading the radar image itself (Microsoft's
terrain-corrected copy of the same scenes) at the centre of each city's square on four
dates per city settles which is right, and the answer differs by city:

- **Valencia and Maracay:** the image has data at the centre on every date checked, so
  Microsoft's outline is too tight there and NASA's count is right.
- **Córdoba and Rosario:** the image has no data at the centre on any date checked, so
  NASA's outline is too wide there and Microsoft's count is right.

So a square within about 15 km of a swath's edge can be counted either way, and neither
archive's outlines are right everywhere. This moves single cities, not the headline: the
two archives still agree within a point for 164 of 175 countries.

South Sudan's gap has the same cause. [confirmed] Its 2022 difference is one town,
Gogrial: five South Sudanese towns are dark in Microsoft's copy and four in NASA's. NASA's
copy gives Gogrial one orbit track every 12 days (29 passes in 2022). Microsoft's copy
holds those scenes, but none of them reaches the centre of Gogrial's square, and the image
has no data there on any of four dates checked (January, April, July and October 2022). So
NASA's outline is too wide there, as at Córdoba and Rosario, and Microsoft's count is
right.

Kazakhstan's search, refused once with an HTTP 400 error, went through when redone. The
refusal did not come back, so its cause is not known. [unverified cause] The single-city
checks above now hold in NASA's archive too: no passes at all over Pyongyang, Harare,
Luanda and Novosibirsk in 2022 or 2023, and none over Rio de Janeiro in 2023 (two in each
of its first two quarters of 2022). [confirmed in two archives] Table: `second_archive.csv`
(per country and year: people per quarter, people dark in each archive, share in each).

## Judged at each city's own position (16 December 2026)

Everything above asks whether the centre of the 0.25 degree square around a city was
imaged. That centre can fall on water the radar does not image (Chicago, above). Also, for
306 of Natural Earth's 7,342 places, the position the ledger reads differs from the map
point by more than 1 km (critique 42 in `../../docs/critique.md`). So the count was run
again asking about each city's own listed position (`gapwatch exposure --at point`), with a
range: outlines grown by 15 km (a pass counts if it comes within 15 km) and shrunk by 15 km
(the city must lie at least 15 km inside). 15 km is the most the two archives' outlines
were seen to differ.

**Judged at the city itself, 6.9% of listed city-dwellers were under the radar hole in
2022 and 6.2% in 2023 (156 and 141 million a quarter), against 7.3% and 6.5% by grid
square.** [confirmed for this archive]

| Year | By grid square | At the city | Outlines 15 km wider | Outlines 15 km narrower |
|---|---|---|---|---|
| 2021 | 0.23% | 0.23% (5 million) | 0.18% | 7.1% |
| 2022 | 7.3% | 6.9% (156 million) | 5.9% (135 million) | 17.7% (403 million) |
| 2023 | 6.5% | 6.2% (141 million) | 5.3% (121 million) | 16.7% (380 million) |

Growing the outlines moves the count by about a point. Shrinking them more than doubles
it, and even 2021 reads 7%. So many cities sit within 15 km of a swath's edge, where the
outline decides. The narrow column is an outer bound, not an estimate: it treats every
outline as 15 km too wide, while the image checks at five towns found the outlines wrong in
both directions. The count at the city is the best single figure. [likely] (Settled the
next day by reading the image: see below.)

(Rerun 19 Dec 2026, code review: the "15 km wider" search only listed outlines touching
each city's own square, so a pass stopping a few km outside it was never fetched. The
search was widened and rerun on the live archive for the 41 countries with any city dark
in the wide column. The wide counts moved only for Angola and Russia, by under 20,000
people a quarter, and the column still reads 0.18%, 5.9% and 5.3%. The other columns are
unchanged, row for row. [confirmed for this archive])

Where it moved most:

- **United States:** 4.2% to 0.5% in 2022 (Chicago).
- **Venezuela:** 30% to 18% in 2022 and 24% to 17% in 2023, close to NASA's 17% and 16%.
- **South Sudan:** 47% to 25% in 2022; Wau and Gogrial are covered at their own
  positions, though not at their squares' centres.

Botswana went the other way, 46% to 49% in 2022. Every other country moved by less than
three points. Table: `at_point.csv` (per country and year: people per quarter, people dark
by square, at the city, and with outlines grown and shrunk).

The same recount at each city's own position in NASA's archive (ASF) agrees. Across the
127 countries whose search finished, 2.98% of their city-dwellers were dark in 2022 and
2.83% in 2023, against 2.88% and 2.81% in Microsoft's copy for the same countries.
[confirmed for these 127 countries] In 2022 and 2023 only three differ by more than three
points: Botswana (46% against 49%) and the Central African Republic (7% against 10%), both
in 2022, and the handful of listed places in Antarctica, where so few people are listed
that the share swings on one place. One of the six search jobs ran out of time, so 29
countries, among them China, Russia, Indonesia, Argentina and Colombia, are not in this
check. The square-centre comparison above already covers them in both archives.

## With no image at all (17 December 2026)

Three passes a quarter is a line I chose (critique 44). The same count at each city's own
position, asking only whether a city got any pass at all in a quarter (`gapwatch exposure
--at point --minimum 1`), gives:

**5.8% of listed city-dwellers had no free radar image at all in a typical quarter of
2022 (131 million) and 5.5% in 2023 (124 million), against 6.9% and 6.2% under three
passes.** [confirmed for this archive] All 175 countries, both years, no search failed.

| Year | Under three passes | No pass at all |
|---|---|---|
| 2022 | 6.9% (156 million) | 5.8% (131 million) |
| 2023 | 6.2% (141 million) | 5.5% (124 million) |

So most of the people under the hole got nothing, not one or two images. The gap between
the two lines is mostly in Brazil (about 9 million in 2022), China (5 to 9 million), India
(3 million in 2022, all of whom had at least one pass), North Korea and Colombia. Where the
hole was deepest the two lines barely differ: Russia 36 and 36 million, Sudan 69% and 87%
of its listed city-dwellers with no image in 2022 and 2023, Angola 97% both years. Table:
`at_point_none.csv` (per country and year: people per quarter, under three passes, no
pass).

## Reading the image at the swath's edge (17 December 2026)

The range above left the city count anywhere from about 6% to 17%, depending on whether an
outline is trusted within 15 km of its edge. So the image itself was read
(`scripts/edge_image_check.py`; the design was fixed in the file and pushed before any
result was read). 150 cities were drawn at random in proportion to population (seed
20261217, the starting number that makes the draw repeatable). For each quarter where
passes within 15 km of an outline's edge could change the verdict, the city's own position
was read in Microsoft's terrain-corrected image of each such pass.

**The outlines were right: the image had data at the city on every edge pass read, and
no city-quarter changed verdict in either year.** [confirmed for these 150 cities]

| Year | Dark by outline | Dark by image | Dark if edges are not trusted | Quarters the edge decides | Edge passes inside the outline read, with data | Edge passes just outside, with data |
|---|---|---|---|---|---|---|
| 2022 | 7.0% | 7.0% | 18.5% | 73 of 600 | 555 of 555 | 17 of 17 |
| 2023 | 5.8% | 5.8% | 17.3% | 75 of 600 | 568 of 568 | 8 of 8 |

- The sample reproduces the ledger: 7.0% and 5.8% dark by outline against 6.9% and 6.2%
  for every city, and 18.5% and 17.3% with edges distrusted against 17.7% and 16.7%.
- So the narrow column above is not a real possibility for Microsoft's outlines: they are,
  if anything, a little tight. Every pass read just outside an outline (up to 5 km) had
  data too. The count at the city stands as the figure, 6 to 7%
  [likely for the whole ledger, from this sample].
- With 0 changes in 148 quarters the edge decides (138 before the 19 Dec rerun), the share
  that would flip is below about 2% of those quarters (the "rule of three", a standard
  estimate when no cases are seen), which is under a quarter of a point of the headline
  [likely].
- 28 edge passes had no terrain-corrected scene and kept the outline's verdict (404 after
  the 19 Dec rerun, which listed passes stopping outside the city too).
- This settles Microsoft's outlines, not NASA's: the earlier checks found NASA's
  four-corner outlines too wide at Córdoba, Rosario and Gogrial.

Table: `edge_image_check.csv`. Per-city rows stay in `local/edgeimg/`.

**Rerun on 19 December 2026 with a wider search (code review).** The first run searched
the archive only about 1 km around each city, so it never listed passes whose outline
stops 1 to 15 km short of it, and those were never read. The search now covers the whole
15 km band. Rerun on the same 150 cities and the live Planetary Computer archive, it found
193 such passes in 2022 and 184 in 2023. Microsoft's terrain-corrected image had no scene
reaching the city for any of them, so none of them imaged it. The edge now decides 73 and
75 quarters (was 69 and 69), and still no city-quarter changed verdict: 7.0% and 5.8% dark
by outline and by image, as before. The finding stands. [confirmed for these 150 cities]
The "no terrain-corrected scene" counts in the table are now 199 and 205, almost all of
them these outside passes.

## Counting everyone, not just cities (16 December 2026)

The same count was run on the High Resolution Settlement Layer (HRSL) from Meta and
CIESIN (Columbia University's Center for International Earth Science Information Network),
a map of where people live at about 30 m detail (CC BY 4.0). It was added up into 0.25
degree squares: about 117,000 populated squares, 5.7 billion people. The map leaves out
about two dozen countries, many of them the ones this work is about: Sudan, Russia, China,
Iran, North Korea, Ukraine, Myanmar, Venezuela, Afghanistan, Syria, Yemen and Somalia, plus
Australia, Canada, Cuba and Morocco. Countries where the map holds less than 60% of
Natural Earth's population estimate are left out of `gridded_countries.csv`. 142 countries
and 5.4 billion people remain.

**In the 142 countries the map covers, 189 million people in an average quarter of
2022 and 150 million in 2023 lived where free radar went dark (3.5% and 2.8%), against
2 million in 2021.** [confirmed for this archive] That is about 2.2 times the number of
listed city-dwellers under the hole in the same countries (86 and 67 million), as expected
once villages are counted. But it is a smaller share, because the listed cities were hit
harder than the countryside around them.

Adding the city-dwellers under the hole in the countries the map leaves out (about 80
million in each year, half of them in Russia and a quarter in China) gives **at least
230 million people a quarter in 2023, and 270 million in 2022**. [confirmed for one archive]
It is a floor (the true number can only be higher): in Sudan, Russia and the rest, only
city-dwellers are counted.

Judging those left-out city-dwellers at each city's own position (`at_point.csv`) instead
of by grid square changes little: 78.4 million in 2022 and 78.5 million in 2023 instead of
80.6 and 80.4, giving about 267 and 229 million. [confirmed for one archive] The
settlement squares were judged at their centres, and a coastal square's centre can sit on
water as Chicago's did. Recounted with each square judged at its population-weighted
centre (17 December 2026, `gridded_weighted_global.csv` and
`gridded_weighted_countries.csv`), the 142 countries' dark count barely moves: **186
million people a quarter in 2022 and 150 million in 2023 (3.4% and 2.7%), against 189
and 150 million by square centre; no country moves by more than 3 points.**
[confirmed for this archive] The total in those countries reads 5.53 billion instead of 5.43, because
a border square now goes to the country holding most of its people. With the left-out
city-dwellers at their own positions, the floor is **at least 228 million people
a quarter in 2023 and 265 million in 2022**. [confirmed for one archive]

The two counts differ most where people live outside the listed towns: Namibia 71% of
people dark against 37% of city-dwellers, Saudi Arabia 14% against 3%, Paraguay 16%
against 8%. It goes the other way in South Sudan, 20% against 44%, where the dark squares
held the towns but not most villages.

Files: `gridded_countries.csv` (per country and year: squares, people per quarter, people
dark per quarter, share) and `gridded_global.csv` (the totals, the city share in the same
countries, and the city-dwellers dark in the countries left out). The weighted-centre
versions are `gridded_weighted_countries.csv` and `gridded_weighted_global.csv` (made with
`population_cells.py --weighted` and `gapwatch exposure --at point`; their floor column
adds the left-out city-dwellers at their own positions). Made with
`scripts/population_cells.py local/pop 2021,2022,2023`, then `gapwatch exposure --part
N/6` on `local/pop/quarters.csv`. HRSL places people using settlement outlines from 2015
to 2020 pictures and census totals of different years, so treat the totals as an order of
magnitude.

## How it was made

1. `python scripts/city_quarters.py local/cities/ne_places.geojson local/cities/part0.csv 2021,2022,2023 0 6`
   (run for parts 0 to 5) writes one row per city per quarter into the `local/` folder,
   which git ignores.
2. `gapwatch exposure --events local/cities/part0.csv --from-year 2021 --to-year 2023 --local local --out local/cities/out0`
   for each part.
3. The six parts' country-year rows are added into `countries.csv` and `global.csv`.
   "People per quarter" is the population added over the four quarters, divided by four.

## What it does not show

- **Cities only.** Natural Earth lists cities and towns, about 2.4 billion people. The
  rural people of Darfur, Kordofan, Chad and the Sahel, where the radar hole was widest,
  are not counted, so the real number of people under the hole is higher. The gridded
  count above fixes this for 142 countries but not for Sudan, Russia and the others the
  map leaves out.
- **Populations are Natural Earth's `pop_max`,** a metro-area figure of uneven date.
  Neighbouring places in one metro area can overlap, so treat the totals as an order of
  magnitude, not a census.
- **One square per city.** A big metro area spans several squares. Only the one around its
  listed centre is checked.
- **Outlines.** Places are matched to countries with Natural Earth's coarse 1:110m
  outlines. 5,628 of 88,008 city-quarters (about 4% of the listed population, mostly small
  coastal and island places) fall outside every outline and are left out.
- **Dark is not unseen.** Camera satellites kept seeing many of these cities in clear
  weather (`../blind/`). Dark means no free radar, which matters most under cloud, at
  night and for measuring ground movement.

Critique entries 26 to 28 in `../../docs/critique.md`.
