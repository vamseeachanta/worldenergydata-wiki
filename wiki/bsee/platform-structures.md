---
title: "BSEE platform structures (PlatStruc raw data)"
tags: [bsee, platforms, structures, dataset, platstruc]
added: 2026-12-25
last_updated: 2026-12-25
domain: bsee
source_authority: "Bureau of Safety and Environmental Enforcement (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.data.bsee.gov/Platform/Files/PlatStrucRawData.zip
  - https://www.data.bsee.gov/
  - https://www.bsee.gov/site-page/disclaimer
---

# BSEE platform structures (PlatStruc raw data)

BSEE publishes its platform and structure tables as one file, `PlatStrucRawData.zip`, on [data.bsee.gov](https://www.data.bsee.gov/). Its address in the worldenergydata source registry (`data/catalog/source-registry.yml`) is `https://www.data.bsee.gov/Platform/Files/PlatStrucRawData.zip`.

## Tables

The library's refresh registry (`DatasetSpec("platstruc", ...)` in `worldenergydata.bsee.data.refresh.url_registry`) stores eight tables from the file:

| Table | Table |
|---|---|
| `mv_platstruc_structures` | `mv_platstruc_leases` |
| `mv_platstruc_authorityhist` | `mv_platstruc_platformincs` |
| `mv_platstruc_cgrefcodes` | `mv_platstruc_rightofways` |
| `mv_platstruc_inccount` | `mv_platstruc_ruers` |

The library reads a table as the archive member `<table>.txt`: comma-separated, cp1252 text with a header row (`_records` in `worldenergydata.bsee.analysis.abex`).

## Structure fields

The library's record schema (`PlatformStructureSchema` in `worldenergydata.bsee.data.schemas.platform`) names these fields:

| Field | Schema rule |
|---|---|
| `AREA_CODE`, `BLOCK_NUMBER`, `STRUCTURE_NUMBER` | required |
| `COMPLEX_ID_NUM`, `STRUCTURE_NAME`, `STRUC_TYPE_CODE`, `MAJ_STRUC_FLAG`, `FIELD_NAME_CODE`, `LEASE_NUMBER`, `DISTRICT_CODE`, `INSTALL_DATE`, `REMOVAL_DATE` | optional; a blank value is read as missing |
| `WATER_DEPTH` | optional; at least 0 |
| `DECK_COUNT`, `SLOT_COUNT` | optional integers |
| `LATITUDE`, `LONGITUDE` | optional; within -90 to 90 and -180 to 180 |

The table gives the library's schema. BSEE's own field definitions were not read for this page, so the units of `WATER_DEPTH` and the date formats are not stated here.

## Record key

The library identifies a structure by complex ID and structure number (`COMPLEX_ID_NUM`, `STRUCTURE_NUMBER`). Its decommissioning cost reader stops when one key carries two different `STRUC_TYPE_CODE` values (`_asset_details` in `worldenergydata.bsee.analysis.abex`).

## Structure types

The library's subsea-well classifier sorts `STRUC_TYPE_CODE` values into two groups to tag the type of host (`worldenergydata.bsee.analysis.intervention.subsea_classifier`):

- floating: `SPAR`, `TLP`, `SEMI`, `MTLP`, `FPSO`;
- fixed or bottom-founded: `FIXED`, `CAIS`, `WP`, `MOPU`, `CT`.

The classifier uses these groups only as context for the host type. The full list of BSEE codes and their meanings was not read for this page.

## Use

- Library loader: `worldenergydata.bsee.data.sources.zip.platform_data.PlatformDataFromZip`, which saves the tables to the library's binary store.
- The raw file is fetched from BSEE and kept outside Git. Cite the retrieval date with any count.

## Limits

- This page describes the file and how the library reads it. It publishes no structure counts.
- The structure name is not a field name. The field nickname comes from the deepwater-leases table (`FieldNameResolver` in `worldenergydata.bsee.data.field_names`).

## Cross-references

- Agency page: [BSEE](../bsee/index.md)
- Production file: [BSEE production (OGOR-A raw data)](../bsee/production.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-bsee/src/worldenergydata/bsee/`
