# Ontology design: typed objects, links and actions for this repository

18 December 2026. Status: a working first slice (`ontology/src/hontology`), tested on the
repository's own findings, sources and Sudan event tables. Labels as elsewhere:
**confirmed** (read in a primary source today), **likely**, **unverified**.

## Short version

This folder is a bookkeeping layer. It lists each finding the repository has made, the
data and sources behind it, and the checks done on it. A finding may go into a public post
only after two checks pass: its numbers are recomputed from the saved data, and its cited
sources are read again. On 23 December 2026 all 15 findings were checked again, and the
owner approved those checks on 27 December, so all 15 pass. New checks wait in `branches/`
until the owner approves them.
The rest of this document explains the design in more detail.

## 1. The idea in one paragraph

The repository holds many findings, and each rests on data files and outside sources.
This layer gives each of those things a fixed type (finding, source, dataset, check) and
records how they connect. It also says what an agent may change, and how: only through
named steps ("actions") that check their rules before writing anything, such as "a
finding can't go into a post unless it was checked after its wording last changed". The
two parts need each other. Without fixed types, agents writing freely fill the record
with half-checked links. Without named steps, nothing stops an agent from skipping a
check. Palantir's documentation makes the same point: "semantics must be paired with
kinetics" [confirmed, 1]. A third part decides when an agent's change joins the shared
record. The agent's steps are first saved on a side copy (a "branch"), with a note of
everything they read. Merging replays each step against the current record, and refuses
if anything the agent read has changed or the step now gives a different result. So no
change lands on facts that have moved on since.

## 2. What was built, and where I pushed back

| Asked for | Built | Why |
|---|---|---|
| Omnigraph schema and engine | One Python schema (`schema.py`) that checks every write, and a copy in Omnigraph's format (`schema.pg`). The Omnigraph program itself is **not** installed. | Omnigraph is a Rust program installed by a script, with no Python library [confirmed, 5]. Installing it needs your yes, and every tool here is Python. The copy lets you try Omnigraph later. It was written from the docs and has **not** been tested in Omnigraph [unverified]. |
| Palantir-style actions | Seven named actions, each with rules that must hold first. Each returns its changes, which are checked before anything is written (`actions.py`). | The most useful part. It turns "no claim goes into a post without a fresh rerun and a reread of its source" into code instead of a habit. |
| Permission rules (Cedar) | About a dozen lines of rules in Cedar's style (`policy.py`): nothing is allowed unless a rule allows it, and a rule that forbids always wins. | Cedar itself would be a new library for four rules. The rules sit in one place, so moving them to Cedar later is easy. |
| A branch per agent, merged after human review | Staged steps in `branches/<name>.jsonl`, reviewed in the pull request, merged with `python -m hontology merge`, logged in `log/main.jsonl`. | Git already keeps versions and handles review. This layer adds what git can't: refusing a merge when something it relied on has changed (section 7). |
| Search that mixes links, keywords and meaning | Walks along typed links, plus a small keyword search that only picks where to start. No meaning-based (vector) search. | The record has about 1,000 objects. Vector search would need a model download and gain nothing at this size. |
| Simulations feeding the record | Not built. The record is rebuilt from the repository's files on every run, so a reworded finding shows up at once and any earlier check counts as out of date. | Simulated results don't belong here: every result comes from real data. The feedback that matters is that a changed finding goes back to "unchecked" by itself. |

The shared record ("main") is never saved as a file. It is rebuilt each time from the
repository's files plus the merged log, so a pull request that rewords a finding needs no
extra step. Nothing changes main except a merged action.

## 3. Sources read

1. Palantir, *The Ontology system* (architecture centre): objects, properties and links
   as the semantic layer; "semantics must be paired with kinetics"; data, logic, action
   and security integrated, with access control over both people and AI agents.
   palantir.com/docs/foundry/architecture-center/ontology-system/ [confirmed]
2. Palantir, *Core concepts*: "An object type is the schema definition of a real-world
   entity or event"; "A link type is the schema definition of a relationship between two
   object types"; actions, functions and interfaces defined the same way.
   palantir.com/docs/foundry/ontology/core-concepts/ [confirmed]
3. Palantir, *Action types overview*: an action is "the definition of a set of changes or
   edits to objects, property values, and links that a user can take at once", with side
   effects such as notifications, and edits written to a writeback dataset.
   palantir.com/docs/foundry/action-types/overview/ [confirmed]. The detail on submission
   criteria sits on pages not read here [unverified].
