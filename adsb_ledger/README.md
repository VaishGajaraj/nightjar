# Where open flight tracking cannot hear aircraft

This folder measures, country by country, where free flight-tracking data is good enough
to tell whether GPS was being jammed. It matters because public jamming maps are built
from this kind of data, and where nobody is listening the map is blank, which can look
like "no jamming".

How the maps work. Planes broadcast their own GPS position, along with a number called NIC
(Navigation Integrity Category) that says how much to trust that position. This broadcast
is called ADS-B (Automatic Dependent Surveillance-Broadcast). Volunteer receivers on the
ground pick it up. Where the NIC drops, a jamming map turns red. Where no receiver hears
the planes, the map shows nothing. This ledger counts, per country per quarter, how much
of the land that aircraft actually fly over is heard well enough to be judged at all.

One limit to keep in mind. This ledger measures one network, adsb.lol. The best-known maps
use other networks: [gpsjam.org](https://gpsjam.org/faq/) uses airplanes.live and ADS-B
Exchange, and Flightradar24 uses its own receivers. Their gaps can be smaller than the ones here.
Their full history is not open. (Both pages read 26 December 2026.) A second network, OpenSky, was
compared for 2025 and shows the same gap ([`results/second_network.md`](results/second_network.md)).

Status: the rules were pre-registered (written down and committed before looking at the
results) on 16 December 2026 (commit ea1f4b0), before any sample day was counted. All 35
days were counted the same evening. That commit is kept on the `adsb-ledger` branch of
this repository, which is not to be deleted. The squash merge into main (pull request 89)
carries the same rules but not the separate commit. Findings K to N are in
[`results/FINDINGS.md`](results/FINDINGS.md): H1 supported, H2 not supported.

Counted again from the start on 26 December 2026. All 35 days were downloaded again and
counted by a separate program in another language. Every result file came out the same, byte
for byte. [`results/days.csv`](results/days.csv) lists the archive files read each day, with
a fingerprint of the counts, so anyone can check a day of their own.

Revised 17 December 2026 after a review (see "Changes after review" below): the NIC
counts were tightened and the 35 days recounted. The heard and unheard counts, and so
H1 and H2, did not change.

## Data

- Positions: the daily public archive of [adsb.lol](https://adsb.lol), a volunteer
  flight-tracking network, published under the Open Database License at
  github.com/adsblol/globe_history_2024, _2025 and _2026. It holds what adsb.lol's ground
  receivers and partners heard. Each day's tally of position types is written beside its
  counts. In all 35 days there were no positions relayed by satellite (ADS-C, Automatic
  Dependent Surveillance-Contract), and any that appear would be skipped.
- Country outlines: Natural Earth 1:50m, downloaded each run, never stored here.
- Crisis countries: `../gapwatch/data/watchlist.csv`, the countries rated High or Very
  High on the INFORM Severity Index (a humanitarian crisis rating) in June 2026.

## Sample

The 15th of every month, January 2024 to November 2026 (35 days). Where adsb.lol kept
two copies of a day (prod and staging), the larger is used. The release used for each
day is recorded beside its counts.

## Counting (scripts/day_cells.py)

The world is cut into 1-degree squares (one degree of latitude by one degree of longitude). Per
square per day, the script keeps counts only, never an aircraft id:

- heard: distinct (aircraft, 15-minute slot) pairs with a position in the square, of
  any ground-received type: direct ADS-B, multilateration (MLAT, where several receivers
  work out a position from signal arrival times) or relayed (TIS-B and ADS-R, positions
  rebroadcast from the ground).
- unheard: pairs inferred to have flown through the square but not heard there. An
  aircraft's trace has a gap of more than 5 minutes and at most 4 hours, both ends at
  10,000 ft or higher, implied speed 150 to 600 knots. The shortest path across the gap
  (the great circle) is walked in steps of 20 km or less.
- NIC: airborne direct ADS-B positions with a NIC value, and how many of them had NIC
  below 7 (low trust). Positions on the ground are left out.

The unheard count only sees aircraft that were heard on both sides of a gap. A flight
that is never heard (a domestic flight inside a country with no receivers) leaves no
trace at all. So both "flown" and "unheard" are floors: the true numbers can only be
higher.

## Ledger (scripts/aggregate.py)

Per square per quarter, summing that quarter's sample days:

- flown: any heard or unheard slot.
- measurable: heard slots at least 8 per sample day, and at least half of the flown
  slots heard.

Per country per quarter, by land area (a square split between countries is shared by
area): flown km2, measurable km2, heard and unheard slots, and the NIC counts in its
measurable squares, each shared out by the share of the square's area the country holds.

## Pre-registered tests

- H1. In the INFORM High and Very High countries, the median country-quarter has less
  than half of its flown land measurable. Supported if the median share is below 0.50.
- H2. In the Copernicus countries (EU 27, Norway, Iceland: the members of Europe's
  Copernicus Earth-observation programme), every country-quarter has at least 0.90 of
  its flown land measurable.

Anything else in `results/` is descriptive, and `results/jamming_check.md` is exploratory.

## Pre-registered test: does jamming hide aircraft? (17 December 2026)

Written and committed before any square was compared on these terms. The question: when
GPS is jammed, do aircraft go quiet on open flight tracking? If so, the tool used to map
jamming is blindest where jamming is strongest.

- Unit: one 1 degree square on one sample day, kept if it had at least 50 flown slots
  and at least 200 airborne direct ADS-B positions with a NIC value.
- A jammed day: at least 10% of those positions had NIC below 7. A clean day: at most 2%.
  Days in between are left out.
- A square qualifies with at least 3 jammed and 3 clean days. For each, the difference is
  its mean heard share of flown slots on jammed days minus on clean days.
- H3. The median difference across qualifying squares is below zero. Tested one-sided
  with a permutation test: shuffle the jammed and clean labels among each square's own
  days and see how often the shuffled result is as extreme as the real one (5,000 draws,
  seed 20261217). That share is p. Supported if p is below 0.05 and the median difference
  is at most -0.02 (two points of heard share). With fewer than 20 qualifying squares the
  test is inconclusive.
- Described, not tested: the same comparison using only days from one calendar year;
  how often jammed and clean square-days are measurable; squares inside and outside the
  regions named by EASA (the European Union Aviation Safety Agency), by the country
  holding most of the square.
- Known bias, stated now: a square-day needs 200 heard positions to enter, so a day when
  jamming silenced aircraft completely drops out. That pushes the test toward no effect.
  The square's own receivers stay the same across its days, which is the point of the
  design. But receivers are added or lost over the three years, which the same-year
  comparison partly checks.
- Set when the code was written, after this list and before the run: the same-year
  comparison needs at least 2 jammed and 2 clean days in a year.
- Output: totals and medians only, in `results/self_blinding.md`. No square, coordinate
  or list of jammed places is written, because where integrity drops is where emitters
  are. Code: `scripts/self_blinding.py`, using `hcommon.stats.within_unit_permutation`.


## Pre-registered test: does jamming hide aircraft, judged from the neighbours? (17 December 2026)

Written and committed before any square was compared on these terms. The first test
(above) needed 200 judged positions in a square before a day could enter, so a day when
jamming silenced the square could not enter it. This version judges each day from the
eight squares around it, so the square's own silent days can enter.

- Unit: one 1 degree square on one sample day, kept if it had at least 50 flown slots.
  No minimum on its own positions.
- The ring: the eight squares that touch it. The day is judged only if the ring's pooled
  airborne direct ADS-B positions with a NIC value number at least 200.
- A jammed day: at least 10% of the ring's pooled positions had NIC below 7. A clean day:
  at most 2%. Days in between are left out.
- A square qualifies with at least 3 jammed and 3 clean days. For each, the difference is
  its mean heard share of flown slots on jammed days minus on clean days.
- H4. The median difference across qualifying squares is below zero. Tested one-sided by
  shuffling the jammed and clean labels among each square's own days (5,000 draws, seed
  20261218). Supported if p is below 0.05 and the median difference is at most -0.02.
  With fewer than 20 qualifying squares the test is inconclusive.
- Described, not tested: how many qualifying square-days had fewer than 200 positions of
  their own (the days the first test could not use), and the mean heard share on ring
  jammed and ring clean days among just those; how often jammed and clean square-days
  are measurable; squares inside and outside EASA's named regions, read as in the first
  test.
- Known biases, stated now: a jamming area is usually larger than one square, so a day
  that silenced the square may also have silenced its ring, and that day still drops
  out. Pooling eight squares only reaches part of the way. Neighbouring squares can share
  receivers. Both push toward no effect.
- Output: totals and medians only, in `results/self_blinding_ring.md`, with no square,
  coordinate or list of jammed places. Code: `scripts/self_blinding_ring.py`, using
  `hcommon.stats.within_unit_permutation`.

## Pre-registered test: on jammed days, do aircraft drop out more often at cruise? (17 December 2026)

Written and committed before any gap was counted. Tests O and P count heard 15-minute
slots, so an aircraft that loses its position for two minutes still counts as heard
that slot. Aireon (a company that tracks aircraft from satellites) reports that jammed
aircraft keep transmitting but without positions. A check of the archive (4,000 traces,
5.9 million points from 15 November 2026, done before this was written) found no points
without a position. So the archive keeps positions only, and a dropout shows as a gap in
the trace. At 25,000 ft or higher, 98% of the intervals between an aircraft's points were
20 seconds or less and 0.5% were longer than 60 seconds, so a gap over 60 seconds is rare
in ordinary flight.

- Counting (`scripts/day_gaps.py`, the same 35 sample days, the same archive route): for
  each pair of consecutive points of one aircraft, both at barometric altitude 25,000 ft
  or higher, neither of type "adsc", at most 4 hours apart, the interval is credited to
  the 1 degree square of its great-circle midpoint. Per square and day: cruise seconds
  (the sum of all such intervals) and gaps (intervals longer than 60 seconds with an
  implied speed of 150 to 600 knots). Counts only, no aircraft id, into the git-ignored
  `cache/gaps/`.
- Day labels: test O's own rule from `cache/cells/` (the square's own 200 judged
  positions; jammed at a low-NIC share of 10% or more, clean at 2% or less). A square-day
  also needs at least one hour of cruise time.
