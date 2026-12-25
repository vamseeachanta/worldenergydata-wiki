---
title: "BSEE deepwater permitted structures (PermStruc raw data)"
tags: [bsee, structures, subsea, boreholes, dataset, permstruc]
added: 2026-12-25
last_updated: 2026-12-25
domain: bsee
source_authority: "Bureau of Safety and Environmental Enforcement (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.data.bsee.gov/Other/Files/PermStrucRawData.zip
  - https://www.data.bsee.gov/
  - https://www.bsee.gov/site-page/disclaimer
---

# BSEE deepwater permitted structures (PermStruc raw data)

BSEE publishes its deepwater permitted structures as one file, `PermStrucRawData.zip`, on [data.bsee.gov](https://www.data.bsee.gov/). Its address in the worldenergydata source registry (`data/catalog/source-registry.yml`) is `https://www.data.bsee.gov/Other/Files/PermStrucRawData.zip`.

The library's configuration (`config/bsee.yml`, key `deepwater_structure`) records that the file moved from `/Platform/Files/` to `/Other/Files/` upstream and that the old path serves HTML (correction of 10 Jun 2026, worldenergydata #267). The same entry gives the zip as about 8.5 KB, measured live on 10 Jun 2026. The configuration router (`worldenergydata.bsee.data.config.config_router`) sets a daily update frequency.

## Tables

The library's refresh registry (`DatasetSpec("permstruc", ...)` in `worldenergydata.bsee.data.refresh.url_registry`) stores two tables from the file:

| Table | Library use |
|---|---|
| `mv_perm_platforms` | primary member (`primary_member_patterns: mv_perm_platforms.txt` in `config/bsee.yml`); written as `bsee_deepwater_structures.parquet` |
| `mv_subsea_boreholes` | subsea-borehole registry read by the intervention screens and the field-infrastructure bundles |

## Structure fields (mv_perm_platforms)

The library schema (`DeepwaterStructureSchema` in `worldenergydata.bsee.data.schemas.deepwater_structure`) mirrors the platform-structure schema and adds two permit fields. Field names follow the BSEE column headers.

| Field | Library use |
|---|---|
| `AREA_CODE`, `BLOCK_NUMBER`, `STRUCTURE_NUMBER` | required; the structure's location key |
| `COMPLEX_ID_NUM`, `STRUCTURE_NAME`, `STRUC_TYPE_CODE`, `MAJ_STRUC_FLAG`, `FIELD_NAME_CODE` | optional text; blank read as missing |
| `WATER_DEPTH`, `LATITUDE`, `LONGITUDE` | optional numbers; text that does not parse is read as missing |
| `INSTALL_DATE`, `REMOVAL_DATE` | optional dates |
| `DECK_COUNT`, `SLOT_COUNT` | optional integers |
| `LEASE_NUMBER`, `DISTRICT_CODE` | optional text |
| `PERMIT_NUMBER`, `BUS_ASC_NAME` | permit fields: permit number and the operator's business name |

The in-memory processor (`process_deepwater_structure_data` in `worldenergydata.bsee.data.processors.in_memory`) also parses `STE_CLRNCE_DATE` as a date when present.

BSEE's own field definitions were not read for this page, so the unit of `WATER_DEPTH` and the meanings of the type and flag codes are not stated here.

## Subsea boreholes (mv_subsea_boreholes)

The field-infrastructure bundle (`_append_subsea_boreholes` in `worldenergydata.bsee.pipeline.field_infrastructure`) matches rows to the requested area and block by `AREA_CODE` and `BLOCK_NUMBER`, and reads `WELL_NAME` (structure name and number), `BUS_ASC_NAME` (operator) and `WATER_DEPTH`. It records the match as `join_key: area_block` with no latitude, longitude or lease number.

The subsea classifier (`worldenergydata.bsee.analysis.intervention.subsea_classifier`) notes that the table has no `API_WELL_NUMBER`. Its wells therefore cannot be joined row by row to well tables keyed by API number; the classifier compares populations only.

## Use

- Field infrastructure bundles: subsea boreholes join to a field's area and block list.
- Intervention screens: `subsea_classifier` and `well_inventory_by_band` count the registry's subsea wells as context.
- The raw file is fetched from BSEE and kept outside Git. Cite the retrieval date with any count.

## Limits

- This page describes the file and how the library reads it. It publishes no structure or well counts.
- The borehole join uses area and block only; the bundle reads no field key from this table.

## Cross-references

- Agency page: [BSEE](../bsee/index.md)
- Platform file: [BSEE platform structures (PlatStruc raw data)](../bsee/platform-structures.md)
- Pipeline files: [BSEE pipelines (PipePerm and PipeLoc raw data)](../bsee/pipelines.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-bsee/src/worldenergydata/bsee/`
