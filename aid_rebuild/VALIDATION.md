# Validation: aid_rebuild

19 December 2026. Covers `aid_rebuild/` and the aid layer in `ontology/src/hontology/aid.py`.

## How the research was checked

Three researchers worked in parallel (cuts and gaps; lessons and institutional history;
doctrine, authorities and military history). Each labelled every claim:
**confirmed** when read in the primary page that day, **likely** when from a reputable
secondary source or consistent sources, **unverified** otherwise. A second reader then
reopened the sources behind the claims that carry the most weight. Results are in
`data/rechecks.json` and feed each claim's tier.

| Claim | Source reopened | Result |
|---|---|---|
| a-gao-staff | GAO-26-108607 | Pass: about 13,600 staff (January 2025) to 241 (April 2026) |
| a-gao-6780 | GAO-26-108607 | Pass: about 6,780 of 7,510 awards; $52.1B active in March 2026 |
| a-fy26-approps | CRS R48624 | Pass: P.L. 119-75, 3 February 2026; $50.07B; foreign operations $35.0B, -3.6% |
| a-fy26-accounts | CRS R48624 | Pass: NSIP $6.77B (DA, ESF, AEECA authorities); IHA $5.40B (IDA, MRA) |
| a-mmr-2012 | Senate Foreign Relations testimony, April 2012 | Pass: every figure matched |
| a-vnm-return | CRS IB98033 | Pass: every date matched |
| a-khm-waiver | PBS NewsHour | Partial: $6.36M waiver and $220M since 1993 matched; the $675,000 figure was not in the text the reader saw |

## Round 2 (19 December 2026)

Every claim that a channel, change or lesson rests on was reopened at its cited page (109
more). 98 passed. 11 had one detail wrong or unsupported; each was rewritten to what the
page says and its original text is kept in `data/rechecks.json` (result "corrected").
Examples: the 2023 Niger takeover date was not on the cited page; the NSAM 362 memo does
not name CORDS; Haiti was wrongly called a Global Fragility Act partner on a page that
never says so. None failed.

The ForeignAssistance.gov ledger was cross-checked against Pew's figures, which were
computed from the same source: $73.46B vs $73.5B disbursed in FY2024 and $47.75B vs $47.3B
in FY2025. The China comparison claims (d-001 to d-042) have not yet been rechecked.

## Round 3 (19 December 2026)

All 42 China comparison claims were reopened: 34 passed and 8 were corrected (for
example, a WFP page says China's contribution "will enable WFP to procure" food, not that
it gave food in kind). Rechecks now cover 158 claims: 138 pass, 19 corrected, 1 partial.

The activity file (3.7 GB, SHA-256 in `fa_ledger/complete_provenance.json`) and the
sector summary were downloaded separately; their obligations agree to within $2 for every
tracked country, category and year (`test_partners_and_ledger_agree`). Reading the
activity file by agency exposed the round-2 MCC error described in
`research/ledger.md`; it is fixed and the old figures are listed there.

The 43 case claims (e-001 to e-043) have not yet been rechecked; 35 were read in official
primary pages.

## Round 4 (19 December 2026, scheduled run)

All 43 case claims (e-001 to e-043) were reopened: 38 passed and 5 were corrected (a wrong
official title, two news dates that were publication dates rather than decision dates,
a coup date not on the cited page, and a CRS humanitarian figure that sits inside a total
rather than on top of it). Every claim that a channel, change, case or lesson rests on
has now been reopened at its page: 201 rechecks, 176 pass, 24 corrected, 1 partial.

The activity counts come from a third pass over the same activity file (same SHA-256);
a test checks that each country-year total counts every activity once.

## Round 5 (19 December 2026): restart briefs

- The briefs add no data: every figure is read from `measured_channels.csv`,
  `live_channels.csv` or a claim, and tests check the Nepal totals and MCC line against them.
- The starting-point rules cite lessons and a case; a test fails if those ids leave the graph.
  An early draft cited the lesson on waivers for Rule 2, which is about demining and dioxin,
  not MCC or the Peace Corps; it now cites the ledger finding on activity counts, and says
  why State, whose count also held, is left to Rule 1 (part of it is relabelled USAID awards).
- An independent review found, and this round fixed: the sector table dropped its smallest
  rows (humanitarian among them), so it no longer added up to the total; claim ids named as
  contesting a lesson or disputing a claim had no source line; open questions counted a
  dispute in one direction only (Cambodia's e-001 and e-007 were missing, in `query rebuild`
  too); region-level donor claims were left out; constant 2025 dollars and deobligations were
  not explained. Tests now cover each.
