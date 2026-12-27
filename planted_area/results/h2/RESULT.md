# Hypothesis 2 on real radar: the season signal does not show planting

This test asked whether free radar from satellites can show how much farmland in
Darfur, Sudan, was planted in a season, as an early warning of famine. The signal
tested is how much the radar echo from cropland varies over the growing season. It
passed its pre-set mark by the smallest margin. But land the map marks as grass, shrub or
bare ground moved the same way, so the signal cannot show planting. (Corrected 26 December
2026: this page said the signal follows the season's weather. A check against rain records
does not support that. See "Is it the weather?" below.)

Run 16 December 2026, with settings fixed in amendment 1 of
[`../../docs/preregistration.md`](../../docs/preregistration.md) before any radar was
read for scoring. Data: Sentinel-1 VH (Europe's free radar satellite; VH is one version
of the echo, called a polarisation), from Planetary Computer (Microsoft's free copy of
the archive), radiometrically terrain corrected (adjusted for slopes). Dates 1 May to
15 October, 2019 to 2021, inside the cropland of ESA WorldCover 2020 (a land-cover map
from the European Space Agency), five Darfur states. The yardstick is FAO's (the UN Food
and Agriculture Organization's) traditional sorghum and millet harvested area.

## Pre-registered result: a bare pass that shows little

| State | Squares | Scenes a year | FAO 2019 to 2020 | Radar | FAO 2020 to 2021 | Radar |
|---|---|---|---|---|---|---|
| North Darfur | 31 (cap of 3,000 draws reached) | 13 | up 64% | down 0.005 | down 53% | down 0.21 |
| West Darfur | 40 | 13 | up 26% | up 0.27 | down 79% | down 0.31 |
| South Darfur | 40 | 13 | up 15% | down 0.03 | down 3% | down 0.15 |
| Central Darfur | 40 | 12 | down 49% | up 0.02 | down 20% | down 0.006 |
| East Darfur | 40 | 13 | up 76% | up 0.08 | down 16% | down 0.16 |

Radar columns are the change in the share of cropland pixels above the state's 2019
median season variation (0.5 in 2019 by construction).

- **Direction right in 7 of 10 pairs.** The registered pass mark is 7, so hypothesis 2
  passes, by the smallest margin [confirmed: `result.json`].
- **That is worse than knowing only the year.** Nine of the ten FAO changes move with
  the year (up into 2020, down into 2021). A rule that said "up in 2020, down in 2021"
  for every state scores 9 of 10. Amendment 1 named this weakness before scoring.
- **All five right in 2021, two of five in 2020.** Every state's signal fell in 2021,
  when every state's harvest fell. In 2020, the radar missed the rise in North and
  South Darfur and showed a small rise in Central Darfur, the one state whose harvest
  fell.
- **Within a year, ranks agree weakly:** rank correlation across the five states (how
  well the order of states by radar matches their order by FAO, from -1 to 1) is 0.3
  for the 2020 change and 0.7 for 2021. Five states are too few for these to mean much.

## Exploratory check, decided after seeing the first states: unsown land moves the same way

This was not pre-registered. In the same squares, the same season variation was
measured on WorldCover shrubland, grassland and bare ground, which get the same rain
but are not sown (each with its own 2019 median as threshold).

| State | Change into 2020: cropland, unsown | Change into 2021: cropland, unsown |
|---|---|---|
| North Darfur | -0.020, -0.036 | -0.201, -0.170 |
| West Darfur | +0.270, +0.257 | -0.312, -0.268 |
| South Darfur | -0.029, -0.046 | -0.149, -0.096 |
| Central Darfur | +0.022, +0.042 | -0.006, -0.033 |
| East Darfur | +0.081, +0.094 | -0.161, -0.126 |

Unsown land moved in the same direction as cropland in all 10 pairs, by nearly the
same amount [confirmed: `control_exploratory.json`]. So what this signal measures in
Darfur is something the whole land shares in a season, not whether fields were sown.

One hint is left: cropland fell further than unsown land in 2021 in four of five
states, and the cropland-minus-unsown difference points the way FAO's harvest moved in
8 of 10 pairs, including Central Darfur's 2020 fall, the one pair against the year
[unverified: exploratory, chosen after seeing the data, differences of 0.01 to 0.05
with no uncertainty estimate].

**Then measured, and it mostly does not survive.** Resampling the squares 2,000 times
(`scripts/did_noise.py`) gives a 90% interval for each difference: the range the
difference falls in when the squares are re-drawn at random. Only 3 of the 10 exclude
zero, and all three are 2021 falls (West, South and East Darfur), the year when
everything fell. Every 2020 difference sits inside its noise. So the hint is one more
year effect, not a field signal that tracks each state [confirmed: resampled
intervals; one rerun reproduced the scored numbers exactly].

