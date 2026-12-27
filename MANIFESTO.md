# Count what could be seen

*This project, Nightjar, checks what free, open sources such as satellites and flight tracking could actually see in wars and crises, because a blank picture is often read as "nothing happened" when it really means "nobody looked". This page says why the project exists, what it claims, what it will and won't do, and the evidence rules it follows. Every factual sentence below carries a label (confirmed, likely, unverified) and a footnote to a public source or to a file in this repository. Written 16 December 2026; revised 17, 23 and 26 December 2026 after reviews, with the changes listed in `RETRO.md`.*

## The war that started in the dark

Sudan's war began on 15 April 2023. In 2023 and 2024, Europe's free radar satellites took no images of Khartoum at all. [confirmed, one archive][^1] Microsoft's copy of the same archive holds 222 images of Kyiv over those two years. [confirmed, one archive][^1] The first free radar image of Khartoum after the war began was taken on 6 April 2025, nine days before the war's second anniversary, by a new satellite, Sentinel-1C. [confirmed, one archive][^1]

I found no record of anyone deciding to stop watching Sudan. One satellite, Sentinel-1B, failed in December 2021. [confirmed][^2] The one left was pointed, in the words of the European Space Agency (ESA), "giving priority to Copernicus Services and Participating States to the Copernicus programme". [confirmed][^3] (Copernicus is the EU's Earth-watching programme.) Everyone else had always been served "on a best effort basis and with lower priority". [likely: read in a stored copy; ESA has taken the page down, so a reader can't check it][^4] Sudan was not a participating state: it is not in the EU, and I found no agreement bringing it into the programme. [likely; a claim about my search] Neither was most of the world. From 2022 to early 2025, 21 to 25% of the world's land outside Antarctica got fewer than three free radar passes a quarter, against 3% or less from 2019 to 2021. NASA's copy gives 25 to 28%. [confirmed in two archives][^5] Counting only the mode the satellite uses to image land, it was 28 to 29% on average, for the land of 139 countries, in both archives. [confirmed in two archives][^5] Every EU country the ledger could measure stayed fully covered; Malta is too small to count. [confirmed][^5]

The war was still seen. Free optical (ordinary camera) satellites kept passing over Sudan's deserts, and commercial companies sold pictures to those who could pay. [confirmed for the optical counts; likely for the commercial sales][^6] But the gap was real and it lasted three years. As far as I could find, nobody had counted it across countries or named where it fell. A graduate poster on wartime Khartoum and a forum thread had noticed the gap. [likely; a claim about my search][^1]

## The thesis

Open sources are now how the public learns what happens in wars: free satellite archives, commercial images released to the press, open flight and ship tracking, and maps of GPS jamming built from the signals aircraft broadcast. When those sources show nothing, people read the silence as proof that nothing happened.

Often the silence is a side effect of the tools. Open instruments go dark in four ways, and each one leaves a trace that can be measured:

