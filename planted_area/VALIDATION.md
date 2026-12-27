# Validation log: planted_area

This log records each check of the planted-fields study's numbers and sources. The study
asked whether free radar can show if farmers in Darfur, Sudan, planted their fields. The
signal tested is how much the radar echo from farmland changes over the growing season,
set against the harvest area that FAO (the UN Food and Agriculture Organization) reports.

## 23 December 2026: fresh re-review

| Finding | What was redone | Verdict |
|---|---|---|
| The radar signal matched the harvest's direction in 7 of 10 state-years | Recounted from the shares in `result.json` and the FAO table with new code that uses none of this repo's: 7 of 10, and still 7 of 10 with the 2019 FAO report's figures. A rule that knows only the year gets 9 of 10. Rank correlations 0.3 and 0.7 (-0.3 for 2020 with the other FAO report) | holds |
| Land not mapped as fields moved the same way in 10 of 10 | Recounted from `control_exploratory.json`: 10 of 10; the two sets of changes correlate at 0.99 and differ by 0.053 at most | holds |
| "The signal tracks weather, not planting" | The comparison land is "unsown" only by the land map, and this project's own critique says the map misses many small fields | corrected: it mostly follows the season's weather and cannot show planting. Later the same day: the weather part is in doubt too, because rain totals do not match it (`results/h2/RESULT.md`) |
| Harvest figures | All three FAO mission reports opened again: 2019 mission Table 12, 2020 mission Table 12, 2022 mission Table 9. All 30 Darfur figures in `cfsam_harvested_area.csv`, the 20 in `cfsam_2019_mission_darfur.csv`, and the sector totals match | holds |
| FAO's two reports disagree on Darfur in 2019/20 | Both tables opened: the 2020 report prints as 2019/20 what the 2019 report prints as 2018/19 | holds |
| Differences between fields and other land are mostly noise | Not rerun: it needs the map squares, and the land map's hosts are not reachable from this machine | not rerun |

**A sample from the raw radar.** The land map could not be reached, so fields could not be
picked out. Instead, 20 new one-kilometre squares were drawn at random in each state (100
in all, a different random seed) and the season signal was worked out over all their land
from Sentinel-1 images on Planetary Computer, with new code. Change in the share of
pixels above the 2019 median, with a 90% range from resampling squares:

| State | Into 2020 | Into 2021 | Same sign as the published fields figure |
|---|---|---|---|
| North Darfur | -0.02 (-0.08 to +0.03) | -0.05 (-0.10 to -0.02) | both |
| West Darfur | +0.09 (+0.03 to +0.13) | -0.01 (-0.06 to +0.04) | both |
| South Darfur | -0.05 (-0.09 to -0.01) | -0.03 (-0.07 to +0.01) | both |
| Central Darfur | +0.01 (-0.02 to +0.03) | -0.07 (-0.11 to -0.03) | both |
| East Darfur | -0.08 (-0.19 to +0.01) | +0.02 (-0.04 to +0.12) | neither, both within noise |

Eight of ten signs agree with the published fields figures. That supports the reading that
the signal follows the whole area's season, not the fields. It is a sample of all land,
not a rerun of the test.

**Code read line by line.** No bug that changes a published figure. One thing to fix
before any new run: `run_h2.py` counts two image frames from the same pass as two scenes
if a square sits where the frames meet, unlike `sudan_radar`, which merges them. In the
100 fresh squares above that happened in none.

**Words.** "Land nobody sows" became "land mapped as grass, shrub or bare ground" on the
site page, in the README and in the result page. The result page now says that ten coin
flips give seven or more matches 17% of the time.
