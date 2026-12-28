# Editorial plan

This file is the plan for turning the work in this repository into posts on Vaish's
Substack. It lists the findings worth writing about, the rules every post follows, and
the posts in the queue. Drafts live in `posts/drafts/` until he reads the full text and
decides to publish. Nothing here is published automatically.

## The niche

**Proposed line:** *I test whether free satellite data can really document harm to
civilians, in the open, with code you can rerun, and I report it when it fails.*

Khthon investigates events: a grave, a village, a viral claim. This work investigates
the tools. Each post tests a tool an investigator would reach for, against harm that
others have already confirmed. That makes it a neighbour to Khthon, not a copy. Its
findings help Khthon, Yale's Humanitarian Research Lab, the Centre for Information
Resilience and anyone else who has to decide whether to trust a radar image or an NDVI
map (a satellite map of how green the plants are).

What sets it apart:

- **Methods are the story.** Each post answers "does this work, where, and when does
  it fail?"
- **Pre-registered.** The pass marks and success tests are written down before any real
  data is looked at, and posts say so.
- **Rerunnable.** Every number links to code in this repository that a reader can
  run.
- **Negative results get posts.** A free data source that fails in the rainy season
  is a finding worth publishing.

## What to borrow from Khthon

Read from Khthon's site and its Suakin piece (December 2026).

- **Structure.** A short content note, a concrete opening, background, the claim or
  question, the evidence step by step with figures, limits, and a closing position.
  Footnotes for every source, with the date each was read.
- **Confidence language.** Firm but careful: "almost certainly", "most likely",
  "probable". Here that maps onto the repository's labels (confirmed, likely,
  unverified), written in the text next to the claim.
- **Limits stated in the body**, not buried: what cannot be seen from above, what
  was not checked, who was not asked.
- **Restraint.** No sensational framing of real atrocities, and a closing ask to
  check before sharing.

## Rules for every post

- No coordinates, no maps of villages, camps or people, and no new detections.
  Totals and methods only.
- Every factual claim carries its label and a footnote.
- No made-up numbers in any post. Every number comes from real public data; made-up
  data stays in the code's tests, where it only checks that the code runs.
- Written in Vaish's voice: first person, plain words, real paragraphs of varied
  length, no em dashes, signed "V.".
- Nothing about his other professional work.

## Findings worth a post (running list)

Updated as the work turns things up. Each entry gives the hook, the evidence, and what
is still unconfirmed. Strongest first. A, B and C are drafted together as
`posts/drafts/02-the-war-europes-free-radar-didnt-see.md`; nothing is published.

Terms used below: Sentinel-1 is Europe's free radar satellite pair, run by the European
Space Agency (ESA). Radar sees through cloud and at night. A "pass" is one trip of the
satellite over a place. The two copies of its archive checked here are Microsoft's
Planetary Computer and NASA's Alaska Satellite Facility (ASF).

### A. Two years without radar: much of Sudan's war happened in a satellite blind spot

- **Hook.** In 2023 and 2024 Europe's free radar satellites took zero images of
  Khartoum. The same archive holds 222 of Kyiv over those two years.
- **Evidence (confirmed).** Khartoum, Wad Madani and El Obeid had no image in 2023 or
  2024 in Microsoft's copy of the archive, and neither did El Fasher. In the same copy, 77% of
  Sudan and 66% of Darfur had no image in either year. NASA's saved country table shows the
  same share of Sudan dark in 2024. Counted again 26 December 2026 with new code:
  `sudan_radar/results/recount/`. (An earlier version said two thirds of Sudan and three
  quarters of Darfur. That was 2023 only, over a box that took in parts of Sudan's
  neighbours.)
- **Not all of the war was in the dark.** West Darfur kept its radar. Only 17% of the
  deaths recorded in Sudan in 2023 were in dark places, against 90% in 2024 (finding M).
