# gapwatch critique

`gapwatch` counts how often Europe's free Sentinel-1 radar satellites photographed each
country. Radar sees through cloud and at night, so a gap in free radar removes the only
free picture record that works in any weather. This file is a running list of the tool's
weaknesses and of the mistakes found in its results, newest at the bottom, each with what
was done about it. The numbered entries are referred to from other files, so the numbers
stay fixed.

A few terms used throughout: a "look" or "pass" is one satellite passing over and taking a
picture. A "cell" or "square" is one 0.25 degree square of the grid laid over each country
(about 28 km across). A place is "dark" when it got fewer than 3 looks in the time window.
"Optical" means camera pictures (Sentinel-2), which need clear sky. Planetary Computer is
Microsoft's online copy of the satellite archive; ASF is NASA's copy at the Alaska
Satellite Facility.

## 16 December 2026: first version, and a backtest on Sudan in 2023

**Does it find the gap it was built for?** Yes. Run as if on 30 June 2023 (window 2 April
to 30 June, compared with the same weeks of 2022 and 2021), it flags:

| Country | Radar: share below 3 looks | Radar median looks (2023 / 2022 / 2021) | Flags |
|---|---|---|---|
| Sudan | 83% | 0 / 0 / 7 | RADAR_DARK, RADAR_DROP |
| Chad | 47% | 6 / 6 / 8 | RADAR_DARK |
| South Sudan | 31% | 7 / 6 / 9 | RADAR_DARK |
| Mali | 0% | 7 / 7 / 7 | none |

Run as if on 30 September 2023 (the rainy season), Sudan is 82% dark on radar again. The
same flags would have appeared in a run in mid-2022, before the war: the 2022 figures match
2023.

**What it found that I had wrong.** Free camera pictures never left Sudan. Sentinel-2
scenes under 30% cloud reached at least 3 clear days in 100% of Sudan's cells in April to
June 2023 and 98% in July to September. The radar-gap draft said that what anyone could
check for free "stopped at Sudan's edges". That was wrong; it was corrected in the draft
and `RETRO.md`. The accurate claim is narrower: the free *all-weather* record stopped.

**Weaknesses, in order of how much they matter.**

1. *Long gaps lose the drop flag (fixed in the schedule).* By 2024, both comparison years
   (2023, 2022) are dark too, so Sudan would show RADAR_DARK without RADAR_DROP. That is
   correct as far as it goes, but a reader may miss that the gap is years old. The
   scheduled run now adds 2021, the last year with two Sentinel-1 satellites, as a fixed
   comparison, so a long gap keeps its drop flag.
2. *Cloud is judged per tile.* Camera coverage is overstated, most of all in the tropics
   and rainy seasons. Fix: use the scene's own cloud map per cell. That is expensive, so
   only for flagged countries.
3. *One catalogue.* Planetary Computer only. Add ASF for radar.
4. *Country shares hide strips.* Chad's dark area was its eastern side, next to Sudan,
   where the refugees went. A country-wide share does not say where. A breakdown by
   province (admin 1, still coarse and safe) would.
5. *Speed.* About 3 minutes per country with three windows; a full run is about two hours.
   Fine monthly, too slow to explore. Saving catalogue answers by window would cut reruns
   to seconds.
6. *Priority weights are a judgement.* Stake times dark share, with radar-only gaps at a
   quarter. Defensible, not derived from data. The report shows the parts, so a reader can
   re-weight.

**Safety check.** The report holds country codes, shares, counts and sources. A test fails
if any key named like a shape or coordinate appears. Outlines stay in the `local/` folder,
which git ignores.

## First real run, 16 December 2026

Window 13 September to 11 December 2026, all 36 countries, compared with 2025, 2024 and
2021. Report kept in `local/reports/`, which git ignores.

