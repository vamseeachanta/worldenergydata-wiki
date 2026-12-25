---
title: "BSEE pipelines (PipePerm and PipeLoc raw data)"
tags: [bsee, pipelines, segments, dataset, pipeperm, pipeloc]
added: 2026-12-25
last_updated: 2026-12-25
domain: bsee
source_authority: "Bureau of Safety and Environmental Enforcement (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.data.bsee.gov/Pipeline/Files/PipePermRawData.zip
  - https://www.data.bsee.gov/Pipeline/Files/PipeLocRawData.zip
  - https://www.data.bsee.gov/
  - https://www.bsee.gov/site-page/disclaimer
---

# BSEE pipelines (PipePerm and PipeLoc raw data)

BSEE publishes its pipeline records as two files on [data.bsee.gov](https://www.data.bsee.gov/): the pipeline permits, `PipePermRawData.zip`, and the pipeline locations, `PipeLocRawData.zip`. The worldenergydata source registry (`data/catalog/source-registry.yml`) lists them at these addresses:

| Registry key | Address |
|---|---|
| `PipePermRawData` | `https://www.data.bsee.gov/Pipeline/Files/PipePermRawData.zip` |
| `PipeLocAllRawData` | `https://www.data.bsee.gov/Pipeline/Files/PipeLocRawData.zip` |

The library's configuration router (`worldenergydata.bsee.data.config.config_router`) records that the older `PipeLocAll` file went stale and that the live location file is `PipeLocRawData.zip` (correction of 10 Jun 2026, worldenergydata #267). It sets a daily update frequency for both files.

## Tables

| File | Archive member | Library reader |
|---|---|---|
| `PipePermRawData.zip` | `mv_pipeperm_segments.txt` | `read_bulk_archive(..., "permit", ...)` in `worldenergydata.bsee.pipeline_screening_io`; `_asset_details` in `worldenergydata.bsee.analysis.abex` |
| `PipeLocRawData.zip` | `mv_pipelinelocation.txt` | `read_bulk_archive(..., "location", ...)` in `worldenergydata.bsee.pipeline_screening_io` |

The refresh registry (`worldenergydata.bsee.data.refresh.url_registry`) stores the location table as `pipeloc/mv_pipelinelocation.bin`. It has no entry for the permit file; the permit file is fetched by the enhanced refresh (`refresh_pipeline_permit_data_enhanced` in `worldenergydata.bsee.data.refresh.data_refresh_enhanced`) and by the readers above.

The two readers decode the members differently: the screening reader as UTF-8 with an optional byte-order mark, the decommissioning cost reader as cp1252. Both expect a header row.

## Segment fields (PipePerm)

The screening reader refuses a permit member that lacks any of these columns or repeats a column name:

| Field | Library use |
|---|---|
| `SEGMENT_NUM` | segment key; joins permits to locations |
| `STATUS_CODE` | segment status |
| `PPL_SIZE_CODE` | pipeline size code |
| `PROD_CODE` | product code |
| `SEG_LENGTH` | segment length; the decommissioning cost reader reads it as an integer, with a blank read as 0 |
| `MAOP_PRSS` | maximum allowable operating pressure |

BSEE's own field definitions were not read for this page, so the units of `SEG_LENGTH` and `MAOP_PRSS` and the meanings of the status, size and product codes are not stated here.

## Location fields (PipeLoc)

The screening reader requires `SEGMENT_NUM`, `ASBUILT_SEQ_NUM`, `LATITUDE` and `LONGITUDE`, and copies `ASBUILT_SEQ_NUM` to `POINT_NUM` as the point order along the segment. The field-infrastructure bundle (`_match_pipeline_locations` in `worldenergydata.bsee.pipeline.field_infrastructure`) also reads `NAD_YEAR_CD` (datum year), `PROJ_CODE` and `PPL_APURT_TYPE`; a row with an appurtenance type becomes an appurtenance record.

## Record key

A pipeline segment is identified by `SEGMENT_NUM` in both files. The decommissioning cost reader keeps a segment's length only when every permit row for that segment number gives the same `SEG_LENGTH`; otherwise it records 0 for that segment.

## Use

- Pipeline screening: `worldenergydata.bsee.pipeline_screening_io` reads both members, checks each input file against an expected SHA-256 digest and refuses a mismatch.
- Field infrastructure bundles: `worldenergydata.bsee.pipeline.field_infrastructure` joins locations to the segments matched from pipeline maps and decommissioning cost tables.
- The raw files are fetched from BSEE and kept outside Git. Cite the retrieval date with any count.

## Limits

- This page describes the files and how the library reads them. It publishes no segment or pipeline counts.
- The right-of-way descriptions (`RowDescRawData.zip`, table `mv_rowdescriptions`) and the deepwater permitted structures (`PermStrucRawData.zip`, [its page](../bsee/permitted-structures.md)) are separate files.

## Cross-references

- Agency page: [BSEE](../bsee/index.md)
- Platform file: [BSEE platform structures (PlatStruc raw data)](../bsee/platform-structures.md)
- Production file: [BSEE production (OGOR-A raw data)](../bsee/production.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-bsee/src/worldenergydata/bsee/`
