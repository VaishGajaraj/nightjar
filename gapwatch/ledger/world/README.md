# The rest of the world, 2019 to 2026

This ledger counts how much of every country outside the crisis list Europe's free
Sentinel-1 radar satellites photographed each quarter (three-month period). Radar sees
through cloud and at night, so it is the only free picture record that works in any
weather. A square of ground is "dark" in a quarter when it got fewer than three radar
passes. Together with the crisis ledger, it shows how big the 2022 to 2025 gap was across
the whole planet.

Built on 16 December 2026 with `gapwatch ledger` over every Natural Earth country not on
the crisis watchlist: 140 countries. That includes Russia, the United States and Fiji,
whose outlines are split into search pieces because they cross the date line. With the 36
crisis countries in `../`, that is 176 countries and about 135 million km² of land:
everything except Antarctica. One archive (Microsoft Planetary Computer), country level
only.

## What it shows

![Share of the world's land without free radar, by quarter, 2019 to 2026: under 3% before 2022, about a quarter from 2022 Q1 to 2025 Q1, then back under 3%](chart.svg)

Redraw it with `gapwatch chart gapwatch/ledger/world/global.csv --out gapwatch/ledger/world/chart.svg`.

**From 2022 to early 2025, nearly a quarter of the world's land outside Antarctica (21% to
25%, depending on the quarter) got fewer than three free radar passes a quarter.** In 2019
to 2021 it was between 0.7% and 2.9%.
[confirmed for this archive] NASA's copy of the archive gives 25% to 28% over 175 countries, and 0.8% to
3.9% before. It reads a little darker because it was searched in the land mode only. [confirmed in two archives]
Counting only the land-imaging mode used to map damage (IW, "Interferometric Wide"), it was more
than a quarter in both: 26% to 30% of the land of 139 countries by quarter, 28 to 29% on average
(below). [confirmed in two archives]

**Most of that land got no image at all, not just a few.** [confirmed for this archive]
Over 2022 Q1 to 2025 Q1, 21.9% of the land had no pass in a quarter, against 23.5% with
fewer than three. In 2019 to 2021, 0.7% had none. So the headline does not depend on
where the three-pass line is drawn (`docs/critique.md` item 44).

| Quarter | Share of land dark | Area dark | Countries at least 25% dark |
|---|---|---|---|
| 2021 Q4 | 0.7% | 0.9 million km² | 0 |
| 2022 Q1 | 25.5% | 34.4 million km² | 26 |
| 2023 Q4 | 23.5% | 31.7 million km² | 24 |
| 2025 Q1 | 21.2% | 28.6 million km² | 20 |
| 2025 Q2 | 3.2% | 4.4 million km² | 2 |
| 2025 Q3 | 0.7% | 0.9 million km² | 0 |

**Weighed by land, not by grid square, the share is about a point higher: 22% to 27%
by quarter, 24.2% on average over the 13 quarters (23.5% by square).**
[confirmed for this archive] The table above counts each 0.25 degree square alike. But
squares shrink toward the poles, and squares on a border hold only part of a country. On
19 Dec 2026 (code review) all 176 countries were rerun on the live archive. Every square
share came out identical to the committed ledgers. The land-weighted shares are in the
`area_share_below_minimum` column of `ledger.csv` and `../ledger.csv`, with the world
total in `global_by_area.csv` (rebuild it with `scripts/global_share.py`).

| Quarter | By square (above) | By land |
|---|---|---|
| 2022 Q1 | 25.5%, 34.4 million km², 26 countries | 26.5%, 35.8 million km², 27 countries |
| 2023 Q4 | 23.5% | 24.1% |
| 2025 Q1 | 21.2% | 22.0% |

The rise comes mostly from Russia and Canada, whose dark land lies in their larger,
southern squares. Canada crosses 25% (20.8% by square, 25.2% by land). The second archive
(NASA's copy at the Alaska Satellite Facility, ASF) moves less: 28.0% to 28.2% in 2022 Q1
(175 countries).

Russia is about a third of that dark area: 59 to 64% of the country got fewer than three
passes a quarter for 13 quarters, from 2022 Q1 to 2025 Q1, against 3 to 4% in 2021 (64 to
67% weighed by land; 19 Dec 2026). Moscow kept coverage, after a break from January to April
2022. Novosibirsk, Russia's third city, had none from 2022 to 2024 in either archive. One
analysis calls Russia's blank "a political gap, not operational" [unverified; Earth Blox's
reading]. The archive points mostly the other way: the gap was already there before Russia
invaded Ukraine, and most of it was land only the lost satellite had been covering (next
section). Without Russia, about 18% of the remaining land was dark. The United States kept
coverage (1 to 6% dark).

