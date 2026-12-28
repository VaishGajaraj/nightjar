# Validation pass: gapwatch, Sudan radar and the radar post draft (17 December 2026)

What was checked, how, and what changed. Scope: `gapwatch/`, `sudan_radar/`, the findings
they feed in `MANIFESTO.md`, `EDITORIAL.md`, `RETRO.md`, and the unpublished draft
`posts/drafts/02-the-war-europes-free-radar-didnt-see.md`.

This file is a record of checking our own work. `gapwatch` counts how often Europe's free
Sentinel-1 radar satellites photographed each country; `sudan_radar` tested whether that
radar could spot burned villages in Sudan. Here each headline number was rerun from its
real public source, each outside source was read again, and every mistake found is listed
with its fix.

## Headline numbers rerun from the real sources

UCDP is the Uppsala Conflict Data Program, a public record of conflict events; GED is its
Georeferenced Event Dataset. SHA-256 is a fingerprint of a file: two files with the same
one are byte for byte the same.

| Claim | How it was rerun | Result |
|---|---|---|
| UCDP GED 26.1 is the file the conflict ledger used | Downloaded `ged261-csv.zip` again from `ucdp.uu.se/downloads` and compared SHA-256 | Byte-identical (zip and CSV) [confirmed] |
| Sudan 2024: 645 events, 589 dark; 6,224 deaths, 5,607 dark | Fresh 2024 events from that download, `gapwatch exposure --at point --areas SDN,TCD`, live Planetary Computer search | Identical, row for row; Chad 2024 identical too [confirmed] |
| World totals per year (`ledger/conflict/totals.csv`) | Summed from `exposure.csv` | All five years match |
| Sudan holds 85% of dark deaths 2022 to 2024; without Sudan under 1% a year | Recomputed from `exposure.csv` | 85.5%; 0.9%, 0.3%, 0.3%, 0.0% [confirmed] |
| 97% of Sudan's 2025 Q4 deaths in El Fasher district | Recomputed from the fresh UCDP file | 60,713 of 62,603 (97%), all of them in October [confirmed] |
| Khartoum: 28 passes in 2021, none in 2023 or 2024 | Live Planetary Computer search over a small box on the city centre | 28 in 2021, all Sentinel-1B; 0 in 2023; 0 in 2024 [confirmed] |
| First free radar image of Khartoum after the war: 18 April 2025 | Same search, March to April 2025 | **Wrong for this archive.** Sentinel-1C imaged the whole box on 6 April 2025, then 18 and 30 April. NASA's copy (ASF), searched on 16 December, listed 18 April as its first; ASF can't be reached from here now, so that is not rechecked. |

(ASF is NASA's Alaska Satellite Facility, which keeps its own copy of the radar archive.
Planetary Computer is Microsoft's copy.)

## Citations

All 12 outside sources in the draft were read again on 17 December 2026, and all exist:
the European Space Agency's (ESA's) May and November 2022 talks and Sentinel-2 facts page,
the Sentinel-1C pages, CEOBS (the Conflict and Environment Observatory), MERIP (the Middle
East Research and Information Project), UNOSAT CE20231504SDN (a UN satellite-centre
report), Capella Space, the Purdue poster abstract, the Copernicus forum thread, and arXiv
2506.14730. So does the Al Jazeera source in the conflict ledger. Seven supported their
sentences as written. Five needed changes:

- **Capella Space (biggest).** The draft said Capella "imaged Khartoum's airport for its
  customers from April 2023". The case study (28 September 2023) uses archive images from
  before 15 April and change between 20 and 29 May 2023, and names no customers. Reworded
  to what it says; footnote dated and linked.
- **Sentinel-1B.** "Failed and could not be recovered" rested on the May 2022 talk, which
  still allowed for recovery. Now: stopped working in December 2021, mission declared over
  in July 2022 (November 2022 deck, slide 3).
- **ESA's additions outside Europe.** Added "some small targets" and that some of the
  earthquake zones are in Africa, as the May 2022 slide says.
- **Copernicus forum.** One user asked, not "users".
- **November 2022 deck.** The footnote had the wrong event name. It now gives its title,
  authors (Miranda, Potin, Martino), the ESA land training course and the address.
