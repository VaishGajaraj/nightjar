# Validation log: manifesto, access ledger and flight ledger

Covers `MANIFESTO.md`, `access_ledger/` and `adsb_ledger/`. This log records each time
the numbers were rerun from the real sources, the citations re-read, and the work checked
for invented data. Earlier pass: 17 Dec 2026 morning, pull request 114 (11 citation
fixes; see `RETRO.md`).

The flight ledger uses open flight-tracking data: planes broadcast their GPS position by
radio, with a trust score (NIC) that drops when GPS is jammed. "H5", "finding O" and
similar names refer to the tests and findings in `results/FINDINGS.md`. A p-value is the
chance of a result this strong if there were no real effect.

## 26 December 2026: a second network

Everything here rested on one network, adsb.lol. A researcher's open files (Zenodo 19557474) hold what
the OpenSky Network heard on every day of 2025, so the main result could be asked of a second one.
What would count as agreement was written down first, the same day. Code: `scripts/second_network.py`.

| Question | Result |
|---|---|
| Is most flown land in crisis countries out of hearing, and nearly all of Europe's within it? | Agrees: 9% against 100% in the middle case (adsb.lol by the same rule: 3% and 100%) |
| Are most crisis country-quarters below half? | Agrees: 92 of 117 (adsb.lol: 97 of 117) |
| Do the 15ths stand for the whole year? | Yes on OpenSky: all 365 days give the same 9% and 89 of 117 below half |
| Are Finland and Sweden short all year? | Agrees, and so are Norway and Iceland |
| Can one country's figure be trusted? | Not always. Guatemala, Honduras, Cuba and Iraq differ by 20 points or more |

The country totals were worked out a second time with separate code: the same in all 233 rows with
flown land.

Not settled: 2024 and 2026, and how many flights OpenSky missed. ADS-B Exchange publishes the 1st of
each month free of charge, which would test the full rule, but its host (samples.adsbexchange.com)
could not be reached from here.

## 26 December 2026: the whole chain, from the archive to the results

The earlier log said tests O, P and Q were "not rerun", and only one day had been counted by a
second program. Both gaps are closed.

| What | What was done | Result |
|---|---|---|
| The day counts | All 35 days downloaded again (2.24 million aircraft traces, 2.65 billion positions) and counted by a separate program written in C++ | The heard, unheard and aircraft counts match the first run's public day files in all 426,005 square-days. No position came by satellite relay |
| The repository's own counters | `day_cells.py` and `day_gaps.py` run on three of those days | The cell counts are the same, byte for byte. For 15 March 2026 the gap counts are too. The cruise seconds differ by 1 in 12 squares, from rounding |
| Every result file | Rebuilt from the new counts with the repository's scripts | `ledger.csv`, `tests.md`, `jamming_check.md`, `overlap_radar.csv`, `overlap_radar.md`, `self_blinding.md`, `self_blinding_ring.md` and `jamming_gaps.md` all the same, byte for byte |
| Tests O, P and Q | Worked out again with `recount_tests.py`, which shares no code with the first scripts | Same squares, medians and verdicts. All three still fail (`tests_recount.csv`) |
| The gap rule's background (finding Q) | First 4,000 traces of 15 November 2026 read again | 5.9 million points, none without a position; 98% of intervals at cruise were 20 seconds or less, 0.5% over 60 seconds. Holds |

What this did not settle: it all rested on one network's archive. The entry above, written later the
same day, adds a second network for 2025.

What changed in the words:

- **The 2% now comes with its spread.** It runs from 0% to 15% from quarter to quarter.
- **"The jamming maps" are not built from this archive.** gpsjam.org uses airplanes.live and ADS-B
  Exchange, and Flightradar24 uses its own receivers. The README said this ledger was "the
  denominator under the jamming maps". Withdrawn.
- **Finding K left out one reason for a blank:** too few planes. Added.
- **Finding N's heading said four countries.** Colombia makes five.
- **Finding O said traffic fell "about 15%" on the worst squares' jammed days.** That is the middle
  square. Added together, it fell 32%.
