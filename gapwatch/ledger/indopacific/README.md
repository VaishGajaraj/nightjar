# Free radar over the Indo-Pacific and US allies (19 December 2026)

This ledger asks how often Europe's free Sentinel-1 radar satellites photographed the
Pacific islands, US territories and US allies in Asia. Radar sees through cloud and at
night, so where it stops, the only free all-weather record stops too.

The world ledger used Natural Earth's coarse country outlines, which drop most Pacific
island states, so Palau, the Marshall Islands, Tuvalu, Guam and others were in no ledger
here. This one counts 44 Indo-Pacific and allied places with Natural Earth's detailed (10m)
outlines. They are US treaty allies, the three Compact of Free Association states (Pacific
nations with a special agreement with the US), the Pacific Islands Forum, US Pacific
territories, and the rest of East, Southeast and South Asia
(`../../data/indo_pacific_watchlist.csv`, each group with its source).

The method is the same as the other ledgers. For each place and quarter (three-month
period) from 2019 Q1 to 2026 Q3, it takes the share of the place's 0.25 degree squares
(about 28 km across) with fewer than three Sentinel-1 passes over their centre. Scenes come
from Microsoft Planetary Computer, read 26 December 2026. The shares below are weighted by
the land in each square (`area_share_below_minimum`), averaged over the quarters named.

## What it shows

**Five Pacific states got no free radar at all, in any quarter since 2019, or nearly so:**
the Marshall Islands (a Compact state that recognises Taiwan), Tuvalu (recognises Taiwan),
Nauru, Niue and the Cook Islands. The archive holds no Sentinel-1 scene over them in 30 to
31 of 31 quarters. [confirmed for this archive] This is not an effect of small islands and
big squares. A search of wide boxes around each country, in every imaging mode, found the
same: no picture of Nauru or Niue at all, and none that shows Tuvalu's islands. The
Marshall Islands got one pass, in early 2024, over about a third of the land. In the last
quarter of 2026, after this ledger ends, the first few scenes near Tuvalu and the Cook
Islands appeared, but each covered 2% of the land or less. (Checked 23 December 2026.)

**Guam, the Northern Mariana Islands, Micronesia and the Solomon Islands went dark when Sentinel-1B
failed.** [confirmed for this archive] It was not every US territory or Compact state. American Samoa stayed at 27%.
Palau went the other way: it got its first regular pictures in late 2022, while only one satellite was flying.
And Guam was mostly dark before, with both satellites up: it had enough pictures in only 3 of the 12 quarters
of 2019 to 2021. (Corrected 26 December 2026: this line said "US territories and Compact states went dark".)

| Place | Group | 2019 to 2021 | 2022 to 2024 | 2025 Q3 to 2026 Q3 |
|---|---|---|---|---|
| Guam | US territory | 75% | 100% (no scene in 11 of 12 quarters) | 0% |
| Micronesia | Compact state | 33% | 100% (no scene in any quarter) | 35% |
| Northern Mariana Islands | US territory | 9% | 69% | 1% |
| Palau | Compact state | 100% (no scene in 11 of 12 quarters) | 30% | 25% |
| Solomon Islands | Pacific Islands Forum | 0% | 97% | 0% |
| Kiribati | Pacific Islands Forum | 96% | 100% | 58% |

**Away from the small islands, the 2022 to 2024 gap fell on North Korea (47%), Mongolia (75%), Australia
(37%) and China (12%),** and the averages for the treaty allies stayed low: Japan 1%, South Korea 7%,
the Philippines and New Zealand under 1%. Taiwan, Vietnam, Thailand and the rest of
Southeast Asia stayed fully covered. All were back near 0% by 2025 Q3.
[confirmed for this archive]

