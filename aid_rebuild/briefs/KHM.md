# Restart brief: Cambodia

The US used to pay for aid programs in Cambodia. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $134M on average in 2023-24, $77M in 2025 (-43%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Health | $37M | $37M | kept going |
| Economic development | $31M | $19M | cut back |
| Democracy and governance | $27M | $0.1M | stopped |
| Program support | $18M | $6.5M | cut back |
| Peace and security | $12M | $9.7M | kept going |
| Education and social services | $8.3M | $3.6M | cut back |
| Humanitarian | $1.0M | $0.0M | stopped |
| Everything else (under $1M a year in 2023-24) | $0.3M | $0.0M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| Peace Corps | Education and social services | the US government itself | 6 | 6 |
| State Department | Health | companies | 3 | 0 |
| State Department | Health | charities (NGOs) | 3 | 0 |
| State Department | Peace and Security | charities (NGOs) | 3 | 10 |
| State Department | Health | the UN and similar international bodies | 1 | 0 |
| State Department | Peace and Security | the UN and similar international bodies | 1 | 1 |
| USAID | Democracy and rights | charities (NGOs) | 1 | 17 |
| USAID | Economic Development | companies | 1 | 8 |
| USAID | Education and social services | universities | 1 | 1 |
| USAID | Health | companies | 1 | 9 |

The Peace Corps books every country as about six cost lines (training, medical care, safety and so on), so
its count shows that it is there, not how big it is.

1 more rows are in `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Health, through charities (NGOs) (3 programs)
- State Department: Health, through the UN and similar international bodies (1 program)
- USAID: Health, through charities (NGOs) (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- Peace Corps: one country program, booked under education and social services

## Timeline

- 1997-07: US assistance to Cambodia's central government: paused (United States). Assistance suspended for one month after the 5 July 1997 coup. [e-001]
- 1997-08: US assistance to Cambodia's central government: restarted (United States). Humanitarian share of the year's aid restored first (Human Rights Watch). [e-003]
- 1998 (month not known): US assistance to Cambodia's central government: removed (US Congress). Appropriations barred most aid to the central government, with health, HIV, education and other exceptions. [e-004, e-005]
- 2005-08: US assistance to Cambodia's central government: allowed to continue (United States). Foreign Military Financing allowed for border control and counterterrorism. [e-006]
- 2007-02: US assistance to Cambodia's central government: restarted (United States). Ten-year ban on direct bilateral aid lifted; about $56M that year (Cambodia Daily). [e-007, e-009]
- 2018-02-27: US assistance to Cambodia's central government: paused (United States). Several Treasury, USAID and military programs for the government suspended or curtailed after the Senate elections. [e-010]
- 2025-01-24: Mine and unexploded-ordnance clearance support: paused (United States). [a-khm-freeze]
- 2025-02: Mine and unexploded-ordnance clearance support: another donor promised money (China). Announced about two weeks after the US freeze; disbursement not confirmed. [a-chn-khm]
- 2025-02: Mine and unexploded-ordnance clearance support: allowed to continue (United States). Waiver let scheduled aid continue to November 2025. [a-khm-waiver]
- 2025-03: USAID country program, Cambodia: stopped (United States). CGD estimate, about 98% of the program. [a-cgd-khm]
- 2025-09-29: Mine and unexploded-ordnance clearance support: restarted (United States). New money for November 2025 to April 2026. [a-khm-waiver]

## Other countries' aid

Here:
- China, announced: China's embassy notified Cambodia of a US$4.4M grant for a year-long mine and UXO clearance project in February 2025, during the US freeze; CMAC had received about US$2M a year from the US. [d-030, weaker]
- China, paid out: China's share of Cambodia's ODF was 28% in 2023, down from 45% in 2021; 89% of Chinese support was loans, 59% of those concessional; China, Japan and ADB together are almost 60% of Cambodia's ODF since 2015. [d-018, strong]

Across the region:
- China, signed up to: AidData's GCDF 3.0 captures 20,985 Chinese-financed projects in 165 low- and middle-income countries worth US$1.34 trillion, organised by commitment year 2000-2021, with implementation detail to 2023. [d-026, strong]
- China, signed up to: AidData reports China's global ODA commitments fell to US$1.9B in 2023, the lowest in two decades; its ODA budget in a typical year is about US$5.7B; the ODA share of China's portfolio fell from 22% in 2000 to 1% in 2023; it lends about $21 per grant dollar to developing countries. [d-027, strong]
- China, paid out: Chinese ODF to Southeast Asia rose by US$1.6B to US$4.9B in 2023 after its lowest recorded level in 2022. [d-010, strong]
- China, paid out: Total Chinese ODF to Southeast Asia fell 22.7% to US$3.67B in 2024 from US$4.74B in 2023; 74% of 2024 Chinese ODF (US$2.7B) was non-concessional; Lowy says China is not filling the gap left by traditional donors' cuts. [d-011, strong]
- China, paid out: Total ODF to Southeast Asia fell 9.8% to US$26.1B in 2024; ODF from traditional bilateral partners is projected to fall at least another US$1.76B in 2025; Japan had the largest 2024 drop (US$1.5B) and China the second largest (US$1.1B). [d-012, strong]
- China, paid out: China implemented US$3B of ODF in Southeast Asia in 2022, down from more than US$9B in 2015; its share of annual ODF fell from 25% to 11%. [d-016, strong]
- China, paid out: A CGD analysis estimates China's finance on a grant-equivalent basis at US$5-8B versus roughly US$63B for the US (no period stated), and calls China's efforts to replace US aid 'largely cosmetic'. [d-028, weaker]
- China, paid out: Devex found none of 10 experts could name an Asian project where China directly replaced USAID funding; an academic quoted put China's 2024 foreign aid budget at US$3.5B. [d-029, weaker]

## Lessons from past cases

Strong means at least two sources and one claim checked twice. Weaker means less than that.

- **appropriations-not-the-limit** (strong, 4 sources): After 2025 Congress kept foreign-aid money near prior levels under new accounts, but obligations and disbursements collapsed; delivery capacity, not legal authority, is the binding limit.
- **certification-after-election** (strong, 4 sources): After the coups in Thailand (2006, 2014) and Fiji (2006), military aid came back when the State Department certified an elected government, five weeks to four months after the vote. In Thailand in 2008 the first restored amounts were below the pre-cut level. Know the certification route before a restart is needed.
- **dod-cannot-substitute** (strong, 10 sources; disputed by c-049): DoD's own aid authorities are narrow, small and shrinking, and need a civilian partner to assess needs and distribute; military lift helps only beside a civilian team.
- **gains-need-presence** (strong, 3 sources): Stabilization gains rarely outlasted the physical presence of US personnel; build with local authorities that will stay.
- **local-partners-lost-first** (strong, 4 sources): Local partners are hard to rebuild: they were a small, disputed share of funding before 2025, and in a small 2025 survey over half of local peacebuilding groups had run out of money or expected to.
- **narrow-first-channel** (strong, 5 sources): The long absences studied (Burma, Vietnam, Ecuador) each ended with one narrow, politically safe program first (health, prosthetics or migrant relief), tied to a diplomatic step, before a full mission came back.
- **ngo-channels-are-the-bridge** (strong, 6 sources): In Cambodia, Thailand, Pakistan and Myanmar, humanitarian, health or NGO programs kept running while aid to the government stopped. In 2025 many local groups ran out of money, so that bridge is weaker now.
- **political-foundation-first** (strong, 2 sources): Put a political strategy and local governance in place before high-cost sector programs; aid conditioned on results, shared with other donors.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
- **rivals-pledge-fast-deliver-less** (strong, 13 sources; disputed by a-aus-119m, d-002, d-007): We found no sign that China filled the 2025 US gap in the Asia-Pacific. It pledged fast and visibly after disasters and gave a few small grants (Cambodian demining, Rohingya cooking gas). How much of its 2025 pledges it has paid is not known. Lowy, CGD and the experts Devex asked all say it has not replaced the US work.
- **start-small** (strong, 5 sources; disputed by b-045): Large, fast reconstruction spending in a live conflict fed waste and corruption; money cannot stand in for time. Start small and grow with absorptive capacity.
- **surge-corps-never-funded** (strong, 7 sources): Staff, not money, binds a rebuild. The standing civilian surge forces set up after 2004 were never fully staffed or funded, and rotations erased memory.
- **us-edge-is-grants** (strong, 5 sources; disputed by d-017): Where China is the larger financier, its money is mostly non-concessional loans and much of it was never spent; the US was the region's largest grant donor. A rebuild competes best on grants in health, governance and civil society, not on infrastructure lending.
- **waivers-saved-ally-work** (strong, 4 sources): Ally-relevant war-legacy work (demining, dioxin, Rohingya food) survived through waivers and quick restarts; these are the cheapest footholds for a wider return.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- Here: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- Here: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.
- In the region: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- In the region: Indonesia: military training cut in 1992, narrowed back in 1996, restored in 2005. First step back: Expanded IMET limited to human rights and civilian control.
- In the region: Laos: US-funded bomb clearance stopped in January 2025 and restarted about two months later. First step back: State Department grants to the same clearance groups.
- In the region: Thailand: military aid suspended after the 2006 coup, certified back in 2008. First step back: Military programs restored by certification 45 days after the election, at lower amounts.
- In the region: Thailand: military aid suspended after the 2014 coup, certified back in 2019. First step back: Certification after an elected government took office.

## Not settled

18 claims about this place or its region rest on one source or are disputed. The first few:
- CGD estimated USAID award cancellations cut about 98% of the Cambodia country program, about $59M of FY24-25 obligations. [a-cgd-khm, one source, not yet confirmed]
- China announced $4.4M for a year-long Cambodian mine/UXO clearance project about two weeks after the US freeze; this was a pledge, disbursement unconfirmed. [a-chn-khm, one source, not yet confirmed]
- The 24 Jan 2025 State freeze suspended US grants to Cambodia's mine action centre (CMAC), which halted work in eight provinces and planned to furlough 210 of ~1,700 staff; CMAC gets about $2M/yr from the US. [a-khm-freeze, one source, not yet confirmed]
- A waiver soon after the freeze let $6.36M of scheduled US demining aid continue through Nov 2025; on 29 Sep 2025 the US Embassy announced a further $675,000 for Nov 2025-Apr 2026. US support since 1993 exceeds $220M. [a-khm-waiver, one source, not yet confirmed]
- Lowy Institute estimates US assistance to Southeast Asia fell 76% in 2025, with terminated projects worth almost $978M; Myanmar ($232M) and the Philippines ($176M) face the largest grant gaps. [a-lowy-sea, one source, not yet confirmed]

## Sources

- a-aus-119m: Australia redirects foreign aid to Pacific and Southeast Asia after US cuts (SBS News). https://www.sbs.com.au/news/article/budget-redirects-foreign-aid-to-pacific-islands-and-southeast-asia-after-trump-aid-cuts/nneoqzs8t
- a-cgd-khm: USAID Cuts: New Estimates at the Country Level (Center for Global Development (Sandefur, Kenny)). https://www.cgdev.org/blog/usaid-cuts-new-estimates-country-level
- a-chn-khm: Beijing announces $4.4 million in funding for landmine clearance in Cambodia (Radio Free Asia). https://rfa.org/english/cambodia/2025/02/10/cambodia-china-mine-clearance-grant/
- a-khm-freeze: Beijing announces $4.4 million in funding for landmine clearance in Cambodia (Radio Free Asia). https://rfa.org/english/cambodia/2025/02/10/cambodia-china-mine-clearance-grant/
- a-khm-waiver: U.S. renews foreign aid funding to clear land mines in Cambodia (PBS NewsHour (AP)). https://www.pbs.org/newshour/world/u-s-renews-foreign-aid-funding-to-clear-land-mines-in-cambodia
- a-lowy-sea: US aid cuts are hitting Southeast Asia especially hard (Lowy Institute, The Interpreter). https://www.lowyinstitute.org/the-interpreter/us-aid-cuts-are-hitting-southeast-asia-especially-hard
- b-045: The State Department Does Foreign Aid Better (German Marshall Fund). https://www.gmfus.org/download/article/24191
- c-049: Trump's Disaster Aid Rebound (Council on Foreign Relations). https://www.cfr.org/expert-brief/trumps-disaster-aid-rebound
- d-002: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-007: China now favours frequent small grants as big project lending subsides (2026 Pacific Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-pacific-aid-map-report/china-now-favours-frequent-small-grants-as-big-project-lending-subsides
- d-010: Southeast Asia Aid Map: 2025 Key Findings (Lowy Institute). https://seamap.lowyinstitute.org/analysis/2025/key-findings/
- d-011: China is cutting rather than stepping into the gap (2026 Southeast Asia Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/china-is-cutting-rather-than-stepping-into-the-gap
- d-012: Bilateral aid in retreat (2026 Southeast Asia Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/bilateral-aid-in-retreat
- d-016: Hedging bets: Southeast Asia's approach to China's aid (Lowy Institute). https://lowyinstitute.org/publications/hedging-bets-southeast-asia-s-approach-china-s-aid
- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- d-018: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- d-026: AidData's Global Chinese Development Finance Dataset, Version 3.0 (AidData (William & Mary)). https://www.aiddata.org/data/aiddatas-global-chinese-development-finance-dataset-version-3-0
- d-027: Chasing China: Executive Summary (AidData (William & Mary)). https://docs.aiddata.org/reports/chasing-china/Chasing_China_Executive_Summary.pdf
- d-028: Chinese Assistance Won't Replace USAID. That's a Problem (Center for Global Development). https://www.cgdev.org/blog/chinese-assistance-wont-replace-usaid-thats-problem
- d-029: After USAID exit, China hasn't moved to fill Asia's funding gap (Devex). https://www.devex.com/news/after-usaid-exit-china-hasn-t-moved-to-fill-asia-s-funding-gap-111405
- d-030: Beijing announces $4.4 million in funding for landmine clearance in Cambodia (Radio Free Asia). https://rfa.org/english/cambodia/2025/02/10/cambodia-china-mine-clearance-grant/
- e-001: Congressional Record H5840, 28 July 1997 (H.Res. on Cambodia) (US Congress (govinfo)). https://www.govinfo.gov/content/pkg/CREC-1997-07-28/html/CREC-1997-07-28-pt1-PgH5840-2.htm
- e-003: Cambodia: Aftermath of the Coup, ch. VII Response of the International Community (Human Rights Watch). https://www.hrw.org/legacy/reports/1997/cambodia/Cambodia-06.htm
- e-004: Cambodia: Background and U.S. Relations (RL32986), Feb 20 2008 (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/20080220_RL32986_fd2f8b5c814612ca3ad2309dd2eb1b86595b53b6.html
- e-005: Cambodia: Background and U.S. Relations (RL32986), Feb 20 2008 (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/20080220_RL32986_fd2f8b5c814612ca3ad2309dd2eb1b86595b53b6.html
- e-006: Cambodia: Background and U.S. Relations (RL32986), Feb 20 2008 (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/20080220_RL32986_fd2f8b5c814612ca3ad2309dd2eb1b86595b53b6.html
- e-007: Cambodia: Background and U.S. Relations (RL32986), Feb 20 2008 (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/20080220_RL32986_fd2f8b5c814612ca3ad2309dd2eb1b86595b53b6.html
- e-009: US Lifts Prohibition on Direct Funding of Gov't (The Cambodia Daily). https://english.cambodiadaily.com/news/us-lifts-prohibition-on-direct-funding-of-govt-73151/?amp=1
- e-010: Statement from the Press Secretary on the Reduction of Assistance to the Government of Cambodia (The White House (archived)). https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-reduction-assistance-government-cambodia

