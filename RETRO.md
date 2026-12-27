# Retrospective, 16 December 2026

A record of checking our own work. Each entry re-checks the main claims from scratch
against the original sources, and says what was wrong, what held and what changed. The
first entry is from 16 December 2026, after about two days of work; later ones follow
in date order.

Labels as elsewhere: **confirmed** (seen in an original source or archive that day),
**likely**, **unverified**.

Terms: Sentinel-1 is Europe's free radar satellite pair (Sentinel-1A and 1B), run by
the European Space Agency (ESA). Its archive has two copies: Microsoft's Planetary
Computer and NASA's Alaska Satellite Facility (ASF). AUC is a score from 0 to 1 where
0.5 is a coin flip.

## The short version

- The core finding holds, and got stronger. Free Sentinel-1 produced no usable image
  of Khartoum, Wad Madani or El Obeid in 2023 or 2024, in either archive, in any
  product type, raw data included (confirmed).
- The cause is clearer than I wrote, and less dramatic. Every 2021 image of those four
  cities came from Sentinel-1B (confirmed). Central Sudan was never on Sentinel-1A's
  plan. When 1B failed, its coverage went with it. ESA's plan for one satellite added
  earthquake and volcano areas in Africa but not central Sudan (confirmed from ESA's
  own slides). "Dropped out of the plan" was the wrong phrase: it was never in 1A's
  plan. (Wrong too, see 26 December 2026 below: 1A imaged these cities in 2016.)
- Two claims in the draft post were wrong and had to change before publishing. The
  UNOSAT (UN satellite centre) product I cited is a **cultural heritage** damage
  assessment, not "the UN's comprehensive damage assessment of Sudan". And "coverage
  came back with more passes than before the war" is false for El Fasher.
- The exploratory radar "hint" (burned villages go darker in VH, the cross-polarised
  radar signal) is weaker than I presented it. The land around the villages darkened
  too. Compared with that land, the villages lost about 0.3 dB (decibels, a unit of
  signal strength), not 0.4.
- The negative results (AUC 0.21, the failed step test) hold. But five amendments
  were written on the day the data was first seen: a "forking paths" problem (trying
  versions of a test until one works).

## 1. The zero-image counts

Re-run today, at city-centre points, in both archives, for every product type.

| City | Planetary Computer GRD, 2021 / 2022 / 2023 / 2024 / 2025 | ASF, all product types incl. raw, 2023 to 2024 |
|---|---|---|
| Khartoum | 28 / 1 / 0 / 0 / 33 | 0 |
| Wad Madani | 37 / 1 / 0 / 0 / 66 | 0 |
| El Obeid | 28 / 0 / 0 / 0 / 30 | 0 |
| El Fasher | 24 / 0 / 0 / 0 / 15 | 129 entries, see below |
| Kyiv | 219 / 113 / 116 / 106 / 322 | 243 GRD |
| Gaza | 170 / 86 / 86 / 78 / 250 | 182 GRD |

What I checked and what it showed:

- **Product types (confirmed).** Was there raw (Level-0) or SLC data where the processed
  images (GRD and RTC) were missing? For Khartoum, Wad Madani and El Obeid, ASF lists
  nothing at all in 2023 to 2024, not even raw downloads. The satellite did not record
  there.
- **El Fasher is an edge case (confirmed).** ASF lists 62 raw files a year from
  Sentinel-1A's descending track 138 (a fixed path it flies), every 12 days. The
  processed images from the same passes (which exist, and are in both archives) stop
  short of the city. ASF's outlines for raw data are rough shapes of the whole
  recording, and the city sits at their eastern edge. So the radar passed close by,
  but the usable strip of ground (the swath) did not reach El Fasher. The one usable
  image in 2023 to 2024 is from track 65 on 5 October 2024 (in ASF; Planetary Computer
  does not have it). Whether the raw data could be reprocessed to reach the city is
  **unverified**, and probably not: a swath is a swath.
- **Counting unit (fix).** The archives count products (frames), not passes, and two
  neighbouring frames from one pass can both touch a point. So Kyiv's 243 is "243 image
  products", not 243 passes; the post must say so or count distinct dates. Planetary
  Computer gives 222 for Kyiv over the same two years, ASF 243; each is right for its
  own archive.
- **The gap began in early 2022, more than a year before the war (confirmed).** The
  draft says so. It is the most important caveat and must stay prominent.
- **2025 return (fix).** Khartoum and Wad Madani got more images in 2025 than in 2021.
  El Fasher got fewer (15 against 24). "More passes than before the war" is wrong as a
  blanket statement.

## 2. The cause

- **Confirmed:** Sentinel-1B became unavailable on 23 December 2021 (ESA, Living Planet
  Symposium 2022, Potin slides).
- **Confirmed:** ESA's single-satellite plan says Sentinel-1A was already "close to its
  max. capacity". It added "tectonic areas and priority volcanoes, in South America,
  Africa and New Zealand" and Antarctic ice. In Europe "all potential Sentinel-1A
  passes are already part of the standard plan". Sudan is not mentioned. The slides do
  not list what was cut.
- **Confirmed (new today):** every 2021 image of Khartoum, Wad Madani, El Obeid and El
  Fasher in Planetary Computer is from Sentinel-1B. Central Sudan was covered only by
  1B.
- **Likely:** the blind spot is a side effect of 1B's failure plus a full 1A plan, not a
  decision about Sudan. **Unverified:** whether anyone asked ESA to add Sudan after
  April 2023. I have not asked ESA.
- **What I got wrong:** the draft and the blind-spot doc said central Sudan "dropped out
  of the plan". It was never in 1A's plan. That is a better story, not a worse one:
  nobody removed Sudan; nobody added it. (Wrong too, see 26 December 2026 below.)

## 3. The Sahel comparison

- Holds as a result from one archive (Planetary Computer only, confirmed). Not checked
  in ASF. Spot check today: N'Djamena kept 53 images in 2023 against 58 in 2021; Bamako
  30 against 30. That fits "Chad lost the side nearest Sudan".
