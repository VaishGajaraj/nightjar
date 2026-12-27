# Free radar over the sea: the Western Pacific and the South China Sea (19 December 2026)

Radar satellites can spot ships at sea, day or night, through cloud. Global Fishing Watch,
the main open source of radar ship detections, finds vessels in pictures from Europe's
free Sentinel-1 radar and publishes the outline of each picture it searched. So a patch of
sea the satellite skipped is a patch where no open radar ship detection was possible. This
ledger counts where those skipped patches are.

The land ledgers count how much of each country Sentinel-1 looked at each quarter
(three-month period). This one does the same at sea. For seventeen sea zones and every
quarter from 2019 Q1 to 2026 Q3, it counts the share of 0.25 degree sea squares (about 28
km across) with fewer than three Sentinel-1 passes over their centre.

Built with `gapwatch/scripts/sea_ledger.py` from the zones in `../../data/sea_zones.csv`.
The zones are rough boxes drawn on whole degrees, with land cut out using Natural Earth's
detailed (10m) outlines. They are study areas, not legal boundaries. One archive: Microsoft
Planetary Computer's `sentinel-1-grd` collection, read on 19 December 2026. Counts per zone
and quarter only.

## What it shows

**Much of the South China Sea is outside free radar's regular view, and has been since
before the 2022 satellite loss.** About half of its sea squares had fewer than three
passes in a quarter in every period: 53% on average in 2019 to 2021, 52% in 2022 to 2024
and 50% from 2025 Q3 to 2026 Q3. Around the Spratly Islands it was 79%, 79% and 78% in those
periods, and around the Paracels 98%, 100% and 99%. One quarter was lighter in both: the end of 2020
(71% and 76%). [confirmed for this archive]

**The North Sea, the control, was never dark in any quarter.** [confirmed for this archive]
(A control is a comparison area expected to be well covered.)

**When Sentinel-1B failed, the waters around the Solomon Islands lost the most, from 54% to
99%; around Guam, already 73%, it reached 90%.** [confirmed for this archive] Counting the
five zones added later, the Korea Strait (4% to 41%), the Sea of Japan (19% to 52%) and the
East China Sea (46% to 66%) rose more than Guam's waters. (Corrected 19 December 2026: this
line said Guam and the Solomon Islands lost the most.)

| Zone | 2019 to 2021 | 2022 to 2024 | 2025 Q3 to 2026 Q3 |
|---|---|---|---|
| Solomon Islands waters | 54% | 99% | 53% |
| Guam and Northern Marianas waters | 73% | 90% | 64% |
| East China Sea | 46% | 66% | 37% |
| Sea of Japan | 19% | 52% | 20% |
| Yellow Sea | 21% | 27% | 11% |
| Taiwan Strait | 25% | 25% | 21% |
| Palau waters | 100% | 84% | 20% |
| Luzon Strait | 52% | 28% | 19% |

Each cell is the average share of sea squares below three passes a quarter. [confirmed for this archive]

**Five more zones (added 19 December 2026, same run settings).** The Strait of Malacca and
the Sulu and Celebes Seas were never dark (0% in every period). The Andaman Sea stayed at
about 30% throughout (32%, 32%, 28%). The Korea Strait went from 4% to 41% in 2022 to 2024
and back to 6%. The water east of Taiwan was the darkest of the five: 61%, 70% and 36%.
[confirmed for this archive]

## What it does not show

- **Not where ships were.** It counts where the satellite looked, nothing about vessels.
- **Not every free radar.** Sentinel-1 also takes small open-ocean "wave mode" snapshots,
  which are not in this collection. NISAR (a NASA and Indian radar satellite, from
  mid-2026) and commercial radar are not counted. Japan's own radar satellites are not
  counted either.
- **One archive.** NASA's copy (ASF, the Alaska Satellite Facility) cannot be reached from
  the machine this ran on. The two archives agreed in 1,115 of 1,116 crisis
  country-quarters on land (`../README.md`), but sea zones have not been compared. Labels
  say "for this archive" for that reason. One place in the Paracels has been checked in NASA's copy, in every
  imaging mode: Antelope Reef got 5 passes in all from 2015 to 24 December 2026 (`../second_archive/places.csv`).
  [confirmed for that one place]
- **Coast squares count too.** A square is in a zone if it holds any sea, even when its
  centre is on land, and coasts are covered better. Counting only squares whose centre is at
  sea makes the zones a little darker: 54% to 57% of the South China Sea instead of 51% to
  54% in four quarters checked (`../../VALIDATION.md`, 23 December 2026).
- **Zone boxes are rough.** A zone is a box of whole degrees, so the shares depend on where
  the box is drawn. Open-ocean corners of a box pull its share up. The North Sea control
  is drawn the same way.
- **The `passes` column counts scenes that touch the zone's sea** (since the 19 December
  rerun; before, every scene the box search returned). A scene can touch the sea without
  covering any square's centre, so the Paracel zone shows a few passes in quarters where
  every square had none. Read `share_below_minimum` and `share_with_none` for coverage.
  The rerun left every share unchanged.

## Who else does this

Global Fishing Watch publishes the picture outlines behind its detections
(globalfishingwatch.org, May 2024 data release). We found no published per-zone,
per-quarter count of where those outlines are missing [likely]. The Asia Maritime
Transparency Initiative of CSIS (the Center for Strategic and International Studies)
documents the outposts themselves with commercial pictures, which is a different
question.

## Rerun

```
python gapwatch/scripts/sea_ledger.py --zones gapwatch/data/sea_zones.csv --from-year 2019 \
    --local gapwatch/local --out gapwatch/local/sea
```

About 30 minutes for the seventeen zones. Add a zone by adding a row to the CSV.

## A second method: what the satellites were told to do (26 December 2026)

The counts above come from pictures that were taken. ESA also publishes what it tells each satellite to take. For 28 January to
15 February 2023, Sentinel-1A's plan left 55% of the South China Sea without a pass, 80% of the Spratly box, all of the Paracel box and none of
the North Sea. The archive has no picture of 55%, 81%, 100% and 0%. So the hole was planned. [confirmed for these 19 days]

The last plan of Sentinel-1B, for January 2022, left 94% of the South China Sea out too. So this hole did not come from its failure.
Around the Solomon Islands 1B had been due to cover 43% of the sea, and 1A covered under 1%. That fits the jump from 54% to 99% above.
Table and limits: `../plans/`.
