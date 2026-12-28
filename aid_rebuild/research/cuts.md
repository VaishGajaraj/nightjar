# A. Where US aid was cut, what was lost, who filled gaps

Research date 2026-12-19. Claims and labels are in `../data/claims.jsonl`; ids in brackets.

## 1. Timeline of the 2025-26 dismantling

| Date | Step | Claim |
|---|---|---|
| 2025-01-20 | EO 14169 pauses new development-aid obligations and disbursements for a 90-day review | [a-eo14169] confirmed |
| 2025-01-24 | State freezes nearly all foreign aid (date cited by RFA) | [a-khm-freeze] likely |
| 2025-02-26 | Government court filing, per Devex: ~5,800 USAID and 4,100 State awards slated for termination | [a-court-feb26] likely |
| 2025-03-10 | Secretary of State says 83% of USAID programs (5,200 contracts) cancelled and ~1,000 kept | [a-rubio-83] likely |
| 2025-03-28 | Reduction-in-force notices: most USAID staff out by Jul 1, the rest by Sep 2 | [a-crs-rif] confirmed |
| 2025-07-01 | USAID stops implementing aid; State takes over the remaining programs. USAID is still in statute (22 USC 6563) | [a-jul1] confirmed |
| 2025-07 | Rescissions Act (P.L. 119-28) cuts ~$7.9B of foreign-affairs funds, with carve-outs for HIV/TB/malaria, the PRC-influence fund and food aid | [a-rescission-act] confirmed |
| 2025-08-29 | $4.9B "pocket rescission" proposal | [a-pocket] likely |
| 2025-12-29 | US pledges $2B to an OCHA umbrella fund covering 17 countries; Afghanistan excluded | [a-ocha-2b] likely |
| 2026-01 | Order to stop funding or participating in 31 UN entities and 66 other international bodies | [a-io-exit] confirmed |
| 2026-02-03 | FY2026 act (P.L. 119-75): $50.07B NSRP, ~$35.0B foreign aid (-3.6%). New NSIP account ($6.77B) and International Humanitarian Assistance account ($5.40B) replace DA, ESF, IDA and MRA | [a-fy26-approps], [a-fy26-accounts] confirmed |
| 2026-03/04 | GAO: ~6,780 of 7,510 USAID awards terminated; staff fell from 13,600 to 241 | [a-gao-6780], [a-gao-staff] confirmed |
| 2026-10-01 | Health aid moves to bilateral "America First" MOUs: 35-36 countries, ~$14-15.9B over five years | [a-npr-oct1], [a-af-health-mou] likely |

The key structural point is that Congress kept appropriations close to prior levels, but obligations and disbursements collapsed. Pew counts FY2025 disbursements at $47.3B, down from $73.5B, and only ~$7B in FY2026 through July [a-pew-disb]. CGD finds Development Assistance obligations down 82%, IDA down 67.5% and Global Health Programs down 34% [a-cgd-accounts]. For a rebuild, the binding constraint is delivery capacity (staff, mechanisms, award data), not legal authority.

## 2. Country and sector magnitude

USAID's new obligations (money newly promised) by country, from ForeignAssistance.gov's own
data: the FY2023-24 average against FY2025 [fa-usaid-*]. This counts new promises, not ended
awards, and FY2025 may still be incomplete in the file.

| Country | FY2023-24 average, $M | FY2025, $M | Fall |
|---|---|---|---|
| Bangladesh | 401.8 | 184.6 | 54% |
| Burma (Myanmar) | 244.4 | 20.5 | 92% |
| Nepal | 175.6 | 3.9 | 98% |
| Philippines | 174.4 | 21.0 | 88% |
| Indonesia | 158.0 | 57.0 | 64% |
| Vietnam | 146.4 | 109.9 | 25% |
| Cambodia | 102.5 | 34.6 | 66% |
| Sri Lanka | 66.7 | 15.3 | 77% |
| Laos | 47.9 | 8.9 | 81% |
| PNG | 47.4 | 8.8 | 81% |
| Palau, Vanuatu, Solomons and Fiji together | 11.7 | 2.5 | 79% |