- Weakness: I drew the comparison boxes myself, and a box's share of dark squares
  depends on where its edges are. The gap monitor (`gapwatch/`) replaces hand-drawn
  boxes with country outlines.

## 4. "The UN used only paid imagery"

- **Wrong as written.** UNOSAT product CE20231504SDN (10 December 2025) is a damage
  assessment of **cultural heritage sites** in Sudan (museums, archaeological sites,
  mosques, churches), not a full damage assessment of the country.
- What holds (confirmed): it names only commercial optical sensors (GeoEye-1,
  WorldView-1/2/3, Pléiades, Pléiades Neo) and mentions no radar or Sentinel data. It
  also says UNOSAT uses "open-source imagery and procured imagery when possible", so
  "only paid imagery" is too strong even for this product.
- Fix: cite it as one example, correctly named, and say what it shows: a UN damage
  assessment of Sudan's heritage sites in 2023 to 2025 relied on commercial optical
  imagery.

## 5. Other claims in the draft post

| Claim | Status | Fix |
|---|---|---|
| "243 images of Kyiv and 182 of Gaza" | Confirmed in ASF (GRD products) | Say "image products", name ASF |
| "Of Khartoum, none" | Confirmed, both archives, all product types | Keep. Strongest line in the piece |
| El Fasher "imaged once, on 5 October" | Confirmed in ASF only | Say "once in NASA's copy of the archive" |
| First Khartoum image 18 April 2025 by a satellite < 5 months in orbit | Corrected 17 Dec: 6 April 2025 in Planetary Computer (18 April was NASA's copy); Sentinel-1C launched 5 Dec 2024 | Fixed |
| "for the whole planet, every six to twelve days" | Overstated | "most of the world's land, every 6 to 12 days" |
| Gaza damage estimates "newsrooms relied on" built on Sentinel-1 | The paper is confirmed; newsroom reliance is not sourced | Cite a newsroom that used it, or drop "newsrooms relied on" |
| ESA "adjusted the rest of the world around priorities such as earthquake zones and volcanoes" | Confirmed, but it also implies cuts the slides don't list | "added earthquake zones and volcanoes; Sudan was not among them" |
| "dropped from a plan" | Wrong | "covered only by the satellite that failed" |
| UN assessment used only commercial imagery | Wrong product, overstated | See section 4 |
| "Coverage came back with more passes than before" | False for El Fasher | "came back in 2025; around Khartoum, more often than before" |
| "has no free radar before and after, and never will" | Overstated: 2021 "before" images exist | "no free radar from the time it happened" |
| "what the rest of us could check for ourselves stopped at Sudan's edges" | **Wrong.** Found by the gap monitor's 2023 backtest: free Sentinel-2 optical saw 98% of Sudan at least monthly, even July to September | "the free all-weather record stopped at Sudan's edges"; say what optical can and cannot show |
| Title "The war nobody could see on radar" | Overstated: commercial radar saw parts of it | "The war Europe's free radar didn't see" |
| CEOBS and MERIP quotes | Checked 16 Dec in an earlier pass | Re-check word for word before publishing |

## 6. The village study and its negative results

- **AUC 0.21 (first run) holds.** It is a clean negative: in the rainy season, burned
  sites changed less than the same places did in 2021. The simulation that predicted
  0.86 was far too kind, and the critique already says so.
- **The failed step test (amendment 5) holds.**
- **Forking paths (new, serious).** Amendments 1 to 5 were written on 16 December, the
  day the data was first seen, each after a look at results. Each is honest and
  documented, but together they are a search for a test that works. The VH
  "shift" score (AUC about 0.80) was found after trying VV and VH (the radar's two
  signals), step and shift, and both signs. How well it would do on new data is
  unknown.
- **The VH hint is partly regional (new).** In 2024 the rings of land around the
  villages darkened in 92% of cases, more often than the villages themselves (86%). The
  VH `shift` score already measures village compared with ring, so the regional part is
  taken out. What is left is about -0.29 dB in 2024 against about +0.2 dB in the
  comparison years: real in this data but small. And its season (the start of the
  rains) changes villages and fields differently whether or not anything was burned;
  amendment 6 already lists that weakness. Earlier notes said "about 0.4 dB", which was
  the raw village change, not the contrast; the contrast is about 0.3 dB.
- **Satellite and track, re-checked (confirmed).** Every image in the event year
  (2024, with its 2023 lead-in) and in both comparison years (2020, 2021) is from
  relative track 138, descending, at about 04:13 UTC: Sentinel-1A in the event year,
  Sentinel-1B in the comparison years. Same viewing angle, so a track change is ruled
  out. A small calibration difference between 1A and 1B is not, but the score is a
  change within one year's series, which cancels a constant offset.
- **Small sample.** 37 to 38 event sites from one source (Yale HRL, its Humanitarian
  Research Lab). A paired bootstrap (resampling the sites 3,000 times) on the
  village-minus-ring VH change gives AUC 0.75 (95% interval 0.61 to 0.86) against 2021
  and 0.78 (0.65 to 0.89) against 2020. The intervals exclude 0.5 but cannot account
  for the search that found this score, so the honest reading stays "worth testing on
  new events", nothing more.

## 7. Process

What went well: pre-registration (writing the test down) before the first real run;
negative results written up the same day; locations kept out of the repository; every
claim labelled.

What went badly:

- Speed over checking. Reading the product title would have caught the UNOSAT
  mislabel; I cited from search results and a glance at image credits.
- Stories ran ahead of evidence. The EDITORIAL list called the VH result "the first
  faint signal" before the ring breakdown showed most of it was regional.
- One archive per claim, in places. The Sahel comparison and the 2025 return rest on
  Planetary Computer alone.
- Rule from here: no claim goes into a draft until it is read in the original source,
  not a search snippet; every count names its archive and its unit.

## 8. What changed today because of this

- The draft post's errors are listed above; the draft has been corrected and marked
  "not ready".
- I considered a new amendment to score village minus ring, then found amendment 6
  already does; no change to the pre-registration.
- EDITORIAL entry D re-labelled.
- `gapwatch/` (the coverage monitor) counts a square as seen only when a swath covers
  its centre, which avoids the El Fasher edge problem by design.

## Follow-up, 16 December 2026 (after the coverage ledger)

- **Quotes re-checked word for word.** CEOBS, the Conflict and Environment Observatory
  (21 May 2025): "a failure of the ESA's Sentinel-1 satellite meant that the data
  required for Sudan was unavailable". MERIP, the Middle East Research and Information
  Project (11 Feb 2026, Van Den Hoek): "In this case, we saw very clear gaps over a
  stretch of Africa, which included Sudan." Both match the draft.
- **"The only public mentions I found" was wrong.** Two more turned up. A Purdue
  graduate poster on wartime Khartoum (fall 2026) says radar "was limited by a gap of
  more than two years in image coverage"; a February 2026 thread on the
  Copernicus Data Space forum asked about holes in the 2022 to 2025 radar mosaics
  (stitched monthly maps). The draft now cites both, and the claim of being first is
  narrowed to "nobody had counted it across countries or named where it fell".
- **A claim I nearly added and cut.** While adding the ledger to the draft I wrote
  "wherever the dead satellite had been the only one looking, nobody looked". Bogotá
  and Cúcuta were Sentinel-1B only in 2021 and Sentinel-1A covered them in 2023, so
  the sentence was false. The draft says the narrower true thing.

## Second follow-up, 16 December 2026 (after the world ledger)

- **"The blind spot is Sudan-specific" was wrong.** I wrote it after comparing Sudan
  with the Sahel, Tigray and eastern Congo, places I picked. A ledger of 173 countries
  (`gapwatch/ledger/world/`) shows about a fifth of the land counted went dark from
  2022 Q1 to 2025 Q1, across about 20 countries on four continents. Luanda and Astana
  had no data for three years in both archives. Corrected in EDITORIAL (A and new H),
  ROADMAP, `sudan_radar/docs/radar_blind_spot.md` and the draft. What survives: the
  Sahel's other wars kept coverage, Sudan was one of the darkest pieces, and nobody
  patched it after April 2023.
- **A correction recorded here was never made.** The follow-up above says the false
  sentence "wherever the dead satellite had been the only one looking, nobody looked"
  was replaced in the draft. It was still on main; it is replaced now. Lesson: check
  the file, not my note about it, before saying a fix is in.
- **The headline grew once Russia was counted.** The first world ledger left out
  Russia, the United States and Fiji and said "about a fifth". With them counted, the
  answer is nearly a quarter of the world's land outside Antarctica; Russia alone is
  about a third of the dark area.

## Retrospective, 17 December 2026 (after the fire and one-satellite work)

Vaish asked for another hard look. I re-ran each headline on every measure the repo
already holds, looking for a claim that rested on one choice of mine.

- **The three-pass line holds, and the headline gets plainer.** Every "dark" figure in
  gapwatch used one untested line I drew: fewer than three passes a quarter. The ledger
  also records squares with no pass at all: 21.9% of the world's land had none in a
  typical quarter of 2022 Q1 to 2025 Q1, against 23.5% under three, and 0.7%
  in 2019 to 2021. Sudan 82% against 83%. So the hole was not thin coverage; it was no
  images at all. [confirmed for this archive] (gapwatch critique 44)
- **The one-satellite comparison, merged hours earlier, was overstated.** It said Sudan
  was about as dark when one satellite flew in early 2016 (89%) as in 2023 (83%), so the
  2022 plan simply brought the 2016 map back. On the no-pass line, 22% of Sudan got no
  image in early 2016 and 82% in 2023; Chad 2% and 46%, Angola 40% and 86%. Worldwide,
  land under three passes fell from 37% to 24% while land with no pass rose from 20% to
  23%. The 2023 plan widened regular coverage and stopped the occasional passes that
  had still reached Sudan. Corrected in the world README, editorial finding L, the
  ROADMAP and draft post 2. [confirmed for this archive] (critique 45)
- **The fire miss rate was quoted at the wrong distance.** The editorial plan said the
  most-used open fire check "misses close to half" of confirmed burnings. Close to half
  (43 to 44%) is NOAA's product within 1 km. The most-used check, NASA's within 2 km,
  missed 29% of the same villages in Yale's own records. Both are floors, because the
  confirmed lists were partly found with fire data. Corrected in `fire_flags.md` and
  editorial finding K. [confirmed for these 55 villages]
- **What holds after this pass:** the 2022 to 2025 gap and its size in two archives; the
  zero-image counts for Sudan's cities; the people counts (5.5 to 5.8% of
  city-dwellers with no image at all, against 6.2 to 6.9% under three passes); the
  swath-edge check; Europe's 0% dark; the negative village results and the failed
  planted-area signal.