Every quarter is in `global.csv`. "Share of land dark" weights each country's dark share
by its true area (measured on the curved Earth from the outline), so Russia and Australia
count for more than Guyana.

The gap was a set of regions, not one country:

- **Southern Africa's interior:** Angola, Namibia, Botswana, Zimbabwe, Zambia.
- **The eastern Sahara and the Nile:** Sudan, Chad, Libya, Egypt, Algeria, South Sudan.
- **Central South America:** Paraguay, Bolivia, Venezuela, Guyana, eastern Colombia,
  northern Argentina (to 2023).
- **Northern and central Asia:** most of Russia, Kazakhstan, Mongolia, North Korea.
- **Australia's interior,** and a few small islands (the Falklands, the Solomon
  Islands, New Caledonia in 2022).

Spells (runs of dark quarters) for the 140 countries are in `spells.csv` and `LEDGER.md`.
The crisis countries' are in `../spells.csv`.

## Why it went dark: the lost satellite's land (23 December 2026)

Sentinel-1 flew as a pair, 1A and 1B, until 1B failed on 23 December 2021. If the failure
caused the gap, the dark land should be land that only 1B was covering. So one quarter with
both satellites (July to September 2021) was set beside the same quarter with 1A alone
(2023), square by square, for eight countries with big gaps
(`scripts/which_satellite.py`, `which_satellite.csv`). The whole world was counted the same way on
26 December 2026, with separate code (`scripts/world_recount.py`, `who_covered.csv`).

**Worldwide, 92% of the land that was dark in July to September 2023 had been covered in the same
months of 2021 only with 1B's help.** 6% was land 1A had been covering by itself and then stopped.
2% was dark already. [confirmed for this archive and these two quarters]

**North Korea is different.** When 1B failed, 23% of the country went dark, all of it land that had needed 1B.
Then, from July 2022, it jumped to 66%. About two thirds of that dark land was land 1A had covered by itself in 2021
and had since looked at too rarely. That lasted until early 2024, and by July 2024 the country was back to 20%. So at its worst, most of
North Korea's gap came from a change in how often the working satellite was told to look, not from the broken one.
(Corrected 26 December 2026: this said 1A "had stopped covering" that land. It still took one or two pictures of it in most quarters. And the
thinning began before July: a typical square got 6 passes in early 2022, 3 in spring and 2 in summer, and three is our line.) ESA's own plan for
27 January to 16 February 2023 shows the same: it skips turns over about half of the country (`../plans/`). In China about a
quarter of the dark land was of this kind over the whole gap, and at most 41%. We have found no document that says why.
[confirmed for this archive; the reason is unverified] Every quarter is in `who_by_quarter.csv`.

| Country | Dark in 2023 | Of that dark land, share only 1B was covering in 2021 | Of the land 1A was covering in 2021, share dark in 2023 |
|---|---|---|---|
| Sudan | 84% | 100% | 0% |
| Chad | 46% | 100% | 0% |
| Angola | 87% | 100% | 0% |
| Venezuela | 56% | 100% | 0% |
| Kazakhstan | 52% | 100% | 0% |
| Australia | 38% | 100% | 0% |
| Colombia | 30% | 100% | 0% |
| Russia | 67% | 93% | 13% |

("Covering" means at least three passes in the quarter.) In seven of the eight, every bit of
dark land had been 1B's alone, and nothing 1A was covering was dropped.
[confirmed for this archive, these countries and these two quarters]

Of these eight, Russia is the exception, and only in part. 93% of its dark land had been 1B's alone, but 13%
of the land 1A was covering in 2021 had also gone dark by 2023, so 1A's plan there did
change. The war did not start the gap: from 1 January to 23 February 2022, the weeks before
the invasion, 64% of Russia already had no pass at all, the same as in those weeks of 2023
(63%) and against 3% in 2021. [confirmed for this archive; 4,000 random points] Why 1A
dropped the rest is not in anything read here. [unverified]

## Europe first, as stated

The European Space Agency (ESA) said in November 2022 that it adjusted Sentinel-1A's plan
"to some extent only", "giving priority to Copernicus Services and Participating States to
the Copernicus programme" (Copernicus is the EU's Earth-watching programme). The ledger
shows that rule held. Across all 27 EU countries plus Norway, Iceland, Britain and
Switzerland (Malta is too small for the outline file), not one grid square went dark in
any of the 13 quarters from 2022 Q1 to 2025 Q1. That is 390 country-quarters at 0%.
Europe's neighbours stayed covered too: Ukraine, Belarus, Turkey, the Balkans, the
Caucasus, Israel and Tunisia at 0%, Morocco at most 3.5%. [confirmed for this archive]

