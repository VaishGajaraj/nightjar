# Conflict deaths under the radar hole (17 December 2026)

From 2022 to early 2025, Europe's free Sentinel-1 radar satellites stopped photographing
large parts of the world (`../world/`). Radar sees through cloud and at night, so it is the
only free picture record that works in any weather. This page asks: how much recorded
fighting, and how many deaths, happened in places the free radar was not looking?

**Worldwide, only 1 to 3% a year of the conflict events recorded at a known place from 2022
to 2025, and 1 to 6% of their deaths, happened where free radar was dark, while nearly a
quarter of the world's land was dark by the same rule until early 2025. Sudan is the
exception: 90% of its recorded conflict deaths in 2024 fell where free radar took fewer
than three looks that quarter. Of the deaths with a known place, Sudan alone holds 85% of all dark deaths from 2022 to 2024.** [confirmed for this event list and this archive]

**"At a known place" matters.** UCDP ties some events only to a region or a whole country.
They are left out of the shares on this page. They are 15% of the 2021 to 2025 events but hold
52% of the deaths (596,757 of 1,157,048), 79% of them in Ethiopia and Ukraine, where no placed
death was dark. So the shares here describe about half of the recorded deaths. Table:
`unplaced.csv`. (Added 23 December 2026: this page used to give only the number of events
left out, and said "of recorded conflict deaths". It also gave the 1 to 6% for 2021 to 2025,
but 2021, before the gap, was 0.1%.)

**What about the other half? (28 December 2026)** We worked out the lowest and the highest answer for the deaths with no exact
place ([`unplaced/`](unplaced/)). Counting every recorded death, at least 6 in 10 were in view in every year from 2022
to 2025 (at worst, 38% of 2024's fell in the dark), and it is probably more than 9 in 10. In Ethiopia and Ukraine, which hold most of the unplaced deaths, two archives agree that
free radar was passing over. But the 85% can't be stretched to all deaths: Sudan's share of every dark death
could be anywhere from 6% to 87%. This page used to say that these deaths "can't be checked", and gave the 85% without
"with a known place".

So the Sentinel-1 gap of 2022 to early 2025 mostly fell on places where little fighting
was recorded. Where war and the gap did overlap, it was almost entirely Sudan.

## Method

- **Events:** the Uppsala Conflict Data Program's (UCDP's) Georeferenced Event Dataset, a
  public record of conflict events with dates and places, version 26.1 (`ucdp.uu.se`,
  downloaded 17 December 2026), 2021 to 2025. 121,587 events read. Events whose location
  is only a region or a whole country (`where_prec` above 3, 18,444 events) are left out,
  because their square would be a guess. They hold more than half of the recorded deaths
  (`unplaced.csv`). 8,029 more fall outside every Natural Earth 110m
  country outline (small territories, islands and coasts the simplified outlines cut, and
  some at sea) and are left out of the tables below. They were recounted with more
  detailed outlines; see "Events the coarse map left out".
- **Deaths:** UCDP's best estimate per event (`best`).
- **Dark:** each event is judged at its own position. It is dark if fewer than 3
  Sentinel-1 scenes in the Microsoft Planetary Computer archive (`sentinel-1-grd`) covered
  that point in the event's quarter (three-month period). That is the same rule as the
  gapwatch ledgers (one look a month).
- **Out of git:** the event file and every event position stay in the `local/` folder,
  which git ignores. Only counts per country and year are here.
- **Run:** six parts, every country searched, no search failures (`meta.json`); joined
  with `gapwatch exposure-merge`.

## World, per year

| Year | Countries | Events | Dark events | Deaths | Dark deaths |
|---|---|---|---|---|---|
| 2021 | 73 | 14,580 | 11 (0.1%) | 85,174 | 65 (0.1%) |
| 2022 | 72 | 17,086 | 357 (2.1%) | 102,559 | 1,266 (1.2%) |
| 2023 | 70 | 21,867 | 322 (1.5%) | 97,919 | 2,575 (2.6%) |
| 2024 | 68 | 23,027 | 696 (3.0%) | 86,021 | 5,861 (6.8%) |
| 2025 | 66 | 18,554 | 259 (1.4%) | 142,460 | 6,028 (4.2%) |

Without Sudan, the dark share of deaths is 0.9% (2022), 0.3% (2023), 0.3% (2024) and 0.0%
(2025).