- **What is still weak, in order of how much it could move a headline:**
  1. Every coverage count is one mission: "dark" means dark to free Sentinel-1. Canada's
     RADARSAT Constellation, Japan's ALOS-2 and commercial radars are not counted; their
     archives are not open.
  2. Counts use catalogue outlines, not pixels. The edge check settled this for people
     at 150 cities, not for the land shares.
  3. The 2016 comparison and the fire test are in one archive or one product each.
  4. The village radar test used one track and early-rains windows only; coherence and
     L-band are untested.
  5. Who chose the 2022 plan's additions is not in anything I have read.
- **Lesson.** Twice today a conclusion rested on one measure when the data held a
  second that disagreed (the threshold, and the fire distance). Before writing a
  comparison up, run it on every measure the data already has.

## Review of the manifesto, the flight ledger and the access ledger, 17 December 2026

Vaish asked for another hard look. An independent reviewer, not given my conclusions,
read the manifesto, the flight-tracking ledger and the access ledger against their
sources. What it found, and what changed:

- **The manifesto said more than one archive shows.** The Kyiv (243) and Gaza (182)
  counts are NASA's copy only and cover calendar 2023 and 2024, not "the two years after
  15 April 2023". "Nearly a quarter" of the world's land is one archive; it is now "a
  fifth to a quarter" (21 to 26%), against 1 to 3% in 2019 and 2020 and under 1% in
  2021, with the two-archive figure (about 28% of 139 countries, land mode) beside it.
  [confirmed against `gapwatch/ledger/world/global.csv` and `radar_blind_spot.md`]
