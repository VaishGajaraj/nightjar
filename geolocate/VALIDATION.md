# Validation log: geolocate

This log records each check of the geolocate tool, which narrows down where in a city a
photo or video could have been filmed by matching what is visible against open map data.
Each pass reruns the headline numbers from the real sources, reads every citation again
at its source, and checks that nothing rests on invented data. Claims are labelled
confirmed, likely or unverified, as elsewhere in the repo.

## 26 December 2026: the chain of evidence

The event table and the maps were downloaded again and `scripts/all_clues.py` was run for
Kharkiv, Kyiv and Mykolaiv: all 12 rows of `results/rerun_17dec/all_clues.csv` came out the
same. A separate filter gave the same 527 events (374, 108 and 45), dated February to
November 2022. The event table is a copy on GitHub, not the original, and has not been
compared with it. The commands were not written down beside the results. They are now.

## 23 December 2026: fresh re-review

Every script read line by line. The first test was run again for all 527 events with a
second program that shares no code with this folder: its own event filter, map download,
clue rules, distance search and grouping of cells. The other tests were recounted from
their per-event files with new code.

| Finding | What was redone | Verdict |
|---|---|---|
| Best case, first version (3 to 9% one site; 31%, 21%, 50% within ten) | Full rerun from the public event table and Overture 2026-12-16.0 | Holds. Every city figure and all 527 clue counts are the same, 0 true spots missed |
| Best case, current version (8 to 22%; 38%, 28%, 71%) | The same, with all 33 clue kinds | Holds, same |
| Captions (58% name nothing; 128 of 221 found; 34 of 527, 6.5%, within ten) | Recounted from `text_clues.csv`; the clue-kind half (166 events, 122 found) also rerun from source with the separate search | Holds. The best case it is compared with was wrong (below) |
| Photos (5 of 110, 4.5%, against 25.5% and 0%; country 46% and 75%) | Recounted from `photo_clues.csv` | Holds on the committed counts. Photos and image models not rerun |
| Signs (18 of 110 with a usable line, 0 matched) | Recounted from `sign_clues.csv` | Holds on the committed counts. Not rerun |

What was corrected in the words:

- **Shares of what.** The README said "7% of 374 verified Kharkiv events". It is 7% of the
  338 that had a clue on the map. Over all 527 events, ten or fewer sites were left for 28%
  (first version) or 37% (current version).
- **6.5% against 31% was not a fair pair.** The 6.5% is of all 527 events with the current
  clue kinds; the 31% was Kharkiv only, events with a clue only, older kinds. Like for
  like it is 6.5% against 37%.
- **Two caption figures were left behind by the 19 December rerun** (45% missed, 6%). They
  are 42% and 6.5%.
- **One site is not always one spot.** Touching cells count as one site, so a single clue
  can leave "one site" that is a whole road network. That was 12 of 30 one-site results in
  the first version and 5 of 54 now. `scripts/all_clues.py` now writes these areas, and
  `rerun_17dec/all_clues.csv` was made again with them; its older columns did not change.

Does the answer leak into the search? In the first test it does, on purpose: the clues come
from the map around the true spot, which is why it is called a best case. In the photo test
it does not: boxes are moved off centre and sites are not ranked. "Within ten" counts all
the sites left, with no ranking to flatter it.

Bugs fixed, with no effect on published numbers:

- `geolocate check --name "School No. 12"`, an example in the README, always answered "not
  on the map here", because the kind of place was not passed on
  (test: `test_distance_and_geometries_find_a_numbered_school`).
- A search with no clues returned the whole area as one matching site. It is now refused
  (test: `test_a_search_without_clues_is_refused`).

## Pass 3, 19 December 2026 (code review)

**The photo, sign and text tests searched a slightly smaller circle than they judged.**
Each photo's "kinds near the truth" are taken within 150 m of its own point. But the
candidate cells are scored by features within 150 m of each cell's centre, and the
photo's point can sit up to 35 m from that centre. So a kind 120 to 150 m from the true
point could leave the true cell out of the candidates. `scripts/evaluate.py` already
widens its search by that 35 m; `photo_eval.py`, `sign_eval.py` and `text_eval.py` now do
too. The photo test's cached masks are now named by radius so old ones are not reused.
[confirmed: the mechanism]