4. Wilczynski, Gregoire-Wright and Jackson, *Concept-centric Software Development*,
   arXiv:2304.14975 (2023). The first author is from Palantir. Software is organised
   around shared, governed "concepts". [confirmed that it exists and who wrote it; only
   the abstract was read]
5. ModernRelay, Omnigraph README and docs (github.com/ModernRelay/omnigraph, version 0.14,
   MIT licence). Branchable graph on the Lance format; `.pg` schemas with `@key`,
   `@unique`, `@index`, `@range`, `@check` and `@card`, enforced on every write; stored
   `.gq` queries; three-way merges that refuse on seven kinds of conflict; Cedar policy
   enforced server-side on every mutation; graph, BM25 and vector search fused in one
   query; MCP endpoint. [confirmed from the README and docs site. The docs give no full
   grammar, so `schema.pg` here is a best reading of it.]
6. *The Ontological Intelligence Stack*: **not found**. A search turned up a Substack post
   called "What a Modern Ontology Stack Actually Looks Like" and an INCOSE 2024 paper,
   *Towards a Systems Engineering Ontology Stack* (Gregory and Salado). Neither has that
   title, so it isn't relied on here.

## 4. What the audit found: where meaning is ambiguous today

Found on 18 Dec 2026 by building the record from the repository's files. Where each
stands now (20 Dec):

- **Findings live in site page files, not one table.** Each finding is a file in
  `site/views/` with a label, scope, caveats and the write-up it comes from (15 on main).
  The many bold findings in READMEs are not in the record at all. Still true.
- **Checks were prose.** Each project folder has a `VALIDATION.md` log, but no finding
  was linked to a check by name: on 18 Dec, 0 of 10 were. Fixed: checks are now recorded
  per finding in `log/main.jsonl` (section 9).
- **Sources are free text, spelled several ways.** The same catalogue appears as
  "Microsoft Planetary Computer, Sentinel-1 GRD catalogue", "Sentinel-1 on Microsoft
  Planetary Computer" and "Microsoft Planetary Computer (Sentinel-1)". `ingest.py` maps
  each spelling to one source by hand, and stops on any spelling it has not seen. Still
  true.
- **The fire finding's sources were too wide.** `sudan-fire` listed the whole
  `sudan_radar/data/sources.csv`, so it was credited to a report it doesn't use. Fixed
  19 Dec: it lists only the two Yale reports. Its counts come from village results kept
  out of git on purpose, so its figures can't be rerun here.
- **Burned or razed.** Settled 18 Dec: "burned" (section 9).
- **One column carries a link.** Control rows put "same sites as yhrl24-01" in
  `source_org`, and the record turns that into a `CONTROL_FOR` link. A column of its own
  would be cleaner. Still true.
- **"Likely" means two things.** It is used both for "sources agree" and for "nobody has
  done this before", a claim that rests on a search (`site/site.json`). Still open
  (section 9).

## 5. Nouns: object types

Each kind of thing in the record has a fixed list of fields, each of a fixed type. A
write with an unknown field is refused, and so is any map position or shape. Each object
is named by the id the repository already uses.

