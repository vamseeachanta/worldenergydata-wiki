---
title: "BSEE wells (Borehole, eWell WAR, EOR and APM, and APD raw data)"
tags: [bsee, wells, boreholes, war, eor, apm, apd, dataset]
added: 2026-12-25
last_updated: 2026-12-26
domain: bsee
source_authority: "Bureau of Safety and Environmental Enforcement (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.data.bsee.gov/Well/Files/BoreholeRawData.zip
  - https://www.data.bsee.gov/Well/Files/eWellWARRawData.zip
  - https://www.data.bsee.gov/Well/Files/eWellEORRawData.zip
  - https://www.data.bsee.gov/Well/Files/eWellAPMRawData.zip
  - https://www.data.bsee.gov/Well/Files/APDRawData.zip
  - https://www.data.bsee.gov/Main/RawData.aspx
  - https://www.data.bsee.gov/Main/HtmlPage.aspx?page=borehole
  - https://www.data.bsee.gov/Main/HtmlPage.aspx?page=boreholeFields
  - https://www.data.bsee.gov/Well/APD/FieldDefinitions.aspx
  - https://www.bsee.gov/site-page/disclaimer
---

# BSEE wells (Borehole, eWell WAR, EOR and APM, and APD raw data)

BSEE publishes its well records as five raw-data files under `https://www.data.bsee.gov/Well/Files/`, listed on the [raw data page](https://www.data.bsee.gov/Main/RawData.aspx). The worldenergydata source registry (`data/catalog/source-registry.yml`, section `bsee`) lists each of them. It gives the Borehole and the three eWell files a daily update frequency, because BSEE rebuilds them every day at the same address.

## Files

| File | BSEE page label | Tables (members) |
|---|---|---|
| `BoreholeRawData.zip` | Borehole Delimit | `mv_boreholes_all` |
| `eWellWARRawData.zip` | eWell Submissions WAR Delimit | `mv_war_main`, `mv_war_main_prop`, `mv_war_main_prop_remark`, `mv_war_boreholes_view`, `mv_war_open_hole_runs`, `mv_war_open_hole_tools`, `mv_war_tubular_summaries`, `mv_war_tubular_summaries_prop` |
| `eWellEORRawData.zip` | eWell Submissions EOR Delimit | `mv_eor_mainquery`, `mv_eor_mainquery_prop`, `mv_eor_completions`, `mv_eor_completionsprop`, `mv_eor_perf_intervals`, `mv_eor_cut_casings`, `mv_eor_geomarkers`, `mv_eor_hcbearing_intvl_comps`, `mv_hcbearing_intervals`, and four code tables (`mv_eor_casingcutcodes`, `mv_eor_compstatcodes`, `mv_eor_hydrobarbtypecodes`, `mv_eor_operationcodes`) |
| `eWellAPMRawData.zip` | eWell Submissions APM Delimit | `mv_apm_main`, `mv_apm_main_prop`, `mv_apm_main_prop_narrative`, `mv_apm_suboperations`, `mv_apm_preventers`, `mv_apm_rig_view`, `mv_apm_questions`, `mv_apm_question_responses`, `mv_apm_resubmittals`, `mv_apm_verbals`, `mv_apm_attachments`, and four code tables (`mv_apm_borehole_stat_codes`, `mv_apm_primary_op_codes`, `mv_apm_suboperation_codes`, `mv_apm_well_type_codes`) |
| `APDRawData.zip` | not recorded in the library | `mv_apd_main_all`, `mv_apddata_all` |

WAR is the well activity report, EOR the end of operations report and APM the application for permit to modify. APD is the application for permit to drill. The sha256 values below are shortened to their first and last 8 hex digits. The member lists come from the library's pinned snapshot manifest (`data/modules/bsee/series_basis/2026-11-23/manifest.json`) for the Borehole and eWell files. For the APD file they come from the refresh registry (`DatasetSpec("Well_APD_Default", ...)` in `worldenergydata.bsee.data.refresh.url_registry`). The registry also refreshes `war` (`mv_war_main`, `mv_war_main_prop`) and `borehole` (`mv_boreholes_all`).

## Pinned snapshot

BSEE rebuilds the Borehole and eWell files daily, so the file at the address changes and an earlier day's bytes cannot be downloaded again. The library therefore pins one download, made on 23 Nov 2026 between 18:54 and 18:56 UTC, as the one basis for its well counts. The manifest records each file's BSEE page date, HTTP `Last-Modified`, size and sha256, and the sha256 of each member:

| File | BSEE file date (page, US Central) | Bytes | sha256 |
|---|---|---|---|
| `BoreholeRawData.zip` | 11/23/2026 4:31:21 AM | 3,488,947 | `72fa55e5…41c66a5c` |
| `eWellEORRawData.zip` | 11/23/2026 4:36:30 AM | 4,501,468 | `b67c6182…8ee603bc` |
| `eWellAPMRawData.zip` | 11/23/2026 4:36:24 AM | 35,824,667 | `1a38ed6c…7fd7da50` |
| `eWellWARRawData.zip` | 11/23/2026 4:42:43 AM | 131,539,276 | `84a5860c…aac84e8c` |

The archives are kept outside Git. The APD file is not part of the snapshot. Cite the snapshot date with any well count taken from these files.

## Borehole fields

The borehole reader (`worldenergydata.bsee.data.loaders.well.borehole_acquirer`) downloads `BoreholeRawData.zip`, extracts `mv_boreholes_all.txt`, and keeps these 18 columns where they exist. Field names follow the BSEE column headers.

| Field | Library use |
|---|---|
| `API_WELL_NUMBER` | well key, normalised by the library's API-number normaliser |
| `WELL_NAME`, `WELL_NAME_SUFFIX` | well name |
| `BOTM_LEASE_NUMBER`, `BOTM_AREA_CODE`, `BOTM_BLOCK_NUMBER` | bottom-hole lease and block |
| `COMPANY_NAME` | operator name |
| `WELL_SPUD_DATE`, `TOTAL_DEPTH_DATE` | spud and total-depth dates, parsed as dates |
| `BH_TOTAL_MD`, `WELL_BORE_TVD`, `WATER_DEPTH` | measured depth, true vertical depth and water depth, stored as 32-bit floats |
| `BOREHOLE_STAT_CD`, `WELL_TYPE_CODE` | borehole status and well type codes |
| `SURF_LATITUDE`, `SURF_LONGITUDE`, `BOTM_LATITUDE`, `BOTM_LONGITUDE` | surface and bottom-hole positions |

The reader caches the download for up to 30 days.

### BSEE field definitions and code lists

BSEE's [Field Definitions for Boreholes](https://www.data.bsee.gov/Main/HtmlPage.aspx?page=borehole) page and its [code list page](https://www.data.bsee.gov/Main/HtmlPage.aspx?page=boreholeFields) were read on 26 Dec 2026. The definitions page describes the fixed-width dump by column alias (for example "BH Total MD", "True Vertical Depth"), not by the delimited column headers. The mapping below pairs an alias with a header by name only.

| Delimited header | BSEE alias | BSEE definition, in short |
|---|---|---|
| `API_WELL_NUMBER` | API Well Number | 2-digit state code, 3-digit county code (pseudo codes offshore), 5-digit unique well code and, where it applies, a 2-digit sidetrack code, as defined in API Bulletin D12A |
| `WELL_NAME_SUFFIX` | Well Name Suffix | extension that counts the new wellbores drilled |
| `WELL_SPUD_DATE` | Spud Date | date the rig first begins boring into the earth's surface |
| `RKB_ELEVATION` | RKB Elevation | distance in feet from the rig kelly bushing to the mean sea level |
| `BH_TOTAL_MD` | BH Total MD | distance along the borehole axis from the rig kelly bushing to the maximum penetration |
| `WELL_BORE_TVD` | True Vertical Depth | vertical distance from the rig kelly bushing to the maximum depth of the well, in feet |
| `TOTAL_DEPTH_DATE` | Total Depth Date | date drilling reached the final total depth |
| `BOREHOLE_STAT_DT` | Status Date | date the borehole status became effective |
| `WELL_TYPE_CODE` | Type Code | final classification of the borehole by purpose of drilling |
| `BOREHOLE_STAT_CD` | Status Code | conditions relating to the borehole |
| `WATER_DEPTH` | Water Depth | depth of water from the water level to the mud line |
| `SURF_LATITUDE`, `SURF_LONGITUDE`, `BOTM_LATITUDE`, `BOTM_LONGITUDE` | Surface and Bottom Latitude and Longitude | angles on the spheroid; for the bottom position a positive value denotes north or east |

Units: BSEE gives feet for `RKB_ELEVATION` and `WELL_BORE_TVD` only. The definitions page states no unit for `BH_TOTAL_MD` and `WATER_DEPTH`, and no horizontal datum for the four coordinates. No `SURF_LONGITUDE` in the file of 26 Dec 2026 is positive, which is consistent with west longitude under the bottom-position sign rule; BSEE does not state that rule for the surface position.

Code lists (boreholeFields page):

- `WELL_TYPE_CODE`: `C` Core Test, `D` Development, `E` Exploratory, `N` Non-Operation, `O` Other, `R` Relief, `S` Strat Test.
- `BOREHOLE_STAT_CD`: `APD` Application for Permit to Drill, `AST` Approved Sidetrack, `BP` Bypass, `CNL` cancelled after the APD or sundry was approved, `COM` Borehole Completed, `CT` Core Test Well, `DRL` Drilling Active, `DSI` Drilling Suspended, `PA` Permanently Abandoned, `ST` Borehole Side Tracked, `TA` Temporarily Abandoned (BSEE spells it "Abandonded"), `VCW` Volume Chamber Well.
- Well class (fixed dump only): `DIR` Directional, `HOR` Horizontal, `SPK` Spoke, `SPL` Splitter, `STR` Straight Hole.
- The API state and area list pairs each 5-digit code with a parish, county or OCS area, for example `60811` GC Green Canyon and `60817` MC Mississippi Canyon.

The delimited file of 26 Dec 2026 (`BoreholeRawData.zip`, HTTP `Last-Modified` 26 Dec 2026 10:31:22 GMT, sha256 `74a76c3f…18a966be`) has 26 columns. Every `WELL_TYPE_CODE` value in it is on the type list, and every `BOREHOLE_STAT_CD` value is on the status list (`BP` and `CT` do not occur). The definitions page does not cover five of its columns: `WELL_TD_SS`, `WELL_BP_ST_KICKOFF_MD`, `CASING_CUT_CODE`, `UNDWTR_COMP_STUB` and `REGION_CODE`. Their meanings and codes are therefore not established. `COMPANY_NAME` stands in the delimited file where the fixed dump has Operator Number.

### BSEE APD field definitions

BSEE's [APD/AST/ABP Online Query Field Definitions](https://www.data.bsee.gov/Well/APD/FieldDefinitions.aspx) page was read on 26 Dec 2026. It lists 24 fields by the same names as the delimited headers of the `mv_apddata_all` member, with an Oracle data type and length for each.

| Header | BSEE type (length) | BSEE definition, in short |
|---|---|---|
| `API_WELL_NUMBER` | VARCHAR2 (36) | 2-digit state code, 3-digit county code (pseudo codes offshore), 5-digit unique well code and, where it applies, a 2-digit sidetrack code, as defined in API Bulletin D12A |
| `MMS_COMPANY_NUM` | VARCHAR2 (15) | number MMS assigned to the business entity, individual or agency |
| `BUS_ASC_NAME` | VARCHAR2 (300) | name of the business associate |
| `BOTM_AREA_CODE`, `BOTM_BLOCK_NUM`, `BOTM_LEASE_NUM` | VARCHAR2 (6, 18, 21) | OCS area abbreviation, protraction-diagram block and lease of the bottom-hole location |
| `DISTRICT_CODE` | NUMBER | sub-office of an OCS regional office with delegated field-operations authority |
| `APD_RECEIVED_DT` | DATE | date the APD was received by the district office |
| `SURF_N_S_DIST`, `SURF_E_W_DIST` | NUMBER | distance from the borehole surface location to the north or south, and the east or west, block boundary |
| `SURF_N_S_CODE`, `SURF_E_W_CODE` | VARCHAR2 (3) | whether that distance is measured from the north (`N`) or south (`S`), and the east (`E`) or west (`W`), boundary |
| `SURF_AREA_CODE`, `SURF_BLOCK_NUM`, `SURF_LEASE_NUM` | VARCHAR2 (6, 18, 21) | area, block and lease of the surface location |
| `WELL_NAME` | VARCHAR2 (18) | name assigned to the well, a special name or the name of its property |
| `WATER_DEPTH` | NUMBER | depth of the water at a well or platform location from the water level to the mud line |
| `RIG_ID_NUM`, `RIG_NAME` | NUMBER; VARCHAR2 (300) | MMS internal rig number; rig name assigned by the drilling contractor |
| `SURF_X_COORD_LOC`, `SURF_Y_COORD_LOC` | NUMBER | east-west and north-south coordinates of the surface location |
| `SURF_LATITUDE`, `SURF_LONGITUDE` | NUMBER | angles on the spheroid; a positive value denotes north or east |
| `APD_APRV_DATE` | DATE | date the APD was approved by MMS Field Operations |

Units: the page states no unit for `WATER_DEPTH`, `SURF_N_S_DIST` and `SURF_E_W_DIST` (its distance definitions say "footage or distance"), no projection or datum for the X and Y coordinates, and no horizontal datum for the latitude and longitude. No `SURF_LONGITUDE` in the file of 26 Dec 2026 is positive, which is consistent with west longitude under the stated sign rule. The page gives no code list; every `SURF_N_S_CODE` value in that file is `N` or `S`, and every `SURF_E_W_CODE` value is `E` or `W`.

The delimited file of 26 Dec 2026 (`APDRawData.zip`, HTTP `Last-Modified` 26 Dec 2026 10:30:53 GMT, sha256 `67df0ac0…8b939979`) has two members. `mv_apddata_all` has 26 columns: the 24 defined fields plus `WELL_NAME_SFIX` and `REGION_CODE`, which the page does not cover, so their meanings and codes are not established. `mv_apd_main_all` is not covered by the page: it has 63 columns (for example `SN_APD`, `PERMIT_TYPE`, `KICKOFF_POINT_MD`, `SUBSEA_BOP_FLAG`, `RIG_TYPE_CODE`, `RATED_WTR_DEPTH`), and those definitions are not established. Some of its headers spell a defined field differently (`SURF_BLOCK_NUMBER`, `SURF_E_W_DISTANCE`); that they mean the same is assumed by name only.

## Use

- Well activity: the WAR reader (`worldenergydata.bsee.data.loaders.block.war_data`) reads `mv_war_main`. The rig-day, intervention-demand and completion-activity analyses under `worldenergydata.bsee.analysis` use it.
- Per-well records: the well loader (`worldenergydata.bsee.data.loaders.api.well`) merges its well tables on `API_WELL_NUMBER`, the same key the borehole reader normalises.
- End of operations reports: the completion and intervention characterisation (`scripts/reporting/build_completion_intervention.py`, criteria in `config/analysis/bsee/completion_intervention.json`) reads four EOR members through `worldenergydata.bsee.analysis.completion_intervention.activity.read_archive`: `mv_eor_mainquery`, `mv_eor_completions`, `mv_eor_operationcodes` and `mv_eor_compstatcodes`. `read_archive` copies only the named members out of the archive and parses them with the library's in-memory ZIP processor. Before analysis, the run checks that `mv_eor_mainquery` has `SN_EOR`, `API_WELL_NUMBER`, `EOR_OPERATION_CD` and `BOREHOLE_STAT_DT`, and that `mv_eor_completions` has `SN_EOR_FK` and `SN_EOR_WELL_COMP`. It counts EOR records per well and flags workovers by `EOR_OPERATION_CD`; the two code tables are written to the report as the operation and completion-status vocabularies, sorted by `VALUE`. The other nine EOR members are pinned but not read by the library.
- Applications for permit to modify: the jack-up and liftboat activity release (`scripts/bsee/build_jackup_activity.py`) reads one APM member, `mv_apm_rig_view`, and keeps `RIG_ID_NUM`, `RIG_NAME` and `RIG_TYPE_CODE`. Each WAR report's rig name (`mv_war_main`) is matched to it after edge trimming and case folding; a report is kept only when exactly one rig matches and its type is `JU` (jack-up) or `LB` (liftboat), and is otherwise excluded with a recorded reason. The other APM members are pinned but not read by the library. The legacy module configuration (`base_configs/modules/bsee/bsee.yml`) has an `apm` key, but its paths are the APD folders and its column list is an APD field list; it does not read `eWellAPMRawData.zip`.
- The raw files are fetched from BSEE and kept outside Git.

## Limits

- This page describes the files and how the library reads them. It publishes no well, borehole or permit values.
- The EOR and APM tables are pinned but not described field by field here. The fields named under Use are the ones the library code checks or keeps (worldenergydata `main` at `bebb83dd`); their definitions and code values were not read from BSEE.
- BSEE's field definitions were read for the Borehole file and for the APD member `mv_apddata_all` (26 Dec 2026). For the eWell files and the APD member `mv_apd_main_all` they were not read.
- The Borehole definitions describe the fixed-width dump. The delimited header names are paired with the aliases by name, not by a BSEE cross-walk.

## Cross-references

- Agency page: [BSEE](../bsee/index.md)
- Permitted structures: [BSEE deepwater permitted structures (PermStruc raw data)](../bsee/permitted-structures.md)
- Production file: [BSEE production (OGOR-A raw data)](../bsee/production.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-bsee/src/worldenergydata/bsee/`