- Committed briefs must equal the generator's output (`test_committed_briefs_match_the_generator`).

## Round 6 (19 December 2026, scheduled run): Pacific Peace Corps

- Five new claims (f-001 to f-005) from Samoa's government, the Peace Corps, Newsline Samoa
  and Matangi Tonga. Two come from official pages and are marked confirmed. Three are news
  reports from one source each and are marked likely. None has a second check yet.
- The quotes came through a tool that summarises pages. Open each page again before
  quoting it in public.
- A brief now lists past cases about the same place first, then cases in the same region.

## Round 7 (20 December 2026, scheduled run): Solomon Islands

- Five more claims (f-006 to f-010). One is a Peace Corps press release (confirmed). The rest
  are news reports or slides read through an extraction tool (likely).
- The claim that China caused the delay comes from one unnamed former US official quoted by
  Al Jazeera. The data and the brief say so each time it appears.
- No Vanuatu or Fiji channel was added: no page found gave the date volunteers came back.

## Round 8 (20 December 2026, scheduled run): second check of the Pacific claims

- Reopened nine pages (f-001 to f-009). Six matched. Three quotes were corrected to the
  page's exact words: two had a straight apostrophe where the page has a curly one, and two
  were cut mid-sentence. No claim's meaning changed.
- Fiji added from a dated news report (f-011, October 2022). Vanuatu still has no dated source.

## Round 9 (20 December 2026, scheduled run): Papua New Guinea and Kiribati

- Four claims (f-012 to f-015): two MCC pages (confirmed), one AAP report and one RNZ report
  (likely). Not yet checked a second time.
- The PNG news report gives no month for Australia taking over the Bougainville project, so
  the brief says "month not known" and lists it after the dated events of that year.
- The new PNG items were joined to the existing PNG channel rather than a second one, so the
  timeline does not list the same cut twice.

## Round 10 (20 December 2026, scheduled run)

- f-012 to f-015 reopened: all four matched their pages.
- f-016 (Fiji, MCC press release) and f-017 (Tonga, MCC program page) added. Both MCC pages
  show dates that disagree with their own addresses or timestamps; the notes say so, and
  f-017 is marked likely.

## 23 December 2026: fresh re-review

Done by a new reviewer who treated everything above as unproven. The 3.7 GB activity file and the
sector file were downloaded again (same SHA-256 as recorded) and totalled with separate code that
uses none of the scripts here.

| Finding | What was redone | Verdict |
|---|---|---|
| Committed tables (`partners.csv`, `activities.csv`, `measured_channels.csv`) | All 8,548 amounts by country, year, category, agency and partner, all 254 country activity totals and all 119 ordinary channels | Holds: none differs by more than rounding |
| New promises fell 40%, from $3,279M to $1,983M | Totalled with and without the $1M cut-off, by year, in current and constant dollars, with and without MCC | Corrected: 39%, from $3,299M to $2,011M. The old sum left out small programs |
| 54% without the Compact states | Same | Holds |
| "Only about $49M" so far in FY2026 | Same | Corrected: $71M |
| Health -15%; governance (-81%) and education (-78%) "fell furthest" | By category | Corrected: -13%, -81% and -77%; environment fell further (-88%) |
| The Philippines fell 74% | Largest single records listed | Holds, but one $554M military record in 2024 drives it; without it the fall is 44%. Now said wherever the figure is |
| UN agencies lost least | By partner type | Corrected: only among types of $100M a year or more |
| USAID activities 1,015 to 85 | Distinct activity ids | Corrected: 928 in FY2024 and 84 so far in FY2026; the old count took some activities twice |
| MCC measured by money paid out | Obligations by year | Holds, now with its effect stated: with MCC counted by promises the fall would be 48% |
| Briefs: who carries programs out | Partner sub-category of every live row | Corrected: all 24 brief rows that said "the local government" meant the US government itself |
| Briefs: the Peace Corps "kept its programs" by count | Activity names and money | Corrected: the count is about six cost lines per country, whatever its size. The rule now rests on money paid out ($26.5M in FY2024, $28.1M in FY2025) |
| Claims | 57 of 277 reopened: 40 drawn at random (seed 20261223) from groups a to e, and all 17 in group f. GAO, Pew and PBS were also reopened for the README's main figures | 53 match, 4 corrected (b-023, c-023, f-007, f-014). All 4 had been through an earlier recheck |
| Private people named | Every capitalised name in the claims | None: only officials in their official role, and authors of cited work |

