# aid_rebuild: where US aid was cut, and what it takes to restart it

A sourced research base and a working ontology for re-establishing US humanitarian and
development aid in places where it was removed, with weight on US allies, the
Asia-Pacific and competition with China. Public, unclassified sources only.

Built from 294 claims, each tied to the page it was read in (207 pages): official records
(GAO, CRS, inspectors general, statute, appropriations), public joint and DoD doctrine,
budget documents, aid-tracking datasets, think-tank analysis from across the spectrum, and
news. 219 claims were read in the primary page; 75 rest on reputable secondary sources. A
second reader has now reopened the source of all 294 claims. 209 matched as first written, and
85 had a detail wrong and were rewritten to say only what the page says. 15 more were withdrawn
because they rested on a list of ended awards that reached the public only through news
reports (`data/withdrawn.jsonl`). Every claim now keeps
words saved from its page (`claim_gaps.py` checks both). Alongside the claims is a ledger of US obligations
(money promised) and disbursements (money paid out) from ForeignAssistance.gov's own data
(`fa_ledger/`), down to agency and partner type.

## What the research found

1. **Money is not the limit; delivery is.** Congress kept foreign aid near prior levels
   for FY2026 (about $35.0B, down 3.6%) under new account names, but USAID staff went
   from about 13,600 to 241 and about 6,780 of 7,510 awards were terminated (GAO,
   September 2026). A rebuild is limited by people, partners and award mechanisms.
2. **The three long absences we studied each ended with one narrow program first.** Burma 2012
   (health through NGOs, run from Bangkok, then a small mission), Vietnam 1991 to 2000
   (prosthetics, then an office nine years later), Ecuador 2014 to 2020 (migrant
   response, then an agreement, then an office). Each was tied to a diplomatic step. Shorter
   breaks don't fit this: in Thailand and Fiji, military aid came back through a State
   Department certificate (point 6).
3. **USAID's new promises of money fell by more than three quarters in six Asia-Pacific
   countries, by a half to two thirds in three more, and by a quarter in Vietnam.** In ForeignAssistance.gov's
   own data, USAID's new obligations in FY2025 against the FY2023-24 average fell 98% in
   Nepal, 92% in Burma, 88% in the Philippines, 81% in Laos and Papua New Guinea, 77% in Sri
   Lanka, 66% in Cambodia, 64% in Indonesia, 54% in Bangladesh and 25% in Vietnam. These are
   new promises, not ended awards. Demining in Cambodia, war-legacy work in Vietnam and
   Rohingya food survived through waivers or quick restarts. Those are the cheapest footholds
   for a wider return.
4. **We found no sign that China filled the gap.** Lowy's 2026 Southeast Asia report, a 2025
   Lowy article on the Pacific and CGD say it has not. We found no published total for what China paid out in 2025,
   so this can still change. China pledged fast after disasters ($137M
   for the Myanmar earthquake, against a $13.9M first batch) and gave a few small grants
   (Cambodian demining, Rohingya cooking gas). Where it is large, its money is mostly
   non-concessional loans, and much of it was never spent: in the Philippines, under $1B
   of about $29B committed in 2015-22. The US had been the region's largest grant donor.
5. **ForeignAssistance.gov's own data:** new US promises of aid (obligations, every agency but
   MCC) to 26 Asia-Pacific countries fell 39% in FY2025 from the FY2023-24 average, and 54%
   without the three Compact states (Micronesia, the Marshall Islands, Palau), which get
   payments under a treaty. One $554M military record for the Philippines swells the "before"
   figure; without it the falls are 33% and 48%. Health fell least (-13%); environment (-88%, a
   small budget), governance (-81%) and education (-77%) fell most. UN agencies lost least
   among the large partner types (-18%); non-US NGOs lost 56%. Money paid out fell less (25%).
   About $71M of new aid has been reported for FY2026. The newest entry in the file is from June
   2026, so that year isn't complete. In the six largest cuts 928 USAID activities got money in
   FY2024, 828 in FY2025 and 84 so far in FY2026. State's number held up better, and MCC (the Millennium Challenge
   Corporation) and the Peace Corps paid out more in FY2025 than in FY2024, so those are the
   live channels to restart from.
6. **After three coups, an election opened the way back for military aid.** In Thailand (2008,
   2019) and Fiji (2014) the State Department certified an elected government between five weeks and four months after the vote. Other breaks ended in other ways: political
   prisoners were freed in Cambodia (2007), Indonesia worked with the FBI on a murder case and
   got a waiver (2005), and Pakistan's sanctions were lifted after 11 September 2001. Aid to
   Myanmar's government, cut after the 2021 coup, has not come back. Health, relief or charity
   programs kept running in Cambodia, Thailand, Pakistan and Myanmar. Aid that had been restored
   was cut again in Cambodia (2018), Pakistan (2018) and Myanmar (2021).
7. **Military doctrine assumes a civilian aid agency exists.** JP 3-29 names USAID as
   lead for foreign disaster relief, and DoD Directive 3000.05 makes it the lead
   implementer for stabilization. DoD's own humanitarian money (OHDACA) fell from
   $225.8M in FY2024 to a $78.2M request for FY2027, and its laws need a civilian partner
   to assess and distribute. After the 2025 Myanmar earthquake three USAID staff
   went, and got notice that their jobs were ending days later; about ten days after the quake no
   full US disaster team (DART) was there.
