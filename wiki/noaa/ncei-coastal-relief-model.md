---
title: "NOAA NCEI U.S. Coastal Relief Model (CRM volumes, THREDDS and OPeNDAP)"
tags: [noaa, ncei, bathymetry, terrain, coastal-relief, dataset]
added: 2026-12-25
last_updated: 2026-12-25
domain: noaa
source_authority: "National Centers for Environmental Information, National Oceanic and Atmospheric Administration (US DOC)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-07-10
sources:
  - https://www.ngdc.noaa.gov/mgg/coastal/crm.html
  - https://www.ngdc.noaa.gov/thredds/catalog/crm/catalog.xml
  - https://www.ngdc.noaa.gov/thredds/dodsC/crm/crm_vol3.nc.dds
  - https://opendap.github.io/documentation/UserGuideComprehensive.html
---

# NOAA NCEI U.S. Coastal Relief Model (CRM volumes, THREDDS and OPeNDAP)

The U.S. Coastal Relief Model (CRM) of NOAA's National Centers for Environmental Information (NCEI) is a merged land and sea elevation grid of the US coastal zone, published as numbered volumes (`crm_vol1.nc`, `crm_vol2.nc`, ...). The worldenergydata library lists it in the `terrain` group of its source registry (`data/catalog/source-registry.yml`, dataset `noaa_ncei_coastal_relief`, update frequency `static`). The endpoint and verification record is in `src/worldenergydata/field_development/terrain_sources.yml`. The publisher pages were not re-read for this page; what follows is what the library records and how it reads the product.

## Endpoints

| Item | Value in the library |
|---|---|
| Canonical page | `https://www.ngdc.noaa.gov/mgg/coastal/crm.html` (`canonical_url`) |
| THREDDS catalog | `https://www.ngdc.noaa.gov/thredds/catalog/crm/catalog.xml` (`thredds_catalog`) |
| One volume, whole file | `https://www.ngdc.noaa.gov/thredds/fileServer/crm/{volume}.nc` (`http_file_template`) |
| One volume, OPeNDAP | `https://www.ngdc.noaa.gov/thredds/dodsC/crm/{volume}.nc` (`opendap_template`) |
| Access method and format | `api_thredds`; netCDF |
| Resolution and coverage (as recorded) | "3 arc-second (~90 m), by coastal volume"; "US coastal zone (land-sea merged), incl. Gulf of Mexico volumes" |

## Verification record

The terrain catalog marks the source `verified` on 10 July 2026:

- the THREDDS catalog XML returned HTTP 200 and listed HTTPServer, OpenDAP, WCS and WMS services for "Coastal Relief Model by Volume";
- a range request (bytes 0-0) on `crm_vol3.nc` (Florida and eastern Gulf of Mexico) returned HTTP 206, `Content-Range` bytes 0-0/570,529,124 and `Content-Type` application/x-netcdf;
- the notes record that volumes 3 to 5 cover the Gulf of Mexico coast, and that OPeNDAP and WCS allow subsets without downloading a whole volume of about 570 MB.

The registry comment states that rasters are fetched on demand only and never committed.

## How the library reads it

Module `worldenergydata.field_development.coastal_relief`:

| Function | What it does |
|---|---|
| `discover_crm_volumes` | Reads a saved THREDDS catalog XML and returns the numbered `crm_vol*.nc` volumes (`CrmVolume`: name, HTTP and OPeNDAP URLs). URLs are built from the catalogued templates, so the XML cannot point a volume at another host. It refuses DTDs and entity declarations, malformed XML, an unexpected `urlPath`, duplicate volumes and an empty inventory, and it requires the terrain source status `verified`. |
| `IndexRange` | Zero-based inclusive index range on one axis, checked against the axis length taken from the volume's `.dds`. The count is `floor((stop - start) / stride) + 1`, after the OPeNDAP User Guide, section 4.4.2. |
| `plan_crm_subset` | Builds an ASCII DAP request URL for a two-dimensional grid (for example `z[y][x]` of `crm_vol3`). It refuses a request above the caller's `max_cells` budget and a grid name that is not a simple identifier. It returns a plan and downloads nothing. |
| `fetch_crm_subset` | Executes one planned URL on the catalogued OPeNDAP endpoint. It refuses redirects and non-200 replies, stops past the caller's `max_bytes`, never replaces an existing file and requires a DAP2 ASCII `Dataset {` header. It returns a receipt (`CrmSubsetReceipt`) with the URL, file name, byte count, SHA-256 and UTC retrieval time. |

The library's own guide is `docs/data-sources/terrain/noaa-coastal-relief.md`. Its tests are `tests/unit/field_development/test_coastal_relief.py` and `test_coastal_relief_fetch.py`.

## Limits

- This page describes the endpoints and the library's reader. It publishes no elevations, depths, contours or design values.
- The library does not establish spatial resolution per volume, vertical datum, depth sign or units. The module states that these must be read from each volume's `.das` before use, and that a receipt does not qualify datum, sign, units or engineering suitability.
- Volume coverage beyond the recorded notes (volume 3: Florida and eastern Gulf of Mexico; volumes 3 to 5: Gulf of Mexico coast) is not recorded in the library.
- The `.dds` axis lengths in the library guide (13,201 rows and 10,801 columns for `crm_vol3`, accessed 19 October 2026) are an example of inspected metadata, not a value checked on every run.
- The verification and licence check date from 10 July 2026; the NOAA pages were not re-read for this page.

## Public-domain status

The terrain catalog records the licence as "US Government public domain (NOAA NCEI)". This is a US federal government work, [17 USC §105](https://uscode.house.gov/view.xhtml?req=%28title:17%20section:105%20edition:prelim%29). The NCEI page was not re-read for this page; `last_license_check` is the catalog's verification date.

## Cross-references

- Agency page: [NOAA](../noaa/index.md)
- Related: [NOAA CO-OPS tides and currents](../noaa/coops-tides-and-currents.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `src/worldenergydata/field_development/coastal_relief.py`
