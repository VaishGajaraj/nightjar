# How long after an event did the first free image exist? (19 December 2026)

When something happens on the ground, how many days pass before a free satellite takes a
picture of that spot? This folder measures that wait for conflict events, for Europe's
free radar (Sentinel-1, which sees through cloud and at night) and free camera
(Sentinel-2, which needs clear sky). A long wait means there was no free picture to check
what happened.

The tests were written down before any data was matched
(`../../docs/preregistration_latency.md`, commit a297e26, made before any event was matched
to any scene), so the results could not shape the questions. Built with
`gapwatch/scripts/latency.py` and `gapwatch.latency`.

The events come from the Uppsala Conflict Data Program (UCDP), a public record of conflict
events (its Georeferenced Event Dataset, GED, version 26.1). The count takes every
single-day event placed at the exact spot or within 25 km, in Sudan, Ukraine, Myanmar and
the Philippines from 2019 to 2025. For each one it counts the days from the event to the
first Sentinel-1 radar scene, and to the first Sentinel-2 scene with 30% cloud or less,
whose outline holds the event's point, on or after its day. Scenes come from Microsoft
Planetary Computer, read 19 December 2026. An event with no image within 120 days counts
as 121 days. Tables: `latency.csv` (per country, year and sensor) and `tests.json` (the
tests written down in advance).

## What it shows

**From 2022 to 2025, more than half of Sudan's recorded single-day events (53% of 1,411)
had no free radar image of their place within 120 days; in 2024 it was 88%. In Ukraine the
median wait was 2 days.** [confirmed for this archive and these events]

The median is the middle value: half the events waited less, half waited more.

- H1 (first test) passed: Sudan's median radar wait (121 days, the cap) is 60 times
  Ukraine's (2 days), interval (the likely range) 60.5 to 60.5. The ratio is a floor (the true figure can
  only be higher), because Sudan's median sits at the cap.
- H2 (second test) passed: free camera pictures did not have this gap. Sudan's median wait
  for a cloud-free Sentinel-2 image was 2 days, a third of Ukraine's 6 (interval 0.33 to
  0.5).
- The control expectation failed: before the gap, in 2019 to 2021, Sudan already waited 6
  days for radar against Ukraine's 1 (ratio 6, interval 5 to 7). So radar was always
  thinner over Sudan. The 2022 to 2024 loss turned a slow record into an absent one.
- By year, Sudan's median radar wait was 6 days in 2019 to 2021, the 121-day cap in 2022,
  2023 and 2024, and 9 days in 2025.

Counted again on 26 December 2026 with new code (`tools/recount.py wait`, table
`recount.csv`): 53% of 1,422 Sudan events with no radar image, 88% in 2024, a median of 2 days
for a cloud-free photo in Sudan and 2 days for radar in Ukraine. It is the same archive, so it
checks our counting, not Microsoft's copy.

**Myanmar (exploratory, not tested) never had the gap.** Its median radar wait was 2 to 5
days in every year from 2019 to 2025, and its cloud-free camera wait 4 to 6 days, with up
to 9% of 2025's events getting no clear image within 120 days.
[confirmed for this archive]

**The Philippines (exploratory, added 19 December 2026) shows the opposite pattern to Sudan:
radar is the reliable free sensor and optical the slow one.** The median radar wait was 2
to 4.5 days in every year from 2019 to 2025. The median wait for a cloud-free Sentinel-2
image was 8 to 37 days, with 12% of 2022's events getting none within 120 days.
[confirmed for this archive]

## What it does not show

- **Recorded events only.** UCDP records what reached its sources. Places nobody reported
  from are missing, which tends to undercount the gap.
- **One archive.** NASA's copy (ASF, the Alaska Satellite Facility) cannot be reached here.
  On land the two agreed in 1,115 of 1,116 crisis country-quarters.
- **Free sensors only.** Commercial pictures were available to those who could pay or were
  given them. That is the point of the comparison, not a flaw.
- **An outline holding the point is not a usable image of the event.** Cloud is judged by
  the whole scene's cloud cover, not at the point. Radar may not show the damage at all
  (`../../../sudan_radar/`).
- **Coarse outlines** (Natural Earth 110m, simplified country borders) decide which events
  count. Events on coasts and small islands fall outside them: Sudan keeps 1,543 of 1,556
  events, Ukraine 21,476 of 22,053 and Myanmar 2,597 of 2,636, but the Philippines only 428
  of 540. Counted with every event, the radar results hold: 53% of Sudan's 1,422 events from
  2022 to 2025 had no image, and the Philippines' median wait was 2 to 5 days a year
  (`../../VALIDATION.md`, 23 December 2026).
- **Each event counts once, so busy places count often.** Sudan's 1,422 events sit at 244
  places. Giving each place equal weight, instead of each event, gives 52% with no image.

## Rerun

```
python gapwatch/scripts/latency.py --events local/ucdp/GEDEvent_v26_1.csv --areas SDN,UKR,MMR,PHL \
    --from-year 2019 --to-year 2025 --local gapwatch/local --out gapwatch/local/latency
```

Download `ged261-csv.zip` from ucdp.uu.se into the local folder first. Scene lists are
saved per country, sensor and year. The camera lists take about eight minutes a
country-year the first time.

Run again whole on 26 December 2026, for all four countries, with every picture searched
fresh. `latency.csv` came out the same, byte for byte. In `tests.json` only the time of the run
differs.
