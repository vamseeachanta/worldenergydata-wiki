---
title: "Migration manifest — public energy datasets"
added: 2026-05-20
last_updated: 2026-12-14
domain: cross-domain
---

# Migration manifest — public-data corpus routing

Publish new analyses of public federal data here. Review older material page by page before copying it. Exclude licensed interpretations, correspondence and project inputs.

## Source data and software

Keep raw files outside Git. Cite the agency dataset URL and version in each page. Use the [public library](https://github.com/vamseeachanta/worldenergydata) for ingestion code and the dataset catalogue.

## What LANDS HERE going forward

| Artifact class | Lands at | Notes |
|---|---|---|
| New BSEE-derived analyses | `wiki/bsee/<topic>.md` | Use the page-shape contract from README.md |
| New NOAA-derived methodology / dataset summaries | `wiki/noaa/<topic>.md` | NOAA mixed-contributor datasets (e.g., NDBC ship-of-opportunity) carry `contribution_status: mixed_private_contributors` — route summary public, keep the full data outside this wiki |
| New USGS-derived material | `wiki/usgs/<topic>.md` | Geological surveys, oil-and-gas reserve assessments, mineral economics |
| New MMS legacy material | `wiki/mms/<topic>.md` | Pre-2010 MMS publications under 17 USC §105 |
| New academic papers cited as supporting context (SPE, OTC, JPT) | `wiki/<domain>/sources/<paper>.md` | DOI-only references; verbatim quoting under fair-use ≤ 50 words per source |

## Exclusions

Keep vendor standards, client records and mixed analyses with unclear rights outside the public collection. Recheck the source terms when a publisher changes them and record the review date in `last_license_check`.
