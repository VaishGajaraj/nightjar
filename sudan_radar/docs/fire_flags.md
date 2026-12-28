# Did the fire satellites flag the burned villages? (result, 17 December 2026; village comparison added 28 December)

Satellites that spot fires by their heat are a common first check for burned villages.
This page reports how often one such product flagged villages in Sudan that Yale's
Humanitarian Research Lab (HRL) had already confirmed as burned in 2024. The product is
NOAA's fire product from VIIRS (Visible Infrared Imaging Radiometer Suite), a heat sensor
on two US weather satellites; NOAA is the US National Oceanic and Atmospheric
Administration.

The test was fixed in `preregistration_fire.md` and merged before any fire data for the
sites was read. This page reports what `scripts/fire_check.py summary` printed, and
nothing per site. The comparison with other villages came later: its rules are amendment 1
in the same file, fixed on 28 December before those villages were counted. The flag counts were recounted on 23 December 2026 from the public
archive with outlines rebuilt from Yale's report. Every count came out the same
(`../results/fire/totals.csv`, and `../VALIDATION.md` for how).

## Headline

**About half of the confirmed burned villages carried a VIIRS fire flag within 1 km
during their window, and cloud does not explain the misses: the ground was clear on most
passes** [confirmed for this product and these 55 villages]. In North Darfur, 23 of the 41 villages Yale HRL confirmed
burned between 31 March and 12 June 2024 had a flag (56%), against 1 of 135 other villages
2 to 10 km away in the same weeks. For the 14 Kutum villages burned 2 to 12 October 2024,
8 had a flag (57%), against none of 26 other villages.

Two warnings go with those numbers. Yale used fire satellites to help find these villages,
so 56% is likely too high for burnings in general. And nobody has confirmed that the other
villages were left alone: they are villages that Yale's reports don't name.

**The first comparison, with points on the map.** Until 28 December this page compared the
burned villages with discs of the same size 5 km away: 18 of 164 had a flag in North Darfur
(11%) and 7 of 56 around Kutum (12%). A year later, 4 of the same 41 places had one (10%),
and 1 of 14 (7%). The burned villages beat the shifted
discs in both sets (one-sided Fisher exact test, which gives the chance that a gap this
large is luck: p < 0.001 for North Darfur, p = 0.001 for Kutum).

The Fisher test treats every disc as separate. The four shifted discs belong to one
village, and villages lie close together, so a second check asked how often a random pick
of one disc out of each village's five would do as well: fewer than 1 in 10,000 tries for
North Darfur and about 2 in 1,000 for Kutum [exploratory, 23 December].

My prediction before looking was that fewer than half would carry a flag. That was wrong:
slightly more than half did.

## The numbers

| Set | Discs | With a flag, any confidence (7 to 9) | Nominal or high only (8 to 9) | Clear looks, median (range) | Cloudy looks, median (range) |
|---|---|---|---|---|---|
| North Darfur, burned | 41 | 23 (56%) | 19 (46%) | 281 (37 to 409) | 11 (0 to 19) |
| North Darfur, shifted 5 km | 164 | 18 (11%) | 16 (10%) | 281 (36 to 412) | 11 (0 to 22) |
| North Darfur, same weeks 2025 | 41 | 4 (10%) | 4 (10%) | 310 (53 to 444) | 6 (0 to 12) |
| Kutum, burned | 14 | 8 (57%) | 7 (50%) | 42 (38 to 45) | 4 (2 to 7) |
| Kutum, shifted 5 km | 56 | 7 (12%) | 3 (5%) | 41 (38 to 44) | 4 (1 to 8) |
| Kutum, same weeks 2025 | 14 | 1 (7%) | 1 (7%) | 48 (47 to 50) | 0 (0 to 1) |