**Result.** No country lost free radar. Every country's radar median is 8 or more looks
per cell in 90 days, and no cell anywhere fell below 3. Sudan's median is 8, the same as
2021. Three countries are flagged, all for cloud only (OPTICAL_DARK): Ecuador (68% of
cells below 3 clear camera days), Honduras (46%) and Colombia (39%). None of them is
flagged on radar, so radar still sees them. Confirmed from the catalogue; not checked
against a second archive.

**What the comparison years show that the flags don't.** The 2024 column of the report is
the useful part of this run. In the same September to December window of 2024, the share
of cells below 3 radar looks was:

| Country | 2024 | 2025 | 2026 |
|---|---|---|---|
| Sudan | 82% | 0% | 0% |
| Libya | 69% | 0% | 0% |
| Chad | 46% | 17% | 0% |
| South Sudan | 30% | 0% | 0% |
| Central African Republic | 20% | 3% | 0% |

Libya was not on my list. A spot check by city, counting Planetary Computer GRD images
(the standard processed radar image) per year 2021 to 2025: Tripoli 168, 86, 86, 66, 244;
Benghazi 109, 63, 68, 85, 251; Sabha 52, 0, 0, 0, 67; Kufra 55, 0, 0, 5, 71. Sabha's 2021
images are all from Sentinel-1B, and NASA's archive (ASF, every product type) has none for
Sabha from 2022 to 2024, raw data included. So the blind spot ran north into southern
Libya, with the same cause as in central Sudan. Confirmed for Sabha in two archives; the
country share is one archive. The coast kept coverage.

**Critique of the tool, from this run.**

7. *The monitor only raises the alarm about now.* The Libya gap was sitting in a
   comparison column and raised no flag, because flags are for the current window only. A
   gap that has already closed is invisible unless someone reads the table. That is the
   coverage ledger's job (ROADMAP 2b): a `ledger` mode that goes back through past windows
   and lists every country and year that went dark.
8. *Quiet is the normal result now.* With Sentinel-1C and 1D both flying, a monthly run
   will mostly say "no radar gaps". That is still worth having, since the 2022 to 2025 gap
   went unremarked for three years. But the monitor's value is insurance, not a stream of
   findings. The forecast from the European Space Agency's (ESA's) plans (2c) is the part
   that could warn before a gap, not after.
9. *Priority reads 0.0 for everyone (fixed: flagged countries now sort above quiet ones),*
   including the three cloud flags, because priority counts only radar and joint gaps.
   Correct by design, but it hides the cloud flags at the bottom of the sort. The flagged
   countries should sort above unflagged ones.

## The ledger, first build, 16 December 2026

36 countries, 2019 Q1 to 2026 Q3, about two minutes a country (four runs at the same time,
merged). Findings are in `../ledger/README.md`. Critique:

10. *The 2022 Q1 spike is a change-over, not a separate event.* Nearly every country is
    darker in 2022 Q1 than in the quarters after, which turns the Central African
    Republic's 2022 Q1 into a one-quarter "spell". Left as is, with a reading note, rather
    than tuning the threshold until it goes away.
11. *The edges stop at the watchlist (addressed: `../ledger/world/`).* The eastern
    Colombia gap likely continues into countries that are not on the crisis list. A ledger
    of every country would show the true shape of the 2022 to 2025 gap. That is about six
    hours of catalogue reads, fine for the quarterly Actions job if the list is widened.
12. *Still one archive (addressed: `--archive asf` and `gapwatch compare`, run in the
    quarterly job).* The ledger counts Planetary Computer products. Spot checks against
    ASF agree for every place checked so far (Sabha, Puerto Carreño, the four Sudanese
    cities), but ASF as a second source in code would make that routine.

## The world ledger, 16 December 2026

137 more countries, six batches at the same time, about four hours. Findings are in
`../ledger/world/README.md`: from 2022 Q1 to 2025 Q1, about a fifth of the land counted
got fewer than three passes a quarter. Critique:

13. *It overturned a claim I had written in four places.* Sudan's notes said the blind
    spot was specific to Sudan, because the comparison set was the Sahel, Tigray and
    eastern Congo, which all kept coverage. A comparison set I picked could not show that
    the gap was global. The claim is corrected in `EDITORIAL.md`, `RETRO.md`,
    `sudan_radar/docs/radar_blind_spot.md`, `ROADMAP.md` and draft post 2. Lesson: count
    every country before saying "only".
14. *Country shares are not land shares.* A share of 0.25-degree cells is a share of grid
    squares, which shrink toward the poles. The global figure is weighted by each country's
    approximate area, which fixes the mix of countries but not the shape inside one.
    Acceptable for a headline; a grid of equal-area squares would be better.
15. *Two countries that matter most for the total are missing (fixed: wide outlines are
    now searched and gridded in pieces, and Russia, the United States and Fiji are
    counted. Russia was 60 to 64% dark, which raised the headline from about a fifth to
    nearly a quarter of the world's land. The global share now uses areas measured on the
    curved Earth.)* Russia and the United States are left out because one search box cannot
    hold them. Splitting an outline into pieces would fix it.
16. *Duplicate codes.* Natural Earth gives South Sudan, Palestine and Western Sahara two
    codes each. The world files drop the second code; the first build of `world_merge`
    counted South Sudan twice.
17. *Small islands read as 100% dark.* The Falklands and the Solomon Islands top the spell
    list on a handful of cells. They are kept, but they are not findings.
    *Corrected 19 Dec 2026:* at Natural Earth's detailed 10m outlines the Solomon Islands
    are 146 squares and still 97% dark in 2022 to 2024, so its spell is a finding, not an
    artefact of the method (`ledger/indopacific/README.md`).
18. *Two archives, all 36 crisis countries (16 Dec).* One quarter in 1,116 disagrees by
    more than 10 points (Eritrea 2023 Q4). The single-archive worry behind entry 12 is
    settled for the crisis list. The world list is still one archive; running it in ASF
    needs the workflow to take a watchlist as input.
19. *Radar dark is not the same as unseen.* Over deserts, cloud-free camera pictures kept
    coming: in 2023 Sudan, Chad and Namibia had almost no camera gaps. Over the wet tropics
    they did not. `gapwatch blind` counts cells that neither saw. Published in
    `ledger/blind/` (16 Dec): deserts under 1% blind in most quarters; Guyana up to 56%,
    Venezuela 42%, Colombia 28%, Angola 33%. Gabon, cloudier still but never cut from
    radar, was 0% blind: the radar cut, not the cloud alone, made the hole.
20. *Cells are not equal in area (16 Dec).* The ledger counts 0.25 degree cells, and a
    cell in northern Russia covers about half the ground of one at the equator. I reran
    2023 Q1 and Q3 for Kazakhstan, Mongolia and Russia, weighting each cell by the true area
    of its part inside the country. The shares moved by 3 points at most (Russia 61.5% by
    cell, 64.5% by area in Q1; Kazakhstan 59.6% and 58.5%). Russia's dark part is bigger by
    area, not smaller, so the "nearly a quarter" headline is, if anything, slightly low.
    Weighting stays a one-off check, not a change to the table's columns.

## Events in the dark, first build, 16 December 2026

21. *Recorded events are not all events.* `exposure` counts events that a dataset
    recorded. Where nobody could see, fewer events may have been recorded, so the dark
    share is likely an undercount. The tool cannot correct for that; a reader should read
    the share as a floor (the true share can only be higher).
22. *Wrong cell.* An event placed at a district's centre can land in a neighbouring 0.25
    degree cell. Events with vague locations are left out (`where_prec` above 3 in the
    Uppsala Conflict Data Program, UCDP; `geo_precision` above 2 in the Armed Conflict
    Location and Event Data project, ACLED). But second-level districts can still be larger
    than a cell. A check worth running once data is in: the share with `where_prec` 1 only,
    against the share with 1 to 3.
23. *Long events.* An event is placed in the quarter it started. UCDP events that run over
    weeks can cross into the next quarter. They are few, but the count of such events
    should go in `meta.json` once real data shows how many there are.