- **Why it is more than a footnote.** The gap began when Sentinel-1B failed in
  December 2021, more than a year before the war. I found no sign that anyone chose to stop
  watching Sudan in wartime; the war started inside a hole that already existed. But ESA
  did choose where its one remaining satellite looked, and Sudan was not on that list for
  the war's first two years. Others have mentioned the gap in passing (the Conflict and
  Environment Observatory, CEOBS; the geographer Van Den Hoek in MERIP, the Middle East
  Research and Information Project; a 2026 student poster at Purdue University). I found
  nobody who had counted it for Sudan or set it beside Ukraine [likely; a claim about my
  search]. Others have counted the wider effect of losing Sentinel-1B, for floods and for
  ports.
- **Corrected 16 December 2026: not Sudan alone.** See H. The gap ran across about 20
  countries. The story is that the war happened in one of the darkest pieces of a
  much larger hole, and nobody patched that piece.
- **The sharper version (one archive only, Planetary Computer).** It was not the Sahel in general. Mali, Burkina Faso,
  Niger and Tigray kept 23 to 29 passes a year in 2023 and 2024, and eastern Congo about
  50. The dark band sat over the middle of Sudan. Of these wars, the one with the most
  recorded deaths in those two years was the one that went mostly unwatched.
- **The turn in the story.** The UN's damage assessment of Sudan's heritage sites
  (Dec 2025) names only commercial optical satellites; a commercial radar firm imaged
  Khartoum's airport for its customers. Seeing Sudan's war from space depended on who
  could pay.
- **Cause.** Every 2021 image of central Sudan's cities came from Sentinel-1B [confirmed].
  When it failed, 1A was not turned to cover them [confirmed from the archive]. Corrected
  26 December 2026: this file said central Sudan "was never on 1A's plan". That is wrong.
  1A imaged Khartoum, Wad Madani, El Obeid and El Fasher in 2016, before 1B took over, and
  Khartoum and Wad Madani three times in 2020. So it could reach them.
- **Unconfirmed.** Whether anyone asked ESA to add Sudan after April 2023; how much of
  Sudan any commercial radar covered.
- **Safety.** City-level counts only.

### B. The satellite came back just before the war's second anniversary

- **Hook.** The first free radar image of Khartoum since the war began was taken on
  6 April 2025 by a brand-new satellite, Sentinel-1C. The war began on 15 April
  2023.
- **Evidence (confirmed, one archive).** Planetary Computer, rechecked 17 December 2026.
  An earlier date in this file, 18 April, came from a search of NASA's copy that was never
  saved, so it is no longer used.
- **Use.** A strong opening scene for post A, or a short standalone note.
- **Unconfirmed.** Nothing important; check the date once more against ESA's own
  catalogue before publishing.

### C. El Fasher's siege, with no radar in its first year

- **Hook.** From the start of the siege of El Fasher in spring 2024 to the end of that
  year, Microsoft's copy of the archive holds no free radar image of the city.
- **Evidence (confirmed in one archive).** `sudan_radar/results/recount/city_images.csv`.
  The same copy holds images of the city on seven days from 2 July 2025 until it fell in
  October 2025.
- **Withdrawn 26 December 2026.** This said radar imaged the city once, on 5 October 2024. That
  came from a search of NASA's copy that was read by hand and never saved, so nobody can
  check it. One saved table from NASA's copy fits an extra pass over part of Sudan that quarter.
- **Safety.** City level only; no imagery of the city in the post.

### D. The first faint signal: burned villages may go dark in cross-polarised radar

- **Hook.** After a failed pre-registered test, one exploratory number stood out. In
  23 of 37 burned villages the cross-polarised (VH, one of the two ways the radar
  sends and receives its signal) echo fell compared with the land around them, against
  8 and 5 of 39 in normal years.
- **Evidence (exploratory).** `sudan_radar/docs/critique.md`, amendment 5 result. The
  images were fetched again on 26 December 2026 and gave the same counts:
  `sudan_radar/results/radar_test/totals.csv`.
- **Why it is honest to write about now.** As a story about method: how a researcher
  stops himself from believing a result he found by looking, and pre-registers the
  direction (amendment 6) before testing it on new data.
- **Unconfirmed.** Everything about whether it is real. It could be season, the
  satellite's noise floor (the weakest echo it can measure), or shared weather. Must
  not be framed as a way to detect burnings.