| State | Into 2020 (FAO) | Difference, 90% interval | Into 2021 (FAO) | Difference, 90% interval |
|---|---|---|---|---|
| North Darfur | up | +0.025 (-0.015 to +0.066) | down | -0.038 (-0.083 to +0.007) |
| West Darfur | up | +0.013 (-0.009 to +0.036) | down | -0.043 (-0.072 to -0.013) |
| South Darfur | up | +0.017 (-0.004 to +0.038) | down | -0.053 (-0.078 to -0.027) |
| Central Darfur | down | -0.020 (-0.052 to +0.009) | down | +0.027 (-0.005 to +0.066) |
| East Darfur | up | -0.012 (-0.029 to +0.003) | down | -0.035 (-0.057 to -0.012) |

**Decision.** Season variation in VH is not a planted-area signal for Darfur's hand-sown
fields, with or without the unsown-land correction. It is not worth a further
pre-registration on older seasons: the effect is the size of the noise. A different
signal is needed (see the project roadmap).

## Is it the weather? A camera and three rain records (26 December 2026)

Until now the weather reading had no rain data behind it and no second instrument. The rule
for what would support it was written first, the same day, in
[`second_signals.py`](../../scripts/second_signals.py). The squares and years are the same.

| | Same direction, out of 10 changes |
|---|---|
| Greenness from a camera (Sentinel-2): fields with other land | 9 |
| Radar with rain, PERSIANN | 5 |
| Radar with rain, CMORPH | 7 |
| Radar with rain, CHIRPS | 2 |
| Radar with greenness, on fields | 6 |
| Greenness with FAO's harvest change | 9 |

- **The main result stands, now with a second instrument.** Seen by a camera, fields and the
  land around them also rise and fall together, in 9 of 10. So neither radar nor
  greenness, measured this way, shows planting apart from everything else that grows.
- **The weather reading is in doubt.** The rule needed rain to match the radar in 8 of 10
  for two of the three records. None reached 8. By the same rule, 5 or fewer in two of them
  puts the reading in doubt, and that is what came out. Total rain from May to October does
  not explain the radar signal. When the rain fell, or how wet the soil was, might. That was
  not tested.
- **The rain records themselves disagree.** Into 2021, CMORPH falls by 45% to 77% in all five
  states. CHIRPS rises in four of the five. So rain is hard to pin down here with any of them.
- **Greenness followed the harvest better than radar did** (9 of 10 against 7), and it got
  the one state right that went against the year, Central Darfur in 2020. This was not the
  question asked, and a rule that knows only the year also gets 9. It is a lead, not a finding.

Files: [second_signals.csv](second_signals.csv), [second_signals.json](second_signals.json),
and the names of the pictures read in
[second_signals_images.csv](second_signals_images.csv).

## The radar run made again (26 December 2026)

The whole test was run again from the public archives, land map included. Every figure in
`result.json` came out the same, digit for digit, and all 191 squares loaded. The result and
the names of the radar images it read are in [rerun_26dec/](rerun_26dec/).

## FAO's own reports disagree about Darfur in 2019

Found after scoring, while looking for older tables. FAO's 2020 mission report, the
source fixed in amendment 1, prints Darfur's 2019/20 harvested area. FAO's 2019 mission
report prints different 2019/20 figures, and its 2018/19 figures for the five Darfur
states are exactly the numbers the 2020 report gives as 2019/20, in both crops
[confirmed: both tables read twice, each checked against its own percentage columns].
The likeliest reading is that the 2020 report carried the 2018/19 Darfur figures
forward as the previous season [likely, not confirmed with FAO].

It does not change the scored directions: with the 2019 report's figures every state
moves the same way into 2020, so direction agreement stays 7 of 10. It does change the
within-year rank correlation for 2020, from 0.3 to -0.3. Both tables are in `data/`.
For anyone using these tables for Darfur: the survey figures for one season can differ
by more than a third between two FAO reports (Central Darfur 2019/20: 746 or 475
thousand hectares of sorghum and millet).

## Limits

- **"Unsown" is what the map says, not what anyone checked** (added 23 December 2026).
  The same map misses many small fields, as the next line says, so some of the land called
  unsown here may have been sown. That could make it move with the fields for a reason
  other than a shared season. FAO's report calls the 2020 rains "exceptionally abundant". The
  three rain records do not show that for Darfur: from May to October most states got less
  rain in 2020 than in 2019.
- Seven of ten is weak evidence by itself: ten coin flips give seven or more matches 17%
  of the time. Four of the ten (three misses and one match) rest on radar changes of 0.03
  or less.
- WorldCover 2020 is a single-year map and misses many small rain-fed fields in the
  Sahel; North Darfur reached only 31 squares in 3,000 draws.
- FAO reports harvested, not planted, area.
- The exploratory rerun lost one North Darfur square to a failed read (30 of 31) and
  reproduced the other four states exactly; the scored run used all squares. The
  runner now retries a failed square.
- Square locations and pixel values stay in the git-ignored `local/` folder. Only
  these state totals are published.