24. *No data yet.* The tool is tested only on invented test events. UCDP's host is not
    reachable from the cloud machine. Nothing it says about the world exists until it has
    run on real events.

## The world in two archives, partial (16 December 2026)

25. *The two archives were not asked the same question.* The Planetary Computer search
    counts every Sentinel-1 GRD product, in both the Interferometric Wide (IW) and the Extra
    Wide (EW) mode. The ASF search asks for IW only. EW is a coarser mode used mostly over
    polar land, sea ice and some remote ocean. A check over central Greenland in early 2019
    found 103 EW and 97 IW products in the Planetary Computer catalogue. So where EW was
    taken, the Planetary Computer ledger counts a place as seen and ASF may not. In the
    first three of six world parts (70 countries, 2,170 country-quarters), the archives
    disagree in 61 quarters, all in four places: Greenland (15), the French Southern and
    Antarctic Lands (14), Fiji (31) and Western Sahara (1). Every other country agrees in
    every quarter. Fiji is a different problem. ASF reads a quarter of it as dark in every
    quarter of every year, and IW products exist there in the Planetary Computer, so it is
    most likely the date line in the ASF search or its outlines, not coverage [likely].
    What it means for the headline: counting EW can only make the Planetary Computer share
    of dark land lower. So "nearly a quarter" is, if anything, low for IW, the mode that
    damage mapping uses. The full two-archive join will say by how much.

## People in the dark, first run (16 December 2026)

26. *Cities, not people.* The count uses Natural Earth's list of populated places, about
    2.4 billion people in cities and towns. The radar hole was widest over rural Darfur,
    Kordofan, Chad and the Sahel, so the 7% figure undercounts the people under it. A
    population grid is the fix; none was reachable from the cloud machine.
27. *Populations of uneven date and overlap.* `pop_max` is a metro-area figure from
    different years, and places in one metro area can overlap. The totals are only an order
    of magnitude. The country shares rank places more reliably than they count people.
28. *One square, one archive.* Each city is checked only in the 0.25 degree square around
    its listed centre, and only in the Planetary Computer catalogue. The single-city checks
    (Rio de Janeiro, Pyongyang, Harare at zero in 2023) are counts in that square; a city
    whose edge got passes is still called dark. The workflow's `people` job repeats the
    count in the NASA archive. *Done for 173 countries (16 December): 7.0% against 7.5% in
    2022, `ledger/people/second_archive.csv`.*

## The world in two archives, nearly complete (16 December 2026)

29. *Entry 25 checked.* With 138 countries in both archives, the gap-quarter dark share is
    0.6 to 2 points higher in ASF. Leaving out Greenland, Canada and the French Southern
    and Antarctic Lands brings the two within about a point. That is what entry 25
    predicted from the EW mode. Fiji's disagreement was the date line in the ASF outlines
    (fixed; it now agrees). The run found two more failures. NASA's gateway kept failing
    the same month-sized searches for Brazil, Russia and North Korea, so a whole country
    was dropped (fixed by halving the window). And North Korea fails even one day at a
    time with a server error, which no change on our side can fix. One lesson for the
    tool: the job's results lived only in files that the analysis machine cannot download,
    so the logs now print the counts too.
32. *Russia's number depends on what counts as seen.* With Russia in both archives, Russia
    reads 60 to 64% dark counting every mode and 76 to 79% counting only the land-imaging
    (IW) mode. Scene counts confirm why: during the gap, Arctic Siberia got only sea-ice
    mode (EW) passes and central Siberia none. The ledger's headline uses every mode, which
    flatters coverage for damage mapping. The land-mode figure is the one that matches the
    question the tool asks. A `--mode iw` option for the Planetary Computer search would
    let one archive answer it. *Done:* `--source sentinel-1-iw`. In the land mode the two
    archives agree within about a point for Russia, Canada and Greenland and within half a
    point for all 139 countries (28.7% against 28.3%). The headline "nearly a quarter"
    counts every mode; the land-mode figure, more than a quarter, is now quoted beside it.

