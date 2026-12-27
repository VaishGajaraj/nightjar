# aid_rebuild roadmap

Goal: a sourced, checkable base for re-establishing US aid where it was removed, organised
so it answers "what would restarting aid in this place take, and what does the record say
works?" Asia-Pacific allies and partners first. Public data only.

## Done
- **Round 1 (19 Dec 2026, PR 151):** 175 claims on cuts, lessons and doctrine; the channel
  ontology inside hontology; 7 claims rechecked at source.
- **Round 2 (19 Dec 2026):**
  - Rechecked all 109 remaining claims that a channel, change or lesson rests on: 98 passed,
    11 had one detail wrong and were rewritten to what the page says (originals kept in
    `data/rechecks.json`), none failed.
  - 42 claims comparing what China actually disbursed with what it pledged, and with US
    aid, across the Asia-Pacific (`research/china.md`).
  - A US aid ledger from ForeignAssistance.gov's own data, FY2019 to FY2026, all countries,
    and 121 measured channels for 25 Asia-Pacific countries (`fa_ledger/`,
    `research/ledger.md`).

- **Round 3 (19 Dec 2026):**
  - Rechecked all 42 China claims: 34 passed, 8 corrected, none failed.
  - Streamed ForeignAssistance.gov's 3.7 GB activity file into a partner-type table and a
    US-to-DAC crosswalk. Found and fixed a round-2 error: MCC obligates whole compacts in
    one year, which had made Indonesia's and Nepal's compacts look like cuts. MCC is now
    measured on disbursements (`research/ledger.md`, "Correction to round 2").
  - 43 claims and 8 cut-and-restore cases from CRS, State, the Federal Register and the
    congressional record (`research/cases.md`); three new lessons.

- **Round 4 (19 Dec 2026, scheduled run):**
  - Rechecked all 43 case claims: 38 passed, 5 corrected (for example, CRS's Burma FY2012
    humanitarian line sits inside the $38.1M, not on top of it), none failed.
  - Counted the activities still receiving money each year (`fa_ledger/activities.csv`):
    USAID activities with any disbursement in the six largest cuts fell from 928
    (FY2024) to 84 (FY2026 to June; first published as 1,015 and 85), while State's, MCC's and the Peace Corps'
    held up (`research/ledger.md`).
  - Live channels per country (`fa_ledger/live_channels.csv`, `still_funded_fy2026` in
    the dossier): the programs still receiving money in FY2026, operating costs set apart.

- Round 5: per-country restart briefs (`aid_rebuild/briefs/`, `python -m hontology brief AREA`)
  for the six largest cuts plus Vietnam and Cambodia. Two fixed, cited rules name starting
  points: still-paid health or humanitarian work through NGOs, the UN or faith-based groups,
  and still-paid MCC or Peace Corps channels. A test keeps the committed briefs equal to the
  generator's output. Samoa and Tonga added; amounts under $10M now show one decimal.
- Round 6: Samoa and Tonga now have sourced Peace Corps channels: all volunteers left in
  March 2020 and came back in 2023, after the US promised at the Pacific Islands Forum in
  July 2022 to return them. This is recorded as a past case, so it shows up in briefs.
- Round 7: Solomon Islands. The Peace Corps left in 2000. It promised in 2019 to return by
  2021, but no volunteers came; one former US official blamed Chinese influence (not
  confirmed). The two governments signed a letter of intent in July 2026. Brief added.
- Round 8: second check of the Pacific claims (6 passed, 3 quotes corrected to the pages'
  exact words). Fiji added: volunteers came back in October 2022. Brief added.
- Round 9: Papua New Guinea and Kiribati. In PNG a US farming project was dropped in 2025
  and Australia took over a US governance project in Bougainville. In Kiribati a $29.1M MCC
  program (helping workers find jobs abroad) is still running. In August 2025 MCC picked
  Fiji for a new compact and Tonga for a smaller program, so some US aid to the Pacific grew
  while the rest was cut. Briefs added for both countries.
