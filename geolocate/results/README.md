# Results: how far a clue search narrows a city (first run, 16 Dec 2026)

These are the test results for the geolocate tool. The tool takes clues seen in a photo or
video (a tram line, a river, a school) and lists every place in a city where those clues
occur together on an open map. The question tested here: how short is that list, and does
it contain the right place?

Map: Overture Maps release 2026-12-16.0 (a free, open world map dataset). Ground truth
(the known right answers): 527 pieces of public footage from Kharkiv (374), Kyiv (108) and
Mykolaiv (45) that Bellingcat and the Centre for Information Resilience geolocated in 2022.
Settings were fixed before the run ([`../README.md`](../README.md), "Evaluation, as
planned"). Files:

- `narrowing.csv`: the planned measure, k = 1 to 4 clues;
- `all_clues.csv`: added after the run, every clue at once;
- `coverage.csv`: how much of each city has any clue mapped near it;
- `per_event.csv`: event ids, no coordinates.

To make them again, download the event table and run the two scripts (map data is fetched
from Overture's public store; the first version's tables need commit 67e8b4b):

```bash
curl -o events.csv https://raw.githubusercontent.com/mauforonda/ukraine/master/events.csv
python geolocate/scripts/evaluate.py --events events.csv --out geolocate/results/rerun_17dec
python geolocate/scripts/all_clues.py --events events.csv --out geolocate/results/rerun_17dec
```

The event table is someone else's copy and could change. Check it with
`sha256sum events.csv`: on 26 December 2026 it was
`06533b65d4090fd88f9e2732107da74b2c3c7cdc7d8df33c5fc5e8d92de848c9`. With that table,
`rerun_17dec/all_clues.csv` came out the same that day, all 20 rows, byte for byte.

Every figure here is an upper bound (the best the method could possibly do): the clues are
the map features within 100 m of the true point, as if a perfect analyst had named all of
them and only them. A "site" is a group of touching 50 m map cells that match every clue.

## 1. With every clue a perfect analyst could name

| City | Events | No mapped clue within 100 m | Median clues | Median sites left | One site | 10 or fewer | 100 or fewer |
|---|---|---|---|---|---|---|---|
| Kharkiv (555 km2) | 374 | 36 (10%) | 2 | 25.5 | 7% | 31% | 78% |
| Kyiv (1,343 km2) | 108 | 5 (5%) | 2 | 60 | 3% | 21% | 62% |
| Mykolaiv (252 km2) | 45 | 1 (2%) | 2 | 11 | 9% | 50% | 100% |

Physical and signed clues together; shares are of events with at least one clue (485 of
the 527). Counted over all 527, ten or fewer sites were left for 28%. With
physical clues only (things that look the same whatever the signs say), Kharkiv falls to
21% within 10 sites and Kyiv to 10%.

**Confirmed, for these three cities:** a clue search over open map data rarely places
footage on its own. Even with perfect clue-reading, of the verified events with any
mapped clue it left one site for 3 to 9% and ten or fewer for a fifth to a half (8 to
22% and 28 to 71% with the 33 clue kinds of the current version; see the recheck
below). It turns a city into a
short list to check on imagery, which is how Bellingcat's guide presents its own
tool. It is not a way to get coordinates.

The true location was inside a candidate site in every search (0 misses), as the search
radius guarantees. A miss would have been a bug.

**Rechecked 17 Dec 2026.** Run again from fresh downloads of the events table and the
map, with the code that made this table (#88), every number above came out the same.
The second version (#104) added eight clue kinds (park, university, post office,
market, government office, police station, museum, theatre), so the current code gives
different numbers for the same events. With all 33 kinds, a median of three clues per
event instead of two:

| City | One site | 10 or fewer | 100 or fewer |
|---|---|---|---|
| Kharkiv | 10% | 38% | 83% |
| Kyiv | 8% | 28% | 65% |
| Mykolaiv | 22% (10 of 45) | 71% | 100% |

(Shares of the 499 events with a mapped clue; over all 527, 37% end within 10 sites.)
Physical clues alone barely move (Kharkiv 17%, Kyiv 7% within 10 sites). The finding
stands: a short list to check, rarely a single site. The rerun's tables are in
[`rerun_17dec/`](rerun_17dec/).

**How big is a "site"? (added 23 Dec 2026)** Touching cells count as one site, so a lone
clue such as "a main road" can leave one site that is a road network across the city. In
the first run 12 of the 30 one-site results covered more than 1 km2 (8 to 91 km2). With
the current version it is 5 of 54, and 13 of the 195 results with ten or fewer sites.
Where ten or fewer were left, the candidates together covered 0.04 to 0.12 km2 in the
middle case, by city, so the usual short list really is short. The last columns of
`rerun_17dec/all_clues.csv` hold these counts.

## 2. More clues help, but few places have many

Planned measure (`narrowing.csv`), Kharkiv events, physical and signed clues:

| Clues named | Events with that many | Median sites | 10 or fewer |
|---|---|---|---|
| 1 | 338 | 79 | 10% |
| 2 | 263 | 57 | 3% |
| 3 | 163 | 23 | 13% |
| 4 | 106 | 10 | 56% |

Only 106 of 374 events (28%) had four different clue kinds mapped within 100 m. Events
with many clues are in dense central areas, so the rows are not the same events. Do not
read them as a curve for one photo.

Footage locations behaved like the city at large: random cells in Kharkiv gave a median
of 47 sites with every clue (events: 25.5).

## 3. Where the map is thin, the search has little to work with

Share of the city (50 m cells) with any clue kind mapped within 100 m, and named
places per km2 (Overture confidence 0.5 or more):

| City | Share with a clue | Named places per km2 |
|---|---|---|
| Mykolaiv | 62% | 1.7 |
| Kyiv | 49% | 5.1 |
| Kharkiv | 49% | 3.0 |
| Gaza City | 47% | 4.8 |
| Khartoum | 26% | 0.9 |
| Nyala | 22% | 0.1 |
| El Fasher | 8% | 0.2 |

In El Fasher, 92% of the city has no railway, road of note, water, bridge, power line,
cemetery, pitch or named place mapped within 100 m. Where a clue is mapped there, the
search leaves few sites (median 4). But that is because almost nothing else is mapped,
not because the clue is distinctive. **Likely:** for footage from El Fasher or Nyala, an
analyst who correctly sees a clue that the map lacks will be sent to the wrong places,
and a clue search over open map data is close to useless there. This was not tested
against verified Sudanese footage; no geolocated event table for Sudan was at hand.

Box sizes differ (El Fasher 108 km2, Kyiv 1,343 km2), and site counts grow with area,
so compare the coverage column across cities, not the site counts.

## Limits

- Upper bound: real analysts see part of 100 m, name fewer clues and sometimes wrong
  ones. A test with clues read from the footage itself is the next step.
- The map is from December 2026 and the footage from 2022. Destroyed, rebuilt and
  newly mapped features are wrong in both directions.
- Three Ukrainian cities, one archive of events, one map provider.
- Many events are different videos of the same place: grouping events less than 100 m
  apart leaves 296 places. Counting each place once changes the shares within ten sites
  to 26%, 23% and 47% (first run), so the finding does not rest on the repeats.

## 4. Second test, planned before running (17 Dec 2026): clues from the captions

The first test cannot miss, because its clues come from the map around the true
point. This one takes clues from what people wrote about the footage. The plan below is
kept as it was committed before the run.

- **Events:** the same 527 (Kharkiv, Kyiv, Mykolaiv).
- **Clues:** each event's "brief description" in the CIR/Bellingcat table, read by
  `geolocate.textclues.parse` as committed with this plan: clue kinds from a fixed word
  list, plus names (a mall, a street, a numbered school). I read about a hundred of the
  470 captions while writing the word list, so the parser has seen part of the test.
- **Search:** the whole city box, 50 m cells, clues within 150 m (captions say "near"
  and "at", not "within 100 m"), every clue required. Second run: one clue may be
  missing (n − 1 of n, for two or more clues).
- **Measures:** share of events whose caption gives any clue; share where the true
  point falls inside a candidate site ("found"); for found events, median sites and
  share with 10 or fewer. Reported for kinds only, names only, and both.
- **Known leak:** captions were written by the people who placed the footage, so a
  street or shop name may come from the geolocation, not from what the footage shows.
  Names are reported apart for that reason; read the names rows as the best case for a
  sign or street name visible in the footage.

### Results of the second test (run 17 Dec 2026)

Files: `text_summary.csv`, `text_clues.csv` (event ids and counts, no coordinates or
captions), `TEXT_RUN.md`. All 527 events:

| Clues used | Events whose caption gives them | True spot inside a candidate | Median sites when found | Placed within 10 sites (of all 527) |
|---|---|---|---|---|
| Kinds only | 166 (31%) | 122 (73%) | 72 | 10 (2%) |
| Names only | 124 (24%) | 63 (51%) | 13 | 28 (5%) |
| Both | 221 (42%) | 128 (58%) | 51 | 34 (6.5%) |

(Rerun 19 Dec 2026 with the search widened to 185 m around cell centres, so a clue within
150 m of the true point always leaves its cell a candidate; before: kinds 113 found, names
62 and 25 within ten sites, both 121 and 32. [confirmed for this run])

By city, both: Kharkiv 148 captions with clues, 49% found, 24 events (6%) within 10
sites; Kyiv 50, 72%, 5 (5%); Mykolaiv 23, 83%, 5 (11%).

Allowing one clue to be missing (78 events with two or more clues): the true spot was
found for 59 instead of 31, but the median rose to 54 sites and only 7 were within 10
(19 Dec rerun; before: 54 instead of 28, median 58, 6 within 10).

Which caption clues were mapped within 150 m of the true point: government building
9 of 9, tram 7 of 7, university 16 of 20, school 31 of 45, shopping mall 9 of 14,
park 6 of 10, market 2 of 15, memorial or monument 1 of 5. Of 150 names read, 126
matched something on the map somewhere in the city.

**Confirmed, for these captions:** the clues people actually wrote place far fewer
events than the best case. 58% of captions give nothing to search. Where they do, the
true spot is missed 42% of the time. 6.5% of all events end within 10 sites, against 37%
of the same events in the first test with the same clue kinds. Names did most of the
useful work. (Corrected 23 Dec 2026: this said 45%, 6% and 31% in Kharkiv. The first two
predate the 19 December rerun. The third used the older clue kinds, one city, and only
events with a clue.)

**Likely:** markets miss because open map data lists few of them (about ten in all of
Kharkiv). Changes in the city since 2022, and captions describing what is in view
rather than within 150 m, explain some other misses; this was not checked case by case.

**Not shown:** how well clues read from the footage itself would do. Captions are a
sentence long and were written after placing the footage, so a street or shop name in
them may come from the geolocation rather than the image.

## 5. Third test, planned before running (17 Dec 2026): clues read from photos

The second test read clues from captions written after the footage was placed. This
one reads them from photos with an open image model, on photos whose place is known
from the camera's GPS, not from anyone's geolocation. The image model, CLIP, scores how
well a photo matches a short text such as "a railway". The plan below is kept as it was
committed before the run.

- **Photos:** OpenStreetView-5M test split (Astruc et al., CVPR 2024; CC BY-SA 4.0;
  Mapillary street photos with GPS, faces blurred by Mapillary), from 17 countries:
  Ukraine, Russia, Belarus, Poland, Moldova, Romania, Lithuania, Latvia, Estonia,
  Slovakia, Czechia, Hungary, Bulgaria, Serbia, Georgia, Armenia, Kazakhstan. The war
  footage itself sits on social sites and is not used. The split has only 48 photos
  from Ukraine, none in Kharkiv, Kyiv or Mykolaiv, so this is a test of the method on
  similar streets, not on the events.
- **Sample:** photos grouped by the dataset's city field; groups with at least 5
  photos; 40 groups drawn at random (seed 2026), at most 12 from one country; 5 photos
  drawn from each, 200 in all. A further 300 photos from the same countries but outside
  the chosen groups set each kind's usual score (calibration). No test photo is looked
  at before the run.
- **Search area:** one 12 km by 12 km box per group, centred on the group's mean point
  moved by up to 1.5 km in each direction at random (same seed), so the true points are
  not at the centre. A photo outside its box (less than 200 m inside the edge) is
  dropped and counted. Overture release 2026-12-16.0, as before.
- **Clues from the photo:** CLIP ViT-L/14 (openai/clip-vit-large-patch14), one fixed
  prompt per clue kind (`geolocate/imageclues.py`, committed with this plan). A kind
  counts as seen when its score is at least 1.5 standard deviations above its mean on
  the calibration photos; at most 3 kinds, highest first. Second reading: the single
  highest-scoring kind, with no threshold. Thresholds are not tuned on the test.
- **Search:** 50 m cells, clues within 150 m, every clue required; second run with one
  clue allowed missing (n − 1 of n, for two or more clues). Same code as the earlier tests.
- **Two comparisons on the same photos and boxes,** with the same number of kinds as
  the photo gave: best case, kinds drawn at random from those the map shows within
  150 m of the true point (the first test's setting); and chance, kinds drawn at random
  from those mapped anywhere in the box.
- **Measures:** share of photos giving any kind; share whose true point falls inside a
  candidate site ("found"); median sites when found; share within 10 sites. For each
  kind the model reports, how often the map shows it within 150 m of the true point,
  against how often it does for all test photos (does the model beat guessing?).
- **Choosing the country:** StreetCLIP (geolocal/StreetCLIP, CC BY-NC 4.0, research
  use) and plain CLIP ViT-L/14, prompt "A street view photo in {country}.", choosing
  among the 17 countries: share right first time and within the top 3.
- **Stored:** counts and group numbers only (`photo_clues.csv`, `photo_summary.csv`,
  `PHOTO_RUN.md`); no photo ids, file names or coordinates. Anyone can redraw the same
  sample from the public test list with the seed.
- **Known limits:** most photos are taken from cars on roads, many outside towns, and
  Russia and Kazakhstan supply most groups. Rural map data is thinner, which hurts the
  best case and the photo alike. One prompt per kind, never tried before the run.

### Results of the third test (run 17 Dec 2026)

Run as planned; the files are `photo_clues.csv`, `photo_summary.csv` and `PHOTO_RUN.md`.
Three code fixes came after the plan was committed and before any score was seen: an
adapter for the newer `transformers` output type, saving the boxes, and reusing saved
map grids. None changes how anything is scored.

**Sample.** 90 of the 200 photos were outside their 12 km box and dropped, as the plan
says, because the dataset's "city" is often a district far wider than 12 km. That
leaves 110 photos in 33 of the 40 groups, from Russia 39, Belarus 23, Kazakhstan 22,
Latvia 7, Bulgaria 5, Romania 5, Poland 4, Georgia 3 and Moldova 2. No Ukrainian group
was drawn.

| Clues from | Photos with a clue | True spot in a candidate site | Within 10 sites, share of all 110 |
|---|---|---|---|
| The photo (CLIP, score at least 1.5 above usual) | 37 (34%) | 6 of 37 (16%) | 5 (4.5%) |
| Same, one clue allowed missing | 29 | 3 of 29 | 3 (2.7%) |
| Chance (same number of kinds, any in the box) | 37 | 2 of 37 (5%) | 0 |
| Best case (kinds the map shows at the true spot) | 35 | 35 of 35 (34 before 19 Dec) | 28 (25.5%; 27, 24.5%, before 19 Dec) |

**Likely, for photos like these:** reading clue kinds from a street photo with an
off-the-shelf image model narrows a 12 km box far less than a perfect reader would
(4.5% of photos within ten sites, against 25.5%), though more than guessing (0%). The
sample is small and the gap between the photo and chance rests on six photos.

**Which kinds the model gets right.** For each kind the model reported, how often the
map shows it within 150 m of the true spot, against how often it does for all 110:

- Railway: 5 of 7, against 13% of all photos.
- Water: 4 of 12, against 11%. Industrial land: 2 of 2, against 16%.
- Major road: 4 of 4, against 70%, so this tells almost nothing.
- Every signed kind (university 13 times, hotel 6, station 5, supermarket 4,
  monument 4, pharmacy 2 and others): never right. Cemetery: 1 of 7.

Physical things the eye can see (tracks, water, factories) carry the signal. Signed
kinds need the sign read, and a general model guessing "university" from a building's
front is noise.

**The single highest kind, every photo.** The true spot had that kind within 150 m for
32 of 110 photos (29%), median 2 sites when found. This flatters the method: the top
pick was a major road 19 times, and one site can be a whole road network. Where it was
found, the candidate cells covered a median 4% of the box (about 6 km2), so it is a
narrower area, not a place.

**Choosing the country,** among the 17 candidates: StreetCLIP right first time for 46%
of photos and within its top three for 75%; plain CLIP 36% and 71%. Most photos are
from Russia, Belarus and Kazakhstan, so these shares mostly measure telling those three
apart. Always answering "Russia" would have been right for 35% (39 of 110).

**Limits found in the run.** The best case missed one photo it should not have. The true
point is checked at its own position, but the map grid at cell centres up to 35 m away.
The first test avoided this with a 135 m search for 100 m clues; this one did not.
(Fixed 19 Dec 2026: the search is now 185 m for 150 m clues. Rerun from scratch, same
200 photos, fresh Overture download and image models: the photo rows are unchanged, 5
photos (4.5%) within ten sites; the best case now finds 35 of 35, 28 (25.5%) within ten
sites. [confirmed for this run])
The map shows a major road within 150 m of 70% of the true spots, which is why major
roads dominate.

## 6. Fourth test, planned before running (17 Dec 2026): names read from signs in photos

The third test found that signed places (shops, schools, pharmacies) were never right
when the image model said it saw one. Its README listed sign reading as the next step:
read the words on signs and street plates, and look those names up on the map. This
test measures whether that helps on the same photos. The plan below is kept as it was
committed before the run.

- **Photos, boxes, map:** exactly the third test's 110 photos (seed 2026, same 12 km
  boxes, same Overture release 2026-12-16.0). Nothing new is drawn.
- **Reader:** Florence-2 base (florence-community/Florence-2-base, MIT licence), task
  `<OCR_WITH_REGION>`, greedy decoding, no tuning. Each text region it returns is one
  line. Reader code: `hcommon.imagetext`, committed with this plan.
- **Lines kept:** a line is a query when it has at least one name word of 4 or more
  letters after the existing name rules (`geolocate.names.tokens`: kind words such as
  "street" or "shop" and stop words dropped, Cyrillic spelled in Latin letters). Lines
  that are only numbers are dropped (a bare number matches too much).
- **Lookup:** each kept line is searched as a name among Overture places and streets in
  the box with the existing `named_geometries` (every word of the line must match a word
  of the name). A cell scores one point for each line with a match within 150 m; the
  candidate cells are those with the highest score (at least 1). 50 m cells, connected
  cells form a site, as before.
- **Comparison, chance:** each photo's lines are searched in another photo's box
  (a fixed derangement of the 110 photos, seed 2026, preferring a box in the same
  country so the language matches). A match there can only be a coincidence of words,
  so this measures how often sign text "finds" a spot by accident.
- **Measures:** share of photos with any text read; with any kept line; with any line
  matched in the box; found (true point inside a candidate site); found within 10
  sites; the same for chance. Combined reading, reported but not the headline: sign
  sites intersected with the third test's photo clue kinds where both exist.
- **Expectation, written down now:** most of these photos are rural roads, so few will
  carry legible text. I expect under 20% with any kept line and under 5% found within
  10 sites. The test is worth running because a found sign is usually a single site.
- **Hypothesis:** H1, sign reading finds the true spot within 10 sites for more photos
  than chance does (one-sided exact sign test on the photos where the two differ,
  p < 0.05). If fewer than 5 photos differ, the test is reported as too small to judge.
- **Stored:** counts and group numbers only (`sign_clues.csv`, `sign_summary.csv`,
  `SIGN_RUN.md`). The text read from each photo stays in the git-ignored work folder,
  because it can include house numbers or other small details; it is never committed.
- **Known limits:** Florence-2 is a general model, not trained for street signs; the
  test uses its default task with no prompt tuning. Overture holds a shop's name only
  where the map has the shop.

### Results of the fourth test (run 18 Dec 2026, UTC)

Files: `sign_clues.csv`, `sign_summary.csv`, `SIGN_RUN.md`. Counts only; the text read
from each photo stays in the git-ignored work folder.

- **Text read:** the reader returned something for all 110 photos, but for 75 it was a
  lone dash. 18 photos (16%) gave a line worth looking up, inside the expected range
  (under 20%). Confirmed.
- **What those lines were:** dashcam overlays (date and time, speed, a position), photo
  credits and copyright lines, a few short codes. No shop sign or street plate was among
  them. (Read from the work folder; not committed, because some overlays carry a
  position.)
- **Lookup:** none of the 18 matched a place or street name in its own box, and none
  matched in another photo's box. Found: 0 of 110; chance: 0 of 110.
- **H1:** there was no photo where sign reading and chance differed, so the test is too
  small to judge, as the plan set out. Not supported and not refuted.
- **Check that the lookup itself works:** three names taken from the first box's own
  map (a chain store and a shop, in Cyrillic and Latin letters) were each found again;
  a name made only of a kind word and a number was dropped, as the rules say. This is a
  code check, not part of the test.
- **What it means:** on street photos taken mostly from cars, often outside towns, a
  general open reader finds almost no sign text. The next attempt needs photos from
  town centres and a reader built for text in street scenes. The third test's finding
  (signed places never right from the image model) still stands; this test neither
  fixes nor explains it.
