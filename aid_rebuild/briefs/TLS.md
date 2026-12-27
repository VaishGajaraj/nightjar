# Restart brief: Timor-Leste

The US used to pay for aid programs in Timor-Leste. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $29M on average in 2023-24, $14M in 2025 (-52%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Democracy and governance | $10M | $3.8M | cut back |
| Program support | $7.0M | $3.0M | cut back |
| Economic development | $4.5M | $3.5M | kept going |
| Health | $2.8M | $1.3M | cut back |
| Humanitarian | $2.5M | $0.0M | stopped |
| Education and social services | $2.1M | $2.2M | kept going |
| Everything else (under $1M a year in 2023-24) | $0.4M | $0.4M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.

MCC (the Millennium Challenge Corporation) signs large deals that run for years, so it is counted by money actually spent: $8.6M in 2024, $7.8M in 2025 (kept going).

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| Peace Corps | Education and social services | the US government itself | 6 | 6 |
| Millennium Challenge Corporation | Health | the US government itself | 2 | 3 |
| State Department | Health | charities (NGOs) | 1 | 0 |

The Peace Corps books every country as about six cost lines (training, medical care, safety and so on), so
its count shows that it is there, not how big it is.

Full table: `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Health, through charities (NGOs) (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- Millennium Challenge Corporation: Health (2 programs)
  - Not a starting point: the record `tls:mcc-compact` says this program was ended (since 2025-12). MCC still paid out money in 2025 and 2026 while it closed the compact (closure date 20 April 2026), so the spending data shows it as running.
- Peace Corps: one country program, booked under education and social services

## Timeline

- 2022-07-19: MCC compact, Timor-Leste (Dili sewage and water, teacher training): agreement (MCC). Compact signed. [h-003]
- 2025-08: MCC compact, Timor-Leste (Dili sewage and water, teacher training): removed (MCC board). Board voted to end the compact, one of 13 MCC programs ended that month. [h-003, h-004, h-005]
- 2025-12-19: MCC compact, Timor-Leste (Dili sewage and water, teacher training): stopped (MCC). Compact terminated; the local office was dissolved and returned the government's US$11M in March 2026. [h-003, h-005]

## Other countries' aid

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
- **narrow-first-channel** (strong, 5 sources): The long absences studied (Burma, Vietnam, Ecuador) each ended with one narrow, politically safe program first (health, prosthetics or migrant relief), tied to a diplomatic step, before a full mission came back.
- **political-foundation-first** (strong, 2 sources): Put a political strategy and local governance in place before high-cost sector programs; aid conditioned on results, shared with other donors.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
- **rivals-pledge-fast-deliver-less** (strong, 13 sources; disputed by a-aus-119m, d-002, d-007): We found no sign that China filled the 2025 US gap in the Asia-Pacific. It pledged fast and visibly after disasters and gave a few small grants (Cambodian demining, Rohingya cooking gas). How much of its 2025 pledges it has paid is not known. Lowy, CGD and the experts Devex asked all say it has not replaced the US work.
- **start-small** (strong, 5 sources; disputed by b-045): Large, fast reconstruction spending in a live conflict fed waste and corruption; money cannot stand in for time. Start small and grow with absorptive capacity.
- **us-edge-is-grants** (strong, 5 sources; disputed by d-017): Where China is the larger financier, its money is mostly non-concessional loans and much of it was never spent; the US was the region's largest grant donor. A rebuild competes best on grants in health, governance and civil society, not on infrastructure lending.
- **waivers-saved-ally-work** (strong, 4 sources): Ally-relevant war-legacy work (demining, dioxin, Rohingya food) survived through waivers and quick restarts; these are the cheapest footholds for a wider return.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- Here: Timor-Leste: MCC ended its $420M compact in 2025 before the Dili sewage plant was built. First step back: None yet.
- In the region: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- In the region: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- In the region: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.
- In the region: Indonesia: military training cut in 1992, narrowed back in 1996, restored in 2005. First step back: Expanded IMET limited to human rights and civilian control.
- In the region: Laos: US-funded bomb clearance stopped in January 2025 and restarted about two months later. First step back: State Department grants to the same clearance groups.

## Not settled

8 claims about this place or its region rest on one source or are disputed. The first few:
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
- d-026: AidData's Global Chinese Development Finance Dataset, Version 3.0 (AidData (William & Mary)). https://www.aiddata.org/data/aiddatas-global-chinese-development-finance-dataset-version-3-0
- d-027: Chasing China: Executive Summary (AidData (William & Mary)). https://docs.aiddata.org/reports/chasing-china/Chasing_China_Executive_Summary.pdf
- d-028: Chinese Assistance Won't Replace USAID. That's a Problem (Center for Global Development). https://www.cgdev.org/blog/chinese-assistance-wont-replace-usaid-thats-problem
- d-029: After USAID exit, China hasn't moved to fill Asia's funding gap (Devex). https://www.devex.com/news/after-usaid-exit-china-hasn-t-moved-to-fill-asia-s-funding-gap-111405
- h-003: Timor-Leste Compact (Millennium Challenge Corporation). https://www.mcc.gov/where-we-work/program/timor-leste-compact/
- h-004: In East Timor, U.S. Retreats From Plan To Build 'Lifesaving' Sewage Plant (The New York Times (Ted Alcorn), republished by the Pulitzer Center). https://pulitzercenter.org/stories/east-timor-us-retreats-plan-build-lifesaving-sewage-plant
- h-005: Timorese Govt dissolves Millennium Challenge Account-Timor-Leste (Tatoli (Timor-Leste news agency)). https://en.tatoli.tl/2026/04/01/govt-dissolves-millennium-challenge-account-timor-leste/16/

