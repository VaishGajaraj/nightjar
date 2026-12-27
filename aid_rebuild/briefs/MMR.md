# Restart brief: Myanmar (Burma)

The US used to pay for aid programs in Myanmar (Burma). Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $254M on average in 2023-24, $79M in 2025 (-69%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Humanitarian | $108M | $25M | cut back |
| Democracy and governance | $44M | -$1.1M | stopped |
| Health | $39M | $45M | kept going |
| Economic development | $26M | $0.2M | stopped |
| Program support | $18M | $5.7M | cut back |
| Education and social services | $17M | $3.3M | cut back |
| Peace and security | $1.4M | $0.5M | cut back |
| Everything else (under $1M a year in 2023-24) | $0.2M | $0.0M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.
A negative amount means the US took back more old money than it agreed to spend new.

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| State Department | Emergency relief | charities (NGOs) | 5 | 1 |
| State Department | Health | charities (NGOs) | 3 | 0 |
| State Department | Emergency relief | the UN and similar international bodies | 3 | 0 |
| State Department | Democracy and rights | companies | 2 | 0 |
| State Department | Health | companies | 2 | 0 |
| State Department | Emergency relief | religious groups | 2 | 0 |
| USAID | Education and social services | charities (NGOs) | 2 | 4 |
| State Department | Education and social services | companies | 1 | 1 |
| State Department | Health | the UN and similar international bodies | 1 | 0 |
| USAID | Health | the UN and similar international bodies | 1 | 4 |

1 more rows are in `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Emergency relief, through charities (NGOs) (5 programs)
- State Department: Health, through charities (NGOs) (3 programs)
- State Department: Emergency relief, through the UN and similar international bodies (3 programs)
- State Department: Emergency relief, through religious groups (2 programs)
- State Department: Health, through the UN and similar international bodies (1 program)
- USAID: Health, through the UN and similar international bodies (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- None found here.

## Timeline

- 1988 (month not known): USAID mission re-established in Burma: removed (USAID). All economic assistance halted; no mission inside Burma after that. [a-mmr-2012]
- 2003 (month not known): USAID mission re-established in Burma: restarted (USAID). Limited health programs through NGOs, managed from the regional mission in Bangkok. [a-mmr-2012]
- 2012-04-04: USAID mission re-established in Burma: reopened (United States). Start-up cost; 5-7 US direct hires and 8-10 local staff planned; about $38M a year through US and international organizations only. [a-mmr-2012]
- 2021-02-02: US assistance benefiting Burma's government after the 2021 coup: removed (United States). Coup determination under section 7008. [e-011]
- 2021-02-11: US assistance benefiting Burma's government after the 2021 coup: money moved (United States). $42.4M redirected away from work benefiting the government, toward civil society and the private sector. [e-012]
- 2022-12-23: US assistance benefiting Burma's government after the 2021 coup: new law (US Congress). BURMA Act enacted; authorises non-lethal aid to non-state groups for FY2023-2027. [e-013, e-014]
- 2025-03: USAID program for Burma/Myanmar: cut back (United States). CGD estimate in March 2025: about 34% of the program. In November 2026 Lowy said almost all US projects in Myanmar had ended. [a-cgd-mmr, d-020]
- 2025-04: US disaster response to the March 2025 earthquake: not sent (United States). US pledged $2M then $7M more. Three USAID staff went and got termination notices days later; no full disaster team (DART) was there about ten days after the quake. [a-mmr-quake-us, c-046]
- 2025-04-10: US disaster response to the March 2025 earthquake: another donor promised money (China). 1 billion yuan pledged after a first batch of about $13.9M; CSIS counted $13.8M and 135+ rescuers. Pledge, not confirmed disbursement. [a-chn-mmr, a-csis-chn]
- 2025-05-10: US disaster response to the March 2025 earthquake: another donor paid (China). Thirteenth batch handed over (prefabricated houses); no cumulative value published. WFP also bought rice with a Chinese contribution. [d-033, d-034]

## Other countries' aid

Here:
- China, paid out: China averaged about US$340M a year in Myanmar, mostly non-concessional loans, with a 13% implementation rate since 2015; US support to Myanmar became 100% grants after the 2021 coup, had an 85% implementation rate, and 2023 US spending was its highest since before 2015. [d-019, strong]
- China, paid out: Chinese state media reported a 13th batch of Chinese aid (1,576 prefabricated houses) handed over in Yangon on 10 May 2025; no cumulative value was given. [d-033, weaker]
- China, paid out: WFP welcomed a Chinese contribution for Myanmar earthquake response enabling procurement of 4,900 metric tons of rice for 320,000 people (no dollar value stated). [d-034, strong]
- China, promised: After the March 2025 Myanmar earthquake China pledged 1 billion yuan (US$137M) and had earlier sent a first batch of US$13.9M in emergency aid; the US pledged US$2M, later US$9M; the UN appealed for US$275M. [d-032, weaker]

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
- **exercises-build-trust** (strong, 3 sources): Fast disaster response in allied Asia-Pacific countries came from trust built in earlier joint exercises, with a civilian disaster team leading.
- **gains-need-presence** (strong, 3 sources): Stabilization gains rarely outlasted the physical presence of US personnel; build with local authorities that will stay.
- **local-partners-lost-first** (strong, 4 sources): Local partners are hard to rebuild: they were a small, disputed share of funding before 2025, and in a small 2025 survey over half of local peacebuilding groups had run out of money or expected to.
- **monitoring-from-day-one** (strong, 6 sources): Plan third-party monitoring and vetting from the start in restricted places; when it stopped in 2025, food and medicines spoiled and assets were stranded.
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

- Here: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- Here: Myanmar: 2021 coup determination; aid redirected to civil society; BURMA Act 2022. First step back: Civil society, private sector and humanitarian channels kept.
- Here: Myanmar earthquake 2025: no full US disaster team; China, Russia and others sent rescuers. First step back: None: $9M pledged; three USAID staff went and got termination notices days later.
- In the region: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- In the region: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.
- In the region: Indonesia: military training cut in 1992, narrowed back in 1996, restored in 2005. First step back: Expanded IMET limited to human rights and civilian control.
- In the region: Laos: US-funded bomb clearance stopped in January 2025 and restarted about two months later. First step back: State Department grants to the same clearance groups.
- In the region: Thailand: military aid suspended after the 2006 coup, certified back in 2008. First step back: Military programs restored by certification 45 days after the election, at lower amounts.

## Not settled

14 claims about this place or its region rest on one source or are disputed. The first few:
- CGD estimated USAID award cancellations cut about 34% of the Myanmar country program, about $52M of FY24-25 obligations. [a-cgd-mmr, one source, not yet confirmed]
- China pledged 1 billion yuan (~$137M) for Myanmar quake relief on 10 Apr 2025 after a first batch of ~$13.9M, versus $9M from the US; UN appealed for $275M. [a-chn-mmr, disputed by a-csis-chn]
- CSIS counted China's Myanmar quake pledge at $13.8M with 135+ rescuers, Russia 120 rescuers, the EU $2.7M and a joint Quad pledge of over $20M. [a-csis-chn, disputed by a-chn-mmr]
- Lowy Institute estimates US assistance to Southeast Asia fell 76% in 2025, with terminated projects worth almost $978M; Myanmar ($232M) and the Philippines ($176M) face the largest grant gaps. [a-lowy-sea, one source, not yet confirmed]
- After the 28 Mar 2025 Myanmar earthquake the US pledged $2M then $7M more ($9M). A three-person USAID assessment team went to Myanmar and got termination notices on 4 Apr. No full disaster team (DART) was on the ground about ten days after the quake. [a-mmr-quake-us, one source, not yet confirmed]

## Sources

- a-aus-119m: Australia redirects foreign aid to Pacific and Southeast Asia after US cuts (SBS News). https://www.sbs.com.au/news/article/budget-redirects-foreign-aid-to-pacific-islands-and-southeast-asia-after-trump-aid-cuts/nneoqzs8t
- a-cgd-mmr: USAID Cuts: New Estimates at the Country Level (Center for Global Development (Sandefur, Kenny)). https://www.cgdev.org/blog/usaid-cuts-new-estimates-country-level
- a-chn-mmr: As UN appeals for $275M for quake-hit Myanmar, China weighs in with major donation (Radio Free Asia). https://rfa.org/english/myanmar/2025/04/11/china-aid-myanmar-earthquake/
- a-csis-chn: Where Is the United States? An Earthquake in Myanmar ... (CSIS). https://www.csis.org/analysis/where-united-states-earthquake-myanmar-first-test-president-trumps-emergency-aid-cuts
- a-lowy-sea: US aid cuts are hitting Southeast Asia especially hard (Lowy Institute, The Interpreter). https://www.lowyinstitute.org/the-interpreter/us-aid-cuts-are-hitting-southeast-asia-especially-hard
- a-mmr-2012: Statement of the USAID Assistant Administrator for Asia, Senate Foreign Relations Subcommittee on East Asian and Pacific Affairs (U.S. Senate Committee on Foreign Relations). https://foreign.senate.gov/download/biswal-testimony-042612
- a-mmr-quake-us: Where Is the United States? An Earthquake in Myanmar ... (CSIS). https://www.csis.org/analysis/where-united-states-earthquake-myanmar-first-test-president-trumps-emergency-aid-cuts
- b-045: The State Department Does Foreign Aid Better (German Marshall Fund). https://www.gmfus.org/download/article/24191
- c-046: Where Is the United States? An Earthquake in Myanmar ... (CSIS). https://www.csis.org/analysis/where-united-states-earthquake-myanmar-first-test-president-trumps-emergency-aid-cuts
- c-049: Trump's Disaster Aid Rebound (Council on Foreign Relations). https://www.cfr.org/expert-brief/trumps-disaster-aid-rebound
- d-002: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-007: China now favours frequent small grants as big project lending subsides (2026 Pacific Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-pacific-aid-map-report/china-now-favours-frequent-small-grants-as-big-project-lending-subsides
- d-010: Southeast Asia Aid Map: 2025 Key Findings (Lowy Institute). https://seamap.lowyinstitute.org/analysis/2025/key-findings/
- d-011: China is cutting rather than stepping into the gap (2026 Southeast Asia Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/china-is-cutting-rather-than-stepping-into-the-gap
- d-012: Bilateral aid in retreat (2026 Southeast Asia Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/bilateral-aid-in-retreat
- d-016: Hedging bets: Southeast Asia's approach to China's aid (Lowy Institute). https://lowyinstitute.org/publications/hedging-bets-southeast-asia-s-approach-china-s-aid
- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- d-019: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- d-020: US aid cuts are hitting Southeast Asia especially hard (Lowy Institute, The Interpreter). https://www.lowyinstitute.org/the-interpreter/us-aid-cuts-are-hitting-southeast-asia-especially-hard
- d-026: AidData's Global Chinese Development Finance Dataset, Version 3.0 (AidData (William & Mary)). https://www.aiddata.org/data/aiddatas-global-chinese-development-finance-dataset-version-3-0
- d-027: Chasing China: Executive Summary (AidData (William & Mary)). https://docs.aiddata.org/reports/chasing-china/Chasing_China_Executive_Summary.pdf
- d-028: Chinese Assistance Won't Replace USAID. That's a Problem (Center for Global Development). https://www.cgdev.org/blog/chinese-assistance-wont-replace-usaid-thats-problem
- d-029: After USAID exit, China hasn't moved to fill Asia's funding gap (Devex). https://www.devex.com/news/after-usaid-exit-china-hasn-t-moved-to-fill-asia-s-funding-gap-111405
- d-032: As UN appeals for $275M for quake-hit Myanmar, China weighs in with major donation (Radio Free Asia). https://rfa.org/english/myanmar/2025/04/11/china-aid-myanmar-earthquake/
- d-033: China's 13th batch of aid supplies handed over to quake-hit Myanmar (People's Daily Online). https://en.people.cn/n3/2025/0511/c90000-20313302.html
- d-034: China steps up support for response to heightened needs post-quake in Myanmar (UN Myanmar / WFP). https://myanmar.un.org/en/298847-china-steps-support-response-heightened-needs-post-quake-myanmar
- e-011: Coup in Burma (Myanmar): Issues for U.S. Policy (IN11594), Feb 23 2021 version (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/2021-02-23_IN11594_466e1ff096a11bb539e1389244a331cfce642668.html
- e-012: Fact Sheet: Biden-Harris Administration Actions in Response to the Coup in Burma (The White House (archived)). https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/02/11/fact-sheet-biden-harris-administration-actions-in-response-to-the-coup-in-burma/
- e-013: BURMA Act of 2022 (Popular Name Table) (Legal Information Institute, Cornell). https://www.law.cornell.edu/topn/burma_act_of_2022
- e-014: 22 U.S.C. 10241 (Office of the Law Revision Counsel). https://uscode.house.gov/us/usc/119-124/t22/s10241/

