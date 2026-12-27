# ontology: a checked list of what this repository has found (`hontology`)

## What this is, in plain words

This repository studies when free satellites stopped watching places in crisis. It has
made 15 findings, such as "from 2022 to 2024, 4.5% to 4.9% of the world's people lived
where free radar satellites took almost no pictures".

Before a finding goes into a public post, two things must be true:

1. Its numbers come out the same when recomputed from the data saved here, as that data is now.
2. The sources it cites still say what the finding says they say.

If the wording changes, both must be done again. If only the data, the figures' rules or the
caveats change, the numbers must be recomputed: `python -m hontology recheck my-branch` does that
for every finding that needs it.

This folder keeps a record of every finding, the data and sources behind it, and every
check done on it. It answers one question: may this finding be used in a post yet, and
if not, what is missing? Changes go through named steps (for example "record a check"),
are saved on a separate branch first, and are only accepted if nothing they depended on
changed in the meantime. The longer design notes are in [`DESIGN.md`](DESIGN.md).

```
pip install -e ./common -e "./ontology[test]"
python -m hontology query ready                  # which findings a post may state, and why not
python -m hontology query claim sudan-fire       # everything to read before restating a finding
python -m hontology recheck my-branch            # recompute every finding whose data or wording moved
python -m hontology actions                      # what an agent may change
```

## The public toolkit

For aid analysts, newsroom and open-source researchers, and US and allied policy staff:
which findings here have been checked, and could free satellite radar see a crisis country
in a given quarter? Country and quarter level only; `ontology/public.json` lists what is
left out and why.

```
python -m hontology findings                     # findings with a passing rerun and a cited source
python -m hontology coverage SDN 2024Q1          # "Not well. Free Sentinel-1 radar was dark over Sudan ..."
python -m hontology countries                    # the countries the coverage ledger covers
python -m hontology export out/ [--outlines ne_110m_admin_0_countries.geojson]
```

The same in Python: `from hontology.public import Toolkit; Toolkit(Path(".")).coverage("SDN", "2024 Q1")`.
The public site publishes these exports under `api/`.

| Path | What it is |
|---|---|
| `src/hontology/schema.py` | Object and link types, checked on every write. |
| `src/hontology/ingest.py` | Builds the base graph from committed files; maps free-text source names to source ids. |
| `src/hontology/actions.py` | The actions, their preconditions and the post guardrail. |
| `src/hontology/policy.py` | Who may run what, where. |
| `src/hontology/store.py` | Main (rebuilt, never stored), branches, merges and conflicts. |
| `src/hontology/queries.py` | The canonical context queries. |
| `src/hontology/public.py` | The public toolkit: gated findings, coverage lookup, exports. |
| `src/hontology/aid.py` | The aid-rebuild layer: claims, channels, changes, cases and lessons from `aid_rebuild/data/`. |
| `src/hontology/aidbrief.py` | One-page restart brief per place (`brief AREA`, `briefs DIR`), written to `aid_rebuild/briefs/`. |
| `public.json` | What the public toolkit and site leave out, and why. |
| `schema.pg` | The same schema in Omnigraph's syntax, generated. |
| `log/main.jsonl` | Every merged action, in order. |
| `branches/` | Staged actions waiting for review. |

The graph holds ids, names, dates and wording already in the repository. It refuses any
coordinate or shape.
