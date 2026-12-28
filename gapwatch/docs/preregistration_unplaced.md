# Written before counting: could the war deaths with no exact place have been in the dark? (28 December 2026)

Written and committed before any unplaced death was matched to any radar count.

## Question

We say that from 2022 to 2025 only 1% to 6% a year of the war deaths recorded *at a known place*
fell where free radar was dark, and that Sudan holds 85% of the dark ones. But 596,757 of the
1,157,048 deaths UCDP recorded from 2021 to 2025 (52%) are tied only to a region, a country or a
vague area, and we left them out. If those deaths were in the dark, both sentences are wrong.
How wrong could they be?

## Method: the best case and the worst case

This is borrowed from economics. When part of the data is missing, Charles Manski's answer is not
to guess it. It is to work out the lowest and the highest number the missing part could give, and
report both.

For each death with no exact place:

- **Where it could have been:** every 0.25-degree land square of the area UCDP names.
- **When:** every quarter the event touches, from its first day to its last.
- **Low:** it counts as dark only if every such square was dark in every such quarter.
- **High:** it counts as dark if any such square was dark in any such quarter.
- **Middle:** the average share of those squares that was dark. This is a rough guide and not a
  finding, because people don't live evenly over the land.

Dark means fewer than three Sentinel-1 passes in the quarter, as everywhere in this repository.
Deaths with a known place keep the verdict already saved in `recount.csv`.

The answer is given twice:

- **Wide (assumes the least).** Precision 4 (UCDP knows the region): that region. Precision 5 (a
  river, road, border or vague area) and 6 (only the country): the whole country. Precision 7 (sea or
  air): low 0, high 1.
- **Narrow (assumes more).** Precision 5 with a region named: that region. Precision 5 or 6 with no
  region: every region where UCDP places at least one other event between the same two sides that
  began in the same calendar year. If there is none, the whole country. In plain words: people were
  killed somewhere that these two sides are known to have fought that year.

**Areas.** Outlines are Natural Earth's 1:10m regions. UCDP's region names don't match them, so UCDP's own
placed events (precision 1 to 3, every year since 1989) draw each region: every outline that holds
at least one event UCDP lists under that country and region name, plus the outline holding UCDP's own
marker for the region. That errs towards too large, which can only widen the answer. A country is the
outlines of the country that holds most of its events, plus any outline that holds one of its
events.

## Tests, set now

1. **The radar count is right.** Judging the placed deaths by this count's square, not their own point,
   gives the world's dark share of deaths within one point of `recount.csv` in each year from 2022 to
   2025, and Sudan's within five points.
2. **Hidden places.** Take the deaths whose place UCDP does know and hide the place. Give the method
   only the region. The true dark share must lie between low and high in at least 95% of country-years with
   100 or more placed deaths.
3. **Is the narrow rule fair?** For placed events, hide the place and use the regions where the same two
   sides have *another* placed event that year. The true region must be in that set for at least 95% of deaths,
   from 2022 to 2025. If not, the narrow answer is shown as failed and no sentence may rest on it.

## What the answer would mean, set now

- **"Most wars were still in view"** holds without the words "as far as we can check" only if the high number is
  under 50% of all recorded deaths in every year from 2022 to 2025. "Almost all" would need under 10%.
- **"Sudan holds most of the dark deaths"** (2022 to 2024 together) holds only if Sudan's low number is
  more than half of Sudan's low plus everyone else's high.
- Each is judged on the wide answer first. If it holds only on the narrow one, we say so.

## What we already knew when writing this

- From this repository: 79% of the unplaced deaths are in Ethiopia and Ukraine, and no *placed* death there
  was dark. So we expect those two to come out mostly in view.
- From UCDP's file, read today without any radar data: the unplaced deaths by country, year and precision. One
  entry holds 121,848 of them: Ethiopia, 24 August to 24 October 2022, with no region named.
- We have not looked at which squares or regions of any country were dark.

## Limits known now

- It can't find a death UCDP never recorded.
- UCDP's three death numbers (low, best, high) differ a great deal for these entries. We use "best", as before.
- UCDP can list an event under one country that happened just over the border.
- One radar archive (Microsoft's copy).

No event, place or region-level count is written outside the git-ignored `local/` folder. Only
country and year totals are published. All countries are in the totals, as in the count this extends.