For comparison, over 2022 Q1 to 2025 Q1, 23.5% of the world's land outside Antarctica got
fewer than three free radar looks a quarter, and 21.9% got none (`../world/`). The two
numbers measure different things (share of events against share of land). So read the gap
between them as "conflict mostly happened where radar kept looking", not as an exact
ratio.

## Sudan, per year

| Year | Events | Dark events | Deaths | Dark deaths |
|---|---|---|---|---|
| 2021 | 67 | 1 | 836 | 39 (4.7%) |
| 2022 | 92 | 69 (75%) | 1,188 | 332 (28%) |
| 2023 | 367 | 232 (63%) | 14,110 | 2,355 (17%) |
| 2024 | 645 | 589 (91%) | 6,224 | 5,607 (90%) |
| 2025 | 666 | 246 (37%) | 74,206 | 6,000 (8%) |

- **2023 is lower than its events suggest because West Darfur was not dark.** The
  deadliest West Darfur quarters (April to June and October to December 2023, about 10,400
  recorded deaths together) got at least three looks. 6,407 of those deaths are one UCDP
  event that runs from 24 April to 7 November 2023 and is counted at its start; without it,
  31% of Sudan's 2023 deaths were dark, not 17%. Khartoum, Gezira and North and South
  Kordofan were dark through the second to fourth quarters.
  [confirmed for this archive; that the looks came from passes planned over neighbouring Chad is likely, not checked]
- **2025** includes the first quarter, before Sentinel-1C began imaging Sudan again in
  April 2025. The deaths recorded later in 2025 fell where radar was looking again.

## Other countries with dark deaths, 2022 to 2024

| Country | Dark deaths | Of all deaths |
|---|---|---|
| Central African Republic | 399 | 26% |
| Yemen | 241 | 6% |
| Brazil | 192 | 3% |
| Argentina | 139 | 85% |
| Colombia | 98 | 6% |
| Mozambique | 94 | 7% |
| Chad | 81 | 21% |
| South Sudan | 53 | 4% |

Ukraine, Gaza and Israel, Syria, Somalia, Mali and Afghanistan had no dark events at all.
Ethiopia had 2 of 1,428, with no recorded deaths in them. Nigeria, Burkina Faso and Myanmar had a handful, all in 2024. Russia had 10
of 3,508.

Argentina's 132 events in 2022 are all dark, and they are one case. UCDP records them as
one-sided violence (attacks on civilians) by the Los Monos gang, all in Rosario department
of Santa Fe province. Rosario is a city the people ledger already found dark in 2022, and
there the radar image itself had no data at the city on every date checked. So the dark
count is right and not an outline error (`../people/README.md`, "The second archive").
[confirmed]

## By kind of violence (17 December 2026)

UCDP sorts events into three kinds: fighting between a state and an armed group
(state-based), fighting between armed groups (non-state) and attacks on civilians
(one-sided). The 21 countries with any dark event were run again, keeping each place's
verdict in the `local/` folder, which git ignores. The rerun reproduced every one of their
country-year rows above exactly. `gapwatch/scripts/exposure_split.py` then regrouped the
events by kind.

**In Sudan in 2024, 92% of the deaths in fighting and 87% of the deaths in attacks on
civilians fell where free radar was dark.** [confirmed for this archive]

| Sudan | Fighting, state-based | Between armed groups | Attacks on civilians |
|---|---|---|---|
| 2022 | fewer than 5 events | 263 of 1,086 deaths dark | 69 of 71 |
| 2023 | 2,015 of 11,141 (18%) | 211 of 661 | 129 of 2,308 (6%) |
| 2024 | 4,097 of 4,447 (92%) | 7 of 49 | 1,503 of 1,728 (87%) |
| 2025 | 4,648 of 11,602 (40%) | fewer than 5 events | 1,352 of 62,474 (2%) |

- The attacks on civilians recorded in Sudan in 2023 fell mostly where radar was looking
  (6% of their deaths dark), in line with West Darfur getting passes that year (above).
- 2025's attacks on civilians, with by far the most deaths recorded, fell almost entirely
  after free radar came back over Sudan in April 2025 (2% dark).
- Outside Sudan, dark deaths from 2022 to 2024 were few and split across the three kinds:
  about 510 in fighting, 500 between armed groups and 360 in attacks on civilians.

Table: `by_type.csv` (country, year, kind). Groups under five events are withheld, so rows
can add up to a little less than `exposure.csv`.