- **A quote I could not find.** The manifesto quoted Lo et al. (Stanford, 2026) as
  saying "many events are likely undetected". Read in the paper itself today, that
  sentence is not there. Replaced with two sentences that are (coverage "is limited to
  locations where there are ground stations"; "the lack of detection is more likely due
  to lack of information"), cited to the PDF. [confirmed, read in the paper]
- **The manifesto's flight bullet was out of date** ("planned; hosts not reachable")
  after the ledger was merged. Now it gives the result and the radar overlap.
- **Over-general and unsourced lines.** "In the restrictions on record, governments kept
  their own access" is now limited to Gaza 2023 and the Middle East 2026. The Chinese
  sanctions claim now has its own access-ledger row (30, May 2026, via CJR, the Columbia
  Journalism Review; the notice itself not read). "A company whose biggest customer is
  the government" had no source; the ledger now says what CJR says: defense and
  intelligence is Planet's fastest-growing business.
- **Access ledger labels.** Rows 2 and 21 showed summaries of fetched pages inside quote
  marks; they are now marked as paraphrases, and row 2 is likely, not confirmed. Row 4a
  ("shutter control never invoked") is likely: an absence cannot be confirmed from
  outside. The Iran comparison is muddied by Sentinel-1C and 1D entering service between
  the two windows; it now says so and claims only that free coverage did not fall.
- **The flight ledger.** NIC counts (NIC is the accuracy figure each aircraft reports
  with its position) included ground positions and were not shared by area; fixed and
  recounted (finding M moved from 13, 8, 8 to 12, 10, 8 of the top 15). Northern Cyprus
  was missing from the Mediterranean list. Two points are now in the findings: heavy
  jamming can itself remove positions, so "not measurable" can mean interference as
  well as no receiver; and Lebanon and the Palestinian territories look measurable only
  because they share squares with Israel and Cyprus. Per-square day files are no longer
  published. The reviewer also suspected area-sharing explained Liechtenstein and
  Switzerland's high low-NIC shares; it does not (sharing scales counts, not shares),
  and that is now written down.
- **What holds:** H1 and H2 as published; heard and unheard counts were identical in all
  35 recounted days; no satellite (ADS-C) positions in the archive; the radar ledger.
- **Still weak:** the flight ledger is one network (adsb.lol); its 1 degree grid cannot
  speak for small countries; the low-NIC ranking is exploratory and not checked against
  NOTAMs (official notices to pilots); the pre-registration commit lives on a branch,
  because tags could not be pushed.

## Validation pass, 17 December 2026 (radar and gap work)

Asked to check that the work is real and nothing is made up: I reran a sample of
headline numbers from the sources, re-read the cited pages and reran the data guards.

- **Zero images of Khartoum, Wad Madani, El Obeid and El Fasher in 2023 and 2024:**
  holds. A fresh search of Microsoft's Sentinel-1 archive at each city's Natural Earth
  position found no pass in either year. As a control, the same search found 222
  images of Kyiv over 2023 and 2024, exactly the published figure, and 8 passes over
  Khartoum in June to August 2025, after coverage came back.
- **Country ledger rows:** Sudan, Chad, Angola and Russia, all four quarters of 2023,
  recounted from scratch. Every value (share under three passes, share with none,
  passes) matches the published ledgers digit for digit.
- **World headline:** recomputed from the ledgers: 23.5% of land under three passes and
  21.9% with none in 2022 Q1 to 2025 Q1 (135 million km2, 176 countries), 1.4% and
  0.7% in 2019 to 2021. Holds.
- **People:** a fresh download of Natural Earth's populated places has 7,342 places.
  At their listed positions inside country outlines they hold 2,271 million people,
  exactly the ledger's total, and the 6.9% (156 million) and 6.2% (141 million) dark
  figures recompute from `at_point.csv`.
- **Fire check:** `fire_check.py summary` reproduces 31 of 55 villages flagged (23 of
  41 and 8 of 14). It reads the saved scan; the scan itself was not repeated from
  NOAA's archive in this pass.
- **Citations read again:** ESA's Sentinel-1B end-of-mission article (fault on 23
  December 2021, published 3 August 2022, "adjusting the Sentinel-1A observation
  plan"); the November 2022 slides ("Giving priority to Copernicus Services and
  Participating States", Miranda, Potin, Martino); the May 2022 Living Planet talk (no
  war or crisis category); the FRINGE 2023 slides ("tuned to preserve time series
  worldwide"); the Sentinel-1C and 1D data-opening notices; ESA mission status report
  417; NPR on the Gaza limit; Breaking Defense on the Ukraine suspension. Each says
  what the repo quotes.
- **One fix:** ESA's observation-scenario page now returns 404 (not found) at the cited
  address. The quote still checks in a stored copy; the access ledger row now says the
  page has moved.
- **Synthetic data:** `tools/check_real_data.py` finds no made-up data outside
  `tests/`; the claim checker passes on both drafts.
- **Nothing retracted in this pass.**

## The jamming self-blinding test, 17 December 2026

The question: does jamming hide itself, by silencing the aircraft that would reveal
it? Pre-registered (commit 9c43659) and run the same night. Not supported under its own
rule. Design faults: the median was the wrong summary for a share that sits at 1.0 in
most squares, so a real but concentrated drop could not move it, and the p value ended
up measuring how many squares tilt down, not by how much. The entry rule (200 judged
positions a day) shut out the very days in question; that bias was stated beforehand
but was larger than expected (324 square-days, 255 of them under 90% heard). An
independent review found both, and found that part of the drop sits on a few
conflict-period days when traffic itself fell. Next time: choose the summary after
seeing how the outcome is spread on days not used in the test, and let a day enter on
flown traffic, not on what was heard.


## Validation pass on the manifesto, the access ledger and the flight ledger, 17 December 2026

Asked for after the jamming test: the same reruns and citation checks.

- **Numbers rerun from scratch.** One flight-tracking sample day (15 June 2025) was
  downloaded again from adsb.lol's archive and recounted. The per-square file came out
  byte-identical to the stored one, with the same 59,644 trace files and position types.
  The country-quarter ledger and the radar-and-flight overlap were rebuilt from the
  stored days and matched the committed files exactly. The Iran and Gulf box counts
  (1,176 and 1,439 Sentinel-1, 10,014 and 10,117 Sentinel-2, 61 days each) and the Gaza
  counts were rerun against Planetary Computer and matched. The Ukraine counts matched
  only over a 7-day "week before", not the 6-day test window; both are now given.
- **Citations re-read.** Three separate reviewers re-opened every manifesto footnote and
  access-ledger row. All sources were reachable and none was invented. Fixes:
  - Manifesto: the claim that governments kept their access during the Gaza 2023
    restrictions was not in the sources; it now rests on the 2026 case only, where
    Bloomberg quotes Planet. "Nobody decided to stop watching Sudan" became "no record I
    found shows anyone deciding". World shares restated exactly (21 to 26% from 2022 to
    early 2025; 3% or less in 2019 to 2021). "Every EU country" now notes Malta is too
    small to count. The claim of being first now matches the narrower wording already in
    this file and names the poster and forum thread that noticed the gap first. The
    Stanford paper's venue is from its file name only; the authors explain its quiet
    region as aircraft avoiding the fighting; and "no listeners" is marked as my
    inference. The ESA slides' event was mislabelled (Advanced Training Course, not
    Living Planet). The Iran counts now carry the new-satellite caveat. Bellingcat's
    pages show no confidence labels, so only Khthon is credited with them. The access
    ledger has 37 rows, not 36.
  - Access ledger: row 5 no longer says Planet called the Gaza cuts standard protocols
    (that phrase was about catalogue quality); row 11's 96 hours now cites Al-Monitor,
    and its label names only CJR; row 18c's quote keeps the source's doubled "like";
    row 21 quotes the source instead of paraphrasing and gives effective dates (when
    each took effect); the Ukraine outage is "about five days", not "a week"; shutter control is
    placed in the 2020 rule rather than "since the licensing regime began"; claims that
    something is absent say "I found no"; NISAR's catalogue line no longer names CMR.
