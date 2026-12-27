# Pacific tuna: what the public can and can't see (27 December 2026)

About half of the world's main tuna catch comes from the western and central Pacific. An outsider has two
free ways to watch the boats there. One is AIS, a radio signal that a ship sends to say where it is. The
other is Europe's Sentinel-1 satellites, whose radar can spot a ship that isn't sending. This folder counts
how much each one saw.

The box is 130 degrees east to 150 degrees west, 20 south to 20 north. We call it the tuna belt.

## What it shows

**1. The big net boats have gone quiet.** A purse seiner is a large boat that circles a school with a net.
These boats take most of the catch. In 2018 the public could follow 69 days at sea for every hundred fishing days
that the fleets reported. By 2024 it was 18. [confirmed in one tracking source]

| Year | Tracked days at sea | Reported fishing days | Tracked per 100 reported |
|---|---|---|---|
| 2017 | 36,570 | 55,829 | 66 |
| 2018 | 34,151 | 49,182 | 69 |
| 2019 | 32,778 | 48,663 | 67 |
| 2020 | 29,628 | 60,470 | 49 |
| 2021 | 21,335 | 60,465 | 35 |
| 2022 | 14,688 | 56,842 | 26 |
| 2023 | 11,723 | 53,455 | 22 |
| 2024 | 10,034 | 55,138 | 18 |

It isn't that there was less fishing. Reported fishing days rose 12% from 2018 to 2024. And it isn't that
satellites stopped hearing trackers there:

- **The same boats:** we followed the 110 net boats heard in the belt in both 2018 and 2024. The middle one was
  heard for 60% fewer hours.
- **Other boats in the same water:** we did the same for 795 longliners, which fish with long lines of hooks. The
  middle one was heard for only 6% fewer hours.
- **Near land:** tracked days within 24 nautical miles of land fell 18%. Farther out they fell 71%.
- **Net boats elsewhere:** in the eastern Pacific, tracked days of the same kind of boat rose 9%. But in the Atlantic they
  fell 39%, so the change isn't only in the belt.
- **Other labels:** net boats weren't just filed under another name. They lost 26,368 tracked days in the box. Every
  label except net boats and longliners gained 10,613 together (`labels.csv`). So even if all of that were net boats,
  it would explain at most 40% of the fall.
- **Better hearing:** Global Fishing Watch says it added a new source of tracker signals in 2022, which should raise
  counts, not lower them.

By flag, among fleets with at least 10 boats to follow, the middle boat's hours fell 83% for Japan, 71% for Micronesia, 70% for Taiwan, 52%
for South Korea, 38% for the US and 18% for China. Each is only 10 to 16 boats.

The first two checks, and the one on reported days, had pass marks written down before we opened the
boat-by-boat file. All three passed. The others were added afterwards.

**2. Free radar can't fill the gap.** In 2024, 93% of the tuna fishing hours that could be tracked happened in
places where Sentinel-1 took no picture all year. [confirmed in two archives]

| Year | Fishing hours where no picture was taken all year |
|---|---|
| 2018 | 79% |
| 2019 | 83% |
| 2020 | 84% |
| 2021 | 84% |
| 2022 | 92% |
| 2023 | 88% |
| 2024 | 93% |

NASA's copy of the archive, searched on GitHub's machines in every mode, gives 91.8% for 2022 and 92.9% for
2024 (`nasa/`). The catch that fleets reported gives a third check that doesn't use trackers at all. In 2024, 66% of
the tuna came from 5 degree squares where no part of the sea was pictured. Spread evenly over each square's
sea, it is 84% (`catch.csv`).

The belt was the darkest of four tropical tuna oceans in both years checked. The Atlantic was 72% dark in 2022
and 64% in 2024, the Indian Ocean 81% and 72%, and the eastern Pacific 92% and 91%. In 2022 the eastern Pacific was less
than one point behind.

**3. When a tracker went off, radar was almost never looking.** A 2022 study by Welch and others lists 55,368 times in 2017 to
2019 when a fishing boat had probably switched its tracker off. 9,746 of them, 18%, began in the belt. A radar
picture taken during the gap covered the boat's likely path 2.2% of the time, against 18% off West Africa. In 91% of cases the
spot where the boat vanished wasn't pictured once that year. [one archive]

The Northwest Pacific was worse: 0.1% and 99%.