## Sudan by quarter (17 December 2026)

The same kept verdicts, regrouped by each event's own quarter with
`exposure_split.py --column quarter` (no new search). **Sudan's dark quarters run from
early 2022 to early 2025: every quarter from 2024 Q1 to 2025 Q1 had 84% to 97% of its
recorded deaths where free radar was dark.** [confirmed for this archive]

| Sudan | Deaths recorded | Dark | Share dark |
|---|---|---|---|
| 2022 Q1 | 241 | 200 | 83% |
| 2023 Q2 | 9,341 | 551 | 6% |
| 2023 Q3 | 1,639 | 715 | 44% |
| 2023 Q4 | 3,101 | 1,087 | 35% |
| 2024 Q1 | 851 | 793 | 93% |
| 2024 Q2 | 1,512 | 1,468 | 97% |
| 2024 Q3 | 1,552 | 1,412 | 91% |
| 2024 Q4 | 2,309 | 1,934 | 84% |
| 2025 Q1 | 3,496 | 3,232 | 92% |
| 2025 Q2 | 5,385 | 2,768 | 51% |
| 2025 Q3 | 2,740 | 0 | 0% |
| 2025 Q4 | 62,585 | 0 | 0% |

- The war's first quarter (2023 Q2; the war began on 15 April 2023) was mostly seen: 6% of
  its deaths were dark, in line with West Darfur getting passes that year. That share
  leans on one event. 6,407 of the quarter's 9,341 deaths are a single UCDP entry for West
  Darfur that lasts until 7 November; without it, 19% were dark. The place had 7 passes in
  each of the three quarters the event spans, so its own verdict does not change.
- 2025 Q2 is split because coverage came back during it, in April 2025 (Khartoum's first
  image in this archive was on 6 April).