- **May 2022 talk.** It lists nine ESA authors and gives nobody's role, so "ESA's mission
  manager" became "an ESA talk led by Pierre Potin".

## Other fixes

- The `ledger/conflict/README.md` headline said 91% of Sudan's 2024 deaths were dark. The
  table says 90% (5,607 of 6,224). 91% is the share of events. Headline corrected.
- The 6 April date is now used in the draft, `MANIFESTO.md`, `EDITORIAL.md`,
  `sudan_radar/docs/radar_blind_spot.md`, `RETRO.md` and the conflict ledger, each marked
  as one archive. The draft lost its "three days after the anniversary" line.

## The Yale set: "41 burned" checked against Yale's own report (17 December, second pass)

This pass was prompted by the write-up's reading of Yale's news page, which says "at least
28 of 41 communities ... were depopulated following arson attacks ... between 31 March and
12 June 2024". The report itself (Yale's Humanitarian Research Lab, HRL, with NASA Harvest,
March 2026, the PDF linked from that page and cited in
`sudan_radar/data/events_yale_hrl_2024.csv`) was read again:

- Executive summary: the Rapid Support Forces (RSF) "razed at least 41 rural farming
  communities north and west of El-Fasher, Sudan between 31 March to 12 June 2024"
  [confirmed].
- Same summary: "28 (68 percent) of these communities appear to have no visible pattern of
  life" since the razing [confirmed]. The news page's 28 is this count, not a count of
  villages razed inside the window.
- The report's word is "razed". Its signs are burned, charred and discoloured structures
  and repeated burning. It gives no per-community dates and does not count burn scars per
  community. Ten were razed more than once.

**Verdict.** "41 burned" overstated the wording, not the dates. Changed to "razed" in
`sudan_radar/README.md`, `sudan_radar/docs/fire_flags.md`, `EDITORIAL.md` (idea K), the
radar post draft, and two reading-list notes. `MANIFESTO.md`, the first draft post and
`sudan_radar/docs/critique.md` already said razed. The write-up's own correction (that up
to 13 of the 41 fell outside the window) does not hold against the report. So it was
corrected in `research/2026-12-17-findings-in-context.md`, and the roadmap no longer plans
an "in-window subset" rescore. The event table's `kind` column keeps the schema value
`burned`; it is a category name, not a quoted claim.

**Does the AUC 0.21 need a caveat?** (AUC is a score from 0 to 1 for how well a test tells
two groups apart; 0.5 is no better than a coin flip.) Not for dating. The main test takes
"before" pictures from before 31 March and "after" pictures from after 12 June
(`search.plan_stacks`). So where in the window each village was razed cannot move it, and
all 41 were razed in the window by the report's account. Two smaller caveats, now stated in
the critique:

- The amendment 5 dry-months step test only looks at dates up to 31 May. A village razed
  between 1 and 12 June has no "after" date in that series. The report gives no
  per-village dates, so how many is unknown [unverified].
- 13 of the 41 show reduced or near-normal life afterwards. Rebuilding or new crops could
  blur the after-pictures at those sites. That would not change the result registered in
  advance, but a split of the 28 against the 13 is a cheap check, added to the roadmap
  [unverified].

## The June caveat, bounded (17 December, third pass)

The second pass left one caveat unverified: the amendment 5 step test uses radar dates
only up to 31 May, so a village razed between 1 and 12 June has no after-date in it. The
fire record from VIIRS (a NASA and NOAA satellite sensor that flags fires), already
downloaded for `sudan_radar/docs/fire_flags.md`, gives each site's fire-flag dates inside
its own window (1 km circles, the same run). Of the 41 North Darfur sites, 23 had a flag;
22 of them were first flagged by 31 May and fewer than 5 between 1 and 12 June, none
after. 18 had no flag. So for at least 22 of 41 a fire came before the step test's last
date [likely: a fire flag is not the razing date, and the 18 unflagged sites are unknown].
The step test's failure is not explained by June razings among the flagged sites. Recorded
in `sudan_radar/docs/critique.md`. Counts only; per-site dates stay in the `local/` folder,
which git ignores.

## Full rerun by land area, 19 December 2026

The crisis ledger (36 countries) and the world ledger (140 countries, six parts) were rerun
from 2019 on the live Planetary Computer archive with the new area columns, on GitHub
Actions (runs 50437463372 and 50437461357; read back through the new `ledger-print` job).
[confirmed for this archive]

