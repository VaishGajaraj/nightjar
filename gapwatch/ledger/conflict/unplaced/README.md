# The war deaths with no exact place (28 December 2026)

**In every year from 2022 to 2025, at least 6 in 10 of all the war deaths UCDP recorded happened where free
radar was looking.** That includes the deaths UCDP could not place exactly. [confirmed for this event list and this
archive] It is probably more than 9 in 10. [likely]

**But Sudan's share of the dark deaths is only known for deaths with a known place.** Counting every recorded
death, it could be anywhere from 6% to 87%. [confirmed]

## Why we looked

UCDP, a Swedish university's database of war deaths, ties 52% of the deaths it recorded from 2021 to 2025 only
to a region, a country or a vague area. We left those out and gave shares of the rest. So the first thing an expert
would ask is: what if the other half was in the dark?

## How

We can't find out where those people died. We can work out the lowest and the highest answer.

- **Lowest:** a death counts as dark only if *every* map square it could have been in was dark, in every quarter
  the entry covers.
- **Highest:** it counts as dark if *any* of those squares was, in any of those quarters. One dark square in a
  whole country is enough.

The truth must be between the two. Economists use this method when part of their data is missing. Dark means
fewer than three free radar passes in three months, and a square is 0.25 degrees, about 28 km across. The rules and
pass marks were written down before the count:
[`preregistration_unplaced.md`](../../../docs/preregistration_unplaced.md).

## Result

The share of *all* recorded war deaths that fell where free radar was dark:

| Year | Known place only (what we said before) | All deaths, lowest | All deaths, highest | Highest, own land only (added later) |
|---|---|---|---|---|
| 2022 | 1.2% | 0.4% | 12.9% | 1.0% |
| 2023 | 2.3% | 1.5% | 20.0% | 2.9% |
| 2024 | 5.7% | 3.1% | 38.3% | 9.8% |
| 2025 | 3.9% | 2.5% | 10.4% | 5.0% |

What we said in advance these would mean:

| Sentence | Rule set in advance | Result |
|---|---|---|
| Most war deaths were in view | Highest under 50% every year | **Holds** |
| Almost all were in view | Highest under 10% every year | **Not shown.** 10% to 38% |
| Sudan holds most of the dark deaths, 2022 to 2024 | Sudan's lowest is more than half of all, against everyone else's highest | **Not shown.** 8,352 against 137,665 |

**Why the last column is there.** Most of the gap between lowest and highest is one thing. UCDP files a few
events in Russia's Kursk and Bryansk regions under Ukraine. Our rule then says that a death "somewhere in
Ukraine" could have been there. Those two regions had two to six dark squares between them until early 2025. That alone makes 133,000
deaths "possibly dark". So we added a count that leaves out any region where UCDP puts more events under another
country. **We added it after seeing the result**, so it can't pass a test we set before. It rests on taking UCDP at
its word when it says "Ukraine".

## Ethiopia and Ukraine: two archives agree

These two countries hold 80% of the unplaced deaths of 2022 to 2025 (357,921 of 447,763).

- **Ukraine, 195,179 deaths:** no square of its own land was dark in any quarter, in Microsoft's copy of
  the radar archive or in NASA's.
- **Ethiopia, 162,742 deaths:** 159,098 of them were in 2022, when no square in the country was dark in either copy.
  UCDP calls the place "northern Ethiopia" for 157,220. In Microsoft's copy some squares were dark in one quarter of 2023
  and one of 2024. In NASA's copy, none.

So wherever in those countries people died, free radar was passing over. [confirmed in two archives]

`nasa.csv` repeats the worst case for the whole world from the country tables saved earlier, with other outlines and no
shared counting code. With NASA's copy the highest answers are 1.0%, 2.5%, 8.9% and 4.8% for 2022 to
2025. They should be compared with the last column above.

## Tests

| Test | Result | Passed |
|---|---|---|
| The radar count matches our saved one | Within about 0.1 points for the world and 2.3 for Sudan. The scene counts and world shares match the saved table in all 20 quarters | yes |
| Hide the place of deaths UCDP *can* place. The true share must fall between lowest and highest in 95% of country-years | 161 of 161 | yes |
| "Narrow" rule: people died in a region where the same two sides are known to have fought that year | True for 98% of deaths with a known place | yes, but see below |

The second test is easy to pass, because the method is built to be wide. It shows that the code and the
outlines work. It does not show that the range is useful.

**A mistake in our plan.** The "narrow" rule was meant to give a tighter range. We forgot to keep it inside the country
UCDP names, so it put deaths in Ukraine into dark parts of Russia and came out *wider*: up to 60% in 2022. That
answer is in the table as we planned it, and a repaired one beside it. No sentence here rests on either.

## What it does not settle

- **Deaths nobody recorded.** UCDP lists what its sources reported. A place with no radar and no reporters shows nothing
  here.
- **How many died.** One entry holds 121,848 deaths in northern Ethiopia from 24 August to 24 October 2022. UCDP's
  sources for it are a news article and an email exchange. If that number is wrong, the shares for 2022 move. The finding
  that the place was in view does not.
- **Russia.** 11,744 deaths filed under Russia could have been dark, nearly all of them near the border with Ukraine or in Kursk.
  That is most of what is left in 2024.
- **Passes, not useful pictures.** Three passes in three months does not mean that a picture showed the harm.
  Our own tests found that free radar did not show burned villages.
- **Middle.** The tables also have a middle number, which spreads each death evenly over the land. People don't live that
  way, so don't quote it.

## Others' work

Mihai Croicu, in a 2026 preprint, fills in likely places for UCDP's vague entries with a statistical model, and shares a
filled-in copy of the data.[^croicu] That gives a best guess, where this gives a range. Counting his copy the same way
would be the best outside check. We have read only the summary, because the site that hosts it can't be reached from
the machine this ran on.

[^croicu]: M. Croicu, "Enhancing geospatial precision in conflict data", SocArXiv, 2026,
    https://ideas.repec.org/p/osf/socarx/5bcn9_v1.html, summary read 28 December 2026.

## Files

- `bounds.csv`: by rule, area and year. `share_low` and `share_high` are shares of all recorded deaths.
- `countries.csv`: countries with at least 100 unplaced deaths from 2022 to 2025 where at least 5% could have been dark.
- `nasa.csv`: the second count, from both copies of the archive.
- `tests.json`: the three tests, and checks that were not planned.

All countries are in the totals. No event, place or region is written here.

## Rerun

```
python gapwatch/scripts/world_recount.py count --outlines gapwatch/local/ne_10m_admin_0_countries.geojson \
    --cache gapwatch/local/recount 2021Q1 2021Q2 ... 2025Q4      # about 40 seconds a quarter
python gapwatch/scripts/unplaced_bounds.py gapwatch/local/ucdp/GEDEvent_v26_1.csv \
    --regions gapwatch/local/ne_10m_admin_1_states_provinces.geojson \
    --cache gapwatch/local/recount --out gapwatch/ledger/conflict/unplaced
python gapwatch/scripts/unplaced_nasa.py gapwatch/local/ucdp/GEDEvent_v26_1.csv \
    --out gapwatch/ledger/conflict/unplaced/nasa.csv
```

Events: UCDP GED 26.1, `ucdp.uu.se/downloads/ged/ged261-csv.zip` (SHA-256 of the CSV starts 61c3bf0a). Outlines: Natural
Earth 1:10m, from `github.com/nvkelso/natural-earth-vector`. Radar: every Sentinel-1 scene of 2021 to 2025 listed by
Microsoft Planetary Computer, downloaded 28 December 2026. NASA's tables were saved here earlier (`../../second_archive/`).