## The one-satellite map, before and after (17 December 2026)

Sentinel-1 has flown with only one satellite twice. The first time was Sentinel-1A alone
before Sentinel-1B's data opened on 26 September 2016. The second was Sentinel-1A again,
from Sentinel-1B's failure (23 December 2021) until Sentinel-1C in spring 2025. ESA's
mission manager described the second plan as "tuned to preserve time series worldwide",
"compared to 2016" (FRINGE 2023, slide 8; access ledger entry 18c). So the same ledger was
run for the first half of 2016 and set beside 2023 (`scripts/one_satellite.py`, table
`one_satellite.csv`).

**The one-satellite plan of 2023 reached more countries than 2016's, but it left the
land outside it with nothing, where 2016's still glanced at it.**
[confirmed for this archive] With one satellite in the first half of 2016, 35% of the land
of 176 countries got fewer than three passes a quarter. With two, in 2019 to 2021, 1.4%.
With one again in 2023, 23%. But land with no pass at all was 19% in early 2016 and 22% in
2023. In 2016
much of the "dark" land still got one or two images a quarter. In 2023 almost all of it
got none.

| Country | Fewer than three passes: 2016 H1 / 2019–21 / 2023 | No pass at all: 2016 H1 / 2023 |
|---|---|---|
| Sudan | 89% / 1% / 83% | 22% / 82% |
| Angola | 92% / 3% / 86% | 40% / 86% |
| Chad | 80% / 0% / 46% | 2% / 46% |
| Libya | 87% / 1% / 71% | 47% / 71% |
| Venezuela | 33% / 0% / 54% | 11% / 54% |
| Russia | 50% / 7% / 63% | 43% / 62% |
| North Korea | 0% / 0% / 58% | 0% / 29% |
| DR Congo | 85% / 1% / 1% | 46% / 1% |
| India | 42% / 1% / 0% | 20% / 0% |
| Mali, Niger, Mauritania, Somalia | 53–81% / 0–1% / 0–3% | 0–37% / 0–3% |

(H1 means the first half of the year.)

- **Regular coverage grew.** Twelve countries more than a quarter dark in early 2016 were
  under 10% dark in 2023, among them India, DR Congo, Mali, Niger, Mauritania and Somalia.
  In the Sahel the regular plan was widened up to Sudan's western neighbours and stopped
  there. Who decided each addition, and why, is not in anything I have read. [unverified]
- **Everywhere else, the occasional look stopped.** The largest areas that went from some
  images to none are Russia, Sudan, China, Angola, Chad, Argentina, Kazakhstan, Mongolia and
  Venezuela. In early 2016 about four fifths of Sudan got at least one image a quarter. In
  2023 about four fifths got none. [confirmed for this archive]
- **North Korea is the only country that went from covered to dark.** ESA's own maps of what Sentinel-1A was to
  cover in early 2016 agree on the start. Three of them, for 28 January to 9 February, 4 to 16 March and 21 April to 3 May 2016, colour
  all of North Korea, in the same colour as South Korea and eastern China. (Added 26 December 2026.)
- **What this changes.** Sudan was never inside a one-satellite plan, so it was not cut
  from one in 2022. But the 2022 plan was not simply 2016's again. It widened regular
  coverage and dropped the background passes that had still reached Sudan in 2016. For a
  country at war, an image or two a quarter is the difference between some record and
  none. [likely]
- **How this was caught.** The first version of this section, merged earlier on 17
  December, compared only the fewer-than-three measure and said Sudan was about as dark in
  2016 as in 2023. Rerunning with the no-pass measure, as a look-back check, showed that
  was true of the regular plan and not of what Sudan actually got. `docs/critique.md` item
  45.
- **Corrected 23 December 2026.** The table had left out China (7% of the land) without
  saying so, because it had no 2016 row. The first version read 37%, 1.5% and 24% dark, and
  20% and 23% with no pass. The whole of 2016 was counted again: the other 175 countries
  came out identical, and China is now in. The script now names any country it leaves out.