| Type | Named by | Fields it must have | Notes |
|---|---|---|---|
| Source | `id` | kind (investigation, data_catalogue, official, reference), name, label | Publisher, date and web address are optional, but a source marked confirmed must give the address it was read at. |
| Dataset | `path` | columns | One file in the repository. Row count is kept for CSVs. |
| Area | `id` (country code, or country code/region) | level (country, admin1), name | Never a point or a shape. |
| Event | `id` | kind (burned, razed, control), window_start, window_end, label, data_file | Ids and dates only. Positions stay outside git. |
| Finding | `id` (the site page's id) | tool, title, text, label, doc, digest | `digest` is a fingerprint of the text, label and scope. A check records the digest it saw, so a reworded finding needs a new check. `data_digest` is a second fingerprint: of every file the page reads, the rules that turn them into figures, the title and the caveats. A rerun records it too, so changed data needs a new rerun. |
| Correction | `id` | date, kind (corrected, retired), text, doc | One recorded by an action also lists the checks it cancels. |
| Validation (a check) | `id` | date, method, result (pass, fail, not_stated, area_checked, not_possible), scope (finding, area), note | `not_possible` means this kind of check cannot be done for the finding; the note says why. |
| Preregistration | `path` | title | A test written down before its data was looked at. |
| PostDraft | `path` | title, status (draft, approved_by_owner) | There is no "published" status, because publishing happens outside this tool. |

## 6. Relationships: link types

The count limits apply to each starting object, and are checked after each whole action.

| Link | From → To | How many per starting object |
|---|---|---|
| DRAWS_ON | Finding → Dataset | at least 1 |
| FROM_SOURCE | Dataset → Source | any |
| STATED_IN | Finding → Source | any |
| CORRECTS | Correction → Finding | exactly 1 |
| VALIDATES | Validation → Finding | exactly 1 |
| REPORTED_BY | Event → Source | exactly 1 |
| IN_AREA | Event → Area | exactly 1 |
| LISTED_IN | Event → Dataset | exactly 1 |
| CONTROL_FOR | Event → Event | at most 1 |
| TESTS | Finding → Preregistration | any |
| STATES | PostDraft → Finding | any |

On 23 Dec the record built from the repository's files held about 1,130 objects and 2,320
links.

## 7. Verbs: actions, their rules and who may run them

An action checks that everything it names exists and that its own rules hold. It then
**returns** its changes. Nothing is written until those changes pass the type and count
checks on a copy of the record.

| Action | Must hold first | What it adds |
|---|---|---|
| `register_source` | A new lower-case id. A confirmed source needs its address. | Source |
| `record_validation` | The finding exists, any document it cites is a file in the repository, and the date is not in the future. It can't say a figure was recomputed: only `verify_stats` can. | A check of the finding (with its current digest) + VALIDATES |
| `verify_stats` | The finding's page has figures. Each is worked out again from the saved data with the site's own code (`site/build.py`). A figure the finding states must appear in its text, and at least one must be in the finding itself, not only in a caveat. | as above, method `recomputed_from_dataset` |
| `record_correction` | The cited document exists and the date is not in the future. | Correction + CORRECTS. It cancels every check made before it, even on the same day. |
| `link_preregistration` | Both exist. | TESTS |
| `attach_claim_to_post` | The post is a draft. The finding is not unverified, is checked (section 9) on its current wording, has **no correction since**, and has **at least one source** behind its data. | STATES |
| `approve_post` | Every claim in the post still meets the rule above. | PostDraft status `approved_by_owner` |

Who may do what (`policy.py`). Nothing is allowed unless a rule allows it, and a rule
that forbids always wins:

- agents and the owner may run actions on a branch;
- nothing writes to main except a merge;
- only the owner may run `approve_post`; agents and reviewers are refused it;
- reviewers and the owner may merge.

The command line takes the role as a flag, so this guards against an agent's mistakes,
not against an attacker. Real identity is GitHub's: who merged the pull request.

**How a change gets merged.** `stage` saves each action with its inputs, role, changes
and a fingerprint of every object it read. `diff` shows what would change on main.
`merge` (reviewer or owner) refuses if any object read has changed on main since. It
runs each action again on today's main and refuses if the changes come out different,
then adds them to `log/main.jsonl`. A merge is all or nothing. CI (`check`) fails if the
log no longer replays onto today's files, or a staged branch no longer applies. So an
agent works like this: make a git branch, stage actions, open a pull request that shows
`branches/*.jsonl`, get it reviewed, merge with the command, commit the log, merge the
pull request.

Tried on real data on 18 Dec: an agent was refused `approve_post`; `attach_claim_to_post`
was refused for `sudan-fire` (no check of it); a note holding a map position was
refused; and a merge was refused when a finding changed under a staged branch (in
tests).

## 8. Questions an agent should ask the record

Each answer lists ids, so an agent can cite exactly what it read.

1. `query claim <finding>`: the finding, its caveats, data, sources, checks (current or
   out of date), corrections, pre-registrations and the posts that state it, and whether
   a post may state it now, and if not, why. **Run this before restating any finding
   anywhere.**
2. `query ready`: every finding, its tier and what stands between it and a post. On
   27 Dec, all 15 findings pass in full. `sudan-fire` is among them: its village outlines
   stay out of git, but the counts per area are now saved.
3. `query source <source>`: if this source turned out wrong, which data, findings and
   posts would need checking again. On 27 Dec, Sentinel-1 on Planetary Computer fed 14
   datasets and 9 findings.
4. `query area <area>`: events in a country and its regions, by kind, by the group that
   reported them and by file, and any reported event without a comparison window. For
   Sudan: 55 burned villages and 110 comparison windows, from 2 Yale reports. Every
   burned village has a comparison.
5. `query search <words>`: a keyword search over findings, sources, corrections and
   posts. It only picks where to start; each hit names the query to run next.

## 9. Decisions made, and questions still open

**What "checked" means (Vaish decided, 18 Dec 2026).** A finding is checked when two
things pass:

- **A rerun:** its figures are worked out again from the saved data and match its text.
- **A reread:** its cited sources are read again and still say what the finding says.

Both together give the tier `full`. If one of the two cannot be done, and the log says
why (result `not_possible`), the other alone gives the lower tier `single`. Only checks
made on the finding's current wording count, and a dated correction cancels the checks
made before it. The latest check of each kind decides, so a failed rerun takes the tier
away until a new one passes.

**How the rerun works.** Each site page lists `stats` (number tiles on the page) and may
list `checks` (figures the finding states). `verify_stats` works them out with the site's
own code. Every check must appear in the finding's text or caveats, or the rerun fails.
Figures match only as whole figures, sign included: "1%" does not match inside "91%",
and "0.02" does not match inside "-0.02". A figure listed both as a tile and as a check
is counted once (fixed 20 Dec; the notes on people-dark and sea-indo-pacific from 19 Dec
count theirs twice, and their results do not change). Claims that are not a single
figure, such as "China had the largest number in every year", rest on the project's
write-up and the review notes. A check may give `in_text`, the words around its figure
("fell {} in FY2025"), and then the figure counts only there. Each note in `log/main.jsonl` says which figures were
recomputed and which pages were read.

**Ways a finding could pass without being checked (found and closed, 23 Dec).** A reviewer
tried to get past the gate and could, six ways:

- *Changed data.* Only the words were fingerprinted, so a file could change after the check and
  the finding stayed "checked". A rerun now records which data it read. Older reruns don't say,
  so they no longer count, and all 14 findings with figures were rerun.
- *A number in the text for another reason.* conflict-dark's only recomputed figure, 5.7%,
  matched a caveat about map outlines, so nothing the finding says had been checked. A match in
  a caveat alone no longer passes, conflict-dark has two real checks, and the note now shows
  the words around each match and lists the numbers in the finding that no check covers.
- *A hand-written "recomputed: pass".* Only `verify_stats` can record that now.
- *A check dated in the future* would have outranked every later one. Refused.
- *A correction on the same day as a check* left the check standing. It now cancels it.
- *A retired finding* could be checked again and pass. It stays out until it is reworded.

What is still not covered: whether a reread really happened, and claims that aren't a single
number. Those rest on the reviewer reading the note. A change to a caveat forces a new rerun but
not a new reread, so read the caveats when you merge one. Until 27 Dec, nisar, planted-area
and radar-crisis listed no `checks`, only page tiles, so a figure missing from their text did
not fail them. Each now lists the figures its text states as checks. One figure in
radar-crisis is still unchecked: "Seven dark spells" is written as a word, and the check
matches digits only.

**Who approves a check (since 27 Dec).** The agent that writes a check does not approve it.
Checks are staged in `branches/`, the owner says yes, and only then are they merged into the
log, marked "owner". The owner's yes counts the checks; it is given on a summary, not on a
second sum. `VALIDATION.md` records each approval.

**What the checks caught, 18 to 19 Dec.**

- **people-dark:** first failed its reread. It counted people from Natural Earth's city
  list, which is old and meant for sizing map labels. It was redone with the EU's GHSL
  population grid and now passes.
- **people-dark, 2025:** the yearly 1.5% hid a dark first quarter (3.9%), so 2025 is now
  given quarter by quarter.
- **flight-jamming:** its range of 7% to 15% mixed a different set of countries each
  quarter. It now gives the typical (median) crisis country-quarter, 2%.
- **sea-indo-pacific:** it said Guam's waters lost the most coverage when the Sentinel-1B
  satellite failed. Three other seas lost more. The page now says so, with a dated
  correction.

**Which word for the Yale villages (Vaish decided, 18 Dec).** "Burned", the word most
groups in this field use: Human Rights Watch, the Centre for Information Resilience and
Yale's own text. Yale's report titles say "razed" and are quoted as written. Details:
`research/2026-12-18-burned-not-razed.md`.

**Sources named per finding (done 19 Dec).** A page that uses a shared sources table can
list only the rows its finding rests on. sudan-fire does this; other pages can too.

Still open:

1. **Split the "likely" label in two?** For example "likely" for claims backed by
   sources that agree, and "searched" for claims that nobody has done this before.
2. **Try the real Omnigraph?** Only worth it if the graph outgrows plain files or the aid
   plan in section 10 goes ahead. Installing it needs your yes.

## 10. Proposal: the same model for aid work, through a US and allied lens

Written 18 Dec 2026, following your rule that the work should matter to US strategy
abroad and to its allies, with Asia-Pacific and China welcome. Public data only.

**What got built since (19 to 20 Dec).** A different version of this idea now exists:
the aid rebuild layer (`src/hontology/aid.py`, explained in `aid_rebuild/DESIGN.md`).
Its basic unit is a "channel": one way US aid reached one place (the place, the sector
such as health, how it was delivered and through which partner), with its status and a dated history. Every
object traces to a sourced claim. It answers "what was cut here, and what would it take
to restart?", and `brief` writes a one-page restart note per country. The rest of this
section is the original plan for joining awards across public aid datasets, which is
still not built.

**Why the model fits.** US aid data is now scattered and changing. USAID stopped
administering awards on 1 July 2025, and State now manages the roughly $52.1 billion of
remaining active awards. GAO (GAO-26-108607, 30 September 2026) found State "lacks
complete and accurate data about foreign assistance awards, grants, and staffing"
[confirmed]. A record that joins the same award across public datasets, and
records where they disagree, is the same kind of cross-checking this repository
already does between two satellite archives.

**Added types.** Funder (government or multilateral), Award (one obligation, by its
public award id), Implementer (organisations only, never people), Activity, Sector,
Transaction (obligation or disbursement, by fiscal year), Plan (OCHA response plan),
Presence (an organisation working in an Area, from 3W tables), and Mismatch (two
sources disagree on the same award or figure). Links: Award FUNDED_BY Funder,
IMPLEMENTED_BY Implementer, IN_AREA Area, IN_SECTOR Sector, REPORTED_IN Source; Mismatch
BETWEEN Source and Source.

**Sources to ingest, in order.**

- ForeignAssistance.gov, the US government's public foreign assistance data. Its
  download page could not be read here, so the files and fields still need confirming
  [unverified].
- IATI, where US agencies and many allies publish activity-level data [likely].
- OCHA's Financial Tracking Service and HDX 3W tables, for who is funding and working
  where in each crisis [likely].
- For China, AidData's *Global Chinese Development Finance Dataset* 3.0: 20,985
  projects in 165 countries, $1.34 trillion, commitments 2000 to 2021, published
  6 November 2023 [confirmed]. Its page states no licence, so reuse terms need checking
  before anything is published.

**Questions it could answer.**

- Where did US-funded awards stop after January 2025, and in which crises did another
  donor's funding rise or not?
- Where does the same award differ between the US government's own data and IATI?
- In Pacific island and Southeast Asian states, where do US and allied projects sit
  beside Chinese-financed ones, by country and sector, and how did that change after
  2025?

Each would join the existing coverage ledgers by country and quarter: did the
satellites go dark where aid also stopped?

**Guardrails before any of it is public.**

- No private individuals.
- Implementers by organisation only. Naming small local partners in conflict areas can
  put staff at risk, so local partner names stay out of anything public even when a
  dataset carries them.
- Country and region level only.
- Nothing leaked, hacked or restricted.
- **Anything about US government programmes or China should go to you for
  prepublication review before it is posted**, given your background. Your earlier
  answer on prepublication review is still open.

## 11. How to run it

```
pip install -e ./common -e "./ontology[test]"
python -m hontology check            # what CI runs: the log replays, branches apply, schema.pg is current
python -m hontology query ready
python -m hontology recheck my-branch    # verify_stats for every finding whose rerun is out of date
python -m hontology stage my-branch verify_stats '{"finding":"radar-world","date":"2026-12-18"}'
python -m hontology diff my-branch
python -m hontology merge my-branch --role reviewer
python -m hontology export-pg        # after changing schema.py
```