**4. Chinese boats weren't the outlier.** For each 1,000 hours of tracking in 2017 to 2019, China's longliners had 0.64
switch-offs and US longliners 0.63. Among net boats, South Korea had 5.7, the Philippines 4.6, China 2.6, Taiwan
1.8, the US 1.0 and Japan 0.1. [one source] These are small fleets: 28 South Korean and 15 Chinese net boats had one.

## What it does not show

- **Not that anyone broke the law.** Boats turn trackers off to hide good fishing spots from rivals, or for safety. The
  rules on AIS differ by country. Governments follow licensed boats with a separate tracking system, called VMS, and
  net boats must carry an observer. The public can't see either. So "quiet" means quiet to us, not to them.
- **Not why the net boats went quiet.** The fall starts in 2020 and goes on every year. We don't know the reason.
- **One tracking source.** Both tracker counts come from Global Fishing Watch. It calls its 2024 figures provisional. A
  change in how it sorts or hears boats could explain part of the fall. The longliners and the boats near land argue
  against that being most of it. But its count of net boats' days in the Indian Ocean was eight times as high in 2024 as in 2018, which
  shows how far such counts can move.
- **Not that we saw it first.** A 2026 paper in npj Ocean Sustainability, "Spatio-temporal variation of AIS data
  abnormally for tuna fishing fleets in the Pacific Ocean", covers close ground. Its site was down when we tried
  to read it on 27 December 2026.
- **Reported fishing days have their own fault.** Fisheries adviser Francisco Blaha notes that some boats now log searching days as travel
  days. That would make the reported count too low in recent years, so the true ratio would be lower still.
- **A tracked day is not a fishing day.** We divide tracked hours by 24, and a boat at sea may be travelling. So read
  the ratio as a trend and not as the exact share of fishing seen.
- **Some boats never had trackers.** Many Indonesian and Philippine boats don't, which pulls the ratio down in
  every year. Between 140 and 180 east, where there are few of them, it fell from 81 to 20.
- **Radar is expected to skip open ocean.** The study behind Global Fishing Watch's radar map says so. What we haven't found
  published is how much tuna fishing that leaves out.
- **Not every radar.** NISAR, Canada's and Japan's radar satellites and private ones aren't counted. The Pacific's fisheries
  agency uses some of them. Sentinel-1's small "wave mode" snapshots aren't counted either.
- **Whose waters** is the nearest land within 200 nautical miles, not a legal boundary.
- **The switch-offs are a computer's judgement.** The study put its precision at 86%. They cover 2017 to 2019 and only places more
  than 50 nautical miles from land.

## Files

| File | What it holds |
|---|---|
| `trackers.csv` | Tracked and reported days by year, for the belt and for bands of longitude |
| `same_boats.csv` | Tracked hours of the same boats in 2018 and 2024 |
| `labels.csv` | Tracked days in the belt under every boat label |
| `oceans.csv` | Net boats' tracked days in other tropical waters |
| `effort.csv` | Fishing hours where radar took no picture, by year, gear, flag and waters |
| `catch.csv` | The same question for reported catch |
| `nasa/` | `effort.csv` and `catch.csv` counted from NASA's archive |
| `atlantic/`, `indian/`, `eastern_pacific/` | `effort.csv` for the other oceans |
| `switchoffs.csv`, `switchoff_rates.csv` | Switch-offs against radar pictures, and by flag |

## Rerun

```
python gapwatch/scripts/fishing_dark.py --box 130,-20,210,20 --years 2018,2019,2020,2021,2022,2023,2024 \
    --commission WCPFC --local gapwatch/local --out gapwatch/ledger/fishing
python gapwatch/scripts/quiet_trackers.py --box 130,-20,210,20 --years 2017,2018,2019,2020,2021,2022,2023,2024 \
    --same-boats 2018,2024 --commission WCPFC --local gapwatch/local --out gapwatch/ledger/fishing
python gapwatch/scripts/switchoff_looks.py --regions gapwatch/data/fishing_regions.csv --belt "Pacific tuna belt" \
    --local gapwatch/local --out gapwatch/ledger/fishing
```

The first run downloads about 2.5 GB. After that each takes a few minutes. Any box works, so other seas can be
counted the same way. For the other oceans the boxes were `290,-45,380,30`, `30,-45,115,30` and `210,-45,285,30` with
years 2022 and 2024. For NASA's copy, run the `fishing` job of the `gapwatch` workflow.

Global Fishing Watch's data is for non-commercial use (CC BY-NC 4.0).
