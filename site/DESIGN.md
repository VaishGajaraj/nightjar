# Design guide for the tools' pages

One front end for every tool in this repository. A tool joins by adding one JSON file to
`site/views/`; the builder (`site/build.py`) turns it into a page with the same parts in the
same order as every other page. This file says what those parts are, why, and which sites
the patterns were learned from.

## What we studied

We read the pages below on 17 December 2026 and took patterns, not looks: no layout,
logo, typeface, colour scheme or code was copied. Where a site did not load for us, it is
listed as such and nothing was taken from it.

| Site | Page opened | What we took | What we avoided |
|---|---|---|---|
| Khthon | [khthon.org](https://khthon.org), [methodology](https://khthon.org/methodology/) | A methodology page that says what the method can and cannot see; findings stated with their limits next to them | Nothing behind its age gate was opened |
| Centre for Information Resilience | [Sudan Witness fire map and methodology](https://www.info-res.org/sudan-witness-fire-map-and-methodology), [Sudan Witness maps](https://www.info-res.org/sudan-witness-maps/), "How we found an RSF military camp in the Libyan desert" | Counts given as a funnel (detected, then checked, then confirmed); "claimed" kept apart from "verified" in the wording; the method page linked from the map | Maps that place individual sites: this site publishes no positions |
| Bellingcat | El Fasher investigation | The order finding, evidence, method, limitations; each claim tied to the evidence for it | Long single-column narrative as the only way in |
| Yale Humanitarian Research Lab | [Report on agricultural communities near El Fasher](https://ysph.yale.edu/hrl/news-article/hrl-report-rsf-intentionally-targeted-agricultural-communities-el-fasher/) | Confidence language used consistently; the date of the imagery stated next to the claim | PDF-only results that cannot be downloaded as data |
| Lighthouse Reports | Killing Fields of El Fasher | A short plain-language summary above the detail | |
| The Guardian | El Fasher graphic | One chart, one sentence above it that says what to see | |
| Our World in Data | Tree cover loss grapher and its redesign article | Source line under every chart; a table view and a download for every chart; the same chart frame on every page | |
| World Resources Institute | Global Forest Review 2024 | A changelog that says what changed in the numbers and why | |
| GPSJam | [gpsjam.org](https://gpsjam.org) and its FAQ | "Not judged" shown differently from "no interference"; the method's blind spots spelled out in the FAQ | The map needs WebGL; it did not draw for us, so we draw maps as SVG at build time |
| UCDP | Downloads page | Versioned files with the version in the name, so a number can be traced to a release | |
| Alaska Satellite Facility | Vertex manual | Search filters described in plain words | |

Pages we tried and could not read: Forensic Architecture (needs JavaScript we could not
run), a UCDP country page, the ACLED dashboard, an Our World in Data archive page.

## Principles

- **Plain English.** Write for a reader with a high school education and no background on
  the project. Say what a term means the first time (a pass is one satellite picture of a
  place; a quarter is three months). Keep it short and leave out filler. This is the
  rule for all writing in the project (19 December 2026).

1. **Answer first.** Each page opens with the question, the finding in one or two
   sentences, and its label: confirmed, likely or unverified, as defined in `MANIFESTO.md`.
2. **Limits next to the finding, not at the bottom.** The caveats sit beside the finding
   on a wide screen and right under it on a phone.
3. **Every number traceable.** Under each chart: the source, the file, the commit that last
   changed it and its date. A download of the columns shown and of the full file, with a
   checksum. The builder refuses a number in the page's text that is not in a document the
   page cites.
4. **No data is not zero.** Missing values are hatched, never drawn as the lightest colour,
   and the legend says so. A line breaks at a quarter or year with no value. A tool with no committed results gets an empty page that says
   what it is waiting for; nothing is filled in.
5. **Works without JavaScript and on a phone.** Wide charts scroll sideways inside their box
   on a phone, because shrinking them makes the labels too small to read. Charts are SVG drawn at build time. The
   script adds tooltips, table sorting and filtering, and the map's quarter slider. Pages
   make no requests to other sites when they load.
6. **Nothing that places a person or a site.** The builder refuses any column named like a
   coordinate and any cell that holds a coordinate pair (`hcommon.safety`). Village-level
   results stay out of the site entirely.
7. **What changed is visible.** Each page lists the commits that changed its files.

## The page

1. Breadcrumb and topic.
2. Title and question.
3. Any correction or retirement since the page first went up, dated and linked to the
   check that made it, above everything else. Pages are read from old links; the change
   has to come before the claim it changes.
4. Finding (text and label badge) beside "Read this before you use it" (caveats).
5. Up to three headline numbers, each computed from a committed file.
6. Charts, each with a caption that says how to read it, a legend, a source line and a
   "Show the numbers as a table" disclosure.
7. Tables, sortable and filterable.
8. How we got this: method documents, validation log, upstream data.
9. Download: shown columns and full files with checksums.
10. Changes: recent commits to the files.

## Charts

| Kind | Used for |
|---|---|
| Choropleth map (Equal Earth) with a quarter slider | A share per country per quarter |
| Heatmap grid | The same share across many countries and quarters at once |
| Lines or small multiples, with dated markers | A share or count over time; events such as a pre-registered onset |
| Bars, up to three groups | Comparing a few totals |

One axis per chart. Thin marks, recessive grid. Two or more series get a legend and direct
labels. Every chart also has its numbers as a table.

## Colour

Shares go into six fixed bins, `under 5%`, `5 to 10%`, `10 to 25%`, `25 to 50%`,
`50 to 75%`, `75% or more`. The 25% edge is the ledgers' own rule for a dark spell. The
bins are fixed so that the same colour means the same share on every page.

- Light mode ramp: `#88b9f3 #5f9fee #2f80e0 #1f66c4 #164c96 #0d3570`.
- Dark mode ramp (its own steps, not an inversion): `#1d4f8f #2766b5 #338ced #6aabf1 #9cc8f6 #cfe3fa`.
- Series: light `#257de0 #f47230 #00b894`; dark `#338ced #e76624 #00a888`.
- No data: a hatch pattern, the same in charts and legends.

Both ramps and both series sets were run through the dataviz palette validator on
17 December 2026: ramps pass lightness order, step gaps, single hue and light-end
contrast; series pass the colour-blind and normal-vision separation checks. In light mode
two series colours fall under 3:1 against white, so every chart with series also carries a
legend, value labels where they fit, and a table view.

Confidence badges are told apart by shape (solid, half and dashed rings) as well as by
their word, never by colour alone.

## Maps

Country outlines are Natural Earth 110m (public domain), downloaded at build time into a
git-ignored cache and never committed. Countries a ledger does not cover are hatched and
counted in the note under the map.

## Accessibility

Skip link, landmarks, one `h1` per page, focus rings, `aria-sort` on sortable tables, a
text alternative (`title` and `desc`) on every SVG, colours from the system's high-contrast
mode respected (`forced-colors`), animation stopped under `prefers-reduced-motion`, and a
print style that drops the controls.

## What a design tool would add

The pages are generated from data, so most design work is in `build.py` and `site.css`,
not in mock-ups. A design tool such as Figma would help with a visual identity (a name
mark, a cover image for posts). CI opens every page in Chromium, takes screenshots and runs an
accessibility checker (see `README.md`, Browser check). That browser cannot be installed in
the environment the site was built in, so there the charts were checked as images.