**A small national share can hide a place that matters.** South Korea's 7% is an average. It was 31% at the
end of 2023. And Japan's 1% hides Okinawa: Naha, its main city, got 5 passes in the three years 2022 to 2024, against 27
in 2021 alone. Tokyo and Seoul kept regular coverage. [confirmed in two archives for Naha; Tokyo, Seoul and South Korea for
this archive] (Added 26 December 2026.)
Until 27 December this file said the gap "barely touched" the allies. The averages were right, but that
wording hid Okinawa.

## The quarterly watch

`gapwatch/scripts/watch.py` reruns this list and the sea zones for the last two years. It
lists any place whose latest finished quarter crossed the dark line or moved 15 points. The
`coverage watch` workflow runs it on the 5th of January, April, July and October and puts
the list in the run's summary. First run, 19 December 2026 (2026 Q3 against 2026 Q2): the
Luzon Strait went dark (16% to 28% of its sea squares below three passes). Palau (90% to
30%) and Palau's waters (44% to 25%) got lighter. Nothing else crossed.
[confirmed for this archive]

## Checked

`tools/reproduce.py --only indo-pacific-pacific-states` reran Guam, the Marshall Islands,
Micronesia and Palau from the live archive on 19 December 2026 and matched. The Solomon
Islands, North Korea and Mongolia rows of the coarse world ledger reproduce too
(`world-asia-pacific` check). The Solomon Islands read 100% dark at the coarse outlines and
97% at the detailed ones. So the earlier note that its result was a small-island artefact
(an error caused by the method) was wrong (`../../docs/critique.md`, entry 17): the country
was dark.

## What it does not show

- **Mostly one archive.** NASA's copy (ASF, the Alaska Satellite Facility) cannot be reached from
  the machine this ran on. GitHub's machines can reach it, and there single towns were checked in every imaging mode
  (24 and 26 December 2026, `../second_archive/places.csv`). Majuro, Funafuti, Alofi and Avarua, the main towns of the Marshall
  Islands, Tuvalu, Niue and the Cook Islands, got no pass at all from 2019 to 26 December 2026. Nauru was not checked. Palikir, in
  Micronesia, went from 30, 30 and 33 passes a year to none in 2022, 2023 and 2024. Capitol Hill, in
  the Northern Marianas, went from 29 in 2021 to 0, 0 and 1. Suva, in Fiji, is the control: 86 to 94 every year.
  [confirmed in two archives for these towns] Guam has not been checked there.
- **Not every radar.** NISAR (a NASA and Indian radar satellite, from mid-2026), Japan's
  and other national radars and commercial radar are not counted. Free camera pictures are
  not counted here (`../blind/` does that for the crisis list).
- **Tiny places sit on few squares.** Nauru and Niue are two squares each, Guam four, so
  their shares move in big steps. The pass counts say the same thing without the grid.
- **Why** these places were left out of the plan is not shown here. The European Space
  Agency's standing policy serves places outside the priorities of Copernicus (the EU's
  Earth-watching programme) "on a best effort basis" (`../../../access_ledger/`, row 18a).

## Rerun

```
gapwatch ledger --watchlist gapwatch/data/indo_pacific_watchlist.csv --from-year 2019 --outlines 10m \
    --local gapwatch/local --out gapwatch/local/ip
```

About 25 minutes in six parts run at once. China and Australia take longest. To split it, add `--shard 1/6`, `2/6` and so
on, each with its own `--out` folder. To join the parts, copy every part's `areas/` files into one `areas/` folder inside the final `--out`
folder and run the command above once more. It finds every place saved, searches nothing, and writes the tables in a second.

**Run again in full on 26 December 2026.** The first version (19 December) didn't record how its parts were joined, so all 44 places were
searched again and joined as above. All 1,364 rows have the same squares, shares and typical number of passes as before, and `spells.csv` is
identical. One column was wrong: `passes`, the number of separate passes over a place, was too high in 314 rows for 13 places, because it also counted
passes that only touched the neighbours. In 21 rows the list of satellites was wrong for the same reason. The code was fixed on 23 December, and
the new table is the one saved here. No share or finding used that column.
