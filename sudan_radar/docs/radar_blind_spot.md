# Sudan's radar blind spot, 2022 to 2024

Radar satellites can see the ground through cloud and smoke, so free radar images are a
key tool for spotting damage in wars and floods. This note shows that Europe's free
radar satellites, Sentinel-1, took almost no images of central Sudan for the first two
years of its war.

Written 16 December 2026. Every number here comes from public archive catalogues (the
online lists of images each archive holds) and can be rerun with
`scripts/archive_gap.py` (Planetary Computer) or the ASF search API (see "How to check
it yourself"). Planetary Computer is Microsoft's free copy of the Sentinel-1 archive.
ASF, the Alaska Satellite Facility, is NASA's separate copy. No image of any place was
downloaded for this note.

## The finding in one paragraph

From early 2022 until April 2025, Europe's free Sentinel-1 radar satellites took
almost no images of central Sudan. Khartoum, Wad Madani, El Obeid and El Fasher got
**zero** standard images in 2023 and in 2024 in Microsoft's Planetary Computer copy of
the archive, and NASA's independent copy (ASF) agrees: zero for Khartoum and Wad
Madani in 2023 to 2024 across every product type, and a single standard image of El
Fasher in the first year of its siege. Over the same two years ASF holds 243 standard images of
Kyiv and 182 of Gaza. The war began on 15 April 2023, inside the gap. Sentinel-1
returned to Khartoum on 6 April 2025 in Planetary Computer (18 April in NASA's copy,
searched 16 December 2026), with the new Sentinel-1C, just before the war's second
anniversary. **Confirmed** for both archives that the gap ran from 2023 into April
2025; the earlier text gave 18 April for both, which Planetary Computer does not bear
out (rechecked 17 December 2026, `gapwatch/VALIDATION.md`). The reason Sudan was left
out is **likely** (see "Why").

## Counts

### Distinct passes per year, Planetary Computer (Sentinel-1 GRD)

A pass is one satellite flight over the place on one day; several image frames from
the same flight count once. GRD (ground range detected) is the standard Sentinel-1
image product.

| Place | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (to 16 Dec) |
|---|---|---|---|---|---|---|
| Khartoum | 28 | 1 | 0 | 0 | 22 | 30 |
| Wad Madani | 37 | 1 | 0 | 0 | 43 | 63 |
| El Obeid | 28 | 0 | 0 | 0 | 21 | 31 |
| El Fasher | 24 | 0 | 0 | 0 | 13 | 23 |
| Nyala | 52 | 21 | 30 | 25 | 53 | 55 |
| El Geneina | 27 | 21 | 28 | 27 | 41 | 27 |
| Port Sudan | 57 | 25 | 21 | 24 | 45 | 52 |

### Share of the country with no image at all, Planetary Computer

The map is split into a grid of 0.25 degree cells (about 27 km), over a box around
Sudan and over the five Darfur states. "None" means not one pass touched the cell all
year.

| Year | Satellites in orbit over Sudan | Frames | Median passes per cell | Cells with none (Sudan box) | Cells with none (Darfur) |
|---|---|---|---|---|---|
| 2019 | 1A, 1B | 3,011 | 31 | 0% | 0% |
| 2020 | 1A, 1B | 3,141 | 31 | 0% | 0% |
| 2021 | 1A, 1B | 3,078 | 30 | 0% | 0% |
| 2022 | 1A | 889 | 1 | 50% | 75% |
| 2023 | 1A | 909 | 0 | 67% | 74% |
| 2024 | 1A | 871 | 0 | 62% | 68% |
| 2025 | 1A, 1C | 4,611 | 39 | 0% | 0% |
| 2026 | 1A, 1C, 1D | 3,617 | 45 | 0% | 0% |

The box includes some of Chad, South Sudan, Egypt and the Red Sea at its edges, so
the Sudan figures are approximate; the Darfur box is almost all Sudan. Counted again on
26 December 2026 inside Sudan's own outline, more of the country had no image: 61% in
2022, 84% in 2023, 77% in 2024, and 77% in both years together. Darfur's five states: 74%,
73%, 66% and 66% (`../results/recount/land_without_image.csv`).

### Cross-check against NASA's copy of the archive (ASF), standard GRD images

| Place | 2021 | 2022 | 2023 to 2024 | First image after the gap |
|---|---|---|---|---|
| Khartoum | 29 | 1 | 0 (0 of any product type) | 18 April 2025, Sentinel-1C (Planetary Computer: 6 April 2025) |
| Wad Madani | 39 | | 0 (0 of any product type) | 2025 |
| El Fasher | 27 | | 1 (5 October 2024, Sentinel-1A) | 2025 |
| Kyiv, for comparison | | | 243 | |
| Gaza, for comparison | | | 182 | |

ASF also lists some non-standard products over El Fasher in 2022 to 2024 (one SLC
(single-look complex) scene and a number of derived or burst products (processed versions
or pieces of other images)); none adds a separate pass. Counts were taken on 16 December
2026.

**None of the counts in this table were saved.** On 26 December 2026 we looked in every run log,
committed file and earlier version and found no record of them. NASA's archive can't be reached from
here to repeat them. So don't use these two dates: 18 April 2025 for Khartoum and 5 October 2024 for
El Fasher. Two saved tables from NASA's copy do help:

- **Khartoum was dark in NASA's copy in at least three of the four quarters of 2023.** [confirmed]
  In that copy 9.8 million of the 11.2 million people in Sudan's listed cities were in the dark in an
  average quarter (`../../gapwatch/ledger/people/second_archive.csv`). Khartoum holds 4.75 million
  of them, too many to have been seen more than once. Dark means fewer than three passes, not zero.
- **NASA's copy holds at least one pass over Sudan in late 2024 that Microsoft's lacks.** [confirmed]
  From October to December, 78% of Sudan had no image in NASA's copy and 82% in Microsoft's
  (`../../gapwatch/ledger/second_archive/crisis.csv`, `../../gapwatch/ledger/ledger.csv`). That fits
  the El Fasher image, but the tables don't say where the pass was.

## Was Sudan singled out? Other conflict areas, same years

The same count (Planetary Computer, 0.25 degree cells, distinct passes) over a box
around each country or region. Boxes overlap neighbours at the edges, so shares are
approximate.

| Area | Median passes 2021 | Median passes 2023 | Cells with none, 2023 | Cells with none, 2024 |
|---|---|---|---|---|
| Sudan | 30 | 0 | 67% | 62% |
| Darfur (within Sudan) | 28 | 0 | 74% | 68% |
| Chad | 53 | 28 | 39% | 38% |
| South Sudan | 41 | 27 | 33% | 34% |
| Niger | 30 | 29 | 8% | 8% |
| Mali | 30 | 29 | 7% | 7% |
| Burkina Faso | 55 | 29 | 0% | 0% |
| Tigray, Ethiopia | 55 | 30 | 0% | 0% |
| Eastern DR Congo | 73 | 57 | 0% | 0% |

**Correction, 16 December 2026.** The paragraph below compares Sudan with a handful of
places I picked, and that set could not show the larger picture. A ledger of 176
countries (`gapwatch/ledger/world/`) shows the gap ran across about 20 countries,
from southern Africa and the eastern Sahara to central South America and central
Asia and most of Russia: nearly a quarter of the world's land outside Antarctica.
Sudan was one of the darkest pieces, and the one with the largest war. The comparison
below still holds for the places in it.

**What this shows (confirmed for the archive).** Losing a satellite halved the passes
almost everywhere, but among these places only one area went dark. The dark area is a
band centred on Sudan's middle longitudes (in 2023 nearly every cell from Darfur's
eastern edge to the Nile valley had no pass). It spills into the eastern half of
Chad's northern desert and the western part of South Sudan. The Sahel's other
conflicts (Mali, Burkina Faso, Niger), Tigray and eastern Congo kept about 25 to 30
passes a year. Eastern Chad's border area, where most refugees from Darfur went, kept
about 28 passes a year, with a fifth of it dark.

