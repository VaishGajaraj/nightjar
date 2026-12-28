# Pre-registration: can free radar track planted farmland in Sudan's rain-fed belt?

Written 16 December 2026, before any real radar scene has been scored for this
project. Thresholds, areas, seasons and the success test are fixed here so they
cannot drift towards what the data shows. Later changes go below as dated
amendments, with the reason; the original text stays.

## What the radar record allows

The coverage ledger (`gapwatch/ledger/`) settles which seasons can be tested at all.
Sudan had free Sentinel-1 radar in 2019 to 2021 (0 to 2% of the country dark in the
rainy quarters) and from mid-2025 on (0% dark from 2025 Q3). From 2022 Q1 to 2025 Q1,
82 to 91% of it was dark. So the war's first three rainy seasons (2023 and 2024, and
the pre-war 2022 season) have almost no free radar, and nothing here can measure them
[confirmed for one archive]. This study tests the method on pre-war seasons, then
applies it to 2025 and later.

## Farming systems

Critique entry 5: Darfur's farmland is almost all traditional and hand-sown with a
planting stick; Kordofan and the east have large semi-mechanized (tractor) schemes
[likely]. A state is **semi-mechanized** in this study if FAO's CFSAM tables list
semi-mechanized rain-fed area for it in the reference season, and **traditional**
otherwise. The split is taken from the tables before any score is seen.

## Hypotheses

1. **Semi-mechanized states, both signals.** The combined score (`combined_score` of
   `season_cv` and `sowing_dip`) gets the direction of year-on-year change in
   rain-fed planted share right in at least 70% of state-season pairs, 2019 to 2021.
2. **Traditional states, one signal.** `season_cv` alone does the same in at least
   70% of state-season pairs. Expected to do worse than hypothesis 1, because grass
   greening moves it (critique entry 1).
3. **The sowing dip needs ploughing.** Inside the cropland mask, `sowing_dip`
   separates the semi-mechanized states' cropland from their rangeland with an AUC
   at least 0.10 higher than it does in the traditional states. If it does not, entry
   5's reading of the farming systems is wrong, or the dip is not caused by tillage.

Two seasons of change (2019 to 2020, 2020 to 2021) over about 8 semi-mechanized and
8 traditional states gives roughly 16 pairs a hypothesis. That is small; a pass at
70% on 16 pairs is suggestive, not proof, and will be written up that way.

## Fixed settings

| Setting | Value | Where it lives |
|---|---|---|
| Season stack | Sentinel-1 VH, 1 May to 15 October, one relative orbit per area | `simulate.FIRST_DAY`, `N_SCENES` (real loader to follow) |
| Season signal | coefficient of variation of linear VH | `signals.season_cv` |
| Sowing window | coherence pairs starting 1 June to 31 July | `signals.sowing_dip(window=...)` |
| Combination | mean of ranks, no fitted weights | `signals.combined_score` |
| Cropland mask | a public cropland product, chosen and frozen before scoring (ESA WorldCereal temporary crops, else ESA WorldCover cropland) | to be written in amendment 1 |
| Threshold | set per state on 2019 at the reference planted share, then frozen | `evaluate.calibrate_threshold` |
| Smallest reported area | 200 pixels | `evaluate.MIN_PIXELS_PER_AREA` |
| Headline | direction agreement; correlation and error of the change beside it | `evaluate.change_tracking` |

## Ground truth

- **Reference shares and changes:** FAO's Crop and Food Supply Assessment Mission
  reports, Table "Cereal area harvested by State/Scheme/Sector" (for example the 2020
  mission, published 2 April 2021). These are survey-based estimates from state
  teams, checked by field visits, not satellite estimates, so they are independent of
  radar [confirmed for the 2020 report].
- **Known mismatch:** the tables give harvested area, not planted area. Fields that
  were planted and failed count in radar but not in the table. In a drought year this
  pulls the comparison apart; the 2019 to 2021 rains will be stated in the write-up.
- **Rain-fed only:** irrigated schemes are left out of both sides.

## Data access