- **Synthetic data.** `tools/check_real_data.py` and `posts/check_claims.py` pass; no
  result in these three parts rests on made-up data.

## Validation pass on the climate and extremism study, 17 December 2026

Asked for after both parts merged: the same reruns and citation checks. They are in
`climate_extremism/scripts/validate.py` so anyone can rerun them.

What held (confirmed, rerun today):

- Map positions. For PERSIANN, CMORPH and CHIRPS (three satellite rainfall records), the
  value our reader puts in each square matches the file's own latitude and longitude
  (differences below 0.00001 mm), so no axis is swapped or shifted.
- Inputs. Two years of PERSIANN and CMORPH (2005, 2019; 365 files each) and one year of
  CHIRPS (2012) were downloaded again from the publishers: monthly sums identical to the
  cache, to the last digit. The download of UCDP GED 26.1 (the Uppsala Conflict Data
  Program's event dataset) is byte-identical (same SHA-256 fingerprint), 417,968 rows.
  The event counts per area and season (14,047 events in the five treated areas) were
  recounted with plain csv and shapely, without the project's own reader: identical.
  Central Mali's rain-gauge files were fetched again: 2,854 station-days, identical.
- Reproduction. Every results table recomputes byte-identical from the caches. Made-up
  data: none outside tests/fixtures (CI guard clean).

What did not hold, and what changed:

- **A repeatability bug.** The Question 4 permutation test walked its groups in Python
  set order, which changes with each run's random string-hash seed, so the p-values
  moved slightly between runs (0.797 to 0.801 for H4a). Fixed in hcommon.stats
  (sorted order), with a test that runs it under three hash seeds. Both tests still fail
  by a wide margin (p about 0.80 and 0.88); no verdict changed.
- **An overstated headline.** The pre-registered test (H5) says "in all five areas the
  choice of rainfall record changed whether a study finds a link", but its intervals
  resample squares only. Resampling season-years too (unplanned, labelled as such)
  leaves a clear link in one area only, the Euphrates and Tigris, where two records find
  it and CMORPH does not; in the other four no record does. README, ROADMAP, the study
  README, critique and results were corrected; the pre-registered numbers are kept as
  computed, next to the check.
- **Citations.** All ten papers in `climate_extremism/research/literature.md` exist as
  cited, except one: the "2024 Burke update" is a chapter in
  the Elsevier *Handbook of the Economics of Conflict* (2.5% per standard deviation of
  adverse climate, not of warmer temperature). Kelley et al. call it the 2007 to 2010
  drought, not 2006 to 2010. Mach et al., Pham-Duc et al. and Weidmann were reworded to
  match the papers. An out-of-date line saying the event half was blocked was replaced.

## Validation pass, 17 December 2026 (geolocate)

The same reruns and citation checks.

- **Reruns.** Fresh copies of the events table (mauforonda/ukraine, same file hash) and
  of the Overture map (release 2026-12-16.0). The caption test (#104) reproduces every
  row. The first test (#88) does too with its own code, but not with the current code,
  because #104 added eight clue kinds and the committed tables were never rerun. Fixed:
  both versions are now stated in
  `geolocate/results/README.md`, the current-code tables are in
  `geolocate/results/rerun_17dec/`, and the summaries name both. Within ten sites rises
  from 31/21/50% to 38/28/71% (Kharkiv, Kyiv, Mykolaiv); the conclusion does not change.
- **Citations.** Every paper and tool figure in the geolocation survey was re-read at
  its source. Model accuracies (PIGEON, GeoCLIP, StreetCLIP, the vision-language model
  study) and the StreetCLIP licence matched. Three were wrong, now corrected: GeoSpy
  closed public access after 404 Media asked for comment, not "for that reason"; the
  Bellingcat tool's search distance is 100 m by default and at most 500 m; SPOT's 195 is
  queries from journalists, not 195 journalists.
- **Made-up data.** `tools/check_real_data.py` and `posts/check_claims.py` find no
  problems; made-up values appear only in tests.
- **Lesson.** When a later change widens a shared vocabulary, rerun the tables that
  depend on it in the same pull request, or say plainly which version made them.

## The jamming test, judged from the neighbours, 17 December 2026

What worked last session: the first jamming test was pushed before it ran, a reviewer's
three caveats were folded in, and the validation pass reproduced every headline number
from the raw archive.

What was weakest: the first test's entry rule. A day entered only if the square had 200
judged positions of its own, so it could not see the days jamming silenced (324
square-days left out). The finding said so, but a caveat is not a test.

What I corrected: a second test, pre-registered (commit 52366b3) before it ran, judges
each day from the eight surrounding squares, so the square's own quiet days enter. It was
not supported (median 0, p 0.94), and the 425 quiet days that now enter were not quieter
on days when the ring was jammed. The ring check reuses the first test's thresholds and
the shared permutation in `hcommon.stats`, so the only new code is the ring label.

Still weak: jamming wider than one square can silence the ring too, and that day still
drops out. The next way in would be counting aircraft that cross a square (heard before
and after), which needs per-aircraft tracks this ledger deliberately does not keep.

## Work session on the climate and extremism study, 17 December 2026 (evening)

- **What worked last session.** Refetching inputs and reproducing every table byte for
  byte caught one real bug (p-values depended on Python's string-hash order) and one
  overstated headline (5 of 5 areas became 1 of 5).
- **Weakest point.** That corrected headline, the one clear link along the Euphrates and
  Tigris, rested on an unplanned check whose interval still counted neighbouring squares
  as independent evidence.
- **Fix.** Wrote Amendment 1 with a pass mark before running anything. Added block
  resampling (resampling neighbouring squares together) to the shared
  `hcommon.stats.two_way_bootstrap` (tested on made-up data in the test file), and ran
  it on the real data with 1 x 1 degree blocks, the previous season's rain and event
  counts. The pass mark was met: the link holds for PERSIANN and CHIRPS (CHIRPS only
  just) and not CMORPH. The other four areas stay without a clear link. Earlier tables
  in tests.json are unchanged.
- **Still weak.** Years were resampled one at a time, so a run of bad years (the Islamic
  State's 2014-17 campaign) is not resampled as a block, and the result is about one
  event dataset. Next: GDELT against UCDP, and a placebo-year check.

## Placebo check on the Euphrates link, 17 December 2026 (night)

- **What worked.** With the pass mark written first, the result could not be argued
  around: Amendment 1's checks passed, Amendment 2's placebo did not, and the headline
  moves to unverified as written in advance.
- **What was weak.** Every check so far asked whether the link survived noisier
  intervals; none asked whether rain that cannot matter shows it too. Next season's rain
  does (a placebo: rain that falls after the events cannot cause them), for both PERSIANN
  and CHIRPS. So the link is a pattern shared across squares and years, not a
  season-by-season effect. The earlier "likely" label was too generous.
- **Correction.** Results page, study README, critique and ROADMAP now say unverified.
  `hcommon.stats.period_permutation` (shuffle whole periods) is shared for other studies.
  Lesson kept for every future link test: run a lead (future-value) placebo as part of
  the first pre-registration, not after.

## Second validation pass on the manifesto and flight work, 17 December 2026 (evening)

Numbers held: a second archive day recounted byte-identical, every flight output rebuilt
unchanged, and the manifesto's 7 to 15% and 84 to 93% recomputed from the ledger. Two
citation fixes: footnote 10 had shown Bloomberg's reported speech as a spokesperson's
quote, and ESA's observation scenario page now returns 404 (noted where cited). The log
is `adsb_ledger/VALIDATION.md`. Lesson kept: write "X reports that Y said", not "Y said",
unless the source prints Y's own words in quotation marks.

## Decisive retest of the Euphrates link, 17 December 2026 (late)

- **What worked.** I looked for the cause in the rainfall alone before touching the
  events again. Season-to-season persistence was too weak (lag-1 correlation 0.07 to
  0.17) to explain the placebo, while per-square trends carried 23% of PERSIANN's
  remaining variation there. That pointed to one test, written down with its pass mark
  first.
- **Result.** With a trend for every square, and last, this and next season's rain
  entered together, no record keeps a this-season link (PERSIANN -0.022, -0.059 to
  +0.018; CHIRPS -0.002, -0.031 to +0.023). The link is **retired**; no area holds one.
- **Reusable.** `hcommon.stats.residualize_panel`, `panel_slopes` and `panel_bootstrap`
  (fixed effects with optional per-unit trends, several inputs, block bootstrap) serve
  any panel study in the repo.
- **Lesson kept.** Climate-conflict slopes measured square by square need per-square
  trends and a next-season placebo in the first pre-registration. Fixed effects alone
  let a slow drying trend pass as a seasonal effect.

## Claims check on the climate project, 17 December 2026 (late)

Every number sampled from the real sources reproduced (21 of 21 checks, fresh years),
and no made-up data sits outside tests. Of 14 cited sources, 4 lines were fixed: Adams
2018 ("English-speaking" dropped), Eck 2012 (cited for what it shows), Selby 2017
(civil-war onset), and a note that the source behind the 2015 Liptako onset dates
Ansaroul Islam to December 2016 (a recheck with 2016 changed no result). Log:
`climate_extremism/VALIDATION.md`. Lesson kept: read the source in full before giving
an onset year, not a search result.

## Radar work session, 17 December 2026 (late evening)

- **Worked.** The validation pass reproduced every headline number from fresh downloads,
  and checking Yale's own report (not its news page) caught a wrong correction before it
  spread further.
- **Weak.** The Yale fix left a caveat as "unknown" when data already on disk could put
  a limit on it: the amendment 5 step test ends on 31 May, and the fire record gives
  dates. Now limited: at least 22 of the 41 had a fire flag by 31 May (`critique.md`).
- **Correct next.** The reversed AUC (0.21) is still unexplained. Amendment 7 fixes two
  tests before any data is pulled; run them next.


## Work session on the climate study, 18 December 2026 (GDELT against UCDP)

- **What worked last session.** One test written down first settled the Euphrates link,
  and the claims check reproduced every sampled number from fresh downloads.
- **What was weak.** The Amendment 3 write-up called the one Lake Chad placebo hit "of
  the size expected by chance" without counting. Counted now: 1 of 45 intervals in that
  table excludes zero, against about 2.25 expected at 95%. The sentence in
  `results/events/tests.md` now gives the count, and `climex.events.chance_hits` reports
  it for any such table, so every later panel test prints its own count.
- **The bigger weakness.** Every event test so far rested on one hand-built record
  (UCDP). Part 3 adds the largest open record built by computer from news reports,
  GDELT 1.0, pre-registered in `climate_extremism/PREREGISTRATION_gdelt.md` and pushed
  before any GDELT row was read.
- **Result.** GDELT follows UCDP month to month in 3 of 5 areas (Lake Chad 0.42, Liptako
  0.45, Euphrates and Tigris 0.65; Mali 0.28 just under the bar; southern Somalia 0.01),
  so the tracking test failed as written. With the Amendment 3 model GDELT shows no rain
  link anywhere: 0 of 45 intervals exclude zero, as predicted. The no-link answer no
  longer rests on UCDP alone (`climate_extremism/results/gdelt/tests.md`).
- **Reusable.** `hcommon.gdelt` (fetch, filter and read GDELT daily files for any area
  and event type), `hcommon.stats.block_bootstrap_corr` (two monthly series, block
  bootstrap) and `climex.events.decisive_panel` (the Amendment 3 model on any event
  outcome).
- **Lesson kept.** Six days are missing from GDELT's own archive. A fetch log that
  records "not found" separately from errors made that visible instead of a silent gap.

## Dropouts at cruise on jammed days, 18 December 2026 (early)

What worked: the second jamming test merged cleanly, and the claims check on the flight
and manifesto work found only two source wordings to fix. Weakest point: findings O and
P count 15-minute slots, so an aircraft that loses its position for a minute or two
still counts as heard, and the write-up rightly said O should not be cited outside the
repo until that was checked. Correction: checked the archive first (positions only, no
points without a position in 5.9 million), then pre-registered a test of gaps over 60
seconds at cruising height (commit ddda49b) and counted all 35 days again. Result: not
supported, a ratio of 1.05 with p 0.04; a quarter of squares double, mostly in the
regions of EASA (the European Union Aviation Safety Agency). Still weak: the day label
needs the square's own positions, and receivers are not in the archive.

## Work session on geolocation, 18 December 2026 (early, UTC)

What worked last session: the second validation pass reran the photo test end to end
from fresh downloads, every result file came out identical, and the sources and
licences all checked out.

What was weakest: the roadmap's one-line summary said both earlier tests "reproduce
exactly". The first test reproduces only with its own code; with today's wider clue list
its numbers rise. The detailed files said so, the summary did not.

What I corrected: the roadmap line now says which test reproduces how.

Then the next roadmap item, sign reading, as a fourth test with its plan pushed before
the run (commit 410a5ff). An open text reader found text worth looking up on 18 of 110
photos, all dashcam overlays or credits, and none matched a map name. That is too small
to judge, as the plan said it would be with fewer than five differing photos. The reader
is now shared as `hcommon.imagetext` for any study with photos.

Still weak: the photo set. Car photos outside towns carry few signs, so this sample
cannot test sign reading well; a fair test needs town-centre photos, chosen before
reading them.

## Fresh re-review of the checks, the site and the front page, 23 December 2026

Every tool, page builder, workflow and top-level document was read again from scratch.

- **The rerun tool could pass without comparing anything.** An empty table, a column missing
  on both sides or a misspelt check name all read as a pass. They now fail. The four live
  reruns were run again that day and all matched.
- **The claim checker let one label cover a whole list,** and did not see negative figures.
  Both fixed; no document in the repository was relying on either.
- **The made-up-data check read only `results/` and `ledger/` folders.** It now reads every
  data file, script and draft caption. It found nothing. It still reads words, not numbers.
- **The reading-list check accepted an address that was only mentioned in passing.** One
  cited page (Khthon's Sudan index) had never been logged as opened. It was opened, says
  what we quoted, and is now logged.
- **Workflows could go green after a crash,** because a failing command piped into another
  passed. Fixed in the coverage workflow; the NISAR job no longer hides its own failure.
- **Wording corrected.** The manifesto said 21 to 26% of the world's land; the file gives
  21.2% to 25.5%, so it now says 21 to 25%. It said flatly that nobody keeps these records;
  that is a claim about a search and is now labelled likely. The access ledger has 41 rows,
  not 37. The second draft post used a superseded count of people (228 to 265 million, a
  floor); it now uses 352 to 383 million.
- **El Fasher was not at zero.** Finding A, the second draft post and the draft video said four
  Sudanese cities had no free radar image in 2023 and 2024. NASA's copy holds one of El Fasher
  (section 1 above says so). The text is fixed and the video was made again, which also takes
  the project's old address off its cards.
- **Sources.** 49 cited pages, most of them picked at random, were opened and read against
  our sentence. 46 say what we say. Three did not match and were corrected: a Bellingcat
  quote that is not on the page, an 11.1% gain written as 11 points, and NISAR's return
  visits (the same places twice every 12 days, not once).
- **Front page.** The README listed folders before findings. It now says what the project is
  and what it found first.

## 23 December 2026: everything checked again from scratch

Seven reviewers each took one part of the repository and trusted nothing written before.
They recounted with new code, went back to the live public sources where those could be
reached, and read every script. Details are in the `VALIDATION.md` of each folder.

**Held:** the world and crisis radar counts, the number of people living in the gap, the sea
and Pacific island counts, the days until a first picture, NISAR's coverage, the fire flags
over burned villages, the planted-fields test, the footage search and the rainfall test.

**Corrected:**

| What we said | What is true |
|---|---|
| 1 to 6% of the world's war deaths fell where radar was dark | That is a share of the deaths recorded at a known place. 52% of recorded deaths have no such place and can't be checked |
| US aid promises to 25 Asia-Pacific countries fell 40% | 26 countries, 39%. Small programs had been left out. One $554M military record explains part of the fall |
| Rain gauges along the Euphrates nearly stopped after the Islamic State took over | They stopped in 2006, eight years earlier |
| Parts of Guyana and Venezuela had "no free look of either kind" | They had fewer than three looks of each kind. Land with none at all was less |
| The land that nobody sows moved with the fields | It is land the map does not mark as fields. Some may have been sown |
| The archive cannot say why the land went dark | In seven of eight countries tested, all of it had been covered only by the satellite that failed |

**Withdrawn:**

- "Burned villages changed less than the same places in other years." The score follows when
  the rains came that year, not what happened to the village. The radar test still failed.
- "Rain is not the reason for that." The test could not tell, because nearly every pair of
  years differed in rain in the same direction.
- "The emptied villages changed least." The same pattern was there before the attacks.
- "Sudan had 143 NISAR passes." The count included its neighbours.

**The lesson.** Earlier checks reran the same code on the same data, so they could only
find slips in copying. The errors above were in the question being asked: what a share is a
share of, what else changed that year, when the drop began. A check should start from the
sentence and ask what else could make it true.

## 26 December 2026: the chain of evidence behind the Sudan and war claims

Each claim was followed back to its source, and counted again with new code
(`tools/recount.py`). The counts held. Some of the words around them did not.

| What we said | What is true |
|---|---|
| Central Sudan was never on Sentinel-1A's plan | 1A imaged Khartoum, Wad Madani, El Obeid and El Fasher in 2016, before 1B took over, and Khartoum and Wad Madani three times in 2020. It could reach them. After 1B failed it was not turned back to them |
| Nobody chose to stop watching Sudan | I found no sign that anyone chose it. But ESA did choose where the one satellite left would look |
| Free radar saw El Fasher's siege once | Once in 2024. The siege ran until October 2025, and radar images of the city start again on 2 July 2025 |
| Two thirds of Sudan and three quarters of Darfur had no image in 2023 to 2024 | 77% of Sudan and 66% of Darfur. The old figures were for 2023 alone, over a box that took in neighbours |
| Eastern Congo kept 25 to 30 passes a year | About 50. The other places named kept 23 to 29 |
| Four crisis countries lost a third or more of their radar | Three lost about half or more. South Sudan lost 30% |
| 2024 was the year of Sudan's worst killing outside West Darfur | 2025 was far worse in the same list, most of it in El Fasher, when radar was looking |

**The biggest risk is the 90%.** It is right for 2024 only. It was 17% in 2023 and 8% in 2025.
Over the war's first two years, 47% of the recorded deaths that could be placed were dark.

**Links that were missing.** NASA's copy of the country table was never saved; it is now. The
checks of single cities in NASA's copy (16 December) were read by hand and still have no file.
No script was kept for two small steps in the war-death count: cutting UCDP's file to 2021 to
2025, and joining in the events the coarse map left out. The new count needs neither and gives
the same shares.

## 26 December 2026: the chain of evidence behind everything else

The same check was made for every other public claim. Each one now has a record in
[`evidence/`](evidence/) that runs from the sentence to the source, and a script refuses a new
finding without one. What was wrong:

| What we said | What is true |
|---|---|
| The radar forecast could warn of gaps in North Korea and China | It failed there. After nine days, 27 of the 51 squares it said North Korea would lose had already been seen, and 624 of 1,009 in China |
| One broken satellite explains the gap | Mostly. 92% of the land dark in mid-2023 had needed it. North Korea is different: most of its dark land at the worst was land the working satellite had stopped covering |
| US Pacific territories and treaty states went dark | Guam, the Northern Mariana Islands and Micronesia did. American Samoa did not change and Palau improved |
| Rio de Janeiro went without radar for a year | Two and a half years |
| Two rows of the access ledger | Withdrawn. One rested only on a leaked document. The other repeated a claim that a signed report contradicts |
| Our count is "the denominator under the jamming maps" | We counted one open network. The best-known maps use others |
| US aid figures for the 2026 budget year ran to about August | To June at the latest |
| Every return of US aid started with one narrow channel | Not in Thailand or Fiji |
| 298 aid claims, all checked | 117 were opened again today. 8 were wrong, 6 of them written and passed in the last two days |
| Most of Mali's rain gauges went silent in 2012 | Five of six in the centre and north. Across the whole country it was 5 of 18 |
| The radar test's score | Right, but it had never been saved to a file. It is now |

**What still can't be followed to the end.** The EU's population map can't be downloaded: its
server has been down since at least 23 December. The private village outlines are left out on
purpose. Most counts still come from one copy of an archive or one list of events, and each
record says so.

### The second round, same day: a separate method for claims that had one

| Claim | Second method | Result |
|---|---|---|
| Sudan 2024: 90% of placed deaths in the dark | Another event list, Insecurity Insight | 87% of its incidents. Backed, for where the violence was |
| Outside Sudan, almost nothing was dark | The same list | One pass mark missed: 3.5% in 2022, the limit was 3% |
| Flight tracking hears little over crisis countries | Another network, OpenSky, 2025 only | 9% against 100% in Europe. Backed |
| The gap was in the plan, not only the archive | ESA's own orders for 19 days of 2023 | 24% of land unplanned, 24% not pictured. Backed |
| North Korea's land was "dropped" by the working satellite | The same orders | Wrong word. It was still looked at, but too rarely |
| Guyana, Venezuela, Angola and Colombia were barely watched | Landsat photos, and Google's list of the same photos | Only Guyana holds. The others shrink by half or more |
| Darfur's radar signal "follows the weather" | Rain totals | Not shown. It matched in 5, 7 and 2 of 10. "Cannot show planting" holds |
| Mali's gauges went silent in 2012 | The gauges behind CHIRPS | 7 in 2011, 2 in 2012. Backed |
| Radar saw El Fasher once, on 5 October 2024 | None possible | Withdrawn. The search was read by hand and never saved |

ACLED, the largest other list of war deaths, was not used: its terms don't let software read
its files without a licence.