**What it does not show.** Whether anyone chose this. A band of tracks (flight paths)
dropped from the plan for any reason, such as cost, downlink capacity or priority
elsewhere, would look the same. I found no statement from ESA (the European Space
Agency, which runs Sentinel-1) about Sudan (unverified either way).

## Why (likely)

- **Confirmed:** Sentinel-1B failed on 23 December 2021 and the mission was ended
  (ESA, Living Planet Symposium 2022). From then until 2025 only Sentinel-1A flew.
- **Confirmed:** ESA's plan for a single satellite kept Europe's coverage whole ("all
  potential Sentinel-1A passes are already part of the standard plan") and adjusted
  elsewhere for tectonic zones, volcanoes and the polar regions. Sudan and the Sahel
  are not mentioned in the material I read.
- **Confirmed:** every 2021 image of Khartoum, Wad Madani, El Obeid and El Fasher in
  Planetary Computer came from Sentinel-1B. ESA's slides say 1A was "close to its max.
  capacity" and list only additions. **Corrected 26 December 2026:** this note said
  central Sudan "was never on 1A's plan". It was, for a time. 1A imaged all four cities
  in 2016, before 1B took over, and Khartoum and Wad Madani three times in 2020
  (`../results/recount/city_images.csv`).
- **Likely:** central Sudan was simply not added to 1A's plan. The archive shows passes
  continuing at the western and eastern edges (El Geneina, Nyala, Port Sudan), which
  fits tracks being kept or dropped as whole strips rather than any decision about
  Sudan in particular. I found no statement by ESA about Sudan.
- **Confirmed:** Sentinel-1C began delivering data in spring 2025 (user access
  opened 26 March 2025) and coverage over Sudan returned: around Khartoum and Wad
  Madani at a higher rate than in 2021, around El Fasher at a lower one (13 passes in
  2025 against 24 in 2021 in Planetary Computer; an earlier version said 15, which did
  not match the table above). In that archive the first image back was on 1 April 2025
  over Wad Madani, 6 April over Khartoum, 5 May over El Obeid and not until 2 July over
  El Fasher [confirmed for that archive, 23 December 2026].

## Who else noticed (confirmed, each from its own text)

- CEOBS (the Conflict and Environment Observatory), *The environmental costs of the war
  in Sudan*, 21 May 2025, on its own radar-based assessment: "a failure of the ESA's
  Sentinel-1 satellite meant that the data required for Sudan was unavailable".
- Jamon Van Den Hoek, interviewed by MERIP (the Middle East Research and Information
  Project), February 2026: "very clear gaps over a stretch of Africa, which included
  Sudan", and "the gap was there before the war".
- A 2026 Purdue student poster on Khartoum damage mapping notes "a gap of more than
  two years in image coverage".
- A user thread on ESA's STEP forum asks about missing Sentinel-1 data over Sudan.

What this note adds, as far as I found (likely): the counts from two independent
archives, the comparison with Kyiv and Gaza, the share of the country and of Darfur
with no image at all, the exact date coverage came back, and the fact that El Fasher
was imaged once in 2024. (Corrected 26 December 2026: this said its siege was imaged once.
The siege lasted into October 2025, and free radar was back over the city from 2 July.)

## What it meant for people who rely on these images

- **Damage mapping by radar was not possible for the war's first two years** in
  Khartoum, Wad Madani, El Obeid and El Fasher. The free method used in Ukraine and
  Gaza (comparing radar coherence or backscatter, that is, how alike two images are or
  how strongly the ground echoes, before and after) had no "after" images. CEOBS names
  the satellite failure as the reason data for Sudan was missing (confirmed).
  Investigators had to rely on optical imagery (ordinary pictures from space), which is
  blocked by cloud in the rainy season and by smoke, and much of which is commercial
  (likely).
- **Flood monitoring.** The Copernicus Global Flood Monitoring service is built on
  Sentinel-1 (confirmed). During the 2024 floods, including the Arbaat dam collapse on
  25 August 2024, the International Charter (a pact under which space agencies share
  images in disasters) was activated twice for Sudan (activation 906 on 28 August,
  requested by UNOSAT for the World Health Organization (WHO), and 917 on 24 September
  for Darfur). The free radar archive could not serve most of the affected area, except where the swaths kept
  passing, as around El Geneina and Nyala (likely; I did not check which sensors each
  Charter product used).
- **Accountability.** Investigators building cases from imagery have a two-year hole
  in the one free all-weather record for the places where the war began. Anything
  burned, flooded or levelled in central Sudan in 2023 and 2024 has no free radar
  "before and after". This study's own village test ran into the same hole (see
  `critique.md`).
