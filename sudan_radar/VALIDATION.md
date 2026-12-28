# Validation log: sudan_radar

This log records each check of the Sudan village study's numbers and sources. The study
asks whether free satellites (radar, and sensors that spot fires by their heat) can show
that a village in Darfur, Sudan, was burned. Its yardstick is villages that Yale's
Humanitarian Research Lab (HRL) confirmed burned in 2024. Earlier checks are recorded in
`docs/critique.md` and `../gapwatch/VALIDATION.md`.

## 28 December 2026: does the fire test have a fair comparison?

A reviewer said the test has no unburned villages, so "23 of 41" is a catch rate with no
false alarm rate beside it. **Half right.** The page did show two comparisons with the same
dates and the same sky: points on the map 5 km away (18 of 164 flagged) and the same villages
a year later (4 of 41). But the points are not villages, and the page did not say so.

**What was added.** 135 other villages in North Darfur and 26 around Kutum, 2 to 10 km from
the burned ones, from a US State Department list. The rules were written and pushed (commit
4e022b3) before their fires were counted. One of the 135 had a flag, and none of the 26.

**Counted a second time** with separate code (distances on a sphere, its own reading of the
list and the dates): 1 of 134 and 0 of 26. The one missing village sits on the 2 km edge,
where the two ways of measuring distance differ. The burned villages came out at 23 and 8 again. The village
list was downloaded again: byte for byte the one used on 19 and 23 December. The fire files are the
2,561 listed in `results/fire/files_read.csv`, and their names match its checksums.

**What was wrong before.** The 11% was read as the rate of flags by chance. It was too high
for that: 13 of the 18 flagged points lay less than 2 km from another burned village.

**Still open.** Nobody has confirmed that the other villages were unburned, and the months
after the harvest were not tested.

## 26 December 2026: the chain of evidence

Each claim was followed from the sentence to its source. Records: `../evidence/`.

**What was broken.**

- The radar test's score was never saved to a file. It was only a number in a report.
  `scripts/radar_totals.py` now writes `results/radar_test/totals.csv`.
- The clear and cloudy look counts had no file either. Kutum's were counted again and are
  saved in `results/fire/clear_looks.csv`. North Darfur's (about 280 clear looks a village)
  were not: the files of the 17 December run are gone and the count takes many hours.
- "The missed villages were seen clear hundreds of times" was wrong for Kutum, where it was
  about 40. Fixed.
- "About half" is NOAA's product within 1 km. Yale's own check of NASA's data found a fire
  at 39 of the 55 villages (71%). The README now says so.

**What was counted again, from the original files.** Yale's report was downloaded again and
the 41 positions rebuilt from it: identical. All 18 fire counts, with separate code that
checks every file from the hours the satellites pass: identical. The radar change score:
0.203 with the project's code and 0.204 with separate code. The second radar test, on
images fetched again: 0.45 and 0.38 (first run 0.46 and 0.38), and the same 23 of 37, 8 of
39 and 5 of 39 for the echo that fell.

**Not possible.** Yale's October 2024 report on Kutum sits on a site that could not be
reached. Its title, date and count of fourteen were read in Yale's list of reports. The 14
positions, typed in by hand on an earlier day, were not compared again.

## 23 December 2026: fresh re-review

AUC is a score from 0 to 1 for how well a test tells two groups apart: 0.5 is a coin flip.

