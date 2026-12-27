# Restart brief: Vietnam

The US used to pay for aid programs in Vietnam. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $264M on average in 2023-24, $233M in 2025 (-12%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

One record weighs heavily on that average: $103M of military financing (money for weapons and equipment), booked at once in 2024. Without it the average is $213M and the change is +9%. Source: `fa_ledger/large_items.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Peace and security | $92M | $20M | cut back |
| Health | $51M | $29M | cut back |
| Economic development | $44M | $153M | kept going |
| Education and social services | $31M | $24M | kept going |
| Program support | $24M | $8.7M | cut back |
| Democracy and governance | $20M | -$2.1M | stopped |
| Humanitarian | $1.1M | $0.0M | stopped |
| Everything else (under $1M a year in 2023-24) | $0.6M | -$0.3M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.
A negative amount means the US took back more old money than it agreed to spend new.

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| State Department | Peace and Security | charities (NGOs) | 7 | 12 |
| Peace Corps | Education and social services | the US government itself | 6 | 0 |
| State Department | Health | charities (NGOs) | 4 | 0 |
| State Department | Economic Development | companies | 3 | 0 |
| State Department | Education and social services | charities (NGOs) | 3 | 1 |
| State Department | Health | companies | 3 | 4 |
| Treasury | Economic Development | companies | 3 | 8 |
| Defense Department | Health | the US government itself | 2 | 2 |
| State Department | Democracy and rights | charities (NGOs) | 2 | 0 |
| Interior Department | Environment | charities (NGOs) | 1 | 3 |

The Peace Corps books every country as about six cost lines (training, medical care, safety and so on), so
its count shows that it is there, not how big it is.

6 more rows are in `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Health, through charities (NGOs) (4 programs)
- USAID: Health, through charities (NGOs) (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- Peace Corps: one country program, booked under education and social services

## Timeline

- 1991-04: Humanitarian aid and USAID office in Vietnam after normalization: restarted (United States). Humanitarian aid, mainly prosthetics. [a-vnm-return]
- 1994-02-03: Humanitarian aid and USAID office in Vietnam after normalization: agreement (United States). Trade embargo ended. [a-vnm-return]
- 2000-11: Humanitarian aid and USAID office in Vietnam after normalization: reopened (USAID). USAID opened an office in Hanoi; programs grew from under $2M (1996) to over $8M (2001). [a-vnm-return]
- 2025-03: USAID country program, Vietnam: cut back (United States). CGD estimate, about 65% of the program. [a-cgd-vnm]
- 2025-03-20: War-legacy work: unexploded ordnance, dioxin cleanup, disability: restarted (United States). Vietnam's foreign ministry said the projects resumed after a brief halt. [a-vnm-legacy]

## Other countries' aid

Here:
- China, paid out: China is only Vietnam's fifth-largest development partner, about 11% of total ODF, and has fallen below 2% of annual ODF since 2020; 84% of Chinese spending was energy. [d-024, strong]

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
- **gains-need-presence** (strong, 3 sources): Stabilization gains rarely outlasted the physical presence of US personnel; build with local authorities that will stay.
- **local-partners-lost-first** (strong, 4 sources): Local partners are hard to rebuild: they were a small, disputed share of funding before 2025, and in a small 2025 survey over half of local peacebuilding groups had run out of money or expected to.
- **narrow-first-channel** (strong, 5 sources): The long absences studied (Burma, Vietnam, Ecuador) each ended with one narrow, politically safe program first (health, prosthetics or migrant relief), tied to a diplomatic step, before a full mission came back.
- **ngo-channels-are-the-bridge** (strong, 6 sources): In Cambodia, Thailand, Pakistan and Myanmar, humanitarian, health or NGO programs kept running while aid to the government stopped. In 2025 many local groups ran out of money, so that bridge is weaker now.
- **political-foundation-first** (strong, 2 sources): Put a political strategy and local governance in place before high-cost sector programs; aid conditioned on results, shared with other donors.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
- **rivals-pledge-fast-deliver-less** (strong, 13 sources; disputed by a-aus-119m, d-002, d-007): We found no sign that China filled the 2025 US gap in the Asia-Pacific. It pledged fast and visibly after disasters and gave a few small grants (Cambodian demining, Rohingya cooking gas). How much of its 2025 pledges it has paid is not known. Lowy, CGD and the experts Devex asked all say it has not replaced the US work.
- **surge-corps-never-funded** (strong, 7 sources): Staff, not money, binds a rebuild. The standing civilian surge forces set up after 2004 were never fully staffed or funded, and rotations erased memory.
- **us-edge-is-grants** (strong, 5 sources; disputed by d-017): Where China is the larger financier, its money is mostly non-concessional loans and much of it was never spent; the US was the region's largest grant donor. A rebuild competes best on grants in health, governance and civil society, not on infrastructure lending.
- **waivers-saved-ally-work** (strong, 4 sources): Ally-relevant war-legacy work (demining, dioxin, Rohingya food) survived through waivers and quick restarts; these are the cheapest footholds for a wider return.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- Here: Vietnam: humanitarian aid in 1991, USAID office in 2000. First step back: $1M of humanitarian aid, mainly prosthetics, in 1991.
- In the region: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- In the region: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- In the region: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.
- In the region: Indonesia: military training cut in 1992, narrowed back in 1996, restored in 2005. First step back: Expanded IMET limited to human rights and civilian control.
- In the region: Laos: US-funded bomb clearance stopped in January 2025 and restarted about two months later. First step back: State Department grants to the same clearance groups.

## Not settled

12 claims about this place or its region rest on one source or are disputed. The first few:
- CGD estimated USAID award cancellations cut about 65% of the Vietnam country program, about $64M of FY24-25 obligations. [a-cgd-vnm, one source, not yet confirmed]
- Lowy Institute estimates US assistance to Southeast Asia fell 76% in 2025, with terminated projects worth almost $978M; Myanmar ($232M) and the Philippines ($176M) face the largest grant gaps. [a-lowy-sea, one source, not yet confirmed]
- Tuoi Tre News reported that Vietnam's Ministry of Foreign Affairs confirmed on Thursday 20 March 2025 that several US-funded war-legacy projects had resumed after a nearly two-month pause, including UXO clearance and dioxin cleanup at Bien Hoa Airport. A USAID-supported project for people with disabilities (2021-2026, more than $5.6 million) also resumed. [a-vnm-legacy, one source, not yet confirmed]
- Komer (RAND R-967-ARPA, 1972) argued pacification failed for years because it was everybody's business and nobody's, and recommended unified management and ad hoc autonomous organizations for programs outside agency repertoires. [c-032, disputed by c-033]
- A Canadian Forces College paper (Bennett) notes poor South Vietnamese management, questionable 1967 pacification figures, and Phoenix's condemnation as an 'assassination program', while crediting CORDS with the Accelerated Pacification Campaign's success. [c-033, disputed by c-032]

## Sources

- a-aus-119m: Australia redirects foreign aid to Pacific and Southeast Asia after US cuts (SBS News). https://www.sbs.com.au/news/article/budget-redirects-foreign-aid-to-pacific-islands-and-southeast-asia-after-trump-aid-cuts/nneoqzs8t
- a-cgd-vnm: USAID Cuts: New Estimates at the Country Level (Center for Global Development (Sandefur, Kenny)). https://www.cgdev.org/blog/usaid-cuts-new-estimates-country-level
- a-lowy-sea: US aid cuts are hitting Southeast Asia especially hard (Lowy Institute, The Interpreter). https://www.lowyinstitute.org/the-interpreter/us-aid-cuts-are-hitting-southeast-asia-especially-hard
- a-vnm-legacy: US-funded war legacy projects resume in Vietnam after brief halt (Tuoi Tre News). https://news.tuoitre.vn/us-funded-war-legacy-projects-resume-in-vietnam-after-brief-halt-10385403.htm
- a-vnm-return: The Vietnam-U.S. Normalization Process (IB98033) (Congressional Research Service via EveryCRSReport). https://www.everycrsreport.com/files/20030103_IB98033_9c7c83803d3b12bf4e3896e3bea81d749ec6722e.html
- c-032: Bureaucracy Does Its Thing (R-967-ARPA) (RAND Corporation (via DTIC)). https://apps.dtic.mil/sti/pdfs/AD0770405.pdf
- c-033: Pacification Operations in Vietnam (MDS research paper) (Canadian Forces College). https://www.cfc.forces.gc.ca/259/290/297/286/bennett.pdf
- d-002: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-007: China now favours frequent small grants as big project lending subsides (2026 Pacific Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-pacific-aid-map-report/china-now-favours-frequent-small-grants-as-big-project-lending-subsides
- d-010: Southeast Asia Aid Map: 2025 Key Findings (Lowy Institute). https://seamap.lowyinstitute.org/analysis/2025/key-findings/
- d-011: China is cutting rather than stepping into the gap (2026 Southeast Asia Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/china-is-cutting-rather-than-stepping-into-the-gap
- d-012: Bilateral aid in retreat (2026 Southeast Asia Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/bilateral-aid-in-retreat
- d-016: Hedging bets: Southeast Asia's approach to China's aid (Lowy Institute). https://lowyinstitute.org/publications/hedging-bets-southeast-asia-s-approach-china-s-aid
- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- d-024: Hedging bets: Southeast Asia's approach to China's aid (Lowy Institute). https://lowyinstitute.org/publications/hedging-bets-southeast-asia-s-approach-china-s-aid
- d-026: AidData's Global Chinese Development Finance Dataset, Version 3.0 (AidData (William & Mary)). https://www.aiddata.org/data/aiddatas-global-chinese-development-finance-dataset-version-3-0
- d-027: Chasing China: Executive Summary (AidData (William & Mary)). https://docs.aiddata.org/reports/chasing-china/Chasing_China_Executive_Summary.pdf
- d-028: Chinese Assistance Won't Replace USAID. That's a Problem (Center for Global Development). https://www.cgdev.org/blog/chinese-assistance-wont-replace-usaid-thats-problem
- d-029: After USAID exit, China hasn't moved to fill Asia's funding gap (Devex). https://www.devex.com/news/after-usaid-exit-china-hasn-t-moved-to-fill-asia-s-funding-gap-111405

