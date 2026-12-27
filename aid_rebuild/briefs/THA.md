# Restart brief: Thailand

The US used to pay for aid programs in Thailand. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $100M on average in 2023-24, $45M in 2025 (-55%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Humanitarian | $40M | $8.9M | cut back |
| Peace and security | $24M | $14M | cut back |
| Health | $9.7M | $11M | kept going |
| Program support | $9.0M | $5.1M | cut back |
| Democracy and governance | $8.2M | $3.9M | cut back |
| Education and social services | $4.3M | $3.2M | kept going |
| Economic development | $2.8M | $0.1M | stopped |
| Environment | $1.7M | $0.0M | stopped |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| Peace Corps | Education and social services | the US government itself | 6 | 6 |
| State Department | Emergency relief | charities (NGOs) | 2 | 14 |
| Interior Department | Environment | universities | 1 | 3 |
| State Department | Democracy and rights | companies | 1 | 2 |
| State Department | Democracy and rights | the UN and similar international bodies | 1 | 0 |
| State Department | Democracy and rights | charities (NGOs) | 1 | 2 |
| State Department | Health | companies | 1 | 0 |
| State Department | Health | charities (NGOs) | 1 | 0 |
| State Department | Emergency relief | religious groups | 1 | 5 |
| State Department | Peace and Security | companies | 1 | 1 |

The Peace Corps books every country as about six cost lines (training, medical care, safety and so on), so
its count shows that it is there, not how big it is.

2 more rows are in `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Emergency relief, through charities (NGOs) (2 programs)
- State Department: Health, through charities (NGOs) (1 program)
- State Department: Emergency relief, through religious groups (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- Peace Corps: one country program, booked under education and social services

## Timeline

- 2006-09-28: US military assistance to Thailand, 2006 coup: paused (United States). Nearly $24M suspended under section 508 (CRS: over $29M); about $9.8M of other programs continued. [e-018, e-019, e-020]
- 2008-02-06: US military assistance to Thailand, 2006 coup: government certified aid could resume (United States). Certification that an elected government had taken office, 45 days after the election. FY2008 IMET about $1.1M against $2.4M in FY2006. [e-021, e-022]
- 2014 (month not known): US military assistance to Thailand, 2014 coup: paused (United States). $3.5M FMF and $85K IMET suspended after the 2014 coup (State testimony in June 2014: more than $4.7M); non-military aid and Cobra Gold continued. [e-023, e-024]
- 2019-07-19: US military assistance to Thailand, 2014 coup: government certified aid could resume (United States). [e-025]
- 2025-01-24: Health care and food in the refugee camps on the Thai-Myanmar border: paused (State Department). The IRC's 90-day suspension began; clinics were ordered shut. [g-001, g-002]
- 2025-02: Health care and food in the refugee camps on the Thai-Myanmar border: restarted (State Department). Some health services allowed again in seven camps; hospital referrals, family planning and mental health care stayed suspended. [g-002]
- 2025-07-31: Health care and food in the refugee camps on the Thai-Myanmar border: stopped (State Department). IRC primary health care and most food aid ended. [g-003]

## Other countries' aid

Here:
- China, paid out: Chinese ODF to Thailand fell by US$90.3M to US$175,000 in 2024 upon completion of the Northeast Thailand Oil Pipeline. [d-023, strong]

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
- **monitoring-from-day-one** (strong, 6 sources): Plan third-party monitoring and vetting from the start in restricted places; when it stopped in 2025, food and medicines spoiled and assets were stranded.
- **narrow-first-channel** (strong, 5 sources): The long absences studied (Burma, Vietnam, Ecuador) each ended with one narrow, politically safe program first (health, prosthetics or migrant relief), tied to a diplomatic step, before a full mission came back.
- **ngo-channels-are-the-bridge** (strong, 6 sources): In Cambodia, Thailand, Pakistan and Myanmar, humanitarian, health or NGO programs kept running while aid to the government stopped. In 2025 many local groups ran out of money, so that bridge is weaker now.
- **political-foundation-first** (strong, 2 sources): Put a political strategy and local governance in place before high-cost sector programs; aid conditioned on results, shared with other donors.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
- **rivals-pledge-fast-deliver-less** (strong, 13 sources; disputed by a-aus-119m, d-002, d-007): We found no sign that China filled the 2025 US gap in the Asia-Pacific. It pledged fast and visibly after disasters and gave a few small grants (Cambodian demining, Rohingya cooking gas). How much of its 2025 pledges it has paid is not known. Lowy, CGD and the experts Devex asked all say it has not replaced the US work.
- **start-small** (strong, 5 sources; disputed by b-045): Large, fast reconstruction spending in a live conflict fed waste and corruption; money cannot stand in for time. Start small and grow with absorptive capacity.
- **us-edge-is-grants** (strong, 5 sources; disputed by d-017): Where China is the larger financier, its money is mostly non-concessional loans and much of it was never spent; the US was the region's largest grant donor. A rebuild competes best on grants in health, governance and civil society, not on infrastructure lending.
- **waivers-saved-ally-work** (strong, 4 sources): Ally-relevant war-legacy work (demining, dioxin, Rohingya food) survived through waivers and quick restarts; these are the cheapest footholds for a wider return.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- Here: Thailand: military aid suspended after the 2006 coup, certified back in 2008. First step back: Military programs restored by certification 45 days after the election, at lower amounts.
- Here: Thailand: military aid suspended after the 2014 coup, certified back in 2019. First step back: Certification after an elected government took office.
- Here: Thailand: US-funded care in Myanmar refugee camps paused in January 2025, partly reopened, ended in July. First step back: Some health services in seven camps, allowed again by the State Department in February 2025.
- In the region: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- In the region: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- In the region: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.
- In the region: Indonesia: military training cut in 1992, narrowed back in 1996, restored in 2005. First step back: Expanded IMET limited to human rights and civilian control.
- In the region: Laos: US-funded bomb clearance stopped in January 2025 and restarted about two months later. First step back: State Department grants to the same clearance groups.

## Not settled

12 claims about this place or its region rest on one source or are disputed. The first few:
- Lowy Institute estimates US assistance to Southeast Asia fell 76% in 2025, with terminated projects worth almost $978M; Myanmar ($232M) and the Philippines ($176M) face the largest grant gaps. [a-lowy-sea, one source, not yet confirmed]
- Chinese ODF to Southeast Asia rose by US$1.6B to US$4.9B in 2023 after its lowest recorded level in 2022. [d-010, disputed by d-011]
- Total Chinese ODF to Southeast Asia fell 22.7% to US$3.67B in 2024 from US$4.74B in 2023; 74% of 2024 Chinese ODF (US$2.7B) was non-concessional; Lowy says China is not filling the gap left by traditional donors' cuts. [d-011, disputed by d-010]
- Lowy estimates US assistance to Southeast Asia fell 76% in 2025 (vs 56.9% globally); the US was the region's largest grant donor with 23% of all grants in 2024; estimated terminated US projects total almost US$978M. [d-013, disputed by d-014]
- Lowy's 2025 edition expected the US to cut foreign assistance by 83% in 2025 and projected Southeast Asia ODF to fall about 8% to US$26.5B by 2026. [d-014, disputed by d-013]

## Sources

- a-aus-119m: Australia redirects foreign aid to Pacific and Southeast Asia after US cuts (SBS News). https://www.sbs.com.au/news/article/budget-redirects-foreign-aid-to-pacific-islands-and-southeast-asia-after-trump-aid-cuts/nneoqzs8t
- a-lowy-sea: US aid cuts are hitting Southeast Asia especially hard (Lowy Institute, The Interpreter). https://www.lowyinstitute.org/the-interpreter/us-aid-cuts-are-hitting-southeast-asia-especially-hard
- b-045: The State Department Does Foreign Aid Better (German Marshall Fund). https://www.gmfus.org/download/article/24191
- c-049: Trump's Disaster Aid Rebound (Council on Foreign Relations). https://www.cfr.org/expert-brief/trumps-disaster-aid-rebound
- d-002: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-007: China now favours frequent small grants as big project lending subsides (2026 Pacific Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-pacific-aid-map-report/china-now-favours-frequent-small-grants-as-big-project-lending-subsides
- d-010: Southeast Asia Aid Map: 2025 Key Findings (Lowy Institute). https://seamap.lowyinstitute.org/analysis/2025/key-findings/
- d-011: China is cutting rather than stepping into the gap (2026 Southeast Asia Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/china-is-cutting-rather-than-stepping-into-the-gap
- d-012: Bilateral aid in retreat (2026 Southeast Asia Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/bilateral-aid-in-retreat
- d-013: US aid cuts are hitting Southeast Asia especially hard (Lowy Institute, The Interpreter). https://www.lowyinstitute.org/the-interpreter/us-aid-cuts-are-hitting-southeast-asia-especially-hard
- d-014: Southeast Asia Aid Map: 2025 Key Findings (Lowy Institute). https://seamap.lowyinstitute.org/analysis/2025/key-findings/
- d-016: Hedging bets: Southeast Asia's approach to China's aid (Lowy Institute). https://lowyinstitute.org/publications/hedging-bets-southeast-asia-s-approach-china-s-aid
- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- d-023: China is cutting rather than stepping into the gap (2026 Southeast Asia Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/china-is-cutting-rather-than-stepping-into-the-gap
- d-026: AidData's Global Chinese Development Finance Dataset, Version 3.0 (AidData (William & Mary)). https://www.aiddata.org/data/aiddatas-global-chinese-development-finance-dataset-version-3-0
- d-027: Chasing China: Executive Summary (AidData (William & Mary)). https://docs.aiddata.org/reports/chasing-china/Chasing_China_Executive_Summary.pdf
- d-028: Chinese Assistance Won't Replace USAID. That's a Problem (Center for Global Development). https://www.cgdev.org/blog/chinese-assistance-wont-replace-usaid-thats-problem
- d-029: After USAID exit, China hasn't moved to fill Asia's funding gap (Devex). https://www.devex.com/news/after-usaid-exit-china-hasn-t-moved-to-fill-asia-s-funding-gap-111405
- e-018: U.S. Suspending Some Aid to Thai Authorities in Response to Coup (Washington File) (US Department of State, Bureau of International Information Programs (republished by GlobalSecurity.org)). https://www.globalsecurity.org/military/library/news/2006/09/mil-060928-usia02.htm
- e-019: Thailand: Background and U.S. Relations (RL32593), Jul 24 2008 (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/20080724_RL32593_5812770810e02c68935acb1c6f4dae07ccb431a5.html
- e-020: U.S. Suspending Some Aid to Thai Authorities in Response to Coup (Washington File) (US Department of State, Bureau of International Information Programs (republished by GlobalSecurity.org)). https://www.globalsecurity.org/military/library/news/2006/09/mil-060928-usia02.htm
- e-021: Thailand: Background and U.S. Relations (RL32593), Jul 24 2008 (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/20080724_RL32593_5812770810e02c68935acb1c6f4dae07ccb431a5.html
- e-022: Thailand: Background and U.S. Relations (RL32593), Jul 24 2008 (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/20080724_RL32593_5812770810e02c68935acb1c6f4dae07ccb431a5.html
- e-023: Thailand: Background and U.S. Relations (IF10253), Sept 11 2019 (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/2019-09-11_IF10253_fc07f94fe192a5a384de8bb24d50916aab041821.html
- e-024: Testimony of Scot Marciel, House Foreign Affairs Asia-Pacific Subcommittee (US House of Representatives). https://docs.house.gov/meetings/FA/FA05/20140624/102359/HHRG-113-FA05-Wstate-MarcielS-20140624.PDF
- e-025: Thailand: Background and U.S. Relations (IF10253), Sept 11 2019 (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/2019-09-11_IF10253_fc07f94fe192a5a384de8bb24d50916aab041821.html
- g-001: Myanmar refugees face sudden discharge from Thai hospitals shuttered by US aid freeze (Reuters (republished by The Kathmandu Post)). https://kathmandupost.com/world/2025/01/29/myanmar-refugees-face-sudden-discharge-from-thai-hospitals-shuttered-by-us-aid-freeze
- g-002: Food Running Out for 100,000 Myanmar Refugees After US Aid Freeze (The Irrawaddy). https://www.irrawaddy.com/?p=144231
- g-003: Thailand: Aid Cuts Put Myanmar Refugees at Grave Risk (Human Rights Watch). https://www.hrw.org/news/2025/08/11/thailand-aid-cuts-put-myanmar-refugees-at-grave-risk

