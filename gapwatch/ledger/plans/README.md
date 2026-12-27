# Reading ESA's radar plans ahead of time (17 December 2026)

The European Space Agency (ESA) publishes, a few weeks ahead, where each of its free
Sentinel-1 radar satellites plans to take pictures. If we can read those plans, we can
see a coverage gap coming instead of finding it years later. This folder checks whether the
plans match what was later imaged, and reads the plan for the coming weeks.

For each Sentinel-1 satellite, ESA publishes a rolling series of acquisition plans. These
are KML files (a common map file format) that list every planned "datatake" (one planned
stretch of imaging) for about the next three weeks, with its mode, time, orbit and ground
outline. `gapwatch plan` reads them and counts planned passes per country on the same grid
and with the same rule as the ledgers, so a planned window and an imaged one compare like
for like. With `--check` it also searches the archive (Microsoft Planetary Computer) for
the same window.

The plan files stay in the `local/` folder, which git ignores. Only per-country counts are
here.

## Does the plan say what the archive later shows? (November 2026)

**In 50 countries, the share of land the plan left without a pass in November 2026 was
within 2.2 points of what the archive later held, and within 0.5 points in 49 of them.**
[confirmed for this archive and these 50 countries]

- The one larger gap is North Korea: the plan left 26% of its land without a pass, and the
  archive shows 24%.
- The median country (the one in the middle) got the same number of passes as planned.
  The range runs from 11% fewer to 28% more (Colombia 61 planned, 78 imaged).
- Every scene in the archive came from Sentinel-1C or Sentinel-1D. The plans page lists no
  Sentinel-1A plan after 30 June 2026, and the archive held no Sentinel-1A scene over these
  50 countries in November. [confirmed for these two sources; why is unverified]

Table: `check_2026_11.csv` (per country: grid squares, share with no pass in the plan and
in the archive, passes in each).

## The coming weeks (17 December 2026 to 3 January 2027)

**The plans published so far leave about 1.2% of the world's land outside Antarctica
without a pass in these 18 days.** [likely: a forecast, read from ESA's plans]
Tested below, and already wrong for North Korea and China.

North Korea stands out at 19% of its land with no planned pass. China (6%), Colombia (6%)
and Panama (6%) are next. Sudan, Chad, South Sudan, Ukraine and the other crisis countries
the ledgers follow are fully planned. Table: `forecast_2026-12-17_2027-01-03.csv`. Two or three small places are in
it twice, under two codes (SSD and SDS, for example), so do not add its rows up; the code no
longer does this.

**Plans move (checked 23 December 2026).** Counting ESA's files again with separate code gave
the same November result, and the 15 and 16 December files give the table above exactly for the five countries
compared (North Korea, China, Colombia, Panama, Argentina). But
Sentinel-1D's next file, published on 17 December, added passes. With it, North Korea drops
from 19% to 9% of its land without a planned pass and China from 6% to 2%; Colombia stays at
6%. So read a forecast as "as planned on that day". [confirmed]

## The forecast tested after nine days: wrong for North Korea and China (26 December 2026)

Nine of the 18 days are over (17 to 25 December), so the forecast can be checked against the pictures that
were taken. The same two plan files gave the same forecast in all 176 countries. Then every scene of those nine days
in the live archive was laid over it (`scripts/forecast_test.py`, `forecast_test_2026-12-25.csv`).

**For North Korea and China the forecast failed.** It said 51 of North Korea's 271 squares would get no
pass by 3 January. After nine days, 27 of the 51 already had one. In China it was 624 of 1,009.
[confirmed for this archive]

- **Elsewhere it has mostly held so far.** In Colombia 4 of the 103 squares have been seen, in Panama 1 of 9. Worldwide,
  31% of the squares it called empty already have a pass, and 6 in 10 of those are in China.
- **Why it failed.** ESA published a new plan for Sentinel-1D on 17 December, the day the window opened, with more
  passes over both countries. A forecast from a plan is only good until the next plan.
- **Plans also promise pictures that never come.** On 18 December, 29 of Sentinel-1D's 86 planned stretches have no
  picture in the archive. By 25 December, 13% of India's squares and 17% of Burkina Faso's had missed a pass they were due and
  had no other. We don't know why. They may still be seen before 3 January. [confirmed for this archive; the reason is
  unverified]

So this method can say what ESA meant to do. It has not shown that it can warn of a gap in a country whose plan is still
changing. The last nine days are not tested yet.

## What a plan cannot tell you

The plans page also still lists one older plan: Sentinel-1B, 14 January to 3 February
2022, with 1,673 datatakes. But Sentinel-1B had stopped imaging on 23 December 2021, and
the world ledger holds no Sentinel-1B scene anywhere in the first quarter of 2022. So a
plan says what ESA means to image, not what a failing satellite will deliver. The 2022 to
2025 gap began as exactly that kind of failure. [confirmed: the plan and the ledger]

