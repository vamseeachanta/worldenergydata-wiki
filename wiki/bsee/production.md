---
title: "BSEE production (OGOR-A raw data)"
tags: [bsee, production, dataset, ogor-a]
added: 2026-12-25
last_updated: 2026-12-25
domain: bsee
source_authority: "Bureau of Safety and Environmental Enforcement (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.data.bsee.gov/Production/Files/ProductionRawData.zip
  - https://www.data.bsee.gov/
  - https://www.bsee.gov/site-page/disclaimer
---

# BSEE production (OGOR-A raw data)

Monthly oil, gas and water production reported to BSEE on OGOR-A, per lease, completion and month. The file is `ProductionRawData.zip` on [data.bsee.gov](https://www.data.bsee.gov/). Its address in the worldenergydata source registry (`data/catalog/source-registry.yml`) is `https://www.data.bsee.gov/Production/Files/ProductionRawData.zip`.

## Columns

The library reads the 19 OGOR-A columns by position (`OGOR_COLUMN_NAMES` in `worldenergydata.bsee.data.sources.bin.ogor_production_loader`):

| # | Column | # | Column |
|---|---|---|---|
| 1 | `LEASE_NUMBER` | 11 | `AREA_CODE_BLOCK_NUM` |
| 2 | `COMPLETION_NAME` | 12 | `OPERATOR_NUM` |
| 3 | `PRODUCTION_DATE` (YYYYMM) | 13 | `SORT_NAME` |
| 4 | `DAYS_ON_PROD` | 14 | `BOEM_FIELD` |
| 5 | `PRODUCT_CODE` | 15 | `INJECTION_VOLUME` |
| 6 | `MON_O_PROD_VOL` | 16 | `PROD_INTERVAL_CD` |
| 7 | `MON_G_PROD_VOL` | 17 | `FIRST_PROD_DATE` |
| 8 | `MON_WTR_PROD_VOL` | 18 | `UNIT_AGT_NUMBER` |
| 9 | `API_WELL_NUMBER` | 19 | `UNIT_ALOC_SUFFIX` |
| 10 | `WELL_STAT_CD` | | |

The table gives the library's positional names. BSEE's own field definitions were not read for this page, so the volume units are not stated here.

## Record key

Lease, completion and month do not identify a record uniquely. One completion can report separate producing intervals in the same month. The library's committed Green Canyon 478 extract has five such pairs for completion SS006 (intervals S01 and S02, August to December 2024). The library therefore keys a record on lease, API well number, completion, month, producing interval, unit agreement, allocation suffix and product code (`OGOR_RECORD_KEY` in `worldenergydata.bsee.data.production_duplicates`). An exact duplicate row is dropped and counted. Two rows with the same key and different values stop the load, because summing both would count the record twice.

## Use

- Library wrapper: `worldenergydata.bsee.api.ProductionQuery`, with `query(lease=..., years=...)`, `query(year=...)` and `annual_summary(year=...)`.
- The raw files are fetched from BSEE and kept outside Git. Cite the retrieval date with any total.

## Limits

- This page describes the file and how the library reads it. It does not publish production totals.
- The library's stored yearly `.bin` files each lost their first record to a header error when they were written. The library re-labels the columns by position and logs the loss. This affects about 30 of roughly 4.55 million rows over 30 years, as the library's loader documentation states.

## Cross-references

- Agency page: [BSEE](../bsee/index.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-bsee/src/worldenergydata/bsee/`