8. **What is hardest to rebuild:** experienced people (the civilian surge corps set up after
   2004 were never fully staffed), local partners (in a July 2025 online survey of 97 people, 55%
   of the local peacebuilding groups had run out of money or expected to), unbroken data series (famine
   early warning and health surveys went dark in 2025; the gap months are lost), and
   commodities in the pipeline.

Each point is a Lesson in the graph with its tier, the claims behind it and the claims
that contest it. Where sources disagree (for example five different counts of terminated
awards, by date and definition), the disagreement is recorded, not averaged.

## The ontology

The unit is the **channel**: one way US aid reached one place (place x sector x
mechanism x partner), with a status and a dated history of changes, including other
donors' pledges in the gap. Places, sectors and capabilities are facets. The comparison
of shapes and the case tests that chose it are in [`DESIGN.md`](DESIGN.md).

It lives in the existing `hontology` package (no second graph). Today: 171 channels (46
built by hand from claims, 125 measured from ForeignAssistance.gov), 95 dated changes, 17
cut-and-return cases, 10 capabilities and 19 lessons. The sector facet is
ForeignAssistance.gov's US categories.

```
pip install -e ./common -e "./ontology[test]"
python -m hontology query rebuild PHL          # one place: channels, history, gap fillers, analogues, lessons
python -m hontology query rebuild REGION/southeast-asia
python -m hontology brief PHL                  # one-page restart brief (committed ones in briefs/)
python -m hontology query lessons              # every lesson with its computed tier
python -m hontology query channels terminated  # every channel with one status
```

| Path | What it is |
|---|---|
| `data/claims.jsonl` | 294 sourced claims: text, label, place, period, source and its address, any disagreement |
| `data/withdrawn.jsonl` | Claims taken out, each with the day and the reason |
| `data/channels.json`, `data/changes.json` | Aid channels and their dated changes, each tied to claims |
| `data/cases.json` | 17 cut-and-return cases used as analogues |
| `data/capabilities.json`, `data/lessons.json` | What is hard to rebuild, and lessons tied to it |
| `data/rechecks.json` | Claims a second reader reopened at the source, with the result and any original text |
| `claim_gaps.py` | Counts the claims with no web address, no saved words or no day read |
| `fa_ledger/` | `build.py` turns ForeignAssistance.gov's USG sector file into `ledger.csv` (all countries, FY2019-FY2026). `extract_complete.py` streams the 3.7 GB activity file into `partners.csv` (agency and partner type, no names), `activities.csv` (how many activities received money each year, no names or ids) `crosswalk.csv` (US categories to DAC codes) and `large_items.csv` (single records of $100M or more). `measure.py` writes `obligations.csv` (every total comes from here) and `measured_channels.csv` (a status per channel; small ones are left out, so never add it up); `live.py` writes `live_channels.csv`; `summarize.py` writes `summary.md`. Both provenance files hold addresses and SHA-256s |
| `research/cases.md` | Eight cut-and-restore cases checked at source: Cambodia, Myanmar, Thailand twice, Fiji, Indonesia, Nepal's MCC compact, Pakistan |
| `research/china.md` | What China actually disbursed versus pledged, against US aid, by country |
| `research/ledger.md` | What the ledger shows, and what was corrected in it |
| `ROADMAP.md` | What is done and what comes next |
| `research/cuts.md` | Where and when aid was cut, by country and sector; who filled gaps; data standards |
| `research/lessons.md` | Inspector-general, GAO and institutional-history lessons, and the debate on where aid should sit |
| `research/doctrine.md` | Joint and Army doctrine, DoD's own aid authorities, Indo-Pacific practice, CORDS and the Marshall Plan |
| `VALIDATION.md` | What was rechecked and what could not be verified |

## Limits

- ForeignAssistance.gov may still be missing some of FY2025. For USAID alone, worldwide,
  USAspending.gov (which agencies fill in separately, from their budget accounts) shows $15.8B
  promised in FY2025, against $13.7B here. For FY2023 and FY2024 the two are within 5%. If the
  same share were missing in the Asia-Pacific, the fall would be about 37%, not 39%.
- Country figures for 2025 cuts count new promises (obligations) in ForeignAssistance.gov,
  not ended awards. Estimates of ended awards by country (CGD, Lowy, KFF) were withdrawn on
  27 December 2026: they rest on a list that reached the public only through news reports.
- Some doctrine (current JP 3-07, JP 3-57, JP 3-08) could not be opened; older editions
  were read and are labelled as such.
- Nothing here is classified, restricted or leaked, and no private individual is named.
  One item touches contingency planning: public commentary on Taiwan and Ryukyu disaster
  scenarios is mentioned in `research/doctrine.md` as public analysis only. Nothing was
  found that needs prepublication review, but that line should be kept framed as
  commentary if anything is published from it.
- ForeignAssistance.gov itself was not reachable from the build machine; the file came
  from the host its download page uses, and its totals match Pew's published figures
  from ForeignAssistance.gov to within 1% (`fa_ledger/provenance.json`).
- Next steps are in [`ROADMAP.md`](ROADMAP.md).
