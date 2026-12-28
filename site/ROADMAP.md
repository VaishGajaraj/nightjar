# site roadmap

## Where it stands (17 December 2026)

Ten pages built from committed results: five on satellite coverage, one on flight
tracking, two tests against confirmed harm, one verification tool and one on climate and
conflict. Every page builds from real files; the builder refuses positions, made-up data,
unlabelled findings and numbers that are not in the cited documents.

## Retrospective, 19 December 2026 (third session)

- **What changed around the site.** Other threads added the public edition, the country
  lookup and exports (PR 148), and a code review corrected several source documents
  (PR 152). Five pages cited documents that had changed after the page was last read:
  the flight, geolocation, people, world and Sudan fire pages.
- **What was wrong.** The lookup answered its own question backwards. The page asks "Was
  free radar watching?" and a dark quarter began "Yes. Free Sentinel-1 radar was dark".
  Choosing a country quickly could also fill the quarter list from the wrong country, and
  a failed file read on Check went unreported. A public build left its row filter switched
  on for anything built after it in the same process.
- **Fixed this session.** The lookup now opens "Not well" for a dark quarter and "Yes" for
  a covered one, answers as you choose, ignores late replies, and keeps the choice in the
  address (`data.html#SDN/2024-Q1`); the browser check tests all three on Sudan's real
  quarters. The builder flags pages whose cited documents changed after them (stale notes
  on the page, `stale:` lines, CI warnings, `--strict`). The five pages were re-read: the
  world page gains the land-weighting caveat (Russia 65 to 66% by area), the geolocation
  page the sign-reading result, the other three were unchanged and marked checked.
- **Also fixed.** The map's quarter and table sorts are now kept in the address; the map
  slider reads its quarter aloud to screen readers (it read a bare position before), and
  moving the slider stops Play. **Still weak.** There is
  no page for the US aid channel ontology (PR 151) or the China rows in the lookup yet;
  both wait on their threads' data landing.

## Retrospective, 17 December 2026 (second session)

- **What worked.** Building every page from committed files, with the builder refusing
  numbers that its cited documents don't contain, caught nothing wrong at merge and kept
  the pages honest by construction.
- **What was weak.** That check only asks whether a number appears in a cited document,
  not whether the document still stands. Two checks merged on the same day changed
  claims the site shows: Yale's report says the 41 North Darfur villages were razed (the
  Sudan fire page said burned), and the Euphrates and Tigris rain link was retired (the
  climate page said so only in its fourth caveat). A reader of an old link had no way to
  see either change.
