# worldenergydata-wiki

Public wiki of knowledge derived from US federal public-domain energy data: BSEE, NOAA, USGS and MMS. The ingestion code and
the dataset catalogue are in the companion library, [worldenergydata](https://github.com/vamseeachanta/worldenergydata).

The 10 harness rules apply: fleet-ops `harness/AGENTS.md`. The rules below are for this repository only.

## Objective

What each public dataset and field means, for users and their AI.

- Serves: Reach; Fast, clean flow
- Measure: Datasets documented / datasets used by tools.
- Ecosystem objective: watch real-world work, help with the Deckhand MCP, reach people, do the work, offer paid support, and improve every cycle.
- Seamless rule: each repository states what it hands to the next layer and one measure. Work that moves neither this repository's measure nor an ecosystem objective's measure waits.

## Layout

| Path | Content |
|---|---|
| `wiki/<domain>/` | The pages. Edit these. |
| `scripts/build_pages.py` | Builds the static site into `public/`, which Git ignores |
| `scripts/check_pages.py` | Checks the disclosures on the live pages |
| `reports/pages/` | Dated records of those checks |
| `MIGRATION_MANIFEST.md` | Where each kind of material goes, and what stays out |

## Rules

- Use only public-domain federal material, with two exceptions:
  - supporting SPE, OTC and JPT source pages: DOI only, with fair-use quotes of at most 50 words;
  - datasets with mixed contributors (`contribution_status: mixed_private_contributors`, for example NDBC
    ship-of-opportunity reports and wind-farm SCADA): publish the redacted summary here and keep the full data out.
- Give each page the full frontmatter in [README.md](README.md#page-shape-contract).
- This repository is public. Do not publish private paths, client records, licensed standards or private notes.

## Test

```sh
python -m pytest tests
python scripts/build_pages.py
```

Then check the pages in `public/` for broken internal links and private paths.