- **Retrospective (16 Dec).** The surrounding land darkened in 92% of cases too; the
  change in the village compared with the land around it is about 0.3 dB (decibels, a
  unit of signal strength). Five amendments were written on the day the data was first
  seen, so this is the product of a search. See `RETRO.md`.

### E. When a pre-registered test fails twice

- **Added 23 Dec.** The better hook: the first test's reversed score (AUC 0.21) turned out
  to follow when each year's rains came. Two years with no burning swing from 0.96 to 0.17
  when one more image is let in (`sudan_radar/docs/critique.md`) [exploratory].
- **Hook.** Two pre-registered radar tests on the 41 villages that Yale confirmed burned
  (39 and 37 of them had enough images to score), two failures. What that says about free C-band radar (Sentinel-1's short wavelength)
  on thatched villages.
- **Evidence (confirmed).** First run (AUC 0.21) and the dry-months step test (VV AUC
  0.45 and 0.38 when run again on 26 December; 0.46 and 0.38 the first time), saved in
  `sudan_radar/results/radar_test/totals.csv`. AUC is a score from 0 to 1 where 0.5 means no
  better than a coin flip; VV is the radar's other, same-direction signal.
- **Unconfirmed.** Whether L-band (NISAR's longer wavelength) would do better; that
  needs NISAR passes over Sudan and a NASA Earthdata login.

### F. The blind spot reached southern Libya

The free radar gap was not only Sudan's. In the last quarter of 2024, 70% of Libya's
map squares got fewer than 3 Sentinel-1 looks. From April 2025 on, none did. Sabha,
the main city of the south, got 52 images in 2021, all from Sentinel-1B, and none at all
from 2022 to 2024 in both Planetary Computer and NASA's archive. The coast (Tripoli,
Benghazi) kept coverage. Same cause as central Sudan. Source: `gapwatch/ledger/ledger.csv`.
Status: confirmed in two archives, for Sabha and for the country share. Use as a paragraph in post 2, or a short follow-up ("the blind
spot was bigger than Sudan"). Reporting has linked southern Libya to the war next
door; that link is not checked here and stays out unless sourced.

### G. Three crisis countries lost about half or more of their free radar for three years, and a fourth lost 30%

The coverage ledger (`gapwatch/ledger/`) goes through every quarter since 2019 for the
36 crisis countries. Sudan, Chad, Libya and South Sudan each had a dark spell from 2022
Q1 to 2025 Q1: 13 quarters. In Chad, 46 to 47% of the map got fewer than 3 radar passes
a quarter for three years; in Libya 70 to 72%; in Sudan 82 to 85%; in South Sudan 30 to
31%, but for one quarter. The first quarter of 2022 was darker in Chad and Sudan. Colombia is the surprise outside Africa:
about 30% dark for two and a half years, in the east (Puerto Carreño had no Sentinel-1
data at all in 2022 and 2023 in NASA's archive; coverage came back on 15 August 2024).
Status: confirmed in two archives, for the country shares and the spot cities. A
2026 thread on the Copernicus Data Space forum asked why the monthly radar maps had
holes from 2022 to 2025 and was told it was Sentinel-1B plus a Europe-first plan;
nobody there named the places. This names them. Strongest as the data release that
goes with post 2, or a short standalone ("The map of where Europe's free radar stopped
looking, 2022 to 2025") with the table and no map of anything smaller than a country.

### H. Europe's free radar stopped looking at nearly a quarter of the world's land

From 2022 to early 2025, nearly a quarter of the world's land outside Antarctica (176
countries) got fewer than three Sentinel-1 passes a quarter, against 1 to 3% before
Sentinel-1B failed. In the mode used to image land, it was 28 to 29% on average in both
archives (26 to 30% by quarter). Russia is about a third of the dark area (59 to 64% of Russia was dark;
Moscow kept coverage, Novosibirsk had none); without Russia it is about 18%. The dark
pieces: southern Africa's interior, the eastern Sahara and the Nile, central South
America, Kazakhstan, Mongolia and North Korea, inland Australia. Luanda and Astana got
no free radar data at all for three years, in both archives. Windhoek, also covered
only by the dead satellite in 2021, was picked up again. Source:
`gapwatch/ledger/world/`. Status: the global share is confirmed in two archives for
175 countries (NASA's ASF gives 25 to 28%, 2 to 4 points darker, because it leaves out the sea-ice
mode used near the poles; in the land mode about four fifths of Russia went without, against 59
to 64% when the sea-ice mode is counted); the capitals and Novosibirsk are confirmed in
two. Worldwide, 92% of the land dark in mid-2023 had needed the failed satellite in mid-2021. North Korea is the
exception: from mid-2022 to early 2024 about two thirds of its dark land was land the working satellite had covered
and then looked at too rarely (26 Dec) [confirmed for one archive, and in ESA's own plan for 19 days of 2023]. The United States kept coverage. Strongest as the wide shot that opens or closes
post 2 ("Sudan was not the only place; it was the place with the war"), or as a
standalone data note with the quarterly table. Country and city level only.

**Who chose (16 Dec).** ESA's November 2022 mission-status slides say Sentinel-1A's plan was adjusted "to some extent only", "giving priority to Copernicus Services and Participating States to the Copernicus programme" [confirmed]. A user on Copernicus's own forum (Feb 2026) put it as "First priority has always been for European cover ... the rest is more or less on a best effort basis, with extra focus on 'seismically active' regions" [a user's words, not ESA's]. The dark regions in the ledger are mostly stable interiors far from Europe, which fits that rule [likely]. The ledger confirms the first half: every EU country, Norway, Iceland, Britain and Switzerland had 0% dark in all 13 quarters (390 country-quarters), and so did Ukraine, Turkey and the Caucasus [confirmed for one archive]. An Earth Blox article calls Russia's blank "a political gap, not operational" [unverified; their reading]. The archive points mostly the other way (23 Dec): 93% of Russia's dark land in July to September 2023 had been covered only by Sentinel-1B two years before, and 64% of the country already had no pass in the weeks before the invasion of 24 February 2022 [confirmed for this archive]. The second half was tested too (`gapwatch/ledger/faults/`): mapped active earthquake faults were dark 7 to 8% of the time in 2022 and 2023, against about a quarter of land, and Turkey, Iran, Pakistan, Japan, Nepal and Myanmar had none dark [confirmed in two archives]. But faults were dark as often as each country's cities. So this shows the satellite kept watching populated, mountainous ground near the edges of plates, not that earthquakes were a priority of their own [likely]. ESA itself had stated the earthquake part in May 2022: the only additions to 1A's plan outside Europe were "Tectonic areas and priority volcanoes", Antarctic ice and small targets, with about 9% of its tectonic mask (its map of earthquake zones) still uncovered [confirmed; Living Planet Symposium slides, `access_ledger/` row 18b]. No humanitarian or conflict category is named. Good for one line in post 2, not a post.

### I. Where the radar cut left ground barely watched: northern South America

Dark to radar is not the same as unseen. In the dry countries that lost radar (Sudan, Chad, Libya, Egypt, Algeria, Namibia, Botswana, Paraguay), free optical pictures (ordinary photographs from Sentinel-2) kept coming, and almost no land fell below three looks of both kinds. In the cloudy north of South America they did not. At the worst quarter from 2022 to 2024, 56% of Guyana, 42% of Venezuela and 28% of Colombia had neither three radar passes nor three mostly clear optical days, and Colombia and Venezuela had blind ground in all 12 quarters. Angola's rainy first quarter of 2023 was 33% blind. Corrected 26 Dec: with free Landsat photos counted too, the worst quarters are 53% for Guyana, 21% for Venezuela, 16% for Colombia and 11% for Angola. Only Guyana is firm. "Blind" means fewer than three of each, not none: a recount on 23 Dec found that land with no radar pass and no clear photo day at all was about 47% of Guyana in its worst quarter, but only about 4% of Venezuela, 4% of Angola and 8% of Colombia. The comparison case makes the point: Gabon's sky was even cloudier (84 to 97% dark to optical through 2023), but its radar was never cut, so none of it was blind; Malaysia, Indonesia, Peru and Papua New Guinea likewise kept radar. Source: `gapwatch/ledger/blind/`. Status: [confirmed for one archive and these thresholds]; scene cloud is approximate. This also sharpens post 2: Sudan's war was seen by free optical; what Sudan lost was the night-and-cloud record and the radar methods. A standalone data note could lead with Guyana and Gabon side by side. Country level only; Guyana and Venezuela have their own border dispute, so no map of the blind ground. Added 16 Dec: Russia, the biggest piece of the radar hole, stayed seen by optical most of the year but was 13 to 23% blind each October to December, likely because optical needs daylight and the far north has little then [likely]; inland Australia, Mongolia, Kazakhstan and North Korea stayed almost fully seen.

### J. Rio de Janeiro went without free radar for two and a half years: the hole by people, not land

The radar hole covered nearly a quarter of the world's land but only about 7% of its listed city-dwellers, because most of it lay over desert, steppe and Siberia. Where it covered cities, it covered whole ones: in 2023, 98% of Zimbabwe's listed city population, 97% of Angola's, 96% of Mongolia's, 89% of Sudan's and 67% of North Korea's lived in squares that got fewer than three passes a quarter. Russia had the most people under it (about 34 million), then Brazil (about 31 million). The square around central Rio de Janeiro got no Sentinel-1 pass from 14 April 2022 to 10 October 2024 (corrected 26 Dec: this said "for a year"). Pyongyang, Luanda, Harare and Novosibirsk got none in any quarter of 2022 to 2024. São Paulo got about 20 a quarter, two thirds of them from a narrow mode used only on special request (stripmap), and 7 or 8 a quarter in the standard land mode, the same in both archives. And the big disasters of those years (Turkey and Syria, Pakistan, Morocco, Afghanistan, Derna) all fell where radar kept looking. Source: `gapwatch/ledger/people/`. Status: [confirmed in two archives] for the country shares (all 175 countries; NASA's copy reads 6.6% for 2022 against 7.3%, and about 9 million of the 2022 figure is Chicago, whose grid square's centre is in Lake Michigan; judged at each city's own position, Microsoft's copy reads 6.9% for 2022 and 6.2% for 2023, NASA's recount at each city's position finished for 127 of the 175 countries and agrees; reading the image at 150 sampled cities found no city-quarter where the outline of the imaged strip was wrong at its edge, 17 Dec), [confirmed in two archives] for the single-city checks (16 Dec). Counting everyone with Meta's settlement map (16 Dec): at least 228 million people a quarter in 2023 and 265 million in 2022 (judged at each square's population-weighted centre and each left-out city's own position, 17 Dec). That is a floor, because the map leaves out Sudan, Russia, China and other conflict countries, where only city-dwellers are counted. Replaced 19 December as the headline count: on the EU's GHSL population grids, which cover every country, 352 to 383 million people a quarter from 2022 to 2024, or 4.5% to 4.9% of everyone [confirmed for one archive]. The angle for a post: the gap was decided by where Europe pointed one satellite, and it happened to miss the headlines while covering a city of twelve million. Country and city names with counts only.

### K. The fire satellites flagged about half the burned villages, and cloud was not why they missed the rest

Investigators use satellite fire flags to date and back up village burnings in Sudan, and treat a missing flag as weak evidence. Checked against the 55 villages that Yale's Humanitarian Research Lab (HRL) confirmed burned in 2024, the fire product from VIIRS (a heat-sensing instrument on US weather satellites run by NOAA, the National Oceanic and Atmospheric Administration) flagged 56% in North Darfur (23 of 41) and 57% in Kutum (8 of 14) within 1 km during their windows, against 1 of 135 other villages 2 to 10 km away in North Darfur and none of 26 around Kutum (added 28 Dec; those villages are not confirmed unburned). The first comparison, points on the map 5 km away, gave about one in ten, and most of the flagged points lay beside another burned village. The missed villages were seen through clear sky as often as the flagged ones, typically about 280 times in North Darfur and 40 in Kutum (corrected 26 Dec: this said hundreds of times for all of them); a flagged village was usually flagged on one overpass only. Source: `sudan_radar/docs/fire_flags.md`, pre-registered in `sudan_radar/docs/preregistration_fire.md`. Status: [confirmed for this product and these villages] (17 Dec); FIRMS, NASA's fire service, serves a related product that was not tested here. Added the same day (exploratory, not pre-registered): Yale's own reports say they used VIIRS to help find and date these villages, and their per-village VIIRS checks agree with this run (every village flagged here had a detection in Yale's check; 16 of 55 had a detection in neither). So the set leans toward burnings the fire satellites saw, and the true miss rate is likely higher [likely]. How high depends on the check: 43 to 44% had no NOAA flag within 1 km; 29% had no detection in Yale's own check of NASA's data (a floor, for the same reason). The angle for a post: about three in ten confirmed burnings left no trace in the open fire data, in mostly clear weather, and the confirmed lists are partly built from that same data. So "no fire detected" is not a finding, and fire flags alone cannot be how burnings are found. (Corrected 17 Dec: an earlier version said the most-used check misses "close to half"; that figure is NOAA's at 1 km, not NASA's at 2 km.) Added 17 Dec (exploratory): NASA's MODIS daily fire mask, the main open fire record that goes back to 2000, flagged 5 of the 55 within 1 km and none that VIIRS missed [confirmed for these villages]. On the 2003-04 Darfur burnings, tested 19 Dec, MODIS flagged 25% of 1,484 villages the US State Department confirmed destroyed (`sudan_radar/docs/darfur_2003_fire.md`). Overall rates only; no sites.

### L. In 2016 one satellite still glanced at Sudan; in 2023 it left four fifths of it with nothing

When Sentinel-1 last flew alone, in the first half of 2016, about four fifths of Sudan got at least one radar image in an average quarter (all of it in the first quarter, just over half in the second), though most of it got fewer than three. In 2023, also with one satellite, 82% of Sudan got none (Chad 2% to 46%, Angola 40% to 86%). Meanwhile the regular plan was widened to India, DR Congo, Somalia, Mali, Niger and Mauritania. Worldwide, land with fewer than three passes fell from 35% to 23% between the two periods, while land with no pass rose from 19% to 22% (corrected 23 Dec: an earlier version left out China without saying so). An ESA talk in 2023 said the one-satellite plan was "tuned to preserve time series worldwide", "compared to 2016". Source: `gapwatch/ledger/world/one_satellite.csv` and the world ledger README; ESA FRINGE 2023 slides (access ledger 18c). Status: [confirmed for this archive] for the shares (17 Dec; Sudan's counted again 26 Dec); Sudan's and Angola's 2023 figures are confirmed in NASA's copy too, 2016 is not; [unverified] for who chose and why. A first version of this finding, merged the same day, compared only the fewer-than-three measure and missed the difference (gapwatch critique item 45). The angle for a post: the plan that was meant to keep the 2016 record going did not keep Sudan's. Country shares only.

### M. Where war met the radar gap, it was almost only Sudan

Of the conflict events that the Uppsala Conflict Data Program (UCDP) recorded at a known place worldwide from 2022 to 2025, 1 to 3% a year fell where free radar took fewer than three looks that quarter, and 1 to 6% of the deaths (in 2021, before the satellite failed, 0.1% of both), while nearly a quarter of the world's land was dark by the same rule. Of the deaths with a known place, Sudan holds 85% of the dark ones of 2022 to 2024; 90% of its own recorded deaths in 2024 were dark. Without Sudan, the dark share of deaths was under 1% every year. Ukraine, Gaza, Syria, Somalia, Mali and Afghanistan had no dark events; Ethiopia had 2 of 1,428, with no deaths. UCDP ties 52% of its 2021 to 2025 deaths only to a region or a country; those are left out of these shares (added 23 Dec). Counting them at their worst case, at least 6 in 10 of all recorded deaths were in view in every year from 2022 to 2025, but Sudan's share of all dark deaths could be anywhere from 6% to 87%, so never quote the 85% without "with a known place" (added 28 Dec, `gapwatch/ledger/conflict/unplaced/`). Source: `gapwatch/ledger/conflict/`. Status: [confirmed for UCDP GED 26.1 and the Planetary Computer archive] (17 Dec). The angle for a post: the gap was huge by land but narrow by war, and the one war it swallowed was Sudan's, in 2024. (Corrected 26 Dec: this called 2024 the year of the worst killing outside Darfur's west. It was not. UCDP records far more deaths in 2025, most of them in El Fasher in October, when free radar was looking.) Only 17% of Sudan's 2023 deaths were dark, and 8% of its 2025 deaths, so 90% must not be used for the whole war. Country-year counts only.

## Post ideas, soonest first

### 1. Before I look: can free radar see a burned village? (draft ready)

- **Draft:** `posts/drafts/01-before-i-look.md`.
- **Question.** Can free radar confirm the village burnings that optical monitors
  have documented in Darfur, including in the rainy season when clouds block them?
- **Evidence.** The novelty check and the pre-registration. The first real test has
  since run on Sentinel-1 and found nothing (AUC 0.21; `sudan_radar/docs/critique.md`).
- **Honest to claim now.** That the test exists, what it measures, what would count
  as success or failure, and that the first real run failed.
- **Not yet.** Anything about how radar performs on real Sudanese villages.
- **Safety.** No locations. Names only the published Yale report used as the known
  answer.

### 2. Thatch doesn't echo

- **Question.** Why are rural Darfur villages hard for C-band radar, and why might
  L-band do better?
- **Evidence.** Radar physics (walls bounce the signal back strongly, grass roofs
  return little), and the real Sentinel-1 test, which flagged none of the 39
  burned villages it could score (AUC 0.21). That low score comes from the weather, not
  from thatch (`sudan_radar/docs/critique.md`, 23 December).
- **Honest to claim now.** The physical argument, and that C-band failed on real
  villages. Why it failed is unverified.
- **Not yet.** That thatch is the reason; that needs NISAR's L-band on real villages.
- **Safety.** No real imagery of named places.

### 3. Does NISAR even look at Sudan? (answered 16 December 2026: yes)

- **Question.** How often do Sentinel-1 and NASA's new NISAR satellite pass over
  Darfur and Kordofan, month by month, and where are the gaps?
- **Evidence.** `coverage_probe.py` output: scene counts by state and month.
- **Honest to claim once run.** Counts of what the archive holds, confirmed from the
  archive's own search.
- **Safety.** State-level only.
- **Answer.** Yes, at country level: from July to September 2026 NISAR looked at
  almost all of every crisis country, Sudan included
  (`gapwatch/ledger/nisar/`). That is what NISAR's design leads you to expect, so on its
  own it is a line in post 2 or a later post, not a post. It becomes one once the
  L-band village test runs, which needs an Earthdata login.

### 4. The first real score (after footprints, controls and the Sentinel-1 run)

- **Question.** Did Sentinel-1 separate the 41 burned communities from comparison
  villages in the 2024 dry season, at the pre-registered bar (AUC of at least 0.70)?
- **Evidence.** The overall summary the scoring script prints, nothing per site.
- **Honest to claim.** The pre-registered test passed or failed, with its numbers
  and limits. A failure gets the same post.
- **Safety.** Totals only; groups of fewer than five sites are held back by the
  code.

### 5. Were the fields planted? (after roadmap avenue 1 is built)

- **Question.** Did rain-fed farmland in Darfur and Kordofan go unplanted in the war's
  rainy seasons, seen through cloud by radar?
- **Evidence.** Estimates of planted area by locality against a pre-war baseline,
  checked against assessments by FEWS NET (the Famine Early Warning Systems Network)
  and the UN Food and Agriculture Organization (FAO).
- **Honest to claim.** Only what survives a pre-registered test against known
  harvest outcomes.
- **Safety.** Locality totals; no field maps.

### 6. A viral claim, through radar (when one comes up)

- **Question.** When a satellite claim about Sudan spreads, what can free radar add
  or rule out?
- **Evidence.** The claims ledger (roadmap avenue 3) and whatever the instruments
  can honestly say.
- **Safety.** Same rules; check that the claim's location is already public before
  discussing it, and never add precision to it.

## Format

Substack posts of 900 to 1,500 words, with two or three figures. A short series
name keeps them together; a working name is "Field Test".