`season_cv` needs only backscatter (GRD), which Planetary Computer serves and this
machine reads. `sowing_dip` needs coherence, which needs complex (SLC) scenes from
NASA's ASF; those are refused from this machine and are large. Hypotheses 1 and 3
wait until SLC pairs can be processed (in GitHub's runners or on another machine).
Hypothesis 2 can run first. Running 2 before 1 and 3 is fixed here, so its result
cannot steer how 1 and 3 are run.

## What gets published

State-level, season-level aggregates only: estimated and FAO shares, direction
agreement, correlation, error, AUC. No field maps, no pixel results, no cropland
outlines; these stay in git-ignored `local/` folders.

## Amendments

### Amendment 1, 16 December 2026, before any real radar was read for scoring

**Ground truth written down.** `planted_area/data/cfsam_harvested_area.csv` holds
rain-fed sorghum and millet harvested area by state for seasons 2019/20, 2020/21 and
2021/22, copied from FAO's 2020 and 2022 mission reports. Every season-sector column
sums to its printed total except semi-mechanized 2019/20, which is marked and not
used. One oddity is kept as printed: in 2020/21 the traditional millet figures for
Sennar and White Nile equal the semi-mechanized ones (71 and 58). Neither state is in
hypothesis 2.

**States for hypothesis 2.** The five Darfur states (North, West, South, Central and
East Darfur). They have no semi-mechanized rows in any table, each has over 100,000
hectares of traditional sorghum and millet, and FAO's 2023 assessment found no
semi-mechanized farming there. Aj Jazirah is left out although its traditional area is
large: the irrigated Gezira scheme fills most of its cropland mask, and the mask cannot
separate irrigated from rain-fed fields. Outlines come from Natural Earth's admin-1
layer (10 m, matched by name, because two Darfur states share one code there).

**Pairs.** Seasons 2019, 2020 and 2021; changes 2019 to 2020 and 2020 to 2021; five
states, so ten pairs. The pass mark stays 70%, so 7 of 10. 2022 onward is not used:
Sudan had almost no free radar from 2022 Q1 to 2025 Q1.

**Truth per pair.** The sign of the change in traditional sorghum plus millet harvested
area. The FAO directions are written here so they cannot be chosen later:

| State | 2019 to 2020 | 2020 to 2021 |
|---|---|---|
| North Darfur | up (511 to 836) | down (836 to 394) |
| West Darfur | up (823 to 1,036) | down (1,036 to 219) |
| South Darfur | up (1,277 to 1,471) | down (1,471 to 1,422) |
| Central Darfur | down (746 to 383) | down (383 to 308) |
| East Darfur | up (546 to 958) | down (958 to 806) |

**A weakness stated before scoring.** Nine of the ten pairs move with the year: up into
2020, down into 2021. A signal that only knew the year, for example one driven by rain,
would score 9 of 10 and pass. Sudan had its worst Nile floods in decades in 2020, a sign of a wet season, and wetter soil alone
can raise how much backscatter varies over a season. So a pass would show the signal
moves with the season's harvest, not that it sees fields. The test that would show
more is within each year: across the five states, does the state whose harvested area
rose most also show the largest rise in estimated share? With five states that is too
few for a pass mark, so the rank correlation for each change is reported beside the
headline, with no threshold, and the Central Darfur 2019 to 2020 pair (the one that
went against the year) is reported on its own.

**Cropland mask.** ESA WorldCover 2020 (v100), class 40 (cropland). WorldCereal is
not used: its 2021 product covers one year only, which is the year being scored.

**Sampling.** In each state, points are drawn uniformly at random inside the outline
with seed 2026 until 40 one-kilometre squares (100 by 100 pixels of 10 m) have been
found that are at least 30% cropland, or 3,000 draws have been tried. Only cropland
pixels inside each square are scored. Square locations stay in `local/`.

**Scenes.** Sentinel-1 radiometrically terrain-corrected VH from Planetary Computer,
1 May to 15 October each year. Per square, one relative orbit is used for all three
years: the one with the most scenes summed over 2019 to 2021. A square needs at least
6 scenes in every year, or it is dropped. So that scene count does not differ between
years, each year keeps the same number of scenes (the smallest of the three years),
picked evenly spaced in date.

**Reference share and threshold.** FAO gives area, not the share of cropland planted,
and the mask's cropland area is not measured, so the reference share is fixed at 0.5:
the 2019 threshold is the median 2019 `season_cv` over all scored pixels in the state.
The estimated share in 2020 and 2021 is the share of that state's pixels above it, so
only the direction and size of change carry meaning, not the share itself.

**Running.** The mask host is refused from the cloud machine this work runs on, so the
run happens in the repository's GitHub Actions. Actions logs and artifacts in a public
repository are public, so the run prints and uploads only state-season aggregates:
squares used, scenes per year, pixels scored, estimated share and direction of change.

## Results

- **Hypothesis 2, 16 December 2026:** 7 of 10, passes at the registered mark. Below the
  9 of 10 that a year-only rule gets, and unsown land moved with cropland in all 10
  state-years (exploratory). Read as: the signal follows the season, not sowing. See
  [`../results/h2/RESULT.md`](../results/h2/RESULT.md).
- **Hypotheses 1 and 3:** not run (need complex radar pairs).