- **The country ranking in `jamming_check.md`** now opens with what it does not show.
- **Per-square counts from the first run are still public**, on the `adsb-ledger` branch and in the
  history. The README said only the history.

## 23 December 2026: fresh re-review

Every script read line by line and every headline figure recomputed with new code that
does not use this folder's helpers. The access ledger now has its own log,
[`../access_ledger/VALIDATION.md`](../access_ledger/VALIDATION.md).

| Finding | What was redone | Verdict |
|---|---|---|
| K, headline (H1) | Recomputed from `ledger.csv`: median 2.3%, printed as 2%; 282 of 323 below half; 7.1% to 14.7% pooled, 84.1% to 93.1% in the Copernicus countries | Holds. Wording corrected (below) |
| K, the counting itself | One sample day (15 January 2024, 1.5 GB) downloaded and all 41,095 aircraft traces recounted by a second program: 0 of 810,116 square counts differed. Country totals from that day fit inside the 2024 Q1 row for all 242 countries, and give the same 19 crisis countries with flown land | Holds for that day. The other 34 days were not downloaded |
| L (H2) | 66 of 345 short; Finland and Sweden 12, Norway and Iceland 9, Greece and Latvia 5 | Holds. Malta corrected: fully measurable from 2024 Q2, not "by late 2025" |
| M | 12, 10 and 8 of the top 15, against about 5 expected by chance | Holds, with that comparison added |
| N | 22 radar-dark country-quarters, all 22 also flight-dark; 370 of 396 flight-dark | Holds. "The two largest open, free views" corrected: free camera satellites also saw these countries |
| O, P, Q (H3 to H5) | Code read. The day counts are not stored in the repository and 35 days are too much to download here | Not rerun. O's wording corrected (below) |

What changed in the words:

- **Like with like.** The site compared the *median* crisis country-quarter (2%) with a
  *pooled* figure for the Copernicus countries (84% to 93%). The matching median there is
  100%, and it now says so. The pooled pair is 7% to 15% against 84% to 93%.
- **"Almost never" is now "rarely".** 41 of 323 crisis country-quarters are at half or more.
  21 of those are Lebanon and the Palestinian territories, which borrow their neighbours'
  squares.
- **O said the test "shows that jamming costs open tracking some coverage".** The test
  failed and the split by region was only described, so it now says the dips are what such
  a cost would look like.
- **The p-values in O, P and Q** treat neighbouring squares as separate evidence, which
  they are not. Stated in the Limits. No verdict depends on it.

One bug fixed, with no effect on published numbers: `day_cells.release_urls` read any
network fault as "this file is not in the archive". A time-out could have dropped part of a
split day or picked the smaller copy without saying so. Only a 404 now means missing
(test: `test_release_urls_does_not_read_a_network_fault_as_a_missing_part`).

## 19 December 2026, reruns on the archive downloaded again

All 35 sample days were downloaded again from adsb.lol's public archive and recounted,
both the heard slots (`scripts/day_cells.py`) and the cruise gaps (`scripts/day_gaps.py`).
Three gap days broke mid-download and were fetched again. Every result file then rebuilt
byte-identical to the committed one (`self_blinding.md`, `self_blinding_ring.md`,
`ledger.csv`, `jamming_check.md`, `overlap_radar.md`), apart from the one line the code
review changed: [confirmed]

- **H5's "elsewhere" line, land only:** 107 squares, median -0.272 (was 125 squares and
  -0.182 with 18 open-sea squares in). Inside the regions named by EASA (the European
  Union Aviation Safety Agency), unchanged: 144, +0.205. The headline (1.05 times, p
  0.037, not supported) is unchanged.