## Earthquake country (16 December 2026)

30. *A good-looking number that controls took apart.* Mapped active faults (cracks in the
    crust where earthquakes happen) were dark about a third as often as land in 2022 and
    2023 (7 to 8% against a quarter). At first that reads like ESA keeping earthquake
    country in view, as a forum user said it did. Two controls (comparisons that test other
    explanations) changed that reading. Within each country, faults were still dark less
    often than land, but only by about a third of the gap; the rest is which countries kept
    coverage. Against each country's cities, faults were dark no less often (7.4% against
    6.7% expected). So the ledger cannot tell an earthquake priority from a population
    priority or from the shape of the land. The lesson for the tool: an exposure share
    means little without a baseline to compare it with, and land area is the weakest one.
    The fault ledger reports both baselines.
31. *Parts split by square, not by country.* The first run split the fault squares into
    parts by column, so every part asked the archive about every country: six times the
    searches for the same answer. `exposure --part N/M` now splits the countries themselves,
    balanced by event count, and the workflow's `faults` job uses it.

## Everyone, not just cities (16 December 2026)

33. *Entry 26 was half right.* Counting every person with Meta's settlement map more than
    doubles the people under the hole in the countries it covers, as entry 26 expected. But
    the share falls (2.8 to 3.5% against 4.1 to 5.3% for cities in the same countries):
    the dark squares held the listed cities more than the villages around them. The bigger
    problem is the map's own gaps. It leaves out Sudan, Russia, China, Iran, North Korea,
    Ukraine and other conflict countries, exactly the places this work cares most about.
    So the headline is a floor built from two sources: the grid count where it exists and
    the city count elsewhere. Countries are dropped from the grid file when the map holds
    under 60% of their population. That cut-off was chosen by eye from a list with a clean
    break (every dropped country is under 60%, nearly all under 10%).

34. *A disagreement I had blamed on one cause was two.* I put all of the gap between the
    archives down to the polar sea-ice mode. Counting the land mode in both took almost all
    of it away, but not all. The French Southern and Antarctic Lands still differ by up to
    100 points (a few thousand km², ASF listing far fewer passes) and four countries by 5
    to 16 points in a quarter. These are small, but they show that when two archives
    disagree, the first explanation that fits most of the gap should be tested country by
    country before it is written down as the cause.

## NISAR (16 December 2026)

