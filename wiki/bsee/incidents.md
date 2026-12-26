---
title: "BSEE incident investigations and incidents of non-compliance (IncInv and INCS raw data)"
tags: [bsee, incidents, inspections, incs, enforcement, hse, dataset]
added: 2026-12-25
last_updated: 2026-12-26
domain: bsee
source_authority: "Bureau of Safety and Environmental Enforcement (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.data.bsee.gov/Other/Files/IncInvRawData.zip
  - https://www.data.bsee.gov/Company/Files/INCSRawData.zip
  - https://www.data.bsee.gov/Other/DataTables/FieldDefinitions.aspx?page=incinv
  - https://www.bsee.gov/stats-facts/offshore-incident-statistics
  - https://www.data.bsee.gov/
  - https://www.bsee.gov/site-page/disclaimer
---

# BSEE incident investigations and incidents of non-compliance (IncInv and INCS raw data)

BSEE publishes two raw-data files on [data.bsee.gov](https://www.data.bsee.gov/) about safety events and enforcement on the Outer Continental Shelf:

- `IncInvRawData.zip`: incident investigation records. Address in the worldenergydata configuration (`config/bsee.yml`): `https://www.data.bsee.gov/Other/Files/IncInvRawData.zip`.
- `INCSRawData.zip`: incidents of non-compliance (INCs) issued after inspections. Address: `https://www.data.bsee.gov/Company/Files/INCSRawData.zip`.

The library's configuration sets a quarterly update frequency for both (`bsee_incidents` and `bsee_incs`). The yearly [offshore incident statistics](https://www.bsee.gov/stats-facts/offshore-incident-statistics) are a third, separate source. The library keeps them as one workbook per year, because the older `IncidentStatisticsRawData.zip` on data.bsee.gov returned a web page, not a zip, on 2026-11-12 and 2026-12-18 (`config/bsee.yml`, entry `OffshoreIncidentStatistics`).

## Incident investigations (IncInv)

The refresh registry (`DatasetSpec("incinv", ...)` in `worldenergydata.bsee.data.refresh.url_registry`) stores one table, `mv_acc_investigations`. The importer (`BSEEIncInvImporter` in `worldenergydata.hse.importers.bsee_incinv_importer`) and the public refresh (`worldenergydata.hse.public_refresh`) read these columns:

| Field | Library use |
|---|---|
| `DATE_OCCURRED` | key field; parsed as month/day/year |
| `MILITARY_TIME` | key field; time of the event |
| `AREA_BLOCK` | key field; location |
| `ACCIDENT_TYPE` | key field; event type text, used for the severity proxy |
| `LEASE_NUMBER` | optional; the refresh counts the blanks |
| `PANEL_DISTRICT`, `STATUS` | required columns; not part of the key |

Both readers use a comma separator, although the importer's docstring calls the file tab-delimited.

### BSEE IncInv field definitions

BSEE's [Incident Investigations Field Definitions](https://www.data.bsee.gov/Other/DataTables/FieldDefinitions.aspx?page=incinv) page, linked from the [Incident Investigations](https://www.data.bsee.gov/Other/DataTables/IncidentInvestigations.aspx) query, was read on 26 Dec 2026. It lists seven entries with an Oracle data type and length for each.

| Header | BSEE type (length) | BSEE definition, in short |
|---|---|---|
| `DATE_OCCURRED` | DATE (7) | the day, month and year the incident occurred |
| `MILITARY_TIME` | VARCHAR2 (321) | the time in hours and minutes when the incident occurred |
| `LEASE_NUMBER` | VARCHAR2 (21) | the number the regulatory agency assigned to the lease |
| `AREA_BLOCK` | VARCHAR2 (25) | a subdivision of an Official Protraction Diagram |
| `PANEL_DISTRICT` | VARCHAR2 (8) | An indicator of whether a panel was formed to investigate the incident. |
| `STATUS` | VARCHAR2 (8) | the completion level of a study, for example completed, terminated or active |

The page lists `AREA_BLOCK` twice; the second entry has no definition. The delimited file of 26 Dec 2026 (`IncInvRawData.zip`, HTTP `Last-Modified` 26 Dec 2026 10:42:35 GMT, sha256 `42af0c44…8650e88f`, member `mv_acc_investigations.txt`) has the same seven columns in the same order, with `ACCIDENT_TYPE` in fifth place, where the page repeats `AREA_BLOCK`. `ACCIDENT_TYPE` is not on the page, so its definition and code list are not established; the library's severity proxy reads it as free text. In that file every `PANEL_DISTRICT` value is `DISTRICT` or `PANEL`, and every `STATUS` value is `Complete` or `Pending`; the page's examples (completed, terminated, active) are not the file's spellings. The page states no time zone for `MILITARY_TIME`; the file holds it as `HH:MM` text.

The public refresh fails closed before it counts anything. It refuses a file without these columns, a blank or repeated key (`DATE_OCCURRED`, `MILITARY_TIME`, `AREA_BLOCK`, `ACCIDENT_TYPE`), and a date that does not parse or that falls outside the configured window or after the download date. An unknown event code is kept in every count.

The refresh sorts events into five labels by the first match in `ACCIDENT_TYPE`: fatality, major, injury or lost time, serious, and evacuation or muster. Its docstring states that this is an analyst-defined proxy, not a regulatory severity ranking. The vocabulary follows the 30 CFR 250.188 categories as defined in BSEE NTL 2019-N05.

## Incidents of non-compliance (INCS)

The refresh registry (`DatasetSpec("incs", ...)`) stores 14 tables from the file:

| Tables | Content, as named |
|---|---|
| `mv_incs_by_oper` | INC counts by operator; the importer's primary table |
| `mv_incs_warnings_<region>`, `mv_incs_shutins_<region>`, `mv_incs_fac_shutins_<region>` | warnings, component shut-ins and facility shut-ins, for `alaska`, `gulf` and `pacific` |
| `mv_incs_inspections_<region>` | inspections, for the same three regions |
| `mv_insp_by_oper` | inspections by operator |

The importer (`BSEEINCSImporter` in `worldenergydata.hse.importers.bsee_incs_importer`) reads these columns of `mv_incs_by_oper`:

| Field | Library use |
|---|---|
| `INC_DATE` | date; a row whose date does not parse is skipped with a warning |
| `REGION` | region code: `G` Gulf of Mexico, `A` Alaska, `P` Pacific |
| `BUS_ASC_CODE`, `BUS_ASC_NAME` | operator code and name |
| `WARNING_INCS`, `COMP_SHUTIN_INCS`, `FAC_SHUTIN_INCS` | INC counts by enforcement action |

Each row gives up to three records, one for each non-zero action. Each record carries its own count, so the number of records is not the number of INCs (`worldenergydata.hse.enforcement`, worldenergydata issue 1683). That module publishes INCs by year and action with small cells hidden (`annual_inc_table`), and operator totals only by size band, without operator names (`operator_inc_bands`).

## Use

- HSE screens: investigation records by year, area and severity proxy, from the public refresh.
- Enforcement trends: annual INC counts by action.
- The raw files are fetched from BSEE and kept outside Git. Cite the retrieval date with any count.

## Limits

- This page describes the files and how the library reads them. It publishes no incident or INC counts.
- Investigation counts are records, not exposure-normalized incident rates: the files carry no hours worked or other denominator.
- The investigation table has no API well number, so its records cannot be joined row by row to well tables.
- BSEE's field definitions were read for the IncInv file (26 Dec 2026). No field definitions page for the INCS file was found from the [raw data page](https://www.data.bsee.gov/Main/RawData.aspx) or the [INCs query](https://www.data.bsee.gov/Company/INCs/Default.aspx), so the meanings of the INC tables and their fields are taken from their names only.

## Cross-references

- Agency page: [BSEE](../bsee/index.md)
- Platform file: [BSEE platform structures (PlatStruc raw data)](../bsee/platform-structures.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-bsee/src/worldenergydata/hse/`