- Round 10: the four newest claims passed a second check. MCC news added: Fiji signed a
  funding agreement in February 2026 to design its compact, and MCC's board approved a
  Tonga program in December 2026 (MCC's own page dates disagree, so marked likely). Both
  passed a second check.

- Round 11 (23 December 2026, fresh review): the ledger was recomputed from the source file with
  new code. The tables were right; five statements built on them were not, and are corrected in
  `research/ledger.md`. The headline fall is 39% (was 40%), one $554M military record for the
  Philippines is now disclosed, and briefs no longer call US agencies "the local government".
  57 claims were reopened at their source: 53 matched and 4 were corrected.
- Round 12 (24 December 2026, scheduled run): Thailand and Laos briefs. Thailand: the US-funded
  clinics in the nine Myanmar refugee camps on the border (about 100,000 people) were paused in
  January 2025, partly reopened in February and ended with most food aid on 31 July 2025. Laos:
  US bomb clearance stopped in January 2025 for about two months, then the US paid 71% of it
  for the year (79% in 2024). Five new claims, all passed a second check. The Laos restart makes
  the lesson `waivers-saved-ally-work` strong.
- Round 13 (24 December 2026, scheduled run): Timor-Leste and Vanuatu briefs. Timor-Leste: MCC
  signed a $420M compact in 2022 (sewage and water for Dili, teacher training); its board voted to
  end it in August 2025 and it was terminated on 19 December 2025. Vanuatu: Peace Corps volunteers
  came back on 22 July 2024, three days after a US embassy opened in Port Vila. Rule 2 in the
  briefs now says when a hand-built record shows an MCC or Peace Corps program has ended, because
  the spending data still shows closing payments as running programs. Five new claims, all passed a
  second check.
- Round 14 (24 December 2026, scheduled run): Mongolia brief. MCC's $350M water compact was told
  in April 2025 to wind down within three months, then ran to its planned end on 31 March 2026 and
  opened Mongolia's first wastewater recycling plant. New status `completed` (and change kind), so a
  finished program is not confused with a cut one; Rule 2 flags it too. Three new claims, all passed
  a second check.
- Round 15 (24 December 2026, scheduled run): Maldives brief. The US opened an embassy in Malé in
  2023 and directed $9.5M of aid for FY2024 (CRS); in 2025 the Red Crescent's US-funded disaster
  work stopped on 27 January and IRI's $19M democracy program let its 12 local staff go by May
  (Maldives Independent). Chinese lenders held 66% of the Maldives' foreign government debt in 2024
  (CRS). Three new claims, all passed a second check.
- Round 16 (25 December 2026, scheduled run): Malaysia brief, the last measured country. US
  government money to UNHCR in Malaysia fell from $1.76M in 2023 to $0.63M in 2025, when UNHCR was
  45% funded and had about 214,000 refugees registered, 90% from Myanmar. A refugee health group
  lost about RM2M a year of US money in January 2025. New change kind `reduced` ("cut back") for a
  cut that is not a stop. Four new claims, all passed a second check.

- Round 17 (26 December 2026): every claim opened a second time at its source. The 181 claims the
  audit had not reopened, plus 5 with no saved words, were compared fact by fact: 133 matched and 53
  said more than the page and were rewritten, keeping the old wording in `data/rechecks.json`.
  Every claim now keeps words saved from its page (PR 236).
- Round 18 (27 December 2026): 15 claims withdrawn because they rested on a list of ended USAID
  awards that reached the public only through news reports (CGD's country estimates, KFF's count,
  Lowy's Southeast Asia estimates). They are kept with the reason in `data/withdrawn.jsonl`. The
  country figures now come from ForeignAssistance.gov: USAID's new obligations in FY2025 against
  the FY2023-24 average (`fa_ledger/usaid_country.py`). Those channels now read "cut back", not
  "stopped" (PR 242).

## Next, in order
1. **Map the FY2026 accounts** (NSIP, IHA) onto the crosswalk once ForeignAssistance.gov
   reports FY2026 by account.
2. **Rerun the ledger when ForeignAssistance.gov posts FY2026 updates**
   (`python aid_rebuild/fa_ledger/build.py FILE --new-release`, then `extract_complete.py`,
   `measure.py`, `live.py`, `summarize.py` and `python -m hontology briefs aid_rebuild/briefs`),
   and record which channels restarted.
3. **Vanuatu Peace Corps date.** Done in round 13: 22 July 2024 (Vanuatu Daily Post).
4. **Watch MCC's pages** for a signed Tonga threshold program or a signed Fiji compact, and
   rerun the ledger when FY2026 data for the Pacific is posted.
5. **Briefs for every measured country without a Compact of Free Association**: done in
   rounds 5-16 (21 countries). The three Compact states (Micronesia, Marshall Islands, Palau) and
   Tuvalu are left: the Compact states get most US money under separate treaties, and Tuvalu
   got under $2M a year.

## Not planned
- Anything about Israel or Gaza.
- Locating people or facilities; the graph refuses coordinates.
- Publishing any of this without the owner's yes on the full text.