- **Same data:** every one of the 1,116 crisis and 4,340 world country-quarter square
  shares came out identical to the committed ledgers, and `scripts/global_share.py`
  rebuilds `ledger/world/global.csv` from them byte for byte. Only the pass counts moved,
  in 6 crisis and 349 world rows (for example Argentina 2019 Q2, 277 to 254), with no
  share changing. The archive's scene list has changed since 16 Dec. The committed pass
  counts are kept.
- **By land:** in 2022 Q1, 26.5% of the world's land was dark (35.8 million km², 27
  countries at least 25%), against 25.5% by square. On average over 2022 Q1 to 2025 Q1 it
  was 24.2%, against 23.5%. Russia 64 to 67% by land (60 to 64% by square). Canada crosses
  25% in 2022 Q1 (25.2%, 20.8% by square). NASA's archive moves less: 28.0% to 28.2% in
  2022 Q1.
- **Crisis countries:** at most 3 points (Libya 70% to 73%). Sudan's worst quarter is 92%
  by land (91% by square). No crisis country-quarter crosses the 25% line, so the seven
  dark spells are unchanged.

The area columns are now in `ledger/ledger.csv` and `ledger/world/ledger.csv`. The world
total by land is `ledger/world/global_by_area.csv`. The published tables by square stay,
with the land figures beside them.

## Code review, 19 December 2026

**"Share of land" counted grid squares, not land.** The ledger's `share_below_minimum` is
the share of 0.25 degree squares below three passes, with each square counted alike. But
squares shrink toward the poles, and a border square that holds a sliver of a country
counts in full. `weigh.land_share` then multiplies that square share by each country's
true area, so the world figures carried the square count's bias. The ledger now also
writes `area_share_below_minimum` and `area_share_with_none`, which weigh each square by
the land inside it (`coverage.cell_weights`). `weigh` reads them when present.

This was rerun for 2022 on the live Planetary Computer archive for the four countries
where it matters most. The square shares came out identical to the committed ledger, row
for row, so this is the same data. [confirmed for this archive]

| Country | Dark, 2022 Q1-Q4, by square (as published) | By area |
|---|---|---|
| Russia | 60.6%, 63.0%, 62.3%, 63.1% | 65.5%, 66.2%, 65.0%, 66.0% |
| Canada | 20.8%, 18.7%, 14.6%, 15.2% | 25.2%, 22.3%, 17.4%, 18.1% |
| Kazakhstan | 59.6% each quarter | 58.4% to 58.5% |
| Mongolia | 75.7%, 66.9%, 73.5%, 78.9% | 76.4%, 66.9%, 74.1%, 79.9% |