35. *A result that was expected by design is still worth checking, but not worth
    selling.* NISAR (a newer radar satellite from NASA and India's space agency) is planned
    to image land globally on a fixed schedule, so finding it over every crisis country is
    confirmation, not discovery. The first run also took hours, because NISAR searches are
    slow and the job printed nothing until the end. It now runs in parts and prints each
    country as it finishes. What the run does change is the next step for the village
    study: the L-band test (NISAR's longer radar wavelength) is now blocked only on a
    login, not on coverage.

## Checking my own labels (16 December 2026)

36. *The rule was only as good as my reading.* Every draft says each claim carries a label
    (confirmed, likely or unverified). A checker found that four claims in post 1 used a
    fifth label, "simulated", that the rule does not allow, that two of them had no source,
    and that one figure in post 2 (the archive counts for Kyiv) had no label at all. None
    changed a conclusion, but each was a place where the drafts broke their own promise.
    The check now runs in CI (the automatic checks on every change). It cannot tell whether
    a label is right, only whether it is there.

37. *Invented numbers were still sitting next to real ones.* The project's rule is that every
    result comes from real public data. Post 1 still quoted three numbers from a run on
    invented villages, the editorial plan leaned on that run for two post ideas, the
    planted-fields README still printed an invented results table, and the top README
    called that project "simulated so far" after its first real test. All are gone. The
    invented inputs now live only in `tests/fixtures/` folders. `tools/check_real_data.py`
    fails CI if any results or ledger file mentions such data, if code outside the tests
    runs a test fixture, or if a post or post idea mentions one. The dated critique entries
    and pre-registration amendments that describe the old runs stay as written, as a
    record.

38. *I missed a refusal that the tool had reported.* Kazakhstan was absent from the
    second-archive people count. The run had said why in its notes (`search_failed:
    ["KAZ"]`, an HTTP 400 error), but I compared the countries that came back and did not
    read the list of those that did not. A search the archive refuses now prints the
    archive's reason (numbers blanked). The comparison counts a country only when every one
    of its city-quarters came back in both archives, so a missing country shows up as
    missing rather than as agreement.

39. *I called a difference between archives "unknown" when it was an outline.* NASA's
    archive showed Venezuela's and Argentina's cities less dark than Microsoft's. The cause
    was not missing scenes: both archives hold the same scenes, but they draw each scene's
    edge differently, by up to about 15 km. Reading the image itself showed Microsoft's
    outline too tight at two cities and NASA's too wide at two others. Every count in this
    repo uses outlines, never pixels, so a square near the edge of a swath (the strip of
    ground one pass covers) is uncertain in both archives. A count that checks the image at
    the edge, or reports a range with outlines grown and shrunk by 15 km, would settle it;
    ROADMAP item 2j.

40. *One city figure mixed two modes.* The editorial plan said São Paulo got about 20
    passes a quarter in 2023. That is Microsoft's count over all modes. Two of its three
    tracks there are stripmap, a narrow mode taken on special order. In the standard land
    mode São Paulo got 7 or 8 a quarter, the same in both archives. The people ledger in
    Microsoft's archive counts every mode, NASA's counts the land mode only, so special
    orders are one more reason the two can differ city by city.

41. *The labels stopped at the drafts.* The claim checker covered the two draft posts, but
    the ledgers' READMEs are where the findings first appear and where a reader is sent.
    Run over every README and result file, it found one bold headline with a figure and no
    label: the 230 to 270 million people under the hole, which rests on one archive. It is
    labelled now, and CI checks every bold finding in those files.


42. *I judged cities by the centre of a grid square, not by the city.* The people ledger
    asks whether the centre of the 0.25 degree square around a city was imaged. For Chicago
    that centre is in Lake Michigan, which radar does not image, so the city counted as
    dark all of 2022 while 29 passes covered it. That one artefact is about 9 million of
    the 10 million "dark" people in the United States in Microsoft's count, and the cause
    of the largest gap between the two archives. Any coastal or lakeside city can do the
    same. A second, smaller error sits underneath. In 306 of Natural Earth's 7,342 places,
    the position in the file's properties (which the ledger uses) differs from the point in
    its geometry by more than 1 km, up to about 10 km. `gapwatch exposure --at point` now
    judges each city at its own position, and `--edge-km` reports how far the count moves
    when outlines are grown or shrunk. The ledger is being recounted that way in both
    archives.

43. *I published a range wider than the evidence.* The people README gave 6% to 17% as
    the range that swath-edge outlines leave open, and called the narrow end "an outer
    bound". It was a bound on a worry, not on the data. Reading the image at 150
    population-weighted cities found data on all 1,123 edge passes inside Microsoft's
    outlines, and no city-quarter changed verdict in 2022 or 2023
    (`ledger/people/edge_image_check.csv`). The range should have been tested against the
    image before it went into the README. It now says the figure stands.

## Retrospective, 17 December 2026

44. *Every "dark" figure rested on one line I drew, three passes a quarter, and I never
    tested it.* The ledger also records the share of squares with no pass at all. In the
    2022 Q1 to 2025 Q1 gap, 21.9% of land had none, against 23.5% under three (area
    weighted, 175 countries); in 2019 to 2021, 0.7% against 1.4%. Sudan 82% against 83%,
    Russia 62% against 63%. The headline holds at the strictest line there is, and the
    world README now says so. North Korea is the exception (58% under three, 29% none).
    The people count at each city's own position, rerun on the same line: 5.8% (131
    million) of listed city-dwellers had no pass in 2022 and 5.5% (124 million) in 2023,
    against 6.9% and 6.2% under three (`ledger/people/at_point_none.csv`).
45. *The same line hid a real difference in the one-satellite comparison, and I published
    a conclusion it did not support.* PR #100 said Sudan was about as dark in early 2016
    (89%) as in 2023 (83%), and draft post 2 repeated it. With the no-pass measure, 22% of
    Sudan got no image in early 2016 and 82% in 2023; Chad 2% and 46%; Angola 40% and 86%.
    Globally, land with no pass rose from 20% to 23% while land under three fell from 37%
    to 24%. The 2023 plan widened regular coverage but stopped the occasional passes that
    had reached the rest. The section, editorial finding L and the draft are corrected.
    Lesson: a comparison between periods needs every measure the ledger already has, not
    only the one the headline uses.
46. *A forecast is only as good as the satellite.* `gapwatch plan` reads ESA's published
    acquisition plans. In November 2026 the plan matched the archive within 2.2 points of
    land in 50 countries. But the plans page still lists a full Sentinel-1B plan for 14
    January to 3 February 2022, after Sentinel-1B had stopped, and the archive holds no
    Sentinel-1B scene in that quarter. A planned pass is a forecast of intent, so the plan
    README labels the coming-weeks figure [likely] and says this.
47. *The exposure summary printed whole percentages, and every world share would have read
    0% to 3%.* The tool's markdown table now prints one decimal place. The first full run
    (UCDP 26.1, 95 countries, six parts) also showed a trap in my own headline habit:
    Sudan's 2023 events were 63% dark but its deaths only 17%, which looked like a bug. A
    breakdown by state (kept local) showed it is real: West Darfur's deadliest quarters got
    looks while Khartoum, Gezira and Kordofan did not. Lesson: when events and deaths
    disagree, break the country down before believing either.
48. *The sea ledger's `passes` column means something else at sea (19 Dec 2026).* On land
    a country's search box hugs its outline, so "passes" is close to "passes over the
    country". A sea zone is a box with land cut out. The search returns every scene over
    the box, including scenes that only clip a coast, so the Paracel zone shows 15 passes
    in quarters where every one of its sea squares had none. The README says to read
    `share_below_minimum` and `share_with_none` and not `passes`. A fix would keep only
    scenes that overlap the sea shape, as the grouped search already does for groups of
    islands. *Fixed the same day:* the sea ledger now keeps only scenes that touch the sea
    shape. A rerun of all 17 zones left every share unchanged and trimmed `passes` where
    coastal scenes had been counted (South China Sea 2023 Q2: 149 to 142).
49. *Grouped search boxes change `passes` for island groups at 10m (19 Dec 2026).*
    Outlines with more than 32 parts are searched with a few large boxes, and the results
    are then filtered to scenes that touch the outline itself. Shares are unaffected (they
    are counted per square). But `passes` for Japan, the Philippines, Indonesia, Australia,
    China and the like in `ledger/indopacific/` counts scenes touching any part of the
    outline, not scenes returned per island box. The 110m ledgers never reach 32 parts, so
    they are searched as before; the reruns in `tools/reproduce.json` confirm the committed
    tables still match.
50. *The latency ratio is a floor, and its interval says so badly (19 Dec 2026).* Over
    half of Sudan's 2022 to 2025 events were censored at 121 days (no image came within
    the 120-day limit, so the wait is only known to be longer). So its median is the cap,
    and every bootstrap resample (a repeated random redraw of the data) gives the same
    ratio (60.5 to 60.5). The interval looks exact and is not. The honest statement is the
    censored share (53%), which the README leads with. The pre-registration (the plan
    written before the data was read) fixed the ratio test, so it is reported as
    registered. But a future test with this much censoring should register the censored
    share instead.
51. *The control expectation failed, and that is informative.* Before the gap, Sudan
    already waited six times as long as Ukraine for radar (6 days against 1). The 2022 to
    2024 loss turned a slower record into an absent one; it did not create the difference.
    The README says so rather than blaming the ratio wholly on the satellite.