- Matching: each square is compared with itself on clean days, which holds its receivers
  and routes roughly fixed. A square qualifies with at least 3 jammed and 3 clean days.
- Value per square-day: log2 of (gaps + 0.5) per cruise hour. Per square, the mean on
  jammed days minus the mean on clean days. On this log2 scale a difference of 1 means
  twice as many gaps.
- H5. The median of that difference across qualifying squares is at least 1, that is
  gaps at least twice as frequent on jammed days. Tested one-sided by shuffling jammed and
  clean labels among each square's own days (5,000 draws, seed 20261219, with
  `hcommon.stats.within_unit_permutation` on the negated values). Supported if p is below
  0.05 and the median difference is at least 1. With fewer than 20 qualifying squares the
  test is inconclusive.
- Described, not tested: the pooled gap rate on jammed and clean square-days; the share
  of squares with a difference of 1 or more; squares inside and outside EASA's named
  regions, read as in test O.
- Known biases, stated now: the day label needs 200 judged positions, so days when
  jamming removed nearly all positions still drop out, as in test O. A low NIC can come
  from old equipment. A gap can come from a receiver going offline that day; receivers
  are not in the archive. Gaps crossing several squares are credited to one.
- What a result would mean: if supported, finding O's "heard as fully" holds for
  15-minute slots but hides short dropouts, and O should say so. If not supported, O
  stands as written for cruise traffic.
