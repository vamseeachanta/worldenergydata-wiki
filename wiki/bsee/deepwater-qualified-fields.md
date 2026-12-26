---
title: "BSEE deepwater qualified fields (DeepQual raw data)"
tags: [bsee, fields, leases, deepwater, dataset, deepqual]
added: 2026-12-25
last_updated: 2026-12-26
domain: bsee
source_authority: "Bureau of Safety and Environmental Enforcement (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.data.bsee.gov/Other/Files/DeepQualRawData.zip
  - https://www.data.bsee.gov/Other/DataTables/FieldDefinitions.aspx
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

### BSEE DeepQual field definitions

BSEE's [Deepwater Natural Gas and Oil Qualified Field Definitions](https://www.data.bsee.gov/Other/DataTables/FieldDefinitions.aspx) page, linked from the [Deepwater Natural Gas and Oil Qualified Fields](https://www.data.bsee.gov/Other/DataTables/DeepQualFields.aspx) query, was read on 26 Dec 2026. It lists the 12 fields above by the same names, with an Oracle data type and length for each.

| Header | BSEE type (length) | BSEE definition, in short |
|---|---|---|
| `FLD_NICK_NAME` | VARCHAR2 (45) | an administrative name used in industry for a block, tract or potential field, to keep it confidential |
| `LEASE_NUMBER` | VARCHAR2 (21) | the number the regulatory agency assigned to the lease |
| `AREA_CODE` | VARCHAR2 (6) | the abbreviation of an OCS geographical unit |
| `BLOCK_NUMBER` | VARCHAR2 (18) | a subdivision of an Official Protraction Diagram |
| `FLD_AVG_WTR_DPTH` | NUMBER (22) | the average water depth for all wells drilled in that field |
| `BUS_ASC_NAME` | VARCHAR2 (300) | the name of a business associate |
| `FIELD_NAME_CODE` | VARCHAR2 (24) | the name of the field in which the well is located |
| `FLD_DISCVR_DATE` | DATE (7) | the date total depth was reached in the first well that penetrated hydrocarbons in the field |
| `FLD_FIRST_PROD` | DATE (7) | the date any hydrocarbon production is first reported for the field |
| `LEASE_QLFY_DATE` | DATE (7) | the date a lease is determined capable of production in paying quantities, as established by the Minerals Management Service |
| `FIRST_PROD_DATE` | DATE (7) | the date a lease is first placed on continuous extraction or flow primarily for sales rather than testing |
| `FLD_LSE_EXPIR_DT` | DATE (7) | the year and month a lease is no longer associated with a field |

The delimited file of 26 Dec 2026 (`DeepQualRawData.zip`, HTTP `Last-Modified` 26 Dec 2026 10:31:23 GMT, sha256 `560f6ca6…7d3010a5`, member `mv_deep_water_field_leases.txt`) has the same 12 columns in the same order. The page states no unit for `FLD_AVG_WTR_DPTH`; the library's water-depth module takes it in feet, and that unit is not established from BSEE. By its definition the value is a field-level average over all wells drilled in the field, repeated on each lease row, not a water depth at the lease. `FIELD_NAME_CODE` is defined as a field name, but it holds a code (for example `KC875` in the file of 26 Dec 2026).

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