- **The gap was not total.** Western Darfur's edge (El Geneina, Nyala) kept roughly
  its pre-war rate, so radar did exist for the 2023 killings around El Geneina. It was
  central Sudan that went dark.

## Who filled the gap, and with what (confirmed from each source's own text)

- **Commercial optical imagery did most of the work (likely).** UNOSAT (the UN
  satellite centre) made a damage assessment of Sudan's cultural heritage sites
  (product CE20231504SDN, 10 December 2025; corrected in the 16 Dec retrospective,
  which found I had mislabelled it as a comprehensive assessment). It names only
  commercial optical sensors (WorldView, GeoEye, Pléiades) and does not mention radar;
  it says UNOSAT uses open imagery "when possible". Yale's Humanitarian Research Lab
  reports on Khartoum and Darfur also rest on commercial optical imagery and fire
  detections.
- **Commercial radar was there for some places, for paying users.** Capella Space
  published a case study of Khartoum International Airport using its own radar images
  tasked from April 2023, with amplitude change detection through the summer of 2023.
  Its images are sold through its console; the case study does not say the data was
  open.
- **Academic fire mapping used commercial optical too.** A 2025 study of near-real
  time fire detection in the Sudan conflict (arXiv 2512.07925) uses PlanetScope
  imagery.

What this means (likely): in central Sudan in 2023 and 2024, what could be seen from
space depended on who could pay for it or get a provider to point a satellite there.
The free, all-weather, everywhere-every-12-days record that researchers and small
newsrooms used for Ukraine and Gaza did not exist there.