Worldwide, GAO counts about 6,780 of 7,510 USAID awards ended between January 2025 and March
2026 [a-gao-6780].

Earlier versions of this table used CGD's and Lowy's estimates of cancelled awards. Both were
built from a list of ended awards that reached the public only through news reports, so they
were withdrawn on 27 December 2026 (`../data/withdrawn.jsonl`).

**Pacific:** About 80% of US aid goes to the Compact states through Interior and was largely spared. Elsewhere the US was a minor donor (~$42M/yr), but HIV and journalism programs in PNG and Fiji vanished [a-lowy-pacific].

**Sectors:** The FY24 to FY25 fall in disbursements was -60% for peace and security, -37% for democracy, rights and governance, -30% for humanitarian and -28% for health [a-pew-disb]. On TB, the US provided ~50% of donor funding, and Cambodia had >30% of its TB funds from USAID [a-who-tb].

**Ally and war-legacy programs:** These partly survived through waivers or resumption.
- Vietnam's Bien Hoa dioxin and UXO work resumed on 20 Mar 2025 [a-vnm-legacy].
- Cambodian demining continued on a $6.36M waiver plus a new $675K grant [a-khm-waiver].
- Rohingya food was rescued with $73M to WFP [a-bgd-73m].

**Afghanistan:** Effectively zeroed. Only three programs remain [a-afg-terminated].

**Africa and Latin America (brief):** DRC, Ethiopia, Uganda, Liberia and Colombia are the biggest cases. Ghana, Namibia and Zimbabwe declined the health MOUs [a-npr-oct1].

## 3. Who filled gaps (pledged vs delivered)

| Donor | Where | What | Status |
|---|---|---|---|
| China | Cambodia demining | $4.4M, one year, ~2 weeks after the freeze | Pledge [a-chn-khm] |
| China | Myanmar quake | ~$13.9M first batch sent; 1bn yuan (~$137M) pledged, against US $9M | Mostly pledge [a-chn-mmr] |
| Australia | Pacific and SE Asia | A$119M redirected, incl. A$5M for HIV in PNG, Fiji and the Philippines | Reallocated from multilateral funds, not new money [a-aus-119m] |
| Quad, EU, Russia | Myanmar quake | >$20M joint Quad pledge; EU $2.7M; Russia sent rescuers | Pledges and deployments [a-csis-chn] |

Counter-evidence that gaps were not filled:
- Lowy finds China had "so far" not rushed into the Pacific; it gives no trend for Japan or New Zealand [a-lowy-nofill].
- 26 of 34 DAC donors made record cuts in 2025 [a-lowy-26of34].
- Germany, the UK, Japan and Saudi Arabia also cut humanitarian funding [a-cfr-cutters].
- Total DAC ODA fell 23.1% in real terms [a-oecd-23].

China's gains show up mainly as narrative and visibility, not documented large disbursements.

## 4. Historical cut-and-return cases

| Country | Removed | Return | What return looked like | Claims |
|---|---|---|---|---|
| Burma/Myanmar | 1988 (all economic aid halted) | Limited health aid from Bangkok in 2003; mission re-establishment announced 4 Apr 2012 | $600K startup; 5-7 US direct hires and 8-10 local staff; funds only via US and international organizations; ~$38M/yr; civil society, governance, reconciliation | [a-mmr-2012] confirmed |
| Vietnam | Post-1975 (Congress opposed aid in 1977) | $1M prosthetics in 1991; embargo lifted 1994; embassy 1995; USAID office Nov 2000 | Humanitarian aid first, tied to POW/MIA cooperation; <$2M to >$8M by 2001 | [a-vnm-return] confirmed |
| Ecuador | Dec 2013-2014 (non-renewal) | MOU 15 May 2019; presence re-established Nov 2020 | 8-area MOU; started with $30M for the Venezuelan migrant response | [a-bol-ecu-2013], [a-ecu-mou-2019] likely; [a-ecu-2020] confirmed |
| Bolivia | USAID expelled May 2013 (DEA 2008) | Ambassadors and DEA restored Feb 2026; health MOU signed via State, not USAID | Security and health first | [a-bol-2026], [a-af-health-mou] likely |
| Russia | Ordered out by 1 Oct 2012 | None | ~$50M/yr program lost | [a-rus-2012] likely |
| Niger | Aid paused 5 Aug 2023; coup designation 10 Oct 2023 (sec. 7008) | Not restored | Humanitarian, food and health aid continued | [a-ner-2023] likely |
| Afghanistan | Aug 2021 (government-to-government aid ends); 2025 (near-total termination) | None | Only 3 education/survey programs remain | [a-afg-terminated] confirmed |

