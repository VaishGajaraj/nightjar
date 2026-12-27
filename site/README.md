# site: one front end for every tool

A static site built from the results committed in this repository. Each tool gets a page
with its finding, the limits on it, charts, tables, downloads and the history of its
files, all in the same layout. Why it looks the way it does: [`DESIGN.md`](DESIGN.md).

```
python site/build.py --out site/_build        # build the whole site
python site/build.py --check                  # check every view, write nothing
python site/build.py --out site/_build --view radar-crisis   # one page
python -m pytest -q site/tests
```

Open `site/_build/index.html` in a browser. Standard library only; the map needs one
download of Natural Earth outlines into `site/.cache/` (git-ignored). Use `--no-map` when
offline. GitHub Actions (`.github/workflows/site.yml`) builds the site on every push and
pull request. Nothing is published on a push: the public edition goes to GitHub Pages
only when the workflow is started by hand with `deploy` ticked, after Pages is switched on
in the repository settings. The workflow never switches Pages on itself.

```
python site/build.py --public --out site/_build   # the edition that goes to GitHub Pages
```

The public edition builds only the findings the ontology gives the full tier (a passing
rerun and a cited source; `python -m hontology findings`), drops every row on the
leave-out list in `ontology/public.json`, and adds `data.html` (a coverage lookup) and
`api/` (the toolkit's exports as plain files, which also serve as a read-only API).

## Adding a tool

Add `site/views/<id>.json`. The builder reads only the files the view names, keeps only
the columns it names, and refuses to build when:

- the view, a dataset, a chart, a table or a stat has a key the builder does not know (a
  misspelt filter would otherwise be skipped, and the rows shown);
- a column is named like a coordinate, or a cell holds a coordinate pair;
- a cell mentions made-up data;
- a chart has two rows for the same mark;
- the page's `group` is not one of the topics in `site.json`;
- the finding has no label (`confirmed`, `likely` or `unverified`, as in `MANIFESTO.md`);
- a number in the title, question, finding, scope, caveats, captions, legends, stat labels
  or notices is not in a document the view cites (`finding.from`, the `method` paths and each notice's
  `from`);
- a notice has no kind, date, text or record, or its kind is not `corrected` or `retired`;
- a file is not tracked by git.

If a file the view names does not exist yet, the page says what it is waiting for
(`waiting_for`) and shows nothing in its place.

That number check is a safety net, not proof: it asks whether the number appears anywhere in
the cited documents, not whether the sentence means the same thing. Someone still has to read
both.

### The view file

| Key | What it holds |
|---|---|
| `id` | Same as the file name |
| `tool`, `group`, `order` | Tool name; the index section (one of `groups` in `site.json`); position in it |
| `title`, `question` | The page heading and the question the tool answers |
| `finding` | `text`, `short` (for the index card), `label`, `scope` (for example "in two archives"), `from` (the document that states it) |
| `caveats` | Plain sentences shown beside the finding |
| `checked` | The day the view was last re-read against every document it cites (YYYY-MM-DD). The page shows it, and the build stops calling the page stale for changes before that day |
| `notices` | Changes made after a check: `kind` (`corrected` or `retired`), `date` (YYYY-MM-DD), `text`, and `from`, the validation log or retest that records it. Shown above the finding, newest first, and as a tag on the index card, so a reader of an old link sees the change first |
| `datasets` | Files to read, see below |
| `stats` | Up to three headline numbers |
| `checks` | Figures the finding states, written like `stats` but not shown on the page: the ontology's `verify_stats` recomputes `stats` and `checks` together and looks for each in the finding's text and caveats |
| `charts`, `tables` | See below |
| `method`, `sources` | Links to method documents in the repository, and upstream data |
| `waiting_for` | What the page says while a file is missing |

### Datasets

```json
{"id": "flights", "path": "adsb_ledger/results/ledger.csv",
 "filter": [{"column": "iso3", "in_dataset": "watchlist"}, {"column": "flown_km2", "gt": 0}],
 "derive": [{"op": "period", "out": "period", "from": "quarter"},
            {"op": "ratio", "out": "measurable_share", "num": "measurable_km2", "den": "flown_km2"}],
 "columns": ["iso3", "period", "measurable_share"],
 "source": "adsb.lol open flight-tracking archive"}
```

- `path`: one CSV or JSON file, or a list of files with the same columns read as one table,
  or a committed Markdown report with `table` naming the heading above the table to read.
  For JSON, `records` names the list to read (dotted path); a table keyed by name (an object of
  objects) reads as one row per entry, with its name in `key`.
- `rows`: keep only the rows with these ids in the file's first column. For a table of sources,
  the ontology links the finding to the same rows.
- `filter`: `equals`, `not_equals`, `in`, `not_in`, `gt`, `gte`, `lt`, `lte`, or `in_dataset`
  (keep rows whose value appears in an earlier dataset).
- `derive`: `period` (from `year` and `quarter` columns, or `from` a "2024Q1" style
  column), `ratio`, `one_minus`, `name` (country name from an ISO3 code), `concat`,
  `rename` (map values to labels), `split` (one cell into several columns on `sep`),
  `first_number` (the count in a cell such as "23 (56%)").
- `aggregate`: `{"by": [...], "sum": [...], "sort_desc": col}` turns rows into one row per
  value of `by` (an empty list gives one total row). A sum over only missing values stays
  missing.
- `melt`: `{"keep": [...], "columns": {"col": "Label"}, "name": ..., "value": ...}` turns
  columns into rows, for grouped bars such as before and after.
- `then_derive`: derive steps run after `aggregate` and `melt`. `change` gives
  (to - from) / from.
- `columns`: the columns kept. Only these are shown and offered for download.

### Stats

`{"label": ..., "dataset": ..., "col": ..., "where": {...}, "agg": ..., "format": ...}`.
`agg` is `first` (exactly one row must match), `max`, `min`, `sum`, `mean`, `median`, `count` or
`count_distinct`. In `where`, a plain value must be equal, a list means any of these, and a
rule such as `{"lte": 2021}` is read like a dataset filter. `"ratio": {"num": ..., "den": ...,
"by": ...}` groups the rows by `by`, takes sum(num) / sum(den) in each group, and `agg` (`min`,
`max`, `mean` or `median`) picks among the groups, as for an area-weighted share per quarter. `format` is `pct`, `pct1`, `int`, `millions`, `usd_m` ($3,877M), `change` (-42%), `fall` (a negative change written as a fall: -0.42 shows as 42%), `num2` (any number of places), `signed4` (any number of places, with its sign), `text`
or `auto`.

### Charts

Every chart takes `type`, `dataset`, `title`, `caption`, `legend` and `format`, and gets a
table view. Axis and column labels: `x_label`, `y_label`, `value_label`, `series_label` and
the like.

- `map`: `value` (a share), `period`, `default_period` (the quarter shown first). A slider
  moves through the quarters.
- `heatmap`: `row`, `col`, `value`, optional `rows_min_peak` to keep only rows that ever
  reach that share.
- `lines` (a quarter or year with no row leaves a gap in the line): `x`, `y`, optional `series` or `facet` (small multiples), `markers` (a dataset of
  dated events drawn as dashed lines, with `marker_x`, `marker_label`, `marker_match`), `y_max`.
- `bars`: `category`, `value`, optional `group` (up to three), `x_max`.

### Tables

`{"dataset": ..., "title": ..., "columns": [{"col": ..., "label": ..., "format": ...}],
"sort": ..., "max_rows": ...}`. Tables can be sorted by any column and filtered.

Changing a finding's `text`, `label` or `scope` takes it out of the public edition until the
ontology records a new passing check (`ontology/`), so when the finding still stands, put the
new context in a caveat instead.

## Links that keep their place

The page address keeps what a reader changed, so a copied link opens the same view: the
lookup's country and quarter (`data.html#SDN/2024-Q1`), each map's quarter (`#q1=2023-Q1`,
numbered in page order) and a table's sort (`#s-<table id>=<column><a or d>`).

## Stale pages

A page can fall behind its sources: a thread corrects a README or a validation log and
nobody re-reads the page. The builder compares each cited document's last commit with the
view file's last commit and its `checked` day. When a document changed later, the page
says so under Changes (an edit later on the same day as the committed check counts too), `--check` prints a `stale:` line (and a warning on the pull request
in CI), and `--strict` fails the build. To clear it, re-read the document, fix the view if
it is now wrong, and set `checked` to the day you did.

## Browser check

CI opens every built page in Chromium at phone and desktop width, light and dark, and
fails on serious accessibility findings (axe), script errors, a page wider than a phone,
or a sort or map control that does not respond. Screenshots and `report.md` are kept as
the `browser-check` artifact. To run it locally where a browser can be installed:

```
python site/build.py --out site/_build
cd site/tests/browser && npm install && npx playwright install chromium
node check.mjs ../../_build ../../_browser
```

## Pages built now

Fifteen: seven on satellite coverage (the crisis countries, the world, Pacific islands and
allies, Asian seas, people in the dark, places no satellite saw, NISAR), one on flight
tracking, three tests against confirmed harm (war deaths in the dark, days to the first
picture, the Sudan fire check), and one each on geolocation, climate and conflict, US aid, and
farming. The public edition leaves out any that have not passed the ontology's check.

## Next

See [`ROADMAP.md`](ROADMAP.md).