## Limits

- Counts are of catalogue entries, not of usable images; some images may be partly
  over the place or degraded. That would make the gap worse, not better.
- The Planetary Computer archive could in principle be missing scenes that ESA holds;
  the ASF cross-check for single places makes that unlikely for the four central
  cities (likely). The checks in NASA's copy on 16 December were read by hand and
  not saved, and that archive can't be reached from here, so they can't be shown again.
  What is saved from NASA's copy is the country share: 82% of Sudan had no image in every
  quarter of 2023 (`../../gapwatch/ledger/second_archive/crisis.csv`). I could not reach ESA's own catalogue from this machine.
- Other radar satellites (commercial, and national missions such as RADARSAT,
  ALOS-2 and COSMO-SkyMed) may have imaged Sudan; this note is about free, open data.
  Capella's Khartoum work shows commercial radar existed for some places; how much of
  Sudan any commercial radar covered is unverified.

## How to check it yourself

Planetary Computer, whole country: `scripts/archive_gap.py fetch` then `count`, with a
box of your choosing; footprints are saved under `local/`.

ASF, one place (no account needed): a request to
`https://api.daac.asf.alaska.edu/services/search/param` with `platform=SENTINEL-1`,
`processingLevel=GRD_HD`, `start`, `end`, `intersectsWith=POINT(lon lat)` for a city
centre you look up yourself, and `output=count`.