- 97% of the deaths UCDP recorded in 2025 Q4 were in El Fasher district, almost all in
  October [confirmed in UCDP's file], the month the Rapid Support Forces (RSF) claimed
  control of El Fasher, North Darfur's capital.[^fasher] Free radar was looking by then:
  none of that quarter's deaths fell in the dark.
- 2023 Q1 has fewer than five events and is withheld. Other 2022 and 2021 quarters are in
  the table file.

Table: `sudan_by_quarter.csv` (country, year, quarter).

**Exact places only.** The ledger keeps events placed within 25 km or at a district's
centre (UCDP `where_prec` 2 and 3), and a district centre can sit in a different
0.25-degree square (about 28 km across) than the fighting. Rerun with `--max-precision 1`,
keeping only events UCDP places at the spot itself, the dark quarters hold: 2024 Q1 to
2025 Q1 were 89% to 98% dark (against 84% to 97% with every event).
[confirmed for this archive] The earlier quarters move up: 2023 Q2 17% (6%), Q3 59% (44%), Q4 48% (35%). So the
vaguely placed events sat in seen squares more often than the exactly placed ones, and the
2023 shares above are, if anything, low. Exact places hold about seven in ten of 2024's
recorded deaths and one in six of 2025's, since most of the El Fasher deaths are placed
within 25 km. Table: `sudan_by_quarter_exact_place.csv`.

[^fasher]: Al Jazeera, "Concerns for civilians high after RSF claims control of Sudan's
    el-Fasher", 27 October 2025,
    https://www.aljazeera.com/news/2025/10/27/concerns-for-civilians-high-after-rsf-claims-control-of-sudans-el-fasher

## 2026 so far: UCDP's monthly early data (17 December 2026)

UCDP's Candidate Events Dataset releases events each month, before the yearly dataset
checks them (file `GEDEvent_v26_01_26_09.csv`, January to September 2026, 16,633 events,
downloaded 17 December 2026 from `ucdp.uu.se/downloads`). Counted the same way, at each
event's own point, in the Planetary Computer archive:

**From January to September 2026, 5 of 13,644 located events and 10 of 50,738 recorded
deaths fell where free radar was dark, all of them in Chad in the first quarter.**
[confirmed for this archive] Sudan had 372 located events and 2,838 deaths in those
months, none in the dark. With Sentinel-1C delivering since April 2025, the hole that held
90% of Sudan's 2024 deaths had closed by 2026.

- These are early data. UCDP's candidate events can be revised, merged or dropped before
  the yearly release, and the ledger above should be rerun on that release.
- 2,207 events with a vague location were left out, as above.
- Files: `candidate_2026/` (country and year only).

## Events the coarse map left out (17 December 2026)

The tables above place events in Natural Earth's coarse 110m country outlines, which drop
small territories, islands and stretches of coast. That left 8,029 events from 2021 to
2025 (and 782 from 2026) uncounted, and they could have hidden dark events. They were
recounted with Natural Earth's most detailed outlines (10m, `gapwatch exposure --outlines
10m`), judged the same way at each event's own point:

**The left-out events were almost all seen. Of 7,680 recovered events from 2021 to 2025,
with 45,461 recorded deaths, 3 events and 3 deaths fell where free radar was dark (in
Colombia, 2023 and 2024). In 2026, 1 of 745 recovered events was dark.**
[confirmed for this archive]

| Year | Events added | Dark | Deaths added | Dark | Dark share of deaths, coarse map | With finer outlines |
|---|---|---|---|---|---|---|
| 2021 | 187 | 0 | 689 | 0 | 0.1% | 0.1% |
| 2022 | 98 | 0 | 304 | 0 | 1.2% | 1.2% |
| 2023 | 1,311 | 2 | 15,427 | 1 | 2.6% | 2.3% |
| 2024 | 3,027 | 1 | 16,060 | 2 | 6.8% | 5.7% |
| 2025 | 3,057 | 0 | 12,981 | 0 | 4.2% | 3.9% |

Adding them only lowers the world's dark shares, because the recovered events lay where
radar kept looking. With them counted, 1 to 6% a year of the conflict deaths recorded at a
known place fell where free radar was dark in 2022 to 2025 (0.1% in 2021), not 1 to 7%. None of the recovered events are
in Sudan, so Sudan's numbers and its 85% share of dark deaths from 2022 to 2024 stand. 349
events (37 in 2026) are outside even the most detailed outlines, at sea. Files:
`finer_outlines/` (per year only).

## Caveats

- UCDP records what reached its sources. A place nobody reported from has no events, so
  this cannot count fighting that was both unrecorded and unseen.
- An event that lasts several days or months is counted in the quarter it began. 0.4% of
  the placed events run into a later quarter, but they hold 9% of the deaths.
- UCDP's 2025 data are its first release for that year and may change.
- One archive only. NASA's copy at the Alaska Satellite Facility (ASF) agreed with this one
  closely on the country ledgers, but this event count has not been repeated there.
- Events are judged at their own point. A point near the edge of a satellite's strip of
  ground can fall either way, so a single country-year with few events can move. The
  totals above rest on thousands of events.

**Counted again on 26 December 2026** with new code that shares nothing with `gapwatch`
(`tools/recount.py deaths`), on every placed event of 2021 to 2025: `recount.csv`. The
world's shares are the same to the decimal (1.2%, 2.3%, 5.7% and 3.9% for 2022 to 2025). Three
things a reader of the 90% should know:

- It is 89% if every event UCDP lists under Sudan is counted. The coarse outline gives three
  2024 events near the border, with 57 deaths, to a neighbour.
- Nearly all of the dark deaths of 2024 were in places with no pass at all, not one or two.
- **It is 2024 only.** From 15 April 2023 to 31 March 2025, the war's first two years, 82% of
  Sudan's placed events but 47% of the deaths were dark, because West Darfur kept its radar.

**Sudan is not the only country with a large dark share.** Argentina (85%, one gang in one
city), the Central African Republic (26%) and Chad (21%) also had one from 2022 to 2024. Sudan is
the only large war with one: of the 28 countries with at least 1,000 placed deaths in those
years, 26 had under 10% dark.

**Tested with a second event list on 26 December 2026** (`second_list/`). Insecurity Insight
records attacks on hospitals, schools, aid workers and camps. In 2024, 87% of its incidents in Sudan
were where free radar was dark, against 91% of UCDP's events. It was 71% in 2023 and 36% in 2025,
against 63% and 37%. [confirmed for both lists, one archive] It tests where the violence was, not
how many died. One test failed: outside Sudan, 3.5% of its 2022 incidents were dark, and we had said
at most 3%. The 85% and the world's 1 to 6% still rest on UCDP alone.

Files: `exposure.csv` (country, year), `totals.csv` (per year), `meta.json` (settings and
left-out counts), `unplaced.csv` (events and deaths with and without a usable place, per
year; made with `scripts/unplaced_deaths.py`), `unplaced/` (the lowest and highest answer for those deaths).