The site's page prints no claim, and the first section of each brief quotes only the ledger, so
there were no quoted claims to reopen there. Pages were read through a tool that summarises them;
reopen a page before quoting it in public. One claim was added (f-018, the US and Philippine
joint statement on the $500M).

## Round 12 (24 December 2026, scheduled run): Thailand and Laos

- g-001 to g-005 added and reopened: all five matched their pages. g-005's text was reworded
  before the check to say that the 71% is the State Department's own estimate, as the report
  does. Human Rights Watch blames the July 2025 camp cuts on US cuts plus other donors'
  shortfalls; g-003 says so.

## Round 13 (24 December 2026, scheduled run): Timor-Leste and Vanuatu

- h-001 to h-005 added and reopened: all five matched their pages. h-001's arrival day
  (22 July 2024) comes from the word "yesterday" in a 23 July story and matches the date h-002
  gave in advance. h-004 was read in the Pulitzer Center's copy of the New York Times story.

## Round 14 (24 December 2026, scheduled run): Mongolia

- i-001 to i-003 added and reopened: all three matched. i-001 (The Diplomat) has no byline or
  date on the page and reports an internal instruction second-hand, so it stays marked likely;
  MCC's own pages (i-002, i-003) confirm the compact finished on 31 March 2026.

## Round 15 (24 December 2026, scheduled run): the Maldives

- j-001 to j-003 added and reopened: all three matched. CRS's "at least 11 agencies" figure
  is CRS citing local media; j-001's note says so.

## Round 16 (25 December 2026, scheduled run): Malaysia

- k-001 to k-004 added and reopened: all four matched. The UNHCR figures come from tables; the
  2025 table lists "USA for UNHCR" (a US charity) apart from the US government, and only the
  government row is used. k-004 (Free Malaysia Today) has no byline or date on the page and is
  marked likely.

## 26 December 2026: chain-of-evidence audit

A new reader treated everything above as unproven.

| What was redone | Result |
|---|---|
| Both ForeignAssistance.gov files downloaded again | Same SHA-256 as recorded. The live files have not changed since 2 September 2026 |
| Every table in `fa_ledger/` rebuilt with the committed scripts | All identical, except that two pairs of tied rows in `summary.md` could swap places; fixed |
| 39%, 54%, $2,011M, $3,299M, $71M, the falls by kind, 928 / 828 / 84, by separate code | All match |
| "FY2026 to about August" | **Wrong.** The newest entry for any country is June 2026. Corrected here, and in the briefs' opening lines the same day |
| Size of the fall, against USAspending.gov | Same direction, a little smaller for USAID worldwide (50% against 56%). See `research/ledger.md` |
| The 20 claims added on 24 December | All reopened. 14 matched, **6 had a detail wrong**, though each had passed this folder's own recheck on 24 or 25 December: g-001, h-004, i-002, i-003, j-001, j-002 |
| 40 older claims, drawn at random (seed 20261226), weighted to harm, China and money | All reopened. 39 matched, 1 corrected (c-036) |
| 57 more behind the README and the Myanmar, Philippines and Nepal briefs | 56 matched, 1 corrected (a-mmr-quake-us) |
| Claims with no saved words from the page | 104 of 298, 59 of them marked confirmed. Words added for 44; 60 are left (all 60 filled later the same day) |
| Claims with a day they were first read | None. Only the recheck log holds a day, for 265 of 298 (all 298 later the same day) |

Statements in the README, cases and lessons that said more than their claims do, now rewritten:

- "Every return started with one narrow channel." True of Burma, Vietnam and Ecuador, not of Thailand or Fiji.
- "Restarts after coups came by certification soon after an election." True of Thailand (twice) and Fiji.
  Cambodia, Indonesia and Pakistan ended in other ways, and aid to Myanmar's government never came back.
- "USAID's programs were cancelled almost entirely, except where ally interests bought waivers." CGD's own
  table shows 34% in Myanmar, 56% in Bangladesh, 65% in Vietnam and 72% in Laos. The briefs' timelines called
  the first three "stopped"; they now say "cut back".
- "Every quantitative source says China did not fill the gap" named AidData, whose figures stop in 2023. And
  "delivered far less than it announced" is not known for 2025.
- "No US disaster team deployed" after the Myanmar earthquake. CSIS says no full team was there about ten
  days later; three USAID staff did go.
- "Local partners closed first." The source is an online survey of 97 people about running out of money.

