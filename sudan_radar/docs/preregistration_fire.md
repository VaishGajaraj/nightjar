# Pre-registration: did the fire satellites flag the burned villages?

Written 17 December 2026 (UTC), before any fire data for the study sites has been read.
Same rules as `preregistration.md`: settings are fixed here, any later change is a
dated amendment below, and a null result is reported like any other.

## Question

Investigators use satellite active-fire flags (NASA FIRMS, built on VIIRS) to date and
corroborate village burnings in Sudan. CIR's Sudan Witness methodology reports both a
false flag and a confirmed burning with no flag, but gives no miss rate [confirmed,
https://www.info-res.org/_files/ugd/186c16_a52e61646b374537ae16f45d05121cc6.pdf]. This test measures one: of the villages Yale
HRL confirmed burned, how many carried any VIIRS fire flag nearby during their window,
and how many times was the ground there seen clear at all.

## Data

- NOAA Enterprise Active Fire, VIIRS I-band, version v1r2 (`VIIRS_EFIRE_VIIRSI_EDR`),
  from S-NPP and NOAA-20, NOAA's public AWS buckets `noaa-nesdis-snpp-pds` and
  `noaa-nesdis-n20-pds`. Day and night overpasses both count.
- Pixel positions from the matching terrain-corrected geolocation granule
  (`VIIRS-IMG-GEO-TC`, the file the fire granule names as its source).
- `fire_mask` classes, from the product's own legend: 0 not processed, 1 bowtie,
  2 glint, 3 water, 4 cloud, 5 clear land, 6 unclassified fire, 7 low, 8 nominal and
  9 high confidence fire.

## Sites and windows

- **Burned:** the 41 North Darfur communities in `data/events_yale_hrl_2024.csv`,
  each over its own window, and separately the 14 Kutum communities in
  `data/events_yale_hrl_kutum_oct2024.csv` (2 to 12 October 2024). Footprints are the
  private 200 m discs in `local/aois.geojson`, read only through `load_local_aois`.
- A window starts on the later of the source's start date and the first day this
  product is in both buckets, and ends on the source's end date, in UTC days.
- **Shifted discs (background):** each footprint moved 5 km north, south, east and
  west, same window. They say how often a fire flag turns up nearby anyway.
  They are not clean controls: they may fall on farmland that is burned each dry
  season or on other burned villages, which pushes the test towards no difference.
- **Same place, next year (placebo):** the same footprints over the same calendar
  window one year later. 2025 was also a war year in North Darfur, so this is a
  weaker control than the 2020 and 2021 placebo years the radar study used; the
  fire product does not reach back that far.

## Fixed settings

| Setting | Value |
|---|---|
| Neighbourhood | pixel centre within 1.0 km of the footprint's centre |
| Fire flag (primary) | `fire_mask` 7, 8 or 9 |
| Fire flag (secondary) | `fire_mask` 8 or 9 |
| A clear look | at least one neighbourhood pixel in class 5 to 9 on an overpass |
| A cloudy look | neighbourhood pixels present, all in class 4 |
| Unit | the site (one footprint over its window), not the overpass |

## Measures and test

1. **Flag rate.** Share of burned sites with at least one fire flag (primary) on any
   overpass in the window. Also with the secondary flag.
2. **Clear looks.** For each site, the number of overpasses with a clear look and with a
   cloudy look; reported as the median and range across sites.
3. **Background.** The same flag rate for the shifted discs and for the placebo year.
4. **Test.** One-sided Fisher exact test of the burned flag rate against the shifted
   discs' flag rate, alpha 0.05. The placebo year is reported alongside, untested.

My prediction before looking: fewer than half of the burned sites carry a flag. I do
not predict whether the burned rate beats the background.

## Exclusions

A site is dropped only if no overpass put a pixel within 1 km of it, and the count of
dropped sites is reported. Granules that fail to download after retries are counted and
reported; a site is not dropped for them.

## What gets published

Counts, rates, medians and the test result, for the North Darfur set and the Kutum set
separately, with any group under 5 sites withheld. No per-site results, no maps, no
footprints, no positions of fire pixels. A flag near a site is "a fire flag within 1 km";
the cause of a flag is not determined by this test.

## Amendments

### Amendment 1 (28 December 2026): real villages as the comparison

Written before any fire data was read at the villages named here. The results for the
burned villages, the shifted discs and the later year were already known.

**Why.** A reviewer said the test has no unburned villages in it, so its hit rate has no
false alarm rate beside it. That is half right. The test has two comparisons, but the main one
is a set of points on the map 5 km from each village, mostly open land. Lived-in places may
have more fires of every kind: cooking, rubbish, field clearing. If so, the points make the
fire satellites look better at telling burned villages apart than they are.

**Comparison villages.** From the US State Department's "Darfur Damaged and Destroyed
Villages" list (December 2010, public domain, Humanitarian Data Exchange), every village
that

- the list marks "no damage" and does not mark as a secondary town,
- lies at least 2 km from all 55 burned villages, so that no 1 km circle is shared,
- lies at most 10 km from the nearest burned village, whose dates it takes, and
- has at least one building within 200 m in Google's Open Buildings v3 (confidence 0.7 or
  more), as a sign that the village was still there lately.

The choice was made by `scripts/fire_villages.py pick`, which reads no fire data. It gave
**135 villages in North Darfur and 26 around Kutum**. The list is a good match for the
places Yale studied: 36 of Yale's 41 villages are on it within 500 m.

**These are not confirmed unburned villages.** "No damage" means up to 2010. Yale's report
names 41 burned villages but says at least 75 communities in the area had been attacked. So
some comparison villages may have burned in 2024 too. That can only push their flag rate
up, so the rate is a ceiling on false alarms, not an exact figure.

**Fixed settings.** The same fire product, dates, 1 km circle and flag classes as above.

**Test (H10).** The share of burned villages with a flag minus the share of comparison
villages with a flag, North Darfur. The 95% range comes from drawing 0.1 degree map squares
again 2,000 times (seed 7), because neighbouring villages share fires. **Pass:** the lower
end is above zero. Kutum is reported the same way, without a pass mark, because it is small.

**Also reported, whichever way they come out:** flags of nominal or high confidence only; a
2 km circle; the comparison villages in the same weeks of 2025; comparison villages with or
without a mapped building; and a wider ring, out to 14 km.

**What will be said.** The comparison villages' rate replaces the 5 km points as the page's
main comparison, whatever it is. If the test fails, the page will say that a fire flag does
not tell a burned village from any other village.
