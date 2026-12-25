---
title: "USGS — US Geological Survey"
tags: [usgs, geology, reserves, minerals, public-domain]
added: 2026-05-20
last_updated: 2026-12-25
domain: usgs
source_authority: "US Geological Survey (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.usgs.gov/
  - https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits
  - https://uscode.house.gov/view.xhtml?req=%28title:17%20section:105%20edition:prelim%29
---

# USGS — US Geological Survey

US Department of the Interior agency providing geological, hydrological, biological, and geographic surveys. For energy work, the relevant corpora are oil-and-gas resource assessments, mineral economics, and earthquake hazard / seismicity data.

## Data corpus scope

- **Oil & gas resource assessments**: National Assessment of Oil and Gas, World Petroleum Resources Project, basin-level technically-recoverable resource estimates
- **Mineral economics**: Mineral Commodity Summaries (annual), Mineral Industry Surveys (monthly)
- **Earthquake hazard**: National Seismic Hazard Maps, ShakeMap, instrument station data
- **Hydrologic data**: National Water Information System (NWIS) — streamflow, water quality

Library coverage in worldenergydata:

- Earthquake events: `worldenergydata.safety_analysis.geohazard.usgs` — bounded queries to the [USGS FDSN event service](https://earthquake.usgs.gov/fdsnws/event/1/)
- Elevation: USGS 3DEP DEMs, `worldenergydata.field_development.terrain`: clips from the 3DEP dynamic image service, and staged 1-degree tiles found through the TNM Access API (fetched on demand, not stored)

Resource assessments, mineral economics and NWIS have no library wrapper yet.

## Public-domain status

Verified 2026-12-18: the [USGS copyrights and credits page](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits) states "USGS-authored or produced data and information are considered to be in the U.S. public domain" ([17 USC §105](https://uscode.house.gov/view.xhtml?req=%28title:17%20section:105%20edition:prelim%29)). `last_license_check: 2026-12-18`.

**Carve-out**: USGS occasionally publishes data jointly with non-federal partners. Per-source verification required when a USGS page cites a co-author from a state geological survey, university, or industry consortium — those joint datasets may carry additional terms.

## Pages

- [USGS earthquake events (FDSN event service)](../usgs/earthquake-events.md): the service, the two queries, the event fields, the refusals and the provenance manifest
- [USGS 3DEP elevation (dynamic image service and staged tiles)](../usgs/3dep-elevation.md): the clip and tile routes, their request parameters, the refusals and the download receipt

## Cross-references

- [Agency data source](https://www.usgs.gov/)
- Adjacent: BSEE for offshore production / lease data