| Finding | What was redone | Verdict |
|---|---|---|
| VIIRS flagged 23 of 41 North Darfur villages (56%) and 8 of 14 in Kutum (57%), against 18 of 164 and 7 of 56 places 5 km away, and 4 of 41 and 1 of 14 a year later | Counted again from NOAA's public files, with outlines rebuilt from Yale's report, by a different route: the list of fire pixels in each file, not the full image. Every count is the same, at any confidence and at nominal or high. The committed code does this too (`fire_check.py fires`, `totals`) and writes `results/fire/totals.csv` | holds |
| "The misses were not caused by cloud" | Clear and cloudy VIIRS looks not recounted (about 100 GB of position files). MODIS, a separate sensor, was rerun: every missed village was seen clear on at least 21 satellite-days, and missed villages as often as flagged ones (median 151 in North Darfur, 21 in Kutum). A fire on one cloudy day could still be hidden | corrected: cloud does not explain the misses |
| Every flagged village also had a detection in Yale's own check; 16 of 55 had none in either | Rebuilt from Appendix F and the Kutum report's table: 31 both, 8 Yale only, 0 this run only, 16 neither | holds; the "within 2 km" reach applies to North Darfur only, and is now worded so |
| MODIS flagged 5 of 55 | Rerun, 128 files, none failed: 4 of 41, 1 of 14, 1 of 164, 0 of 56; the same p values | holds |
| MODIS flagged 25% of 1,484 villages destroyed in 2003-04, against 2.5% nearby | Village list and 340 MODIS files downloaded again: every rate, interval and table row at 1 km the same | holds; "the only open fire record" corrected to "the main" one. The 2 km figures were not rerun |
| Radar test fails, AUC 0.21 | 2,242 image clips fetched again: 0.203 against 2021 and 0.272 against 2020; with code written from scratch, 0.202 and 0.274. No site above the threshold | holds as a failed test |
| "Burned villages changed less" (AUC below 0.5) | The images looked at date by date (`scripts/date_by_date.py`). The score follows when each year's rains came: two years without burning swing from 0.96 to 0.17 when one more image is let in | withdrawn as a finding about villages |
| "Rain is not why burned villages changed less" (H9) | The test's design read against its own numbers: 38 of 39 pairs had the wetter images in 2024, so there was almost nothing to match. All 142 rainfall files were read again and the scored figures are the same (0.227, 0.102 to 0.366; +37.6 and +22.7 mm). The "matched" half still has 2024 wetter in 18 of 19 pairs. The ground also brightens on the dates when the heavy rain comes | withdrawn; the failed mark stands |
| "Vegetation does not explain the reversal" (H7a) | Not rerun. Reread: 0.34 against a mark of 0.35, 19 pairs | corrected: failed as registered, but no evidence that greening plays no part |
| Village size explains part (H7b) | Not rerun | not rerun |
| Emptied villages are the most reversed (0.17 against 0.31) | Recomputed: the same figures. But the same split appears between 2021 and 2020, before anyone was burned out (0.71 against 0.58) | reading withdrawn |
| Dry-months step test fails (amendment 5) | Not rerun | not rerun |
| Central Sudan got no free radar in 2023 and 2024 | Passes over seven cities counted again for 2021 to 2026 with new code: every 2021 to 2025 count the same, zero for Khartoum, Wad Madani, El Obeid and El Fasher in both years. NASA's copy is not reachable from here | holds for one archive; one wrong figure fixed (El Fasher, 13 passes in 2025, not 15) |

### What Yale's report says

Read again from the report itself ("The Impact of Systematic Razing of Agricultural
Communities around El-Fasher", 10 March 2026). Two different things had been told about
it, so here are its words:

- "Yale HRL assessed that 41 rural communities north and west of El-Fasher, North Darfur
  were intentionally razed between 31 March to 12 June 2024 by the Rapid Support Forces".
- "at least 28 of the 41 communities (68 percent) razed between 31 March to 12 June 2024
  have no visible pattern of life (POL) months later as seen in VHR satellite imagery
  collected between August to November 2024". (VHR means very high resolution.) Five more
  had less life than before, and eight showed little or no change.
- Its analysts "used detections of thermal anomalies co-located at or near communities to
  assess possible destruction and to narrow down possible event dates".

So all 41 were burned inside the window. The 28 is not the number burned in the window: it
is how many looked empty in pictures taken from August to November 2024. The report does
not say they are empty today. "Razed" is Yale's word; this repo says "burned"
(`../research/2026-12-18-burned-not-razed.md`), and the report's signs are burned and
charred buildings.

Three rows of `data/events_yale_hrl_2024.csv` carry dates that differ from the report's
window (two start on 26 November 2023, one on 26 May 2024). Those are the dates of the
report's example "before" pictures. Starting the two early ones on 31 March changes no
fire count.

### Bugs fixed

None changes a published number.

- `fire_check.py`: a data file that failed once and was read on a later run was still
  reported as failed; the median of an even-sized group took the upper middle value; a
  village the satellite never saw would have counted as "not flagged" in the comparison
  with Yale's check.
- `fire_modis.py`: the same median fault. Its published medians do not change.
- `guardrails.py`: the scan that keeps positions out of public files missed positions
  written with compass letters. It now catches them, and finds none in the repository.

### Still open

- `date_by_date.py` was written after seeing the results. It explains an old score; it does
  not test anything new.
- The Fisher tests in `docs/fire_flags.md` treat neighbouring places as separate. A check
  that keeps each village with its own four shifted places gives the same answer, but
  villages close together still share fires.
