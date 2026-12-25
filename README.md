# worldenergydata-wiki

Public summaries and methods for US federal energy data from BSEE, NOAA, USGS and MMS. Read it at
[vamseeachanta.github.io/worldenergydata-wiki](https://vamseeachanta.github.io/worldenergydata-wiki/).

This repository holds the written pages only. The Python library
[worldenergydata](https://github.com/vamseeachanta/worldenergydata) fetches and processes the data.

## Objective

What each public dataset and field means, for users and their AI.

- Serves: Reach; Fast, clean flow
- Measure: Datasets documented / datasets used by tools.
- Ecosystem objective: watch real-world work, help with the Deckhand MCP, reach people, do the work, offer paid support, and improve every cycle.
- Seamless rule: each repository states what it hands to the next layer and one measure. Work that moves neither this repository's measure nor an ecosystem objective's measure waits.

## Pages

Each agency has an index page. It gives the data the agency publishes, what the library covers, and the sources.

| Page | Agency |
|---|---|
| [BSEE](wiki/bsee/index.md) | Bureau of Safety and Environmental Enforcement, Department of the Interior |
| [NOAA](wiki/noaa/index.md) | National Oceanic and Atmospheric Administration, Department of Commerce |
| [USGS](wiki/usgs/index.md) | US Geological Survey, Department of the Interior |
| [MMS](wiki/mms/index.md) | Minerals Management Service. It was reorganized in 2010 and 2011 into BSEE, BOEM and ONRR. |

A dataset page describes one dataset: its files or service, the fields the library reads, and the record key.
MMS has no dataset page.

| Agency | Dataset pages |
|---|---|
| BSEE | [production](wiki/bsee/production.md), [platform structures](wiki/bsee/platform-structures.md), [pipelines](wiki/bsee/pipelines.md), [deepwater permitted structures](wiki/bsee/permitted-structures.md), [wells](wiki/bsee/wells.md), [incidents and INCs](wiki/bsee/incidents.md), [deepwater qualified fields](wiki/bsee/deepwater-qualified-fields.md) |
| NOAA | [NDBC standard meteorological archive](wiki/noaa/ndbc-standard-meteorological.md), [CO-OPS tides and currents](wiki/noaa/coops-tides-and-currents.md), [NCEI Coastal Relief Model](wiki/noaa/ncei-coastal-relief-model.md) |
| USGS | [earthquake events](wiki/usgs/earthquake-events.md), [3DEP elevation](wiki/usgs/3dep-elevation.md) |

## Build and test

CI uses Python 3.12. The build uses only the standard library. The tests need `pytest`.
Every pull request builds the site and checks disclosures and reproducibility.
Page, builder and checker edits run all page tests. Main and nightly runs cover the full suite.

```sh
python -m pytest tests
python scripts/build_pages.py
```

The build writes the site to `public/`, which is not in Git. A push to `main` that changes a page or the builder publishes the site.

## Add or change a page

1. Confirm that the source is in the public domain, from its terms of use or under 17 USC §105.
2. Put the page in `wiki/<domain>/`. [MIGRATION_MANIFEST.md](MIGRATION_MANIFEST.md) says where each kind of material goes and
   what stays out.
3. Cite the dataset by agency, product identifier, release and source URL. Leave out local storage paths.
4. Give the page the frontmatter below and set `last_license_check` to the date of the check.
5. Run the tests and the build.

Do not add licensed standards, restricted inputs or private notes.

## Page-shape contract

Every page starts with these YAML fields:

```yaml
---
title: "Page title"
tags: [domain, topic, concept-class]
added: YYYY-MM-DD
last_updated: YYYY-MM-DD
domain: bsee | noaa | usgs | mms
source_authority: "Full agency name"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only | mixed_private_contributors
last_license_check: YYYY-MM-DD
sources:
  - https://www.data.bsee.gov/  # use the specific public dataset URL when available
---
```

- `visibility` is `public-federal-data` on every published page.
- `contribution_status` is `mixed_private_contributors` for data with private contributors, such as NDBC ship-of-opportunity
  reports or wind-farm SCADA. Publish only the redacted summary here. Keep the full data out of this repository.
- `last_license_check` is the date on which the source terms were last read. Check them every quarter.

## License

| Material | License |
|---|---|
| Wiki pages and other text | CC-BY-4.0, [LICENSE](LICENSE) |
| Scripts and workflows | MIT, [LICENSE-CODE](LICENSE-CODE) |
| The federal source data | Public domain, 17 USC §105 |