- Output: totals and medians only, in `results/jamming_gaps.md`.

## What this will not do

No aircraft tracks, ids, callsigns or receiver locations are written anywhere. Only
country-quarter rows are published. The per-square day counts stay in the git-ignored
`cache/cells/`, because heard counts in a sparse square can hint at where a receiver
sits. But the first run's per-square files are still public. They were committed in pull
request 89 and removed from the main branch on 17 December 2026. They remain in that
commit's history and on the `adsb-ledger` branch. (They hold the first version of the
NIC counts. Heard and unheard counts are the same as now.) It does not
locate jammers or any other emitter. Low-NIC shares are reported only for squares that
are measurable. A low NIC can also come from old equipment or a faulty unit, so it is a
hint, not a finding.

## Run

    python scripts/country_squares.py cache/squares.csv
    scripts/run_sample.sh          # about 2.5 minutes a day on 4 cores
    python scripts/aggregate.py
    python scripts/jamming_check.py   # exploratory
    python scripts/overlap_radar.py   # descriptive: crisis countries dark to radar and flights
    python scripts/self_blinding.py   # pre-registered: does jamming hide aircraft?
    python scripts/self_blinding_ring.py   # the same, each day judged from the neighbours
    scripts/run_gaps.sh            # cruise time and gaps per square-day (test H5)
    python scripts/jamming_gaps.py    # pre-registered: dropouts at cruise on jammed days
    python scripts/day_record.py      # results/days.csv: files read and a fingerprint per day
    python scripts/recount_tests.py --squares cache/squares.csv --cells cache/cells --gaps cache/gaps --name NAME
                                      # the three tests again, with code that shares nothing with the first
    python -m pytest -q tests