- **Corrected this session.** The Sudan fire page now says razed for the Yale set (changed
  back to burned on 18 Dec, the field's usual word; see `research/2026-12-18-burned-not-razed.md`) and
  burned for Kutum, as `sudan_radar/docs/fire_flags.md` does. Pages can carry dated
  notices (`corrected` or `retired`), each tied to the log that records it, shown above
  the finding and tagged on the index card; the two pages above carry one each. A full
  file read by two tables on one page is now linked once.
- **First browser run.** The new CI check opened all 12 pages in four modes. No script
  errors, no page wider than a phone, sorting and the map slider worked, and axe found
  no contrast problems. It found one real fault: the sideways-scrolling charts on the
  three radar pages could not be reached by keyboard at phone width. Fixed by making
  every scroll box focusable and labelled.
- **Still weak.** Notices
  are written by hand from the validation logs; a page whose cited document changes
  could still drift without one. Next step on that: fail the build when a cited
  document's newest commit is newer than the view file and the view has no notice or
  re-check dated after it.

## Self-critique (first session)

- **Checked as images, not in a browser.** Charts were rendered to PNG and read; tooltips,
  sorting, the map slider, keyboard use and dark mode have not been tried in a real
  browser here, because the browser download is blocked in this environment. First job
  when a browser is available: screenshots at phone and desktop width, and an automated
  accessibility check (axe) in CI.
- **The lightest bin is now fairly strong.** To clear 2:1 contrast against white, "under
  5%" is a mid blue. Grids where most cells are near zero look busier than before. Worth
  testing a version where zero itself gets its own outline-only style.
- **The Sudan fire page has no chart.** There is no committed summary table, and
  village-level results are deliberately kept out. A small committed summary (counts by
  locality and month, no positions) would allow one.
- **Downloads repeat a file** when two datasets on a page read the same file (fixed 17 December).
- **No shareable state.** The map's quarter and a table's sort are not kept in the address.

## Next, in order

1. Browser checks: added to CI on 17 December (`tests/browser/check.mjs`: axe, phone-width
   overflow, script errors, sort and map controls, screenshots in light and dark). This
   environment still cannot run a browser, so CI is where they run.
2. Done 17 December: dated notices for corrected or retired findings. Done 19 December:
   the build flags pages whose cited documents changed after them.
3. Pages for the planted-area test and the access ledger when their results are committed.
   The access ledger's committed results include a Gaza area, which this channel keeps
   out of new work, so its page waits until those rows can be left out by rule.
4. Done 19 December: the lookup, the map's quarter and table sorts are kept in the page
   address (`#q1=2023-Q1&s-<table>=2d`), tested in the browser check.
5. Done 17 December: downloads link each full file once.
6. Done 19 December: the Sudan fire page charts the flag shares straight from the table in
   `sudan_radar/docs/fire_flags.md` (views can now read a table under a heading in a
   committed report, `hcommon.mdtable`), so no second copy of the numbers is kept.

## From the repo-wide plan (19 December 2026)

See `../research/2026-12-19-improvement-plan.md`. For the site: go live once Pages is set
to GitHub Actions (item 2), then pages for the allied coverage watch (item 3) and the
maritime ledger (item 4) as they land, and the automatic stale-citation notice (item 14).


## Next, from the 19 December session

7. Done 19 December: a US aid page from the ForeignAssistance.gov ledger (Asia-Pacific
   obligations before and after the 2025 cuts), with reusable `aggregate`, `melt` and
   `change` steps. Next: the channel statuses once they are a committed table.
8. Done 25 December (see item 21). The China rows in the lookup, once the toolkit thread commits them; check the answer
   wording reads right for a country outside the crisis list.
9. Done 19 December: a sea coverage page from the maritime ledger (17 Indo-Pacific zones and
   a North Sea control). Row labels on grids and bar charts now size to the longest name;
   long names such as "Central African Republic" were cut off at the left edge before.
10. Done 19 December: the crisis page gives Sudan's worst quarter by land as well (92%),
    after the land-area rerun flagged it as stale.
11. Done 19 December: a first-image page from the pre-registered latency test (Sudan,
    Ukraine, and exploratory Myanmar and the Philippines): share of recorded events with no
    free image within 120 days, and median days, by year and sensor.
12. Done 19 December: a page for the Indo-Pacific watch ledger (`gapwatch/ledger/indopacific`):
    44 Pacific islands, US territories and allies (PR 192).
13. A local test run failed once twice on 19 December (one test, not captured) and passed
    on every rerun; CI has not shown it. Next run that fails: keep the output (`-rf`) and fix.
14. Done 19 December: a page for the planted-area test (`planted_area/results/h2`), a
    failed test shown as plainly as a passed one. Bar charts now draw falls left of a zero
    line (they drew a sliver to the right before), with a `points` format for changes in
    a share. Seven pages were re-read after the plain-English rewrite of their sources;
    no number or label changed.
15. Next: the access ledger page once its Gaza rows can be left out by rule. (The aid
    channel statuses are done: item 22.)
16. Done 22 December: the site is called Nightjar. The repository is now
    `VaishGajaraj/nightjar`, so links, the sample download command and the site address
    (`vaishgajaraj.github.io/nightjar`) follow the new name. In GitHub Actions the build
    takes the repository's current name, so a later rename needs no code change.

## Retrospective, 23 December 2026 (fresh re-review)

- **What was wrong on the pages.** The Sudan fire page listed four source reports; its
  villages come from two (only the ontology read the view's list of rows; the builder skipped it). The Sudan deaths
  chart drew a line straight across 2023 Q1, a quarter with no recorded deaths, and closed
  the gap on its axis. Panel labels were cut off on the first-image page, and one on the
  climate page. Moving a map's slider changed 43 of 7,003 readings by a point, because the
  script rounded exact halves up and the builder rounds them to the even number. The lookup
  said "0% of its land" for 109 country-quarters where a little land was dark. Bar and line
  charts shrank to about 5 px text on a phone.
- **What the checks missed.** Staleness was judged by day, so documents rewritten 17 minutes
  after a page was checked passed as read: five pages. Numbers in a finding's scope and a
  chart's legend were not checked. All fixed, each with a test.
- **Still weak.** A number in the text only has to appear somewhere in a cited document. (Narrowed 24 December, item 20: a finding's own numbers must be in the document it is from.)
  (Fixed 24 December, item 18: editing a view no longer clears its stale mark.)
17. Done 24 December: a Corrections page lists every dated correction and retirement on the
    site, newest first, with a link to each page, and the top menu links to it. It lists
    only the pages in the edition being built.
18. Done 24 December: a page now counts as checked from the commit that set its `checked`
    day, not from its last edit. Before, any edit to a page (a rename, a new caption) hid
    every source change made before it. Turning this on showed two pages whose sources had
    changed on 23 December after their last check: the conflict page and the planted-area
    page. Both were re-read; neither needed a change.
19. Done 24 December: `checked` can also be a UTC time (`2026-12-24T21:19Z`), so a page
    re-read twice in one day can say so. Item 18 had made that impossible: a day can't move
    forward twice in a day. A time in the future is refused, since it would hide changes.
20. Done 24 December: a finding's numbers (its text, short line and scope) must now appear in
    the one document the finding names as its source, not just in any document the page
    cites. Only the climate page failed: it said disagreement "fell in 2" of 5 areas, which
    is true from the table but not written in the results file. That clause was cut; the
    page still says it rose in 3 of 5. Caveats and captions keep the wider rule.
21. Done 25 December: China's rows are in the lookup (item 8). The page's answer reads right
    for it, but the same answer from the command line and the Python toolkit
    (`python -m hontology coverage CHN 2024Q1`) still began "No. Free Sentinel-1 radar
    could see China": it answered "was it dark?" while the page asks "was free radar
    watching?". It now uses the page's words, and shows a share under 1% with one decimal
    as the page does. A test holds the two to the same words.
22. Done 25 December: the US aid page has a table of each kind of aid in each country, with
    its status (running, cut back or stopped), from `aid_rebuild/fa_ledger/measured_channels.csv`.
    The caption gives the rule from `measure.py`, which the page now cites. MCC's channels
    are left out of the table because they are measured on money paid out, not promised.
    Every row's status was checked against its own two figures; none disagreed.
23. Done 26 December: a page is out of date when the commit that recorded its check did not
    yet hold a source's latest change. Dates alone failed both ways: the US aid research's
    Malaysia change was written on 24 December and merged on 26 December, after the US aid
    page was last read, yet carried the older date, so it would have passed; and dating
    changes by their merge flagged 15 documents that the 23 December review had read on its
    own branch. Asking git whether the check's commit contains the change gets both right.
    A check not yet committed is still compared by day or time. The US aid page was
    re-read (only the research's claim counts changed, which the page does not use).
24. Done 26 December: a link to any page, pasted into a chat app or a social post, now shows
    a preview with the page's title and its short answer (for a finding page, the finding's
    short line, not the question). Each page also names its own address, so a copy of a
    page found elsewhere points back to the original. There is no preview picture yet.
25. Done 26 December: every finding page ends with an evidence chain. For each data file the
    page reads it names the code that wrote it, the record of where its inputs came from,
    where the rebuild steps are written, and each known gap in that chain. The links open
    each file as it was at its last commit. The list lives in `site/evidence.json`; a file
    with no entry is shown as "not yet traced" and fails the strict build. Each stat tile
    now names the file and column its number comes from, and a "Cite this page" box names
    the exact commit. 46 gaps are listed across the 30 files; closing them is the data
    owners' work (see the list in that file). The browser check now also opens every page
    of the full edition, and fails a page with no evidence chain or an unpinned link.
    The video geolocation page's title and question now say plainly that it is a
    best-case test using map features near each known spot, not clues read from videos.
26. Done 26 December: findings used words like "dark", "passes", "Sentinel-1B" and
    "pre-registered" with no explanation on the page. Each such word's first use in a
    finding now links to its plain definition on the How to read page (hover shows it too).
    The definitions live once, in `site/site.json` under `terms`, and the two satellite
    dates cite the research note they come from. "Pass" is matched only as "passes", since
    "pass" alone also means passing a test.
27. Done 26 December, from a reader-first review against Our World in Data, Global Fishing
    Watch and Bellingcat (studied 17 December, see DESIGN.md):
    - The front page opened with a question and a 70-word paragraph; the answer was three
      screens down on a phone. It now shows the main finding, with its label and a link to
      the evidence, right under the headline. Which page leads is `lead` in `site.json`.
    - Long pages (the climate page has over 300 table rows) had no way to jump around. Each
      finding page now lists its charts, tables and record sections under the finding.
    - Stat tiles read "how many different column iso3"; they now say "how many different
      values in column iso3", and the same for the other kinds of number.
    - The browser check now fails a card whose summary runs into its label line, and an
      "On this page" link that leads nowhere.
    Still poor, not fixed here: charts have no headline that says what to see in them
    (the Guardian pattern; titles name the measure, not the result); there is no picture
    for shared links; maps are drawn only at build time, with no zoom.
28. Done 26 December: every chart now has a "What to notice" line above it, as the
    Guardian does, so a reader knows what the chart shows before reading it. Each line's
    numbers must appear in the page's finding document, the same rule as the finding, and a
    chart with no such line fails the strict build. Each line was also checked by hand
    against the chart's own numbers. Two first drafts failed that check and were rewritten:
    the war-deaths chart includes 2021 (0.1%), so "1 to 6% each year" now says 2022 to
    2025; and the geolocation chart shows the current tool's results (28% to 71%), not the
    earlier "a fifth to a half".
29. Done 26 December: maps can be zoomed and moved. Buttons for zoom in, zoom out and the
    whole map sit above each map, double-click zooms in at a point, and a zoomed map can be
    dragged. On a phone the page still scrolls normally until the map is zoomed in, and
    country borders stay thin at any zoom. The browser check clicks zoom in and whole map
    on every map page.
30. Done 26 December: a link to any page, shared in a chat or a social post, now shows a
    picture: the page's title, its short answer, its label and the data date, on a plain
    1200 by 630 card (`site/og_image.py`). The words are the page's own checked title and
    finding, so the picture adds no claim. Pillow draws it; a build without Pillow makes
    no picture and leaves out the picture tag, so no link points at a missing file. The
    browser check fails a page whose picture tag points at a missing file.
31. Done 26 December, from a live look at Our World in Data and Global Fishing Watch
    (Bellingcat's page did not load for us this time):
    - Our World in Data lets a reader focus a world map on a region. Each map now has a
      "Zoom to a region" list, East and Southeast Asia first. The regions are Natural
      Earth's UN subregions, grouped; a country wider than two fifths of the map (Russia)
      is left out of its region's box so the zoom stays useful.
    - Global Fishing Watch says on its front page who the map is for, what a reader can do
      with it and how new the data is. The front page now lists what a reader can do here
      and gives the newest data date. The list says plainly that the code and source are
      recorded only for some files, since the evidence chain still has gaps.
    Not taken: Our World in Data's chart-picture download (our charts use the page's
    colours and would draw wrong on their own) and its chart, map and table tabs (every
    page already has the table under each chart).
32. Done 26 December, after the evidence audit (PR 234):
    - Each finding page's evidence chain now opens with the claims on that page, each
      linked to its record in `evidence/README.md` at the page's commit, with how it stands
      (holds, corrected, weak, a failed test) and whether a second method checked it.
    - Wording that said more than the data: "a quarter" meant both a fraction and three
      months, so the time is now "every three months" in the short answers; titles and
      card lines no longer say a country "went dark" or radar "stopped seeing" it, since
      the measure is fewer than three pictures in three months, not none; the front page
      says most pages are about one kind of satellite, free radar, and no longer says
      every file has its source recorded.
33. Done 26 December: a page whose finding is waiting for a recheck now says so beside its
    label ("Recheck pending", with the plain reason), and its front-page card says
    "recheck pending". Before, 14 of 15 cards said "confirmed" while only 3 pages passed
    the check for the public site. The label itself is unchanged: it says how the claim
    was found; the note says it has not been checked again since its wording changed.
    Card lines with jargon ("median crisis country-quarter", "FY2025", "state-years",
    an unexplained "NISAR") are rewritten in plain words.
34. Done 27 December, from a fresh read of each page as a first-time reader:
    - Tables, chart labels and map tips showed shares under 10% rounded to whole numbers,
      so the world table said 3% beside a "What to notice" line that said 2.9%. They now
      keep one decimal under 10%, and a share above zero prints as "under 0.1%", never 0.
      Claims are still checked with the rounding they were written in (`fmt(..., "pct")`,
      used by `tools/evidence.py` and the ontology's rerun); only what the page shows
      changed (`as_shown`). The map script and the country lookup round the same way,
      tested on every 0.001% below 10%; both rounded a tie such as 2.25% differently from
      Python before.
    - Charts and tiles use words like "dark" and "2022 Q1" that the finding's first-use link
      never reaches. Each page now lists, beside its caveats, the words it uses and what
      they mean (`words_on_page`, from `site.json` terms; a term's "seen" phrases count but
      are never linked).
    - The definition of "dark" said "a quarter or more of its land", which reads as three
      months. It now says 25%. The map note no longer says "(0 map outlines)".
35. Done 27 December, after the site went public: no page told a reader how to report a
    mistake. Each finding page now ends its "Cite this page" box with "Found a mistake?",
    a link that opens a GitHub issue with the page's address and the commit it was built
    from already filled in, and two prompts: what the page says, and what the reader found
    and where (`report_link`, `report_html`). The Corrections page has the same link. The
    Sudan fire page was re-read after the Sudan radar README changed its install steps;
    nothing the page states changed.
36. Done 27 December: the Corrections page is also a feed (`corrections.xml`, Atom), so a
    reader, a reporter or a newsroom tool can follow every correction and retirement
    without checking back. It is built from the same dated notices, newest first, with
    absolute addresses; an entry's id comes from the page, the day and the notice's words,
    so it does not change when a newer notice is added above it. Every page links it in
    its head and footer (`corrections_feed`).
