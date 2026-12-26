---
title: "NOAA NCEI U.S. Coastal Relief Model (CRM volumes, THREDDS and OPeNDAP)"
tags: [noaa, ncei, bathymetry, terrain, coastal-relief, dataset]
added: 2026-12-25
last_updated: 2026-12-26
domain: noaa
source_authority: "National Centers for Environmental Information, National Oceanic and Atmospheric Administration (US DOC)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-07-10
sources:
  - https://www.ngdc.noaa.gov/mgg/coastal/crm.html
  - https://www.ncei.noaa.gov/products/coastal-relief-model
  - https://www.ngdc.noaa.gov/thredds/catalog/crm/catalog.xml
  - https://www.ngdc.noaa.gov/thredds/dodsC/crm/crm_vol3.nc.dds
  - https://www.ngdc.noaa.gov/thredds/dodsC/crm/crm_vol3.nc.das
  - https://www.ngdc.noaa.gov/thredds/catalog/crm/cudem/catalog.xml
  - https://www.ngdc.noaa.gov/thredds/dodsC/crm/cudem/crm_vol3_2023.nc.das
  - https://opendap.github.io/documentation/UserGuideComprehensive.html
---

# NOAA NCEI U.S. Coastal Relief Model (CRM volumes, THREDDS and OPeNDAP)

The U.S. Coastal Relief Model (CRM) of NOAA's National Centers for Environmental Information (NCEI) is a merged land and sea elevation grid of the US coastal zone, published as numbered volumes (`crm_vol1.nc`, `crm_vol2.nc`, ...). The worldenergydata library lists it in the `terrain` group of its source registry (`data/catalog/source-registry.yml`, dataset `noaa_ncei_coastal_relief`, update frequency `static`). The endpoint and verification record is in `src/worldenergydata/field_development/terrain_sources.yml`. The endpoints and the reader below are what the library records. The section "Volumes, resolution and datums" was re-read on 26 December 2026 from the NCEI product page, the two THREDDS catalogs and the `.das` and `.dds` of every volume.

## Endpoints

| Item | Value in the library |
|---|---|
| Canonical page | `https://www.ngdc.noaa.gov/mgg/coastal/crm.html` (`canonical_url`) |
| THREDDS catalog | `https://www.ngdc.noaa.gov/thredds/catalog/crm/catalog.xml` (`thredds_catalog`) |
| One volume, whole file | `https://www.ngdc.noaa.gov/thredds/fileServer/crm/{volume}.nc` (`http_file_template`) |
| One volume, OPeNDAP | `https://www.ngdc.noaa.gov/thredds/dodsC/crm/{volume}.nc` (`opendap_template`) |
| Access method and format | `api_thredds`; netCDF |
| Resolution and coverage (as recorded) | "3 arc-second (~90 m), by coastal volume"; "US coastal zone (land-sea merged), incl. Gulf of Mexico volumes". This holds for the `crm/` files the library reads, not for the current 1 arc-second volumes (next section). |

## Verification record

The terrain catalog marks the source `verified` on 10 July 2026:

- the THREDDS catalog XML returned HTTP 200 and listed HTTPServer, OpenDAP, WCS and WMS services for "Coastal Relief Model by Volume";
- a range request (bytes 0-0) on `crm_vol3.nc` (Florida and eastern Gulf of Mexico) returned HTTP 206, `Content-Range` bytes 0-0/570,529,124 and `Content-Type` application/x-netcdf;
- the notes record that volumes 3 to 5 cover the Gulf of Mexico coast, and that OPeNDAP and WCS allow subsets without downloading a whole volume of about 570 MB.

The registry comment states that rasters are fetched on demand only and never committed.

## Volumes, resolution and datums (read 26 December 2026)

The NCEI product page has two tables. "Coastal Relief Models" lists the current volumes; "Older Versions of Coastal Relief Models" lists the earlier ones. The current volumes 1 to 5, 7 to 10 link to a second THREDDS catalog, `crm/cudem/`. The older versions, and the current volume 6, Southern California version 2 and Southern Alaska rows, link to the `crm/` catalog. The library's catalog and reader use `crm/` only, and its name pattern `crm_vol[1-9][0-9]*\.nc` does not match the `crm/cudem/` names.

Every `crm/crm_volN.nc` file is a 3 arc-second grid: the `.das` history line is GMT `xyz2grd` with `-I3c`, and the lon and lat resolution attributes are 8.33E-4 degrees. The `z` variable has `units` "meters" and `positive` "up", so depths below the vertical datum are negative. The `.das` states no vertical or horizontal datum; the datum column is from the product page.