Install the shared parts first (`pip install -e ./common` from the repository root).
Quarters, and the join of any two country-quarter ledgers on how dark each is, come from
there (`hcommon.periods`, `hcommon.compare`). `scripts/coverage_ledger.py` adds the
square-to-country table and the crisis watchlist reader.

## The same question on a second network (26 December 2026)

OpenSky is another volunteer network, with its own receivers and database. Its history needs a
login, but a researcher published what it heard on every day of 2025 as open files
([Zenodo record 19557474](https://zenodo.org/records/19557474), CC BY 4.0): how many seconds of
flight were heard in each small square. No aircraft are named in it. We added those up into our own
squares, for the same 12 days of 2025 this ledger uses.

What would count as agreement was written at the top of `scripts/second_network.py` on 26 December
2026, before anything was added up. OpenSky passed all four:

| Check | Set beforehand | OpenSky | adsb.lol, same rule |
|---|---|---|---|
| Middle crisis country-quarter | below 50% | 9% | 3% |
| Middle one in the EU, Norway and Iceland | 90% or more | 100% | 100% |
| Crisis country-quarters below half | at least 75% of them | 92 of 117 (79%) | 97 of 117 |
| Sudan, Chad, Libya and South Sudan dark in early 2025 | under 75% of land heard | 0% to 2% | all under 1% |

The figures are the share of flown land where enough planes were heard. The ledger's own rule also
needs half of all flights to be heard, which OpenSky's files can't show, so this compares only the
first half of the rule.

Where the two differ: single countries. OpenSky heard enough over 71% of Guatemala's flown land and
adsb.lol over 20%. For Cuba it is 21% against 77%, for Honduras 51% against 2%, for Iraq 22%
against 0%. So the overall gap does not depend on the network, but one country's figure can.
Using both networks together lifts the middle crisis country-quarter only to 18%.

Limits: some volunteers may feed both networks. 2025 only. We chose 300 seconds as the worth of one
sighting; half and double that give 14% and 7%.

    python scripts/second_network.py EXPOSURE_FOLDER   # the 12 exposure_grids_2025_MM.zip files, unpacked

## Changes after review (17 December 2026)

An independent review of this ledger found these problems. Each is fixed or disclosed.

- The NIC counts included positions on the ground and were given in full to every
  country touching a square. They are now airborne only and shared by area; all 35 days
  were recounted. Sharing by area corrects the counts but not a country's low-NIC share,
  which is still its squares' share, so Liechtenstein's high figure is still its
  neighbours'. The recount changed finding M from 13, 8 and 8 of the top 15 in EASA's
  regions to 12, 10 and 8. Heard and unheard counts were identical in all 35 days.
- Northern Cyprus, which Natural Earth maps as its own unit, was missing from the
  Mediterranean list in the jamming check. Added.
- The counter's description said only direct ADS-B counted as heard. The code counted
  every ground-received type, which is the intended rule. The description now matches,
  and position types are tallied per day.
- Heavy jamming can itself make a square look unmeasurable, and small countries inherit
  their neighbours' squares. Both are now in the Limits of FINDINGS.md.
- Per-square day counts are no longer published (above).