- **Finding O's p:** no square's difference was float noise (tiny rounding errors in the
  computer's arithmetic): none between 0 and 1e-12; 34 exactly zero. The median is a real
  -0.0000015, between the 142nd and 143rd squares, so p 0.0018 measures a real tilt, as
  `FINDINGS.md` says. Finding P unchanged.

## 19 December 2026, code review

A review of the flight scripts and the shared statistics found two things. Neither
changes a verdict.

- **Finding H5's "elsewhere" line counted open sea.** `scripts/jamming_gaps.py` put every
  square without a country into "elsewhere", including open-sea squares over the Black
  Sea, the Baltic and the eastern Mediterranean, which are among EASA's named jamming
  regions. 144 inside plus 125 elsewhere is all 269 squares; `self_blinding.py` already
  left sea squares out (150 plus 116 of 284). Fixed to match. The "elsewhere -0.182"
  in `results/jamming_gaps.md` and `FINDINGS.md` is therefore not a land-only figure and
  is withdrawn until the stored gap counts (`cache/gaps/`, not in this session) are
  rerun. The headline (1.05 times, p 0.037, not supported) does not use this split.
  [confirmed: the code path; the corrected figure is not yet computed]
- **Float noise at a median of zero.** The within-square permutation test (which
  shuffles jammed and clean labels within each square) compares medians of per-square
  differences, and most squares sit at a difference of zero. Averages of the same values
  in another order can differ by about 1e-17, which can turn a true zero into a tiny
  negative and move the median and the p-value with it. Finding O's median is printed
  -0.000 and its p 0.0018 with 142 of 284 squares lower, so its p may partly measure
  this. `hcommon.stats.unit_differences` now rounds to 12 decimal places, so a true zero
  is exactly zero. Finding O's verdict cannot flip (it needs a median at or below -0.02),
  and P's cannot either (median +0.000, p 0.94). Both p-values need a rerun on the stored
  day counts (`cache/cells/`, not in this session). [likely]
- The two climate permutation p-values (`permutation_within`, `period_permutation`) now
  count the observed order as one draw, so p is never exactly 0. That is a shift of at
  most 1/1,001 against what is in the climate results. No climate verdict is near that
  line.

## 17 December 2026, evening

Asked for after the second jamming test (pull request 125) merged.

**Numbers rerun**
- Downloaded adsb.lol's archive for 2026-03-15 again (one of the days the big jammed-day
  dips fall on) and recounted it with `scripts/day_cells.py`: byte-identical to the
  stored count (13,289 squares). The morning pass did the same for 2025-06-15.
- Rebuilt `aggregate.py`, `overlap_radar.py`, `jamming_check.py`, `self_blinding.py` and
  `self_blinding_ring.py` from the stored counts: every output file unchanged.
- Recomputed the manifesto's flight line from `results/ledger.csv`: crisis countries'
  measurable share of flown land ranges 7.1% to 14.7% by quarter, the EU, Norway and
  Iceland 84.1% to 93.1%; Sudan, Ethiopia, Afghanistan and Nigeria measure zero in
  2026 Q3. This matches "7 to 15%", "84 to 93%" and "none at all".
- Finding P's figures match `results/self_blinding_ring.md` as regenerated.

**Citations**
- Every URL in the four files was requested (65). This session's network blocks most
  news hosts, so reachability was checked through a fetch tool's copies instead.
- Fixed: the manifesto's footnote 10 called Bloomberg's line a quote from a Planet
  spokesperson. Bloomberg reports it in its own words ("The spokesperson says the US
  government, as well as some foreign governments and commercial users, still had
  unrestricted access to war imagery"). Footnote 10 and access row 15 now say it is
  Bloomberg's report.
- Fixed: the European Space Agency's (ESA's) Sentinel-1 observation scenario page (manifesto footnote 4, access row
  18a) returns 404 (page not found) as of today. Its quoted wording ("on a best effort
  basis and with lower priority") was confirmed in a stored copy; ESA's High Level
  Operations Plan (issue 3.1) does not carry that sentence. Both citations now note the
  404. Archive.org is blocked here, so no public copy link was added.
- Rechecked and holding: the Stanford GPS Lab paper (Lo et al.) names the six authors as
  cited and puts the India and Pakistan quiet stretch of late April to early May 2025
  down to aircraft avoiding the fighting, as the manifesto says.

**Invented data check**
- `tools/check_real_data.py`: 0 problems. `posts/check_claims.py`: 0 problems.
- Only test files hold invented counts. The random draws in `hcommon.stats` are seeded
  shuffles of real values for permutation tests, not generated data.
- No draft in `posts/` cites the flight or access work.
