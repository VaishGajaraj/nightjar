# Validation log: access ledger

This log records each time the access ledger (a table of who limited what satellites could
show, and when) was checked against its sources. Two earlier passes, on 17 December 2026,
are in [`../adsb_ledger/VALIDATION.md`](../adsb_ledger/VALIDATION.md) and
[`../RETRO.md`](../RETRO.md).

## 26 December 2026: a second source for each row that had one

I looked for a separate public source for every row that rested on one, apart from the rows on
Israel and Gaza, where no new work is done. A law or an official notice is its own best source,
so those rows needed none. All pages were read through the same web fetch tool.

**Two rows changed because the sources disagree:**

| Row | What was found | What changed |
|---|---|---|
| 7 (Ukraine's memorandum) | We said the ministry had signed a memorandum with several companies. That came from one outlet. Five others carry the deputy minister's words: one company was "willing to sign" | Corrected. The row now gives her words and says the outlets conflict |
| 24 (Russia's old limit) | A Russian news agency also says 0.5 m. A trade paper in 2014 says 1 m | The row gives both |

**One open question was answered.** Row 15b said the reports on Planet's hold clashed. Middle East
Eye (28 August 2026) says Planet lifted some limits on 1 July, mainly over Iran, and kept most of
the hold over the Gulf. That fits both older reports. It is still one outlet, and no statement by
Planet was found.

**A second source agrees:** rows 6 (with the company's denial, now in the row), 8, 10, 21, 23, 25,
26, 28, 30, 32, 33 and 34. Row 30's second source is one of the listed companies, which showed the
US notice in its own job advert. Row 33 now rests on two English translations of the law.

**Still one source in effect:** row 27. CGTN and CCTV News both report the Hainan review, but they
are one state broadcaster and cite one office.

No source found here says it rests on a leak. Planet's hold (rows 11 to 15) is known from emails
the company sent to its customers, and from its spokesperson.

A test now stops rows 14 and 15a from coming back, and stops any row that says it rests on leaked
material.

## 26 December 2026: chain of evidence

The sources of all 39 remaining rows were opened again, through the same web fetch tool and with
the same limits as below. Row 18a's page is still gone; its quote was found in a stored copy.

| Row | What was found | What changed |
|---|---|---|
| 14 | It rested on a leaked document. The project's rule is public data only, nothing leaked. No public official statement says the same | Withdrawn. The reason is in the README |
| 15a | A copied news item. It gives no document, and CJR (11 May 2026) says the power was never formally used | Withdrawn |
| 10 | The row gave the US accusation but not the company's denial | Denial added, with its source |
| 15 | The government's request is known only from Planet's email | Reuters' line added: the Pentagon would not comment |
| 15b | The House committee's plan was quoted second-hand | Replaced by the committee's own statement of 20 July 2026 |
| 17 | 3 August 2022 is the day the end of the mission was announced | Says so |
| 22 | The guidelines keep some exceptions to "no prior approval" | Says so |

The README called Planet's 2026 hold "the largest restriction on record" and one US law "the
only" one of its kind. Both now say what we can support: the widest in this table, and the one
we found.

All 42 image counts were asked of Planetary Computer again with separate code. All 42 match.

## 23 December 2026: fresh re-review

Sources were opened through the web fetch tool, which gives answers about a page and often
reads a stored copy, not the live one. So "holds" means the tool found the row's date,
actor and claim on the page. 22 rows were drawn at random (seed 20261223), then every row
about the United States, China, Taiwan, Japan and South Korea was added, then the rest. In
the end every row was opened but 18a, whose page has been gone since 17 December.

| Finding | What was redone | Verdict |
|---|---|---|
| How many rows | `ledger_tool.py` counts 41: numbers 1 to 34, plus 3a, 4a, 15a, 15b, 18a, 18b and 18c | Corrected. `README.md` and `MANIFESTO.md` said 37, `ROADMAP.md` 29; both predate later rows. A test now fails if a document and the data differ |
| Rows 1, 3 to 18, 18b to 28, 31 to 34 | Source opened; date, actor and claim compared | Hold. Four have small wording fixes or limits, listed below |
| Row 2 (Israel, 2 m limit) | The rule's own words were found: "sets this resolution threshold at 2 meters spatial resolution (83 FR 51929, October 15, 2018)" | Holds. Raised from likely to confirmed, with the quote |
| Row 29 (Google, South Korea) | FAS dates Google's agreement to August 2026. The Korea Times quotes Google making the commitment on 5 August 2025 and accepting Seoul's terms on 9 September 2025 | Corrected. The old date also put it after the February 2026 approval it led to (row 32) |
| Row 30 (US sanctions on three Chinese firms) | State Department fact sheet (a copy) and Treasury's notice, both 8 May 2026, read | Corrected and raised to confirmed. The agencies, all three firms and the legal basis are now named |
| Row 18a (Copernicus priority rule) | Page returned 404 on 17 December; not tried again | Not rerun |
| Free archives did not drop when commercial images were cut | All 42 counts asked of Planetary Computer again with separate code | Holds. All 42 match, items and days. Some Sentinel-2 items list the same tile and time twice (340 of 10,014 in 2025, 316 of 10,117 in 2026). Without them it is 9,674 and 9,801, so the answer is the same |

Small wording fixes and limits:

- Row 19: ESA says Sentinel-1D repeats Sentinel-1C's track "with a one-day offset". It does
  not say which flies behind, so the row no longer does.
- Row 23: the 5 m rule is about the Indian space agency's own data. The row now says so.
- Row 18b: the tool found the Europe and "~ 9%" quotes, but not the one naming South
  America, Africa and New Zealand.
- Row 4a: the phrase "smallest area and for the shortest period necessary" is in CJR's
  article. It was not found in the 2020 rule, as the row says.
- Section 2 of the README gave no source for Kevin O'Connell and the Middlebury team. They
  are in The Defense Post (row 15b) and Bloomberg (row 15), now named.

The five rows on Israel and Gaza were checked for facts and neutral wording. No row was
added there.

One bug fixed, with no effect on published counts: `stac_count.py` stopped after 41 pages
and printed the part it had read as if it were the whole. It now stops with an error
(test: `test_stac_count_refuses_a_count_cut_short`). The largest count here took 11 pages.