1. **Failure.** A satellite dies and nothing else covers its orbit. (Sentinel-1B, above.)
2. **Priority.** A shared instrument is pointed at its owners first. (ESA's choices after 2021, above.)
3. **Law and contract.** On 7 March 2025 the US suspended Ukrainian accounts in the government-paid commercial image portal; Maxar's statement read "The U.S. government has decided to temporarily suspend Ukrainian accounts in GEGD." [confirmed][^8]
4. **Request.** In April 2026 Planet told customers that "the U.S. government has requested all satellite imagery providers voluntarily implement an indefinite withhold" of Middle East imagery, back-dated to early March. [confirmed as Planet's words, quoted by several outlets; the request itself is known only through Planet][^9] On 1 July it lifted some limits, mainly over Iran, but kept most over the Gulf. [likely; one outlet, row 15b][^10] The formal US power to order such a limit is called shutter control, and the Columbia Journalism Review (CJR) reported that "The government has never formally invoked that authority". [confirmed that CJR reports it][^9]

So the thesis is simple. **Before you trust what open sources show, count what they could have seen.** And when an instrument went dark, find out who decided, and say so with the document in hand.

As far as I can find, nobody keeps these records. [likely; a claim about my search] In the widest restriction in our list, over the Middle East in 2026, Bloomberg reported, from a Planet spokesperson, that the US and some other governments kept full access while the public and the press lost theirs or got it late. [confirmed, from the record][^10] Companies announce their decisions in customer emails and press statements, not in public registers. [likely, from the record][^10] Open-source investigators use these instruments every day and rarely publish what the instruments missed. This project keeps the records in public.

## Why it matters beyond one war

For people documenting harm to civilians, a blind spot decides which atrocities can be shown and which can only be claimed. For famine early warning, it decides whether a failed planting season is seen in June or found out at harvest. For security, it decides what the public, journalists and parliaments can check for themselves, rather than what they are told. And restrictions leak: when US companies withheld Middle East images in 2026, outlets reported that Iran got images from China, and in May 2026 the US sanctioned three Chinese firms over satellite images and Iran, one of them for publishing open-source images of US military activity. [the first part likely, as reported by CJR; the sanctions confirmed, read in the notice][^9] A restriction that only blinds the public is not a security measure; it is a change in who gets to know.

The same question applies outside satellites. Public GPS-jamming maps colour only the places where open receivers hear aircraft. A Stanford survey of spoofing (false GPS signals sent to mislead receivers) in 2024 and 2025 says crowdsourced coverage "is limited to locations where there are ground stations". Of one quiet stretch on the India and Pakistan border in spring 2025, it says "the lack of detection is more likely due to lack of information", which the authors put down to aircraft staying away from the fighting. [confirmed, read in the paper][^11] So a quiet map over a war zone may mean no jamming, no aircraft, or nobody listening; the last is my inference from the first quote.

## What this project does

- **Coverage ledgers.** A ledger here is a running record. For each country and quarter since 2019, it shows how much of the country free radar and free optical satellites actually imaged, checked in two independent archives where possible. [^5][^6]
- **A ledger of access decisions.** Every documented restriction, delay or change of priority in Earth-watching satellites, dated, sourced and labelled, each paired with a count of what the free archives still saw over the same place and period. [^10] The first pairing: over a box around Iran and the Gulf in March and April 2026, while Planet withheld the region, Europe's free archives held 1,439 Sentinel-1 radar items and 10,117 Sentinel-2 optical items, with images on all 61 days, against 1,176 and 10,014 a year earlier. [confirmed for this archive and box; item counts, not area covered][^12] Sentinel-1C's data opened during the 2025 window and Sentinel-1D's during the 2026 one, so the fleets differed and the rise is not a response to the hold; what the counts show is that free coverage did not fall. [confirmed][^10]
- **Tests of the instruments against confirmed harm.** Free C-band radar (a common radar wavelength) was tested on 41 North Darfur villages that Yale's Humanitarian Research Lab confirmed burned in 2024 (39 could be scored). It failed (AUC 0.21 against a test written down in advance; AUC is a score from 0 to 1 where 0.5 means no better than a coin flip), and that failure is published as plainly as a success would have been. [confirmed][^13]
- **The radio spectrum.** The same counting applied to open flight tracking: where crowdsourced receivers heard enough aircraft to judge GPS interference, country by country and quarter by quarter. In 2024 to 2026 that was 7 to 15% of the land aircraft flew over in the 36 crisis countries, against 84 to 93% in the EU, Norway and Iceland, and none at all over Sudan, Ethiopia, Afghanistan or Nigeria in the third quarter of 2026. [confirmed for adsb.lol's archive][^15] Sudan, Chad, Libya and South Sudan were dark to both free radar and open flight tracking in every quarter from 2024 to early 2025. [confirmed for these two archives][^15]

## What this project will not do

- **No locations of people.** No precise location of a person, village, camp or facility appears here. Work on single sites stays in private folders that git ignores; only totals and methods are published.
- **No targeting.** No new detections of harm, no locating of radar or jamming transmitters, no tracks of single military aircraft or ships, and no lists of images over named bases in a live war.
- **No invented data in results.** Every number comes from real public data or primary documents. Invented values appear only inside unit tests, and are never presented as a finding.
- **Nothing taken.** No classified, leaked or hacked material, and no scraping past access controls. A leaked document is not used, even when others have reported it.
- **No contact with the people in the data.** No contact with people on the ground, armed groups or officials. This is research from public records.
- **No hidden methods.** If a number is published here, the code that produced it is here too, and the inputs are here or public. Village positions are the one thing left out; we say how to rebuild them from Yale's public reports. The [`evidence/`](evidence/) folder walks from each claim back to its source, so anyone can try to prove it wrong.

## The standard of evidence

1. **Every claim carries a label.** *Confirmed* means read in a primary source or measured here from public data. *Likely* means consistent sources, or a novelty claim that rests on a search. *Unverified* means asserted somewhere and not checked. Labels sit in the sentence, not in an appendix.
2. **Two archives before a headline.** A coverage count from one catalogue is reported as one catalogue's count until a second agrees.
3. **Write the test down, then look.** Thresholds and pass marks are written down before the real data is examined (pre-registration), and any later changes are dated.
4. **Check again in public.** `RETRO.md` re-tests every headline claim and records what was wrong. Corrections are dated and kept, not overwritten.
5. **A claim to be first is never better than likely.** "Nobody has done this" always means "I did not find it".
6. **Say who decided, with the document.** A restriction is blamed on someone only when that party's own words, or a primary text, say so. Otherwise it is labelled for what it is.

## How this was shaped

Before writing this, I read how defense-technology companies and open-source investigators state their purpose. [^14] The companies are good at form: an opening scene, a line you can quote alone, a named problem, proof of progress. They are weak on evidence: numbers with no source, product claims stated as settled, and in at least one case a headline finding whose method was kept secret. The investigators, Bellingcat and Khthon in particular, publish their methods and record their corrections in public; Bellingcat says what it refuses to do, and Khthon labels its confidence. [confirmed for these pages][^14] This document tries to take the form of the first and the discipline of the second.

V.

---

## Sources

[^1]: `sudan_radar/docs/radar_blind_spot.md` (counts from NASA's Alaska Satellite Facility and Microsoft Planetary Computer catalogues, read 16 December 2026); re-checked in `RETRO.md`. Novelty search: `research/2026-12-15-sudan-radar-novelty-check.md` and `EDITORIAL.md`, finding A.
[^2]: ESA, "Mission ends for Copernicus Sentinel-1B satellite", 3 August 2022. https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Mission_ends_for_Copernicus_Sentinel-1B_satellite
[^3]: ESA (Miranda, Potin, Martino), "Sentinel-1 mission status and evolution", 11th ESA Advanced Training Course on Land Remote Sensing, November 2022, slide text. https://eo4society.esa.int/training_uploads/LTC2022/1_Monday/MissionStatus/Sentinel-1_mission_status_and_evolution-S1-NG.pdf
[^4]: Copernicus Sentinel-1 observation scenario page. https://sentinels.copernicus.eu/copernicus/sentinel-1/observation-scenario (the page returned 404 on 17 December 2026; the quoted wording was read from a stored copy that day, and the archive that would hold a public copy is not reachable from here)
[^5]: `gapwatch/ledger/world/README.md` and `gapwatch/ledger/world/global.csv` (176 countries; 25.5% of land dark in 2022 Q1, 21.2% in 2025 Q1; 0.66 to 2.93% in every quarter of 2019 to 2021; Malta too small for the outline file); `gapwatch/ledger/README.md` for the 36 crisis countries.
[^6]: `gapwatch/ledger/blind/README.md` (where neither free radar nor clear optical looked); `EDITORIAL.md`, finding A, on commercial imagery of Sudan.
[^8]: Breaking Defense, "NGA suspends Ukraine's access to commercial satellite imagery", 7 March 2025. https://breakingdefense.com/2025/03/nga-suspends-ukraines-access-to-commercial-satellite-imagery
[^9]: Alex Pasternack, "Blind Spots", Columbia Journalism Review, 11 May 2026. https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php ; also Al Jazeera, 5 April 2026. Entries 4a, 11 to 13, 15 and 30 in `access_ledger/README.md`.
[^10]: `access_ledger/README.md`, section 2, "What the record shows" (39 dated rows, numbered 1 to 34 with lettered sub-entries, each with sources and labels). The 2026 access line is Bloomberg's report of what a Planet spokesperson said, not a direct quote of the spokesperson: "the US government, as well as some foreign governments and commercial users, still had unrestricted access to war imagery" (row 15).
[^11]: Sherman Lo, Zixi Liu, Lyla Ibrahim, Yu Hsuan Chen, Dennis Akos and Todd Walter, "Global Incidents of Aviation Spoofing in 2024-2025 Detected with Automatic Dependent Surveillance Broadcast", Stanford GPS Lab paper (the PDF names no venue; the file name says ION ITM 2026), sections 2 and 3.3. https://web.stanford.edu/group/scpnt/gpslab/pubs/papers/Lo_ION_ITM_2026_Observations_of_Spoofing.pdf
[^12]: `access_ledger/results/middle_east_box_mar_apr_2025_2026.jsonl`, produced by `access_ledger/scripts/stac_count.py` against Microsoft Planetary Computer's STAC API on 16 December 2026; box 44 to 63.5 E, 25 to 39.8 N; 1 March to 30 April inclusive.
[^13]: `sudan_radar/docs/critique.md` (pre-registered result, VV against 2021: AUC 0.21); `ROADMAP.md`.
[^14]: `research/2026-12-16-manifestos-compared.md` (American Intelligence Corporation, Palantir, Anduril, Helsing, Bellingcat, Khthon; sources and quotes listed there).
[^15]: `adsb_ledger/results/FINDINGS.md`, findings K and N, and `adsb_ledger/results/overlap_radar.md` (adsb.lol's public daily archive, the 15th of each month from January 2024 to November 2026; "dark" means 25% or more of the country below each system's minimum).
