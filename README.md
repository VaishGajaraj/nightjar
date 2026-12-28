# Nightjar

When reporters and aid workers want to know what happened in a war, they often look at free satellite pictures and public flight tracking. If those show nothing, people tend to read that as "nothing happened". Often it only means that nobody was looking.

Nightjar checks which it was. It counts where the free tools were watching, country by country, every three months. It finds out who decided where they looked. And it tests the tools against attacks that other groups have already confirmed, to see what they catch and what they miss.

## What we found so far

A **pass** is one satellite flying over a place and taking a picture. A place is **dark** when it got fewer than three passes in three months. **Radar** pictures are made with radio waves, so they work through cloud and at night.

- **When one satellite broke, about a quarter of the world's land lost its regular free radar.** Europe's free radar lost one of its two satellites in December 2021. From 2022 to early 2025, 22% to 27% of the world's land outside Antarctica was dark, depending on the quarter, against about 3% or less before. NASA's copy of the same archive gives 25% to 28%. [confirmed in two archives; [ledger](gapwatch/ledger/world/)]
- **Many people lived there.** 352 to 383 million people in an average quarter from 2022 to 2024, about one person in twenty. [confirmed in one archive; [count](gapwatch/ledger/people/)]
- **Most wars were still in view, as far as we can check. Much of Sudan's was not.** Counting every war death on record, at least 6 in 10 happened where free radar was looking, in every year from 2022 to 2025. That includes the half that are tied only to a region or a country, [counted at their worst case](gapwatch/ledger/conflict/unplaced/). But in 2024, 90% of the war deaths recorded at a known place in Sudan happened where free radar was dark. In 2023 it was 17%, because most of that year's recorded deaths were in West Darfur, which kept its radar. A second list, of attacks on aid, health care and schools, puts 87% of Sudan's 2024 incidents in the dark. [confirmed for one archive; [count](gapwatch/ledger/conflict/)]
- **A blank GPS-jamming map means little in a crisis country.** In the middle case (one country in one quarter), one open flight-tracking network could judge jamming over about 2% of the land that planes flew over. In the middle European case it was all of it. A second network, OpenSky, shows the same gap for 2025. The best-known jamming maps use other networks, which we could not count. [confirmed for one archive, backed by a second network for 2025; [findings](adsb_ledger/results/FINDINGS.md)]
- **Free radar did not find burned villages.** We tested it on 41 villages in North Darfur that Yale researchers had confirmed burned in 2024. 39 had enough images to score, and it failed. Satellites that spot fires flagged 23 of the 41 within 1 km, in the US weather agency's data, and 1 of 135 other villages nearby. Yale used fire satellites to help find the 41, so the share for burnings in general is likely lower. Yale's own check, with NASA's data out to 2 km, found a fire at 30. [confirmed; [radar test](sudan_radar/), [fire test](sudan_radar/docs/fire_flags.md)]
- **US aid to Asia and the Pacific fell by two fifths.** New US promises to 26 countries fell 39% in the 2025 budget year, against the average of the two years before. Later reports to that database could still raise the 2025 total a little. [confirmed in one US government database; [aid ledger](aid_rebuild/)]

Every finding has a label. **Confirmed** means we read it in the original source or measured it from public data. **Likely** means several sources agree. **Unverified** means nobody here has checked it yet. Tests that failed are kept and shown too.

## Where to go

| If you want to | Open |
|---|---|
| Know why this exists and what it will not do | [`MANIFESTO.md`](MANIFESTO.md) |
| Learn how to report on war and war crimes, from zero | [`learn/`](learn/), a study path with exercises |
| See the findings as charts and maps | [`site/`](site/), a website built from the saved results |
| See what was wrong and has been corrected | [`RETRO.md`](RETRO.md) and the `VALIDATION.md` in each folder |
| See what comes next | [`ROADMAP.md`](ROADMAP.md) |

The work, folder by folder:

- [`gapwatch/`](gapwatch/): counts what the free satellites saw. Its [`ledger/`](gapwatch/ledger/) folder holds a record per country and quarter since 2019 for 36 crisis countries, [the rest of the world](gapwatch/ledger/world/), [Pacific islands and US allies](gapwatch/ledger/indopacific/) and [Asian seas](gapwatch/ledger/sea/). [Pacific tuna](gapwatch/ledger/fishing/) sets fishing against what trackers and radar saw. Others count [people](gapwatch/ledger/people/), [war deaths](gapwatch/ledger/conflict/), [days until the first picture](gapwatch/ledger/latency/) and [places that ordinary satellite photos missed too](gapwatch/ledger/blind/).
- [`access_ledger/`](access_ledger/): who limited what Earth-watching satellites could show, and when. 39 dated rows, each with its source.
- [`rescue_ledger/`](rescue_ledger/): how often rescue searches miss someone. 36 published tests of lookouts, cameras and software, and which conditions none of them covers.
- [`adsb_ledger/`](adsb_ledger/): where open flight tracking hears enough planes to tell whether GPS was being jammed.
- [`sudan_radar/`](sudan_radar/): whether free radar, or the fire satellites, can show a burned village in rural Sudan.
- [`planted_area/`](planted_area/): whether free radar can tell if rain-fed fields were planted, as an early warning of famine. In the first real test it could not: nearby land that the map does not mark as fields moved the same way.
- [`climate_extremism/`](climate_extremism/): whether free rainfall records get worse where armed groups take over. The tests found no sign of it, though a small change could have been missed. In central and northern Mali, five of the six open rain gauges went silent in 2012, the year armed groups took the north.
- [`geolocate/`](geolocate/): a search that turns the landmarks in a video into a short list of places in a city. It rarely finds the exact place on its own.
- [`aid_rebuild/`](aid_rebuild/): where US aid was cut in 2025, who stepped in, and how aid restarted after past breaks, with a one-page brief for each of 21 countries.

The parts that keep it honest:

- [`evidence/`](evidence/): the chain of evidence for every public claim: the sentence, the file and cell behind each number, the command that made it, the original source, and what is still uncertain.
- [`ontology/`](ontology/): a database linking every finding to its sources, checks and corrections. A finding cannot go into a post without a current check.
- [`common/`](common/): code shared by all the projects. [`tools/`](tools/): checks that run on every change, and a monthly rerun of the main tables from the live archives.
- [`learn/`](learn/): the basics for someone new to this work: aid, the laws of war, protecting people, checking pictures, and what carries over from the defense industry.
- [`research/`](research/): reading notes, and searches for whether someone had already done the work.
- [`funding/`](funding/): what grant programs ask for, and how well this project fits them.
- [`studio/`](studio/) and [`posts/`](posts/drafts/): draft posts and videos. Nothing is published from here automatically. The plan for them is in [`EDITORIAL.md`](EDITORIAL.md).

No exact location of a person, village, camp or building is published here.
