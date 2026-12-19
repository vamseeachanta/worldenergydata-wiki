---
title: "Migration manifest — public energy datasets"
added: 2026-05-20
last_updated: 2026-12-19
domain: cross-domain
---

# Where material goes

New analyses of public federal data are published in this wiki. Older material is reviewed page by page before it is copied here.

## What belongs here

| Material | Location | Note |
|---|---|---|
| BSEE analyses | `wiki/bsee/<topic>.md` | |
| NOAA methods and dataset summaries | `wiki/noaa/<topic>.md` | Some datasets have private contributors, such as NDBC ship-of-opportunity reports. Set `contribution_status: mixed_private_contributors`, publish the redacted summary and keep the full data out. |
| USGS surveys, reserve assessments and mineral economics | `wiki/usgs/<topic>.md` | |
| MMS publications from before 2010 | `wiki/mms/<topic>.md` | Public domain under 17 USC §105 |
| Supporting papers from SPE, OTC and JPT | `wiki/<domain>/sources/<paper>.md` | Cite by DOI only. Quote at most 50 words per source under fair use. |

Each page follows the [page-shape contract](README.md#page-shape-contract).

## What stays out

- Licensed interpretations and vendor standards
- Client records, correspondence and project inputs
- Mixed analyses with unclear rights
- Raw data files. Cite the agency dataset URL and version on the page.

The ingestion code and the dataset catalogue are in the [public library](https://github.com/vamseeachanta/worldenergydata).

When a publisher changes its terms, check them again and record the date in `last_license_check`.