## Was the long gap planned? Yes, in the one window we could test (26 December 2026)

Everything else in this repository counts pictures that were **taken**. A plan file says what the satellite was
**told to take**. So the plans are a separate check, and they can tell a real gap from pictures lost in an archive.

ESA's plans page keeps Sentinel-1A plans only from February 2026 on. For older ones it points to an archive that goes back to
April 2015, on another site (sentiwiki.copernicus.eu) that this machine isn't allowed to open. ESA's own site still serves one Sentinel-1A
plan from inside the gap, 27 January to 16 February 2023, which a web search listed. The plans page also still links
the last plan of Sentinel-1B, 14 January to 3 February 2022. That satellite never carried it out. We set 19 whole days of each
beside the pictures (`scripts/plan_check.py`, `past_plans.csv`). What would count as agreement was written in the
script before counting, on the same day.

**The gap was in the plan.** In that window of 2023, ESA's plan left 24% of the world's land outside Antarctica without a pass. The
archive shows no picture of 24%. They are the same places: 97% of the land with no picture had no pass planned.
[confirmed for these 19 days]

| Place | No pass planned | No picture taken |
|---|---|---|
| Sudan | 84% | 84% |
| Libya | 74% | 74% |
| Russia | 66% | 66% |
| Chad | 48% | 48% |
| South Sudan | 27% | 27% |
| North Korea | 22% | 23% |
| China | 14% | 14% |
| Ukraine | 0% | 0% |
| Paracel Islands area | 100% | 100% |
| Solomon Islands waters | 99% | 100% |
| Guam and Northern Marianas waters | 90% | 87% |
| Spratly Islands area | 80% | 81% |
| South China Sea | 55% | 55% |
| North Sea | 0% | 0% |

One of the 27 places was more than 5 points apart. In the Yellow Sea the plan left out 38% and the archive 29%, so some pictures were
taken that were not in this plan. A later plan may have added them.

**The failed satellite had been due to look at almost all of the missing land.** In late January 2022, 97% of the
land that Sentinel-1A did not photograph was on Sentinel-1B's last plan. This backs up the count in `../world/`, which
found 92% in another way. [confirmed for these 19 days]

**At sea it is different.** Under 1% of the empty part of the South China Sea was on Sentinel-1B's plan, and none of the Spratly or
Paracel boxes' empty part. So neither satellite was told to look there, and the failure did not cause that hole. Around the Solomon Islands,
43% of the empty sea was on its plan. Around Guam it was 23%. [confirmed for these 19 days]

**North Korea was looked at less often, by plan.** A Sentinel-1 satellite flies the same track again every 12 days.
Of the land in North Korea due a pass in the first week of the 2023 window, only 17% was due that track again 12 days later. For the world it was
98%, and for South Korea 88%. In the same weeks of 2026, the same satellite's plan repeated all of North Korea's passes. So the pictures
are not missing from the archive. ESA's plan skipped turns over about half of the country. This test was added after we saw the
first result. [confirmed for these two windows] We have found no document that says why.

What this can't show:
- One 19-day window is not three years. The change in 2022 and the return in 2024 can't be read from plans here.
  The older files on ESA's other site would settle it.
- The 2023 file is the plan as it stood on 27 January. Later files may have changed it.
- Plan and archive both come from ESA. The plan is a separate record, not a separate witness.

**What ESA wrote.** We read 18 of its status reports from January 2022 to 2023. The nine from 11 January to 27 June 2022 all say
that ESA was changing Sentinel-1A's plan "to some extent, to fill some gaps" left by 1B. From late April they add that 1A was "already operated
close to its maximum capacity". The next one we could read, for 5 to 29 August 2022, no longer says it, and neither do
the eight after it. None names a country that lost or gained regular coverage. Reports 409 and 410, for July, could not be opened.

## How to rerun

```
gapwatch plan --plans local/plans --from 2026-12-17 --to 2027-01-03 --local local --out local/plans/fc
python gapwatch/scripts/plan_check.py ...   # the full command is at the top of the script
python gapwatch/scripts/forecast_test.py --plans local/plans_17dec --from 2026-12-17 --to 2027-01-03 \
    --until 2026-12-25 --outlines local/ne_110m_admin_0_countries.geojson --out forecast_test.csv
gapwatch plan --plans local/plans --from 2026-11-01 --to 2026-11-30 --check --areas SDN,TCD,PRK --local local --out local/plans/check
```

The forecast came from two plan files: Sentinel-1C's of 16 December and Sentinel-1D's of 15 December. The
plan files come from ESA's Sentinel-1 acquisition plans page on
sentinels.copernicus.eu. Save them as `.kml` in `local/plans`. Where a satellite's newest
plan ends before the window does, or no file covers part of the window, `meta.json` says so
(`window_not_covered_by_plans`).