| `crm/` file | Product page row | Vertical datum | Horizontal datum | Extent (lon; lat, degrees) | Grid (rows by columns) |
|---|---|---|---|---|---|
| `crm_vol1.nc` | Older Versions, Vol. 1 Northeast Atlantic, 1998 | Sea Level | NAD83 | -80 to -64; 40 to 48 | 9,601 by 19,201 |
| `crm_vol2.nc` | Older Versions, Vol. 2 Southeast Atlantic, 1998 | Sea Level | NAD83 | -85 to -68; 31 to 40 | 10,801 by 20,401 |
| `crm_vol3.nc` | Older Versions, Vol. 3 Florida and East Gulf of America, 2001 | Sea Level | NAD83 | -87 to -78; 24 to 35 | 13,201 by 10,801 |
| `crm_vol4.nc` | Older Versions, Vol. 4 Central Gulf of America, 2001 | Sea Level | NAD83 | -94 to -87; 24 to 36 | 14,401 by 8,401 |
| `crm_vol5.nc` | Older Versions, Vol. 5 Western Gulf of America, 2001 | Sea Level | NAD83 | -108 to -94; 24 to 38 | 16,801 by 16,801 |
| `crm_vol6.nc` | Current table, Vol. 6 Southern California, 2003 | Sea Level | NAD83 | -126 to -114; 32 to 37 | 6,001 by 14,401 |
| `crm_vol7.nc` | not listed (the current Vol. 7 is the 2025 file in `crm/cudem/`) | not established | not established | -128 to -117; 37 to 44 | 8,401 by 13,201 |
| `crm_vol8.nc` | not listed (the current Vol. 8 is the 2025 file in `crm/cudem/`) | not established | not established | -128 to -116; 44 to 49 | 6,001 by 14,401 |
| `crm_vol9.nc` | Older Versions, Vol. 9 Puerto Rico, 2004 | Sea Level | WGS84 | -68 to -64; 16 to 20 | 4,801 by 4,801 |
| `crm_vol10.nc` | Older Versions, Vol. 10 Hawaii, 2004 | Sea Level | WGS84 | -162 to -152; 18 to 24 | 7,201 by 12,001 |

Table 1. The `crm/` volumes the library reads: product page row and datums, `.das` extent and `.dds` grid of `z`.

The current volumes in `crm/cudem/` are 1 arc-second grids (GeoTransform step 0.000277778 degrees, `node_offset` 1, so the extent gives the outer cell edges). Their `z` variable carries `units` "meters" (vol. 7 and 8: "metre"), `positive` "up", `standard_name` "height" and a vertical CRS; the horizontal CRS is WGS 84 (EPSG:4326). Their extents differ from the older volumes with the same number.

| `crm/cudem/` file | Vertical CRS in the `.das` | Extent (lon; lat, degrees) | Grid (rows by columns) |
|---|---|---|---|
| `crm_vol1_2023.nc` | EGM2008, EPSG:3855 | -77 to -65; 39 to 46 | 25,200 by 43,200 |
| `crm_vol2_2023.nc` | EGM2008, EPSG:3855 | -83 to -68; 32 to 39 | 25,200 by 54,000 |
| `crm_vol3_2023.nc` | EGM2008, EPSG:3855 | -84 to -76; 24 to 32 | 28,800 by 28,800 |
| `crm_vol4_2023.nc` | EGM2008, EPSG:3855 | -92 to -84; 24 to 32 | 28,800 by 28,800 |
| `crm_vol5_2023.nc` | EGM2008, EPSG:3855 | -99 to -92; 24 to 32 | 28,800 by 25,200 |
| `crm_vol7_2025.nc` | EGM2008, EPSG:3855 | -127 to -120.75; 37 to 44 | 25,200 by 22,500 |
| `crm_vol8_2025.nc` | EGM2008, EPSG:3855 | -127 to -121.75; 44 to 49 | 18,000 by 18,900 |
| `crm_vol9_2023.nc` | Mean Sea Level, EPSG:5714 | -68 to -64.25; 17 to 19 | 7,200 by 13,500 |
| `crm_vol10_2023.nc` | Mean Sea Level, EPSG:5714 | -161 to -153.5; 18 to 23 | 18,000 by 27,000 |

Table 2. The current 1 arc-second volumes, which the library does not read: vertical CRS, extent and `z` grid from each `.das` and `.dds`.

The product page also lists Southern California version 2 at 1 and 3 arc-seconds (2013, Mean Sea Level, NAD83) and Southern Alaska at 24 arc-seconds (2009, Sea Level, WGS84), both in `crm/`. Their names do not match the library's pattern, so `discover_crm_volumes` skips them.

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
- The library records no per-volume resolution, datum, sign or units; Tables 1 and 2 hold the values read on 26 December 2026. A receipt does not qualify datum, sign, units or engineering suitability. The library reads only the older 3 arc-second `crm/` files, not the current 1 arc-second volumes.
- "Sea Level" in Table 1 is not one datum. The NCEI product page FAQ (read 26 December 2026) states that the source data of the pre-2013 CRMs were not converted to a common vertical datum, because the 3 arc-second cell gives a vertical uncertainty above 1 m. Bathymetry keeps its source datum, mean lower low water (MLLW) or mean low water (MLW). Topography keeps NAVD 88 or NGVD 29. One vertical-datum transformation therefore does not apply to a whole older volume. Which datum applies at a given cell is not recorded in the `.das`. The vertical datum of `crm/crm_vol7.nc` and `crm/crm_vol8.nc` is not established: neither the product page nor their `.das` states one.
- Volume coverage beyond the recorded notes (volume 3: Florida and eastern Gulf of Mexico; volumes 3 to 5: Gulf of Mexico coast) is not recorded in the library.
- The `.dds` axis lengths in the library guide (13,201 rows and 10,801 columns for `crm_vol3`, accessed 19 October 2026) match the 26 December 2026 read; the library does not check them on every run.
- The library's verification and licence check date from 10 July 2026. The product page and catalogs were re-read on 26 December 2026 for Tables 1 and 2 only; the licence was not re-checked.

## Public-domain status

The terrain catalog records the licence as "US Government public domain (NOAA NCEI)". This is a US federal government work, [17 USC §105](https://uscode.house.gov/view.xhtml?req=%28title:17%20section:105%20edition:prelim%29). The NCEI product page was re-read on 26 December 2026 for the volume tables, not for the licence; `last_license_check` is the catalog's verification date.

## Cross-references

- Agency page: [NOAA](../noaa/index.md)
- Related: [NOAA CO-OPS tides and currents](../noaa/coops-tides-and-currents.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `src/worldenergydata/field_development/coastal_relief.py`