- **Limits.** One archive (Microsoft's). The 2016 numbers have not been checked in NASA's
  copy. Early 2016 was Sentinel-1A's second year, so its plan may still have been growing.
  Country shares, not maps.

## Counted again from nothing, and in NASA's copy (26 December 2026)

Two checks on the headline, both saved here so anyone can redo them.

- **A second way of counting** (`recount.csv`, `scripts/world_recount.py`). It asks for every scene of
  a quarter for the whole world at once, instead of country by country. It uses a finer map of coasts
  and borders, counts each square by its true size, and shares no counting code with `gapwatch`. It reads
  the same archive, so it can catch our mistakes but not the archive's.
- **NASA's copy of the archive** (`../second_archive/`). This is the same European data, listed
  separately. The count was made on 19 December 2026 and saved a week later. North Korea is missing from it.

| Quarter | Ledger, by square | Ledger, by land | Counted again, by land | NASA's copy, by square |
|---|---|---|---|---|
| 2019 Q1 | 2.9% | 3.0% | 3.1% | 3.9% |
| 2021 Q3 | 0.7% | 0.7% | 0.7% | 1.4% |
| 2022 Q1 | 25.5% | 26.5% | 26.6% | 28.0% |
| 2023 Q3 | 23.6% | 24.2% | 24.3% | 26.6% |
| 2024 Q4 | 22.4% | 23.1% | 23.2% | 25.9% |
| 2025 Q1 | 21.2% | 22.0% | 22.0% | 24.7% |
| 2025 Q3 | 0.7% | 0.7% | 0.7% | 1.4% |

In all 31 quarters the second count is within 0.05 points of the ledger by land. [confirmed for this archive; the last column in
NASA's copy]

The two archives are more than 10 points apart in 49 of 4,309 country-quarters outside the crisis list
(`../second_archive/compare.csv`): 14 in Canada, 14 in the French Southern Lands, 13 in Russia, 6 in Greenland,
and one each in South Korea and Western Sahara. For Canada, Russia and Greenland the reason is known: NASA's count
leaves out the coarse sea-ice mode. Russia reads 76% to 79% dark there, against 59% to 64%. [confirmed in two archives]

## Capitals that went dark, checked in two archives

Planetary Computer counts standard processed images (GRD, "Ground Range Detected"). NASA's
ASF counts every product type, raw included, so its numbers run several times higher for
the same passes.

| City | GRD images, 2021 | 2022 to 2024 (Planetary Computer) | 2022 to 2024 (ASF, all products) |
|---|---|---|---|
| Luanda, Angola | 27, all Sentinel-1B | 0 | 0 |
| Astana, Kazakhstan | 22, all Sentinel-1B | 0 | 0 |
| Ulaanbaatar, Mongolia | 45, all Sentinel-1B | 2 (both 2024) | 16 |
| Novosibirsk, Russia | 25, all Sentinel-1B | 0 | 0 |
| Windhoek, Namibia | 54, all Sentinel-1B | 66 (67 when recounted on 23 December) | 222 in 2023 alone |

Luanda, a city of millions, had no free radar data at all for three years. Windhoek is the
counter-example: it was Sentinel-1B only in 2021, and Sentinel-1A picked it up. Being
covered only by the dead satellite made a place likely to go dark, not certain.
[confirmed, 16 December 2026; city-level points only]

NASA's counts for Luanda and Novosibirsk are saved for 2021 to 2023 (`../second_archive/places.csv`). Its 2024 counts,
and those for Astana, Ulaanbaatar and Windhoek, were read on the day but not saved. (Added 26 December 2026.)

## The second archive (NASA's ASF), 16 December 2026

The workflow's `world` job ran every one of these countries in NASA's ASF archive too, in
six parts running at the same time, with reruns for parts that hit NASA gateway errors.
138 countries (94 million km², everything here but Russia and North Korea) are now in
both.

- **They agree.** Over those 138 countries the area-weighted dark share in the gap
  quarters averages 18.1% in Planetary Computer and 19.4% in ASF. ASF reads 0.6 to 2
  points darker in every gap quarter. [confirmed]
- **The difference is the polar radar mode.** Sentinel-1 has more than one imaging mode.
  Almost all of the difference comes from Greenland, Canada and the French Southern and
  Antarctic Lands. There Planetary Computer's catalogue also holds Extra Wide (EW) images,
  a coarser mode, while the ASF search asks only for the Interferometric Wide (IW) mode
  used for damage mapping. Leave those three out and the two archives are within about a
  point in every gap quarter. So "nearly a quarter" is, if anything, low for IW.
  [confirmed]
- **Fiji and Brazil.** Fiji first read a quarter dark in every quarter in ASF. The cause
  was picture outlines that cross the date line, fixed in `catalogue.split_at_date_line`,
  and Fiji now agrees in every quarter. Brazil first failed on repeated gateway errors. A
  failing month is now split and asked again, and Brazil agrees in every quarter.
  [confirmed]
- **Russia: darker still in the land mode.** Russia is now in both (139 countries, 111
  million km²). Before the gap the archives agree on Russia (4.0% dark in both in early
  2021). In the gap quarters, 59 to 64% of Russia was dark in Planetary Computer and 76 to
  79% in ASF. The difference is the same polar mode. Over Arctic Siberia, Planetary
  Computer holds 149 IW and 49 EW scenes for the third quarter of 2021, and only 11 EW
  scenes, no IW, for the third quarter of 2023. Over central Siberia, 327 IW scenes against
  none. So the Arctic coast was seen only in the coarse sea-ice mode. In the mode used to
  map damage on land, about four fifths of Russia went without.
  [confirmed for the scene counts; the share in two archives]
- **With Russia.** Over all 139 countries, the gap-quarter dark share averages 24.8% in
  Planetary Computer and 28.3% in ASF. [confirmed]
- **Land mode, like for like (16 December 2026).** `gapwatch ledger --source
  sentinel-1-iw` now asks Planetary Computer for IW scenes only. Recounted that way,
  Russia, Canada and Greenland match ASF within about a point in every quarter of 2021 to
  2025 (Russia 77 to 79% dark in the gap in both, Canada 28 to 33% against 13 to 21%
  counting every mode, Greenland about a quarter in both). Over the 139 countries the
  gap-quarter dark share is 28.7% in Planetary Computer's land mode and 28.3% in ASF. So
  the difference between the archives was the mode, not the catalogues. In the mode that
  matters for damage mapping, the hole was more than a quarter of the land. Tables:
  `land_mode_global.csv`, `land_mode_countries.csv`. [confirmed in two archives]
- **One place the archives still disagree.** For the French Southern and Antarctic Lands
  (about 8,000 km² of islands), Planetary Computer lists about 50 IW scenes a quarter and
  ASF a handful of passes, so ASF reads it fully dark in some gap quarters. South Korea,
  Bolivia, Namibia and Western Sahara differ by 5 to 16 points in one quarter or more.
  These are differences in how the archives list scenes, not in mode, and are not yet
  explained. [unverified cause]
- **Still missing.** North Korea gets a server error from NASA's search even one day at a
  time, so it is left out of ASF (0.1% of the land).

## Why it matters for the Sudan work

Sudan's blind spot (`../../../sudan_radar/docs/radar_blind_spot.md`) was one piece of
this. Sudan was among the darkest large countries (83% of it in 2023, close to Angola's 86%
and darker than Russia's 63%), and it was the one with the largest war. What is still
true: the Sahel's other conflicts (Mali, Burkina Faso, Niger) kept coverage, and nobody
added Sudan back once the war started. What was wrong: earlier notes called the gap
Sudan-specific. It was not.

## Limits

- The country shares here are Planetary Computer's. The second archive (175 countries) agrees within about
  a point outside the polar EW places (above), and within about half a point overall once
  both count the land mode only. North Korea is not in the second archive.
- Natural Earth 1:110m outlines are coarse (simplified borders). Small islands get few
  squares, so a 100% share for the Falklands is a handful of squares.
- Grid squares are 0.25 degrees, so a square near the poles covers less ground than one at
  the equator. Within a country this matters little. The global share above uses country
  areas for that reason.
- 2022 Q1 is a change-over quarter. It is darker than the rest of 2022 in 15 of the 38
  countries where the gap showed, among them Chad, Colombia and Bolivia, and no darker in
  the other 23 (`../README.md`).
- Antarctica is not counted.

## Files

- `ledger.csv`: one row per country and finished quarter, the same columns as `../ledger.csv`.
- `spells.csv`, `LEDGER.md`: dark spells for these 140 countries.
- `global.csv`: all 176 countries together, one row per quarter.
- `one_satellite.csv`: per country, the mean dark share in the first half of 2016, 2019 to 2021 and 2023, with its area.
- `which_satellite.csv`: for eight countries, how much of the dark land only Sentinel-1B had been covering.
- `who_covered.csv`: the same question for the world and 33 countries, counted with separate code.
- `who_by_quarter.csv`: that question for every quarter from 2022 to early 2025, for the world, Russia, China and North Korea.
- `recount.csv`: the world's dark share by quarter, counted a second way.
- `global_by_area.csv`, `land_mode_global.csv`, `land_mode_countries.csv`: the same shares weighed by land, and counted in the land mode only.
- `provenance.json`: every catalogue search, without its search box.