Rerun the same day from scratch: OpenStreetView-5M's test list (a public set of street
photos with GPS) and five photo zips downloaded again from Hugging Face, fresh Overture
map boxes, both image models run again. The sample came out the same (200 photos, 90
outside their box, 110 kept, 300 calibration) and so did every model output (country
picks 46% and 36%, the photo rows). [confirmed for this run]

- **Photo test:** unchanged where it matters, 5 of 110 photos (4.5%) within ten sites.
  The best case now finds 35 of 35 (was 34) and 28 photos (25.5%, was 24.5%) within ten
  sites; the chance rows keep their counts.
- **Caption test (527 events, Bellingcat/CIR table re-downloaded):** found rose from 121
  to 128 of 221 with clues, and within ten sites from 32 (6.1%) to 34 (6.5%); names alone
  from 25 to 28 within ten sites. Conclusions unchanged: captions place few events.
- **Sign test:** not rerun. No line read off a sign matched any name in its own box, so
  a wider radius cannot change its zero counts.

The photo rerun's result files went into main with pull request 168 (a workflow change)
by mistake; this note and the README corrections came with the next one.

## Pass 2, 17 December 2026 (photo test, PR #120)

**Rerun from scratch.** The photo test was run again end to end into a fresh folder:
the same 200 photos drawn from OpenStreetView-5M's test list, fresh Overture map
downloads (release 2026-12-16.0) into an empty cache, the image models read again, and
the scoring rerun.

All three outputs (`photo_summary.csv`, `photo_clues.csv`, `PHOTO_RUN.md`) came out
byte-identical to the committed files. The headline numbers hold: 37 of 110 photos had a
clue the model could read, 5 of those were found within ten sites (4.5% of all 110),
against 0 by chance; StreetCLIP picked the right country first 46% of the time. Confirmed.

**Sources and licences, read at their pages.**

- OpenStreetView-5M `test.csv`: the local copy's SHA-256 fingerprint (`50c1226e…fadfc`)
  matches the file Hugging Face serves today. Confirmed.
- OpenStreetView-5M is CC BY-SA 4.0 (dataset card). Confirmed.
- The test set has 210,122 images and is built from Mapillary (Astruc, Dufour, Siglidis
  et al., CVPR 2024, as cited). Confirmed.
- Mapillary blurs faces and licence plates on upload ("When you upload your images to
  our servers, we automatically process them to blur out faces and license plates",
  Mapillary privacy page). Confirmed.
- StreetCLIP is CC BY-NC 4.0 (model card). Confirmed. The docs make no licence claim for
  `openai/clip-vit-large-patch14`, whose card lists none.
- GeoCLIP is MIT (PyPI licence field). Confirmed.

**Invented data.** `tools/check_real_data.py` finds no problems; `posts/check_claims.py`
finds none in the two drafts. Invented values appear only in `tests/`.

**One sentence fixed.** `results/README.md` said most photos are "from cars on main
roads, which is why major roads dominate". The test never measured how the photos were
taken. It now states what was measured: the map shows a major road within 150 m of 70%
of the true spots. The pre-registered plan text is left as written.

**Nothing retracted.**

## Pass 1, 17 December 2026 (PRs #88 and #104)

Full notes in `RETRO.md`, "Validation pass, 17 December 2026 (geolocate)".

- The caption test (#104) reproduces every row from fresh downloads.
- The first test (#88) reproduces every row with its own code (commit 67e8b4b), but not
  with current code, because #104 added eight clue kinds. Both versions are now stated,
  and the current-code tables are in `results/rerun_17dec/`. Within ten sites: 38%, 28%
  and 71% (Kharkiv, Kyiv, Mykolaiv) with current code. The conclusion does not change.
- Three survey citations were wrong and are corrected: GeoSpy's closure wording, the
  Bellingcat tool's 100 m default and 500 m maximum, and SPOT's 195 queries.
- No invented data outside tests.