Pages were read through a tool that summarises them, sometimes from a stored copy, so the saved words are what
the tool returned. This machine can't open most of these sites directly.

## 26 December 2026: the rest of the claims reopened

The audit above left 181 claims unopened. All 181 were opened at their source, the 54 used in the
briefs, site or README first, and every number, date, name and word like "about" or "only" was
compared with the page. Five claims the audit had opened but saved no words for were opened again too.

| Result | Claims |
|---|---|
| Opened | 186 |
| Matched as written | 133 |
| Said more than the page, now rewritten | 53 |
| Not supported at all, withdrawn | 0 |
| Could not be opened | 0 |

The rewrites were mostly small, but each one mattered to a reader:

- **Numbers made vaguer or sharper than the page.** "About $9.7M" where the page says $9.7 million;
  "$5.6M" where it says more than $5.6 million; "about 13,400" troops where it says more than 13,400.
- **Someone else's words passed off as fact.** The $57 billion left in USAID and State awards is the
  administration's figure, which Devex could not verify. A US Embassy release was called a Samoan
  government announcement. CSIS took its BHA staff numbers from Devex.
- **Dates we worked out ourselves.** The Solomon Islands Peace Corps letter has no signing date, only
  "recently" in an August 2026 report. Fiji's volunteers' arrival month came from the article's date.
- **Things the page does not say.** Lowy does not say China failed to fill the gap; it does not discuss it.
  Awards "slated for termination" were written as terminated. The $7.9 billion rescission total is our own
  sum of the law's 19 lines; the law gives no total.
- **Lowy's dollars.** Lowy writes "$", not "US$", so the claims now say "$".

Each change keeps the old wording in `data/rechecks.json`. All 298 claims have now been opened a
second time: 213 matched as first written and 85 were rewritten at some point. Every claim now has
saved words from its page.

Limits: pages were read through a tool that summarises them, often from a stored copy, and would
not quote more than about 125 characters at a time. Some long pages were read only in part, though
the facts needed were in the part read. A few pages were read on copies hosted elsewhere (West
Point's copy of SIGAR's final report, GlobalSecurity.org for a State statement, a backup of
ForeignAssistance.gov's data dictionary); each claim's note says so.

## 27 December 2026: claims built on a leaked list withdrawn

A check for leaked material found that CGD's country estimates of cancelled USAID awards used a
list of ended and kept awards that CGD says was "shared with Congress", after earlier estimates
"based on two leaked documents". KFF's count and Lowy's Southeast Asia estimates of ended
projects link to news copies of the same list (Politico). We found no official public release of
it. This project uses nothing leaked, so 15 claims were withdrawn and moved, with the reason, to
`data/withdrawn.jsonl`: a-cgd-country, the ten country claims a-cgd-phl to a-cgd-png,
a-cgd-pacific, a-kff-list, a-lowy-sea and d-020. That file keeps the reasons and leaves out the figures. d-013 was narrowed to the one fact from Lowy's
own map (the US gave 23% of grants to Southeast Asia in 2024).

In their place, 11 new claims give USAID's new obligations by country from ForeignAssistance.gov,
FY2023-24 average against FY2025. This measures new promises, not ended awards, so the channels
built on it now say "cut back" with the fall, not "stopped". Worldwide, GAO's count (about 6,780
of 7,510 awards ended) stays.

## What the code checks

- Every claim has exactly one source with an https address; every channel, change and
  lesson links to at least one claim (schema cardinality, `test_aid.py`).
- Unknown statuses, sectors and kinds are refused; no text may carry a coordinate pair.
- Every measured channel's status follows the fixed rule from the committed table.
- A channel needs either a claim or a measured table behind it.
- Lesson tiers are computed, never stored, so a new recheck or a new contesting claim
  changes them at once.
- No claim mentions the topics that are out of scope.

## Could not verify

- SIGIR's numbered lessons in *Hard Lessons* (2009): only the front matter was readable.
- SIGAR's final report (December 2025) and the America First Global Health Strategy
  were read from copies on other sites; both are labelled likely.
- Current texts of JP 3-07 (2022), JP 3-57 (2018) and JP 3-08; whether DoD Directive
  3000.05 changed after 2025.
- The outcome of the August 2025 pocket rescission; whether USAID has been legally
  abolished; the 17 countries in the OCHA umbrella fund.
- Japanese and Korean gap-filling in Asia: no primary evidence found.
- Quotes reached the researchers through a summarising fetch tool. Reopen the page
  before quoting any of them in public.