A look is one overpass of S-NPP or NOAA-20 (the two satellites), day or night. Clear
means at least one pixel within 1 km was classed clear land or fire; cloudy means every
such pixel was cloud. Windows start on 22 February 2024 at the earliest, the first day
of this product on AWS (Amazon's cloud), which shortens two North Darfur windows that
the source starts in November 2023. No site was dropped, and no granule (data file)
failed to download. The search read 35,192 granule headers and used 1,193 matching
granules across the two satellites.

## Real villages as the comparison (28 December 2026)

A reviewer said this test has no unburned villages in it. That was half right. It had two
comparisons, but one was a set of points on the map and the other was the same villages a
year later. Neither says how often an ordinary village gets a fire flag in the same weeks.

So I took a public list of Darfur villages, made by the US State Department in 2010, and
picked every village that the list marks "no damage", that lies 2 to 10 km from a burned
village, and that still has a building on Google's recent map. That gave 135 villages in
North Darfur and 26 around Kutum. The rules were fixed before their fires were counted
(`preregistration_fire.md`, amendment 1).

| Villages | How many | Flag within 1 km | Nominal or high only | Flag within 2 km |
|---|---|---|---|---|
| North Darfur, burned | 41 | 23 (56%) | 19 (46%) | 27 (66%) |
| North Darfur, other villages | 135 | 1 (1%) | 0 | 2 (1%) |
| North Darfur, burned, a year later | 41 | 4 (10%) | 4 (10%) | 11 (27%) |
| North Darfur, other villages, a year later | 135 | 6 (4%) | 6 (4%) | 13 (10%) |
| Kutum, burned | 14 | 8 (57%) | 7 (50%) | 10 (71%) |
| Kutum, other villages | 26 | 0 | 0 | 1 (4%) |

**The test passes.** In North Darfur the gap is 55 points (95% range 42 to 69), against a mark
of above zero. Around Kutum it is 57 points (30 to 75), with no mark set. Counting villages with no
mapped building too, or going out to 14 km, still finds the same single flag in North Darfur
and none around Kutum.

**Villages right beside a burned one.** The rules leave out villages less than 2 km from a
burned village, because their circles overlap. There are 18 such villages in North Darfur, more
than 500 m but less than 2 km away, and 3 had a flag. (There are 9 around Kutum, and none did.)
Nobody can say from the flags alone whether the fire was theirs or their neighbour's. So a flag points to an area, not
to one exact village. This was counted afterwards and was not in the rules
(`../results/fire/villages_checks.csv`).

**Why the map points looked worse.** Of the 18 flagged points in North Darfur, 13 were less
than 2 km from another burned village, so they likely caught that village's fire. Of the
points farther away, 5 of 120 had a flag (4%). This split was made after the counts
(`../results/fire/map_points.csv`). So the old 11% was too high as a false alarm rate, not
too low.

**What this still can't show.**

- **Whether the other villages were really unburned.** Yale's report names 41 villages but says
  at least 75 communities in the area had been attacked. The list only covers damage up to
  2010. A burned village that got a flag would push the rate up. A burned village with no
  flag would hide in the group and push it down a little. (Amendment 1 said it could only
  push the rate up. That was wrong.) If 34 of the 135 had burned unseen, the rate would
  be 1 in 101, still about 1%.
- **Other seasons.** These weeks are mostly April to mid-June, before the rains, and early October. Fields and grass
  burn at other times of year, above all after the harvest. The rate there was not measured.
- **Other years.** In the same weeks of 2025, 6 of the 135 had a flag. Nobody has checked
  whether those were attacks, farm fires or something else.
- **What burned.** A flag is heat near a village. It does not name a cause.

Yale's report has one more piece of evidence, from NASA's data: in the same weeks of 2019
to 2023, all five years together, only two fire detections fell within 2 km of these 41 villages. So
these villages did not usually have fires at that time of year.

Rerun: save the [village list](https://data.humdata.org/dataset/darfur-damaged-and-destroyed-villages)
as `sudan_radar/local/villages/list.csv`, then `fire_villages.py pick` and `fire_villages.py
count --write sudan_radar/results/fire`.

## What else the run showed (exploratory, not pre-registered)

- A flagged village was usually flagged once. In North Darfur the median flagged village
  had a flag on 1 overpass (range 1 to 4) out of about 280 clear ones; in Kutum the median
  was 2 (range 1 to 4).
- Most flags came by day: 35 of 41 flagged overpasses in North Darfur and 14 of 16 in
  Kutum.
- The missed villages were seen clear as often as the flagged ones: median 281 clear
  looks in North Darfur, and at least 37 for every one of them. Cloud cannot explain the
  misses in these windows [confirmed for this product]. Fires too small or too short to
  coincide with an overpass are the likely reason [likely].

## Is the confirmed set independent of the fire satellites? (exploratory, 17 December)

No, and that matters for the headline. Both Yale HRL reports say their analysts used VIIRS
thermal anomalies (heat detections), alongside imagery, to find possible destruction and
to narrow dates. Each report also lists, village by village, whether its own VIIRS check
found anything. Appendix F of the razing report gives a count of VIIRS detections within
2 km (30 of the 41 villages have at least one), and Table 1 of the Kutum report gives a
yes or no (9 of 14 yes). Set against this run's flags, pooled over the 55 villages:

| | Flag in this run (NOAA, 1 km) | No flag in this run |
|---|---|---|
| Detection in Yale's own VIIRS check | 31 | 8 |
| No detection in Yale's own VIIRS check | 0 | 16 |

[confirmed for these 55 villages; not pre-registered]

- The two checks never disagreed the other way: every village this run flagged was one
  where Yale's check had already found a detection. The 8 that Yale's check found and
  this run did not fit the difference in reach (2 km against 1 km, and FIRMS, NASA's
  Fire Information for Resource Management System, keeps low confidence detections)
  [likely]. Checked on 23 December: at a 2 km reach NOAA's product flags about half
  of those 8, and Yale's detection for one of them is dated the day after this run's
  window ends.
- So this run adds no burned village that the source's own fire check had missed. What
  it adds is the comparison: the shifted discs, the year-later weeks and, since 28 December,
  the other villages, which show how rarely a flag turns up where no burning is known.
- 16 of the 55 confirmed burnings (29%) had no thermal detection in either product. Yale
  confirmed them from imagery alone.
- Because thermal detections were one of the inputs used to find these villages, the set
  likely leans toward burnings that fire satellites saw. The 56 to 57% hit rate is
  therefore best read as an upper bound for burnings in general, and the share of
  burnings that fire flags miss is likely higher than 43 to 44% [likely]. A monitor who
  searches for burnings by starting from fire flags would not find the 16, or others
  like them.
- Appendix F's per-village counts add up to 215, while the report's text gives 176
  detections within 2 km of the communities. Villages closer than 4 km to each other
  would share detections, which would explain the gap [likely].

The per-village comparison stays in `sudan_radar/local/fire/`; only the pooled table is
published.

### Do the open lists all lean on fire data? (survey, 17 December)

I read the methods of every Yale HRL report on Sudan listed on its reports page that
names burned communities with positions [confirmed for the reports read]:

| Report | Communities with positions | Per-village fire check | Used fire data to find or date |
|---|---|---|---|
| Razing around El-Fasher (Mar 2026), 31 Mar to 12 Jun 2024 | 41 | VIIRS count within 2 km: 30 of 41 above zero | yes |
| Fourteen arson attacks, Kutum (Oct 2024) | 14 | VIIRS yes or no: 9 of 14 yes | yes |
| Twenty-six arson attacks, Kutum (Nov 2024), 12 Oct to 6 Nov 2024 | 22 rows | a VIIRS date on every row: 22 of 22 | yes |
| Dar Zaghawa (Jul 2026), 12 Jun to 7 Jul 2026 | 5 sites | VIIRS named at 1 of 5; the rest dated with Sentinel-2 | partly |

- The share of listed villages with a fire detection rises with how much the report
  leaned on fire data to find them: every row of the November 2024 list has a VIIRS
  date. That is what a search that starts from fire alerts would produce, and it is why a
  hit rate on these lists cannot be read as a hit rate on burnings [likely].
- The only sites found without fire data are four in Dar Zaghawa in 2026, too few to
  test. No other open list with positions and imagery-only confirmation was found
  (Yale's "Kill Box" report gives no positions; the Sudan Witness map from the Centre for
  Information Resilience (CIR) uses NASA fire data).
- So the one honest number from these lists is the floor already given: at least 29% of
  confirmed burnings (16 of 55) left no detection in Yale's check of NASA's data. A truly
  independent test needs burnings found from imagery or ground reports alone; I have
  not found such a list in the open.

## The older archive: MODIS (exploratory, 17 December)

Follow-up, 19 December: on a test set most likely not found with fire data (the US State
Department's 2003-04 Darfur list), MODIS flagged 25% of 1,484 confirmed burnings within
1 km. See `darfur_2003_fire.md`.

Not pre-registered. `scripts/fire_modis.py` runs the same discs through NASA's MODIS
(Moderate Resolution Imaging Spectroradiometer) daily fire mask: MOD14A1 from the Terra
satellite and MYD14A1 from Aqua, collection 6.1, read from Microsoft's Planetary
Computer. MODIS matters because it is the main open fire record that reaches back to
2000, so it is what most people checking older burnings, such as Darfur in 2003 and 2004,
would lean on. (Corrected 23 December: this page said "the only" record. The European
Space Agency's [World Fire Atlas](https://due.esrin.esa.int/page_wfa.php), night fires
from 1995 to 2012, is also open. It has not been tested here.)

**MODIS flagged 5 of the 55 confirmed burned villages within 1 km, about one in eleven,
against 31 for the NOAA VIIRS product, and it never flagged a village that VIIRS missed.**
[confirmed for these products and these 55 villages]

| Set | Burned villages flagged | Discs 5 km away flagged | Same places a year later | Burned vs shifted, one-sided Fisher | Clear satellite-days, median |
|---|---|---|---|---|---|
| North Darfur (41) | 4 (10%) | 1 of 164 (1%) | 1 of 41 (2%) | p = 0.006 | 151 |
| Kutum (14) | 1 (7%) | 0 of 56 | withheld (see below) | p = 0.20 | 21 |

- Against the VIIRS run, pooled: 5 flagged by both, 26 by VIIRS only, 0 by MODIS only,
  24 by neither. Against Yale's own thermal check: 5 both, 34 Yale only, 0 MODIS only,
  16 neither.
- At 2 km the burned villages stay at 5 of 55, but the shifted discs rise (North Darfur
  6 of 164, Kutum 5 of 56) and neither test is significant any more (p = 0.12 and 0.75).
- The likely reason is resolution, not cloud. The MODIS mask is a 1 km grid, so a 1 km
  disc holds only 3 to 5 cells, while the VIIRS product reads 375 m pixels along the
  swath (the strip the satellite sees). A village fire is small against a 1 km cell.
  [likely; not tested separately]
- The 2025 comparison year for Kutum is withheld: the Planetary Computer catalogue has
  no MODIS fire-mask items for this tile from about 4 July to 17 November 2025, though it
  has them before and after. [confirmed for this catalogue on 17 December; whether NASA's
  own archive has the gap is unverified]
- 128 eight-day items read, none failed.

The practical reading: "no MODIS fire" at a village says little about whether it burned.
(This page first said a check of older burnings would see roughly one in ten. Tested on
the 2003-04 list two days later, MODIS saw about one in four; see the follow-up above.) Totals
only; the village outlines stay in `local/`.

Rerun: `python3 sudan_radar/scripts/fire_modis.py scan --out sudan_radar/local/fire_modis`,
then `summary` with the same `--out` (add `--viirs-records` and `--source-thermal` for the
cross-checks).

## What this does and does not show

- It measures NOAA's Enterprise Active Fire product (v1r2). NASA FIRMS, which
  investigators use, serves NASA's own VIIRS 375 m product, a related but different
  method, so its rate may differ [likely].
- A flag near a village is "a fire flag within 1 km". This test does not show that the
  flag came from the attack rather than a cooking fire, a field burn or a neighbouring
  village. The other villages nearby say how often that happened in the same weeks: 1 of
  135 in North Darfur and none of 26 around Kutum.
- (Answered 28 December.) This page used to warn that the shifted discs are mostly open
  land, so part of the gap could be that lived-in villages have more fires of every kind.
  The other villages show that this was not so in these weeks.
- 2025 was also a war year in North Darfur, so the comparison year is not a quiet year.
- For a monitor, the practical reading is that a missing fire flag says little about
  whether a village burned. How often it is missing depends on the product and the
  distance allowed: 43 to 44% of these burnings had no NOAA flag within 1 km, and 29%
  had no detection in Yale's own check of NASA's data (within 2 km for North Darfur; the
  Kutum report gives no distance). Both are floors,
  since these sets were partly found with fire flags (see the section above). The missed
  villages were typically seen clear about 280 times in North Darfur and 40 times in Kutum.
  (Corrected 26 December: this said hundreds of times for all of them.)
- *Corrected 17 December (retrospective).* An earlier version of the editorial plan
  said "the most-used open check misses close to half". The most-used check is NASA's
  product at a 2 km reach, which missed 29% of these villages, not close to half; the
  43 to 44% belongs to NOAA's product at 1 km.

Rerun: `python3 sudan_radar/scripts/build_aois.py` rebuilds the private footprints in
`sudan_radar/local/` from Yale's public report. Then `fire_check.py fires` and
`fire_check.py totals --write sudan_radar/results/fire` recount the flags in under an
hour. `scan` and `summary` also count clear and cloudy looks, and take many hours for North
Darfur.

## What you can check, and what you cannot (26 December 2026)

- **The 41 North Darfur villages: all of it.** Yale's report is public. Its Appendix F prints
  the villages, and `build_aois.py` turns the report's text into the private outlines. Done
  again on 26 December from a fresh download, the outlines came out identical. The flag
  counts were then made a third time with separate code that reads every file in the hours
  the satellites pass, not only the ones the script picks: the same 23, 18 and 4.
- **The 14 Kutum villages: only after typing in 14 positions by hand** from Table 1 of
  Yale's October 2024 report into a file in `local/` (`event_id,lat,lon,thermal`). The order
  does not matter, because all 14 share one window. Yale's report was opened again later on
  26 December: all 14 positions and all 14 yes-or-no answers in our file are the same as in
  its Table 1. With them, the counts came out the same: 8, 7 and 1.
- **The clear looks: Kutum only.** Counted again on 26 December, the same as in the table
  above. The North Darfur look counts come from the 17 December run, whose files were not
  kept, and were not made again. A second sensor, MODIS, saw every one of the 41 villages
  clear on at least 24 satellite-days. Both are in `../results/fire/clear_looks.csv`.
- **One product, one distance.** The headline is NOAA's product within 1 km. In the same
  villages, Yale's own check of NASA's data found a fire at 30 of the 41 (within 2 km) and 9
  of the 14. That is 39 of 55, or 71%, not about half.

## The same count at 2 km (written 26 December 2026, before it was run)

Yale's report counts NASA detections within 2 km of each of the 41 villages. This page counts
NOAA's flags within 1 km. So the two were never compared at the same distance. NASA and NOAA
read the same sensors with different software, so this checks the software and the archive,
not the satellites.

What would count as agreement: at 2 km, NOAA flags within 4 villages of Yale's 30 of 41 in
North Darfur. The places 5 km away are counted at 2 km too, since a wider circle also
catches more fires by chance. One thing was known before: on 23 December NOAA at 2 km was
seen to flag about half of the 8 villages that Yale's check found and NOAA at 1 km did not.

**Result: they agree.** Within 2 km, NOAA flags 27 of the 41 North Darfur villages (66%).
Yale's check of NASA's data has 30 of 41 (73%). In Kutum it is 10 of 14, against 9 of 14 in
Yale's table, which gives no distance.

The wider circle also catches many more fires by chance:

| North Darfur | Within 1 km | Within 2 km |
|---|---|---|
| Burned villages | 23 of 41 (56%) | 27 of 41 (66%) |
| Places 5 km away | 18 of 164 (11%) | 42 of 164 (26%) |
| Same villages a year later | 4 of 41 (10%) | 11 of 41 (27%) |

So a flag within 1 km is about five times as common at a burned village as at these points,
and a flag within 2 km only about two and a half times. (Many of the points lie close to
another burned village, so both gaps are too small. Against other villages, see above, the 2 km
count is 27 of 41 against 2 of 135.) The wider circle finds a few more
burnings and is a much weaker sign that something burned there. At 2 km NOAA also flags a few
villages where Yale's check found nothing. At 1 km it never did.

Saved in `../results/fire/at_2km/totals.csv`. Command: `fire_check.py totals --radius-km 2
--write sudan_radar/results/fire/at_2km`.

NASA's own fire list (FIRMS) could not be reached from here, so NASA's side is Yale's count.

## The files behind the counts (26 December 2026)

`../results/fire/files_read.csv` has one line per satellite and day: how many of NOAA's files
covered the area, and a checksum of their names. It covers 490 satellite-days and 2,561
files. It was saved on a full new run that day, which gave the same counts as before. The
names are public. `fire_check.py fires` and then `fire_check.py files --write FOLDER` makes
the same list again.
