---
title: "BSEE — Bureau of Safety and Environmental Enforcement"
tags: [bsee, regulator, offshore, oil-gas, public-domain]
added: 2026-05-20
last_updated: 2026-12-25
domain: bsee
source_authority: "Bureau of Safety and Environmental Enforcement (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.data.bsee.gov/
  - https://www.bsee.gov/site-page/disclaimer
  - https://www.bsee.gov/about-bsee/our-organization/organizational-history
  - https://uscode.house.gov/view.xhtml?req=%28title:17%20section:105%20edition:prelim%29
---

# BSEE — Bureau of Safety and Environmental Enforcement

US Department of the Interior agency responsible for safety and environmental enforcement on the US Outer Continental Shelf, including the Gulf of Mexico, Pacific, and Arctic regions. Created in 2011 from the dissolution of the Minerals Management Service (MMS).

## Data corpus scope

BSEE publishes production data, well records, platform and pipeline records, incident investigations and inspection results. The worldenergydata source registry (`data/catalog/source-registry.yml`) lists these BSEE raw-data files:

- Production: `ProductionRawData.zip`
- Wells: `APDRawData.zip` (permits), `BoreholeRawData.zip`, `eWellWARRawData.zip`, `eWellEORRawData.zip`, `eWellAPMRawData.zip`
- Platforms and pipelines: `PlatStrucRawData.zip`, `PipePermRawData.zip`, `PermStrucRawData.zip`, `PipeLocRawData.zip`
- Incidents and inspections: `IncInvRawData.zip` (incident investigations), `INCSRawData.zip` (incidents of non-compliance), [offshore incident statistics](https://www.bsee.gov/stats-facts/offshore-incident-statistics)
- Deepwater qualification: `DeepQualRawData.zip`

Files are fetched from [data.bsee.gov](https://www.data.bsee.gov/) and kept outside Git. The well files are rebuilt daily by BSEE, so cite the retrieval date with any count.

The library wrapper is `worldenergydata.bsee.api` — `ProductionQuery`, `WellsQuery`, `CompaniesQuery`.

## Public-domain status

Verified 2026-12-18: the [BSEE disclaimer](https://www.bsee.gov/site-page/disclaimer) (linked from the data.bsee.gov footer) states "Information presented on this website is considered public information and may be distributed or copied." US federal government work, [17 USC §105](https://uscode.house.gov/view.xhtml?req=%28title:17%20section:105%20edition:prelim%29). Stamp `last_license_check` on every derived page.

## Pages

- [BSEE production (OGOR-A raw data)](../bsee/production.md): the file, its 19 columns as the library reads them, and the record key
- [BSEE platform structures (PlatStruc raw data)](../bsee/platform-structures.md): the eight tables, the structure fields in the library schema, the record key and the host-type groups
- [BSEE pipelines (PipePerm and PipeLoc raw data)](../bsee/pipelines.md): the two files, the segment and location fields the library requires, and the segment key
- [BSEE deepwater permitted structures (PermStruc raw data)](../bsee/permitted-structures.md): the two tables, the structure fields in the library schema and the subsea-borehole join
- [BSEE incident investigations and incidents of non-compliance (IncInv and INCS raw data)](../bsee/incidents.md): the two files, the fields the library reads, the investigation key and its checks, and how INC counts are kept
- [BSEE deepwater qualified fields (DeepQual raw data)](../bsee/deepwater-qualified-fields.md): the lease table, its 12 fields, the fallback field water depth and the discovery and first-production dates
- [BSEE wells (Borehole, eWell WAR, EOR and APM, and APD raw data)](../bsee/wells.md): the five files and their tables, the pinned 23 Nov 2026 snapshot, the 18 borehole fields the library keeps and where the WAR table is used

## Cross-references

- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-bsee/src/worldenergydata/bsee/`
- [Agency data source](https://www.data.bsee.gov/)
- MMS predecessor: [`wiki/mms/index.md`](../mms/index.md)
- Adjacent regulator (Norway): worldenergydata `sodir` package (`packages/worldenergydata-sodir/`; Norwegian open data, out of scope for this federal wiki)