The bias runs the other way from what the review guessed. Russia's and Canada's dark land
lies in their larger, southern squares, and the far north was imaged. Together these four
add about 1.3 million km² of dark land in 2022 Q1 (about 0.9 points of the world's land).
So the world headline of 25.5% (34.4 million km²) is, if anything, low, not high. Russia
reads 65 to 66% by area in 2022, against the published 60 to 64%. The published figures
stand as computed by square until the world ledger is rerun in both archives with the new
columns (the six-part `world` job). The low-latitude crisis countries, Sudan's 91%
included, move by under a point. [likely]

**Searches now reach past the place they judge.** Two searches only listed picture
outlines that touched the place itself, so a pass whose outline stopped a few km short was
never fetched. They were the conflict and people count's "outlines 15 km wider" column
(`exposure.py`), and the swath-edge image check (`scripts/edge_image_check.py`, which
searched about 1 km around each city; a swath is the strip of ground one pass covers).
Both now search the full 15 km (`hcommon.grid.grown_bounds`). The margin-0 counts, which
every headline uses, cannot change, since an outline must cover the place to count. Reruns
on the live archive:

- The edge image check, 2022 and 2023, same 150 cities: it found 193 and 184 more passes
  stopping 0 to 15 km outside a city. Microsoft's terrain-corrected image had no scene
  reaching the city for any of them, and still no city-quarter changed verdict (7.0% and
  5.8%). [confirmed for these 150 cities]
- The people count at each city's own position: see `ledger/people/README.md`.

## Real data check

`tools/check_real_data.py`: 0 problems. Every tracked file under `sudan_radar/data/` names
its public source on each row (Yale Humanitarian Research Lab tables, placebo windows on
the same sites). The only random numbers outside tests are seeded resampling (bootstrap
and permutation tests in `common/src/hcommon/stats.py`) and a seeded sample of which
cities to check in `scripts/edge_image_check.py`. Neither makes data. ("Seeded" means the
random draw starts from a fixed number, so anyone can repeat it exactly.)

## Not checked here

- The NASA-archive (ASF) counts, including its 18 April date: that host can't be reached
  from this environment.
- Wad Madani, El Obeid and El Fasher dates after the gap were not searched again.

## Sudan radar AUC without the three mismatched windows (19 December 2026)

Rerun on real Sentinel-1 RTC scenes (radar pictures corrected for the shape of the
terrain) from Planetary Computer, with village outlines from the Yale report's appendix F
kept in `sudan_radar/local/` (which git ignores). Three burned rows (yhrl24-28, -29, -34)
carry their own time windows, while their placebo controls (the same ground in earlier
years) copy the standard one. Two of the three were scored.

| Check | Result |
|---|---|
| Primary AUC, 2024 against 2021, as scored | 0.204 (published 0.21) [confirmed] |
| Same, without the three pairs | 0.188, 95% 0.09 to 0.30 [confirmed] |
| Same, controls given matching windows | 0.240, 95% 0.14 to 0.35 [confirmed] |
| Against 2020: as scored / without / matched | 0.272 / 0.246 / 0.291 [confirmed] |

(The "95%" ranges are the spans the true score most likely falls in.) The finding stands:
burned villages did not score higher than the same ground in earlier years. Details and
the method are in `sudan_radar/docs/critique.md`; code is
`sudan_radar/scripts/window_check.py`.

## 23 December 2026: fresh re-review (coverage ledgers)

The four coverage findings were checked again from nothing, with new code that uses none of
gapwatch's own functions. The fresh count of the live archive (Microsoft Planetary Computer)
drew 4,000 random points per country inside a finer set of outlines (Natural Earth 1:50m),
fetched every scene itself, and called a "pass" one numbered orbit of one satellite.

| Finding | What was redone | Verdict |
|---|---|---|
| World: 21% to 25% of land dark, 2022 Q1 to 2025 Q1; 0.7% to 2.9% in 2019 to 2021; 21.9% with no pass | Every figure and all 31 dark spells recomputed from the committed tables: identical. Live recount of 31 country-quarters (table below) | holds |
| World: "Europe kept full coverage" | 30 countries times 13 quarters recomputed, all 0%; live recount of Poland and Ukraine, 0% | holds |
| World: Russia "60 to 64%" dark | Recomputed: 59.4% to 64.1% | corrected to 59 to 64% |
| World: land mode "about 28%, the same in both archives" | Recomputed from the committed table: 28.7% and 28.3% | corrected to 28 to 29% |
| World: the failure of Sentinel-1B explains the gap | New test, `scripts/which_satellite.py`: in seven of eight countries all of the 2023 dark land had been covered only by 1B in 2021; in Russia 93% | holds; Russia in part. The text that said the archive "cannot say" is replaced |
| One satellite, 2016 against 2023: 37% / 1.5% / 24% dark | All of 2016 counted again on the live archive. 175 countries identical. China had been left out without a word | corrected to 35% / 1.4% / 23% (no pass: 19% and 22%) |
| Capitals and cities that went dark | Ten cities searched again by point: same counts (Windhoek 67, was 66) | holds |
| Crisis: seven dark spells, Sudan's worst quarter 91% | Recomputed; live recount of Sudan, Chad, Libya, South Sudan, Colombia, Eritrea | holds |
| Crisis: "2022 Q1 is darker nearly everywhere" | Counted: 15 of 38 countries darker, 17 the same, 6 lighter | corrected |
| Crisis: ESA was still changing 1A's plan in spring 2022 | ESA status reports 389, 398 and 403 read | holds [likely]; sources added |
| Crisis: the second archive agrees in 1,115 of 1,116 country-quarters | NASA's archive can't be reached from here | not rerun |
| Blind: Guyana 56%, Venezuela 42%, Angola 33%, Colombia 28% "had no free look of either kind" | Recomputed; live recount of eight country-quarters gives 61%, 46%, 34%, 28% | numbers hold, words corrected: this is fewer than three looks of each kind. No look at all was 47%, 4%, 4% and 8% |
| NISAR: at most 0.2% of any crisis country below three looks, July to September 2026 | Recomputed from the committed table; release dates read on ASF's own pages. NASA's catalogue can't be reached from here | table holds; the catalogue count was not rerun |
| NISAR: "Sudan had 143 passes" | The count covered the whole search rectangle around Sudan, neighbours included | withdrawn |
| Plans: November 2026 plan against archive; the forecast | ESA's files read again with separate code, 8 countries; same files give the same forecast for 5 countries | holds as of 17 December; a newer plan has since filled part of North Korea and China |

Live recount, share of land with fewer than three passes (fresh count / ledger, by land):

| Place and quarter | Fresh | Ledger | Place and quarter | Fresh | Ledger |
|---|---|---|---|---|---|
| Sudan 2021 Q3 | 0% | 0% | North Korea 2026 Q2 | 13% | 12% |
| Sudan 2023 Q2 | 84% | 85% | China 2024 Q1 | 16% | 16% |
| Sudan 2025 Q2 | 10% | 10% | China 2025 Q4 | 2% | 2% |
| Chad 2022 Q1 | 85% | 84% | Australia 2022 Q1 | 42% | 42% |
| Chad 2025 Q4 | 18% | 18% | Japan 2023 Q2 | 1% | 0% |
| Libya 2022 Q2 | 75% | 74% | Philippines 2023 Q1 | 0% | 0% |
| South Sudan 2024 Q2 | 37% | 38% | Angola 2022 Q2 | 89% | 89% |
| Colombia 2024 Q3 | 14% | 14% | Namibia 2022 Q2 | 64% | 65% |
| Eritrea 2023 Q4 | 15% | 18% | Canada 2022 Q1 | 26% | 25% |
| Russia 2021 Q3 | 3% | 3% | United States 2023 Q3 | 2% | 2% |
| Russia 2023 Q3 | 68% | 67% | United States 2024 Q2 | 7% | 7% |
| South Korea 2023 Q4 | 31% | 29% | Solomon Islands 2023 Q1 | 97% | 100% |

Guyana, Mongolia, Fiji, Ukraine and Poland agreed within 2 points too. The one that did
not is Vanuatu, 2019 Q3 (17% fresh, 33% in the ledger): the ledger's coarse outline holds
only its largest islands. Forty points in Russia were also asked for one by one, so that no
long result list was involved, and all forty gave the same number of passes. So no scenes
are being lost when a search runs over many pages.

**Bugs fixed.** None changes a published share.

- `passes` and `platforms` in the country ledgers counted everything in the search
  rectangle, not the country (`ledger.py`). The committed columns still do, and are now
  labelled so; new runs count only passes that touch the country.
- Reading ESA's plans, a short new file erased the rest of a longer older one, and days that
  no file covered were not reported (`plans.py`). With only the files up to 16 November, the
  old code saw 458 of Sentinel-1D's 1,136 planned stretches for the rest of the month. The
  published plan tables were not affected (same count with old and new code).
- `watch.py` said nothing about places whose search had failed; it now names them.
- `one_satellite.py` now names the countries it leaves out.
- A download cut off in the middle, after all retries, stopped a whole ledger run instead of
  leaving out one country (`cli.py`, `catalogue.py`).

## 23 December 2026: fresh re-review (conflict, people, sea, islands, first image)

A reviewer who did not trust the earlier passes recounted these findings with new code
that uses none of `gapwatch`'s counting functions: its own archive reader, its own
geometry, and the public source files downloaded again. Everything is for one archive,
Microsoft Planetary Computer.

| Finding | What was redone | Verdict |
|---|---|---|
| Conflict: 1 to 6% of deaths dark | Every UCDP GED 26.1 event of 2021 to 2025 recounted from a fresh download (121,587 read, 18,444 without a usable place). 150 random placed events outside Sudan, 2022 to 2025, checked one by one in the live archive: 0 dark, as expected from a dark share under 1%. Every placed event of 2022 to 2024 in Yemen, the Central African Republic and Chad: Yemen's dark events and dark deaths are identical to the ledger each year, and the other two differ only by events near a border that the coarse outline gives to a neighbour. Argentina, Mozambique and Colombia: 40 random events each, dark shares within 5 points of the ledger | **Corrected.** The figures are right, but the wording was not. They are shares of deaths *recorded at a known place*. 52% of all recorded deaths have no usable place and can't be checked. And 2021 was 0.1%, not 1 to 6% |
| Conflict: Sudan 90% in 2024, 85% of dark deaths | All placed Sudan events of 2021 to 2025 against every live scene: dark events 1, 69, 232, 589 and 246 and dark deaths 39, 332, 2,355, 5,607 and 6,000 by year, each identical to the ledger, and by quarter too. 85.5% from `exposure.csv` | Holds |
| First image: Sudan 53% and 88% with none, Ukraine 2 days | All 1,422 Sudan events (no country outline applied): 53.0% with no image, 87.6% in 2024. All Ukraine events of 2022 to 2025: median 2 days, none without an image; inside the outline the same 21,248 events and the same yearly medians. Philippines 2019 to 2025: same medians. Optical: 40 random Sudan events, median 3 days, none missing; 40 in Ukraine, 5 days | Holds. Page title changed: it said "never got" an image, but the test stops at 120 days |
| People: 4.5% to 4.9% dark, 2022 to 2024 | Totals re-added from the country table. The four quarters of 2023 recounted with a different population map (Kontur) on all 195,932 live scenes: 4.7%, 4.2%, 4.6% and 4.5%, average 4.5% (344 million). The GHSL files could not be downloaded: the JRC server says it is temporarily unavailable. The grid's total does match the UN's: 7.81 billion counted plus 174 million left out in 2022 | Holds for 2023 by an independent count. 2022, 2024 and 2025: arithmetic only |
| Sea: South China Sea about half, Spratlys 79%, Paracels 98% to 100% | Six zones, four quarters each (2020 Q2, 2021 Q4, 2023 Q3, 2024 Q2), live: South China Sea 54% to 57% (ledger 51% to 54%), Spratlys 79% to 81% (78% to 79%), Paracels 100% (100%), Solomons 58% and 99% (56% and 99%), Guam 68% to 96% (same), North Sea 0% (0%). The small difference is that the ledger also counts coast squares whose centre is on land | Holds |
| Islands: five Pacific states almost never imaged | Wide boxes round eight places, every imaging mode, 2019 to December 2026. Nauru and Niue: no scene at all. Tuvalu and the Cook Islands: none before October 2026. Marshall Islands: one pass, early 2024, over 36% of the land. Guam: full passes each quarter equal the ledger's in every quarter with one. Scenes that cross the date line are stored correctly split | Holds |
| Listed city-dwellers, faults | Totals re-added from the committed country tables; all match. No new search | Holds (arithmetic only) |

**The deaths with no usable place.** 596,757 of 1,157,048 deaths from 2021 to 2025
(`ledger/conflict/unplaced.csv`). 79% are in Ethiopia and Ukraine. As a rough test, each
was given the dark share of its whole country's land in that quarter: the world's share would
then be 0.0%, 0.5%, 1.9%, 6.5% and 3.5% for 2021 to 2025. The 2024 figure is too high,
because most of what it adds is Russia, whose dark land is mostly Siberia. So "mostly not"
survives; the exact share of *all* deaths is not known.

**Also corrected.** Ethiopia was listed with "no dark events"; it had 2 of 1,428, with no
deaths. One UCDP entry of 6,407 deaths in West Darfur, running from April to November 2023,
makes up most of Sudan's 2023 Q2. Without it that quarter is 19% dark, not 6%, and the
year 31%, not 17%. The conflict page now says so. The faults page still credited a talk to
ESA's "mission manager", which this file had already withdrawn.

**Code fixed, no published figure changed.** `EXPOSURE.md` said events were judged in their
grid cell when they were judged at their own position. `latency.py` would have counted an
event from the last 120 days as "no image", and reused a scene list saved in the middle of
a year. `sea_ledger.py` would have reused an old count after a zone's box was redrawn. Each
has a test that fails on the old code.

## 26 December 2026: chain of evidence for the war and first-image claims

All counted with `tools/recount.py`, which shares no code with `gapwatch`. Still one archive,
Microsoft Planetary Computer, unless the row says otherwise.

| Finding | What was redone | Verdict |
|---|---|---|
| Conflict: 1 to 6% of placed deaths dark a year, 2022 to 2025 | All 103,143 placed events of 2021 to 2025, everywhere, against the live archive (`ledger/conflict/recount.csv`) | Holds: 1.2%, 2.3%, 5.7%, 3.9% |
| Conflict: Sudan 90% in 2024, 85% of dark deaths | Same count, by UCDP's own country name | Holds. 89% this way, 90% inside the coarse outline. 2024 only: 17% in 2023, 8% in 2025 |
| First image: 53%, 88%, 2 days, 2 days | Every Sudan and Ukraine event for radar, every Sudan event for photos (`ledger/latency/recount.csv`) | Holds |
| Seven dark spells | Worked out again from NASA's table, now saved (`ledger/second_archive/crisis.csv`) | Holds in both archives |
| Libya: 69% dark in late 2024, none in 2025 | Read from the ledger | **Corrected.** 70% in the last quarter of 2024 and still 70% in the first quarter of 2025; none from April 2025 |

## 26 December 2026: chain of evidence for the world, people, Pacific, sea and forecast claims

Counted with `scripts/world_recount.py`, which shares no counting code with `gapwatch`: every scene of all 31 quarters,
worldwide, from the live archive. NASA's copy was read from saved job logs (`ledger/second_archive/`).

| Finding | What was redone | Verdict |
|---|---|---|
| World: 21% to 25% of land dark | All 31 quarters counted again, and NASA's rows for 175 countries added up | Holds. By land it is 22% to 27% both ways. NASA's copy gives 25% to 28%, and 0.8% to 3.9% before 2022 |
| World: land mode "28 to 29% in both archives" | Read by quarter | **Corrected.** That is the average. By quarter it is 26% to 30% |
| World: the failed satellite explains the gap | New test for the whole world (`ledger/world/who_covered.csv`) | Holds for 92% of the dark land. **Not for North Korea:** from mid-2022 to early 2024 about two thirds of its dark land had been covered by the satellite that kept working |
| People: 352 to 383 million, China the most | Counted again on Kontur's map, 2022 to 2025. The EU's map could not be downloaded | Holds |
| Rio "for a year"; 13 to 16 passes a quarter in 2021 | Every pass over the city, 2021 to 2025 | **Corrected.** Two and a half years without a pass; 7 or 8 passes a quarter in 2021 |
| Pacific: "US territories and Compact states went dark" | Thirteen places counted again live; seven towns read in NASA's copy | **Corrected.** True of Guam, the Northern Marianas and Micronesia. American Samoa did not change and Palau got better |
| Japan 1%, South Korea 7% | Same | Holds as averages. They hide Okinawa and a quarter when South Korea was 31% dark |
| South China Sea about half, Spratlys 79%, Paracels 98% to 100% | All 17 zones, all 31 quarters | Holds |
| The forecast for 17 December to 3 January | First nine days laid over the live archive (`ledger/plans/forecast_test_2026-12-25.csv`) | **Failed** for North Korea and China |

## 28 December 2026: the war deaths with no exact place

The doubt written on 26 December was that 52% of the recorded deaths "can't be checked". They can be, as a lowest and a
highest answer (`ledger/conflict/unplaced/`, rules written first in `docs/preregistration_unplaced.md`).

| Finding | What was done | Verdict |
|---|---|---|
| Conflict: most wars were still in view | Lowest and highest share for all 1,157,048 deaths of 2021 to 2025, placed or not | Holds for all recorded deaths: at most 38% were dark in any year from 2022 to 2025. "Almost all" is not shown |
| Conflict: 85% of dark deaths are Sudan's | The same, against every other country's highest | **Corrected.** True only of deaths with a known place. For all recorded deaths it could be 6% to 87% |
| Ethiopia and Ukraine: where the unplaced deaths were | Both countries' own land, in Microsoft's copy and NASA's | No dark square in Ukraine in any quarter from 2022 to 2025, in either copy. None in Ethiopia in 2022, when 98% of its unplaced deaths of 2022 to 2025 were recorded |
