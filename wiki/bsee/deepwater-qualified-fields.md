---
title: "BSEE deepwater qualified fields (DeepQual raw data)"
tags: [bsee, fields, leases, deepwater, dataset, deepqual]
added: 2026-12-25
last_updated: 2026-12-25
domain: bsee
source_authority: "Bureau of Safety and Environmental Enforcement (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.data.bsee.gov/Other/Files/DeepQualRawData.zip
  - https://www.data.bsee.gov/
  - https://www.bsee.gov/site-page/disclaimer
---

# BSEE deepwater qualified fields (DeepQual raw data)

BSEE publishes its deepwater qualified fields as one file, `DeepQualRawData.zip`, on [data.bsee.gov](https://www.data.bsee.gov/). Its address in the worldenergydata source registry (`data/catalog/source-registry.yml`) is `https://www.data.bsee.gov/Other/Files/DeepQualRawData.zip`, with a weekly update frequency.

The library's configuration (`config/bsee.yml`, key `deepqual`) writes the file as `bsee_deepwater_qualified_fields.parquet` and gives its size as about 0.07 MB. The entry records that the file moved from a registry-only refresh to the weekly cadence so that discovery and first-production dates stay current as fields qualify (worldenergydata #847). The lease-history fetch reads the same archive name from `https://www.data.boem.gov/Other/Files/DeepQualRawData.zip` (`config/source_freshness_register.yml`).

## Table

The library's refresh registry (`DatasetSpec("deepqual", ...)` in `worldenergydata.bsee.data.refresh.url_registry`) stores one table, `mv_deep_water_field_leases` (`primary_member_patterns: mv_deep_water_field_leases.txt` in `config/bsee.yml`). The lower-tertiary discovery builder (`scripts/field_development/build_lt_reserves_discovery.py`) describes it as one row per lease.

## Fields

The lease-history reader (`worldenergydata.bsee.boem_lease_history`) requires these 12 columns. Field names follow the BSEE column headers.

| Field | Library use |
|---|---|
| `FIELD_NAME_CODE` | field key; joins to BOEM field reserves and to the platform structures |
| `FLD_NICK_NAME` | field name; the field-name lookup (`worldenergydata.bsee.data.field_names`) maps code to name from it |
| `LEASE_NUMBER`, `AREA_CODE`, `BLOCK_NUMBER` | lease and block; the lease-to-field map and the block lookups |
| `FLD_AVG_WTR_DPTH` | field average water depth; a fallback field depth |
| `BUS_ASC_NAME` | company name, kept as event detail |
| `FLD_DISCVR_DATE`, `FLD_FIRST_PROD` | field discovery and field first-production dates |
| `LEASE_QLFY_DATE`, `FIRST_PROD_DATE`, `FLD_LSE_EXPIR_DT` | lease qualification, lease first-production and lease expiry dates |

BSEE's own field definitions were not read for this page. The library's water-depth module states `FLD_AVG_WTR_DPTH` in feet; BSEE's definition of the unit and of the averaging is not stated here.

## Use

- Field water depth: `worldenergydata.bsee.data.sources.bin.field_water_depth` averages `FLD_AVG_WTR_DPTH` per `FIELD_NAME_CODE`. It fills only the field codes the platform structures (`WATER_DEPTH` in `mv_platstruc_structures`) do not cover, for example subsea tiebacks with no structure of their own. The platform value wins where both exist.
- Field queries and infrastructure bundles: `worldenergydata.bsee.pipeline.field_query.build_lease_field_map` builds the lease-to-field map from `LEASE_NUMBER`, `FIELD_NAME_CODE` and `AREA_CODE`. `worldenergydata.bsee.pipeline.field_infrastructure` resolves a query by field code, nickname or lease number against this table and raises an error when the table is missing.
- Lease history: each row becomes a `deepwater_field` event dated by `LEASE_QLFY_DATE`, ending at `FLD_LSE_EXPIR_DT`, with the company, discovery and first-production dates as detail.
- Lower-tertiary discovery dates: the builder takes the earliest `FLD_DISCVR_DATE` per field code and prefers the field-level `FLD_FIRST_PROD` over the earliest lease-level `FIRST_PROD_DATE`.
- The raw file is fetched from BSEE and kept outside Git. Cite the retrieval date with any count.

## Limits

- This page describes the file and how the library reads it. It publishes no field, lease or depth values.
- The table covers deepwater qualified leases only, so a field-level value read from it describes the qualified leases, not every lease of the field.

## Cross-references

- Agency page: [BSEE](../bsee/index.md)
- Platform file: [BSEE platform structures (PlatStruc raw data)](../bsee/platform-structures.md)
- Production file: [BSEE production (OGOR-A raw data)](../bsee/production.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-bsee/src/worldenergydata/bsee/`