**Pattern:** The long absences here ended with a narrow, politically safe channel first: humanitarian aid, migrants, health or counternarcotics. Each was tied to a diplomatic quid pro quo and run through NGOs or multilaterals before any government-to-government work.

## 5. Data standards (candidate ontology axes)

- **OECD DAC CRS purpose codes.** 5 digits; the first 3 give the DAC sector. Non-sector-allocable aid is reported separately [a-std-dac]. Codelists: https://search.oecd.org/dac/financing-sustainable-development/development-finance-standards/dacandcrscodelists.htm
- **IATI.** Replicates the DAC codes. Its SectorVocabulary also allows COFOG, SDG goals, targets and indicators, and IASC clusters [a-std-iati-vocab]. https://iati-standard.readthedocs.io/en/latest/codelists/Sector.html
- **US SPSD and ForeignAssistance.gov.** The USG sector field is based on SPSD and is cross-walked to DAC codes [a-std-spsd]. Its 2006 framework objectives are Peace & Security, Governing Justly & Democratically, Investing in People, Economic Growth and Humanitarian Assistance, plus Program Management [a-std-framework]. Note that FY2026 account names changed (NSIP, IHA) [a-fy26-accounts].
- **IASC clusters.** Introduced in 2005. There were 11 clusters plus 4 protection areas of responsibility, now being consolidated to 8 under the "Humanitarian Reset" [a-std-clusters-11], [a-std-clusters-8].

Ontology implication: country x DAC sector x mechanism x time, with versioned crosswalks (US and UN taxonomies both changed in 2025-26).

## Where sources disagree

- **Terminated-award counts** differ by date and definition:
  - 5,800 USAID awards slated for termination (Feb 26 court filing, per Devex)
  - 5,200 contracts, 83% (Mar 10, Secretary of State)
  - 5,341 awards worth $75.9B (Mar 24, SIGAR)
  - ~6,780 of 7,510 (GAO, to Mar 2026)
- **Retained portfolio:** ~500 (court filing), ~1,000 (Secretary of State), and 1,504 programs worth $51.5B (State OIG, Sep 2025). GAO puts the active value at $52.1B.
- **OECD figures:** OECD reports a 23.1% real-terms fall. Al Jazeera's nominal totals imply ~19% overall and ~54% for the US, against its stated "nearly 57%".
- **Health MOUs:** NPR counted 35 countries and ~$14B (Oct). KFF counted 36 countries and $15.9B (Dec). This is a timing difference.
- **China's Myanmar quake aid:** $13.8M (CSIS) vs $13.9M first batch plus a ~$137M pledge (RFA).
- **Measures differ:** Pew counts disbursements, CGD obligations and outlays, and the Secretary's "83%" a program count. Don't compare them directly.

## What I could not verify

- The outcome of the $4.9B pocket rescission (GAO opinion or litigation).
- Whether USAID has been legally abolished.
- The full list of 17 countries in the OCHA fund, and whether Myanmar is included.
- The Rohingya ration-cut figures ($12 to $6 per month): seen in headlines only.
- The exact Bolivia expulsion date (May 2013, via Devex only).
- Ecuador's 2025 status after the dismantling.
- Donor-level OECD 2025 figures for the UK, Germany, France, the Netherlands, Japan, Korea and Australia: the page did not render.
- Japan's and Korea's specific gap-filling in Asia: no primary evidence found.
- The top-level DAC blocks (100-998): from memory, unverified.
- The current SPSD category list: no state.gov page found. The SPSD claim was read on a mirror, and the Niger statement on a mirror rather than state.gov.

**Review flags:** Nothing classified; court material used only via news; no private individuals; Israel/Gaza/West Bank excluded.
