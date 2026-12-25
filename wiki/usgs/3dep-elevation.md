---
title: "USGS 3DEP elevation (dynamic image service and staged tiles)"
tags: [usgs, 3dep, elevation, dem, terrain, dataset, geotiff]
added: 2026-12-25
last_updated: 2026-12-25
domain: usgs
source_authority: "US Geological Survey (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer
  - https://tnmaccess.nationalmap.gov/api/v1/docs
  - https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/current/
  - https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits
---

# USGS 3DEP elevation (dynamic image service and staged tiles)

The USGS 3D Elevation Program (3DEP) publishes bare-earth digital elevation models (DEMs) of the onshore US. The library has two routes to them. Small clips come from the 3DEP dynamic image service. Whole 1-degree tiles are found through The National Map (TNM) Access API and downloaded from the staged-products store. The library stores no rasters. The terrain catalogue (`terrain_sources.yml`) says the rasters are fetched on demand and must never be committed.

| Item | Value in the library |
|---|---|
| Modules | `worldenergydata.field_development.terrain` (`fetch_dem`, `find_dem_tiles`) and `worldenergydata.field_development.terrain_tiles` (`download_dem_tile`) |
| Catalogue | `src/worldenergydata/field_development/terrain_sources.yml`, entries `usgs_3dep_dem` and `usgs_3dep_staged_tiles` (both `status: verified`, `verified_on: 2026-07-10`) |
| Source registry | `data/catalog/source-registry.yml`, group `terrain`, update frequency `continual` for both entries |
| Coverage (catalogue) | Onshore US: CONUS, Alaska, Hawaii and territories |
| Format | GeoTIFF |

## Clips: dynamic image service

`fetch_dem(bbox, out_path=None, *, size=(256, 256), source_id="usgs_3dep_dem", timeout=120.0)` asks the service's `exportImage` endpoint for one clipped raster and writes it as a GeoTIFF.

| Request parameter | Value sent |
|---|---|
| `bbox`, `bboxSR`, `imageSR` | the caller's `(min_lon, min_lat, max_lon, max_lat)` in EPSG:4326 |
| `size` | the caller's width and height in pixels (default 256 x 256) |
| `format`, `pixelType`, `f` | `tiff`, `F32`, `image` |
| `adjustAspectRatio` | `false`, so the service keeps the caller's extent instead of widening it to the pixel shape |

The catalogue describes the service as a seamless, best-available bare-earth DEM, with a 1/3 arc-second (about 10 m) baseline over CONUS and 1 m where lidar is published. The catalogue's verification record dates from 2026-07-10: a 64 x 64 clip near 29.7-29.8 N, 95.3-95.4 W returned HTTP 200 with a float32 GeoTIFF of 66,342 bytes, and the service metadata reported 3DEP data published as of 2026-06-23.

Without an `out_path` the file goes to the system temporary directory under a name built from the source, the box and the size.

## Tiles: TNM Access API and staged products

`find_dem_tiles(bbox, *, max_items, offset=0)` returns one page of TNM products for the dataset "National Elevation Dataset (NED) 1/3 arc-second" in GeoTIFF. The TNM response envelope is returned unchanged, with `total`, `items`, source IDs, download addresses and dates. The caller sets the page size and advances `offset` by the number of items returned. Above an offset of 100, `max_items` must be a multiple of 5 (TNM Access API v1 rule, cited in the module). One page does not establish complete coverage of the box.

`download_dem_tile(product, out_path, *, max_bytes, timeout)` streams one product chosen from that page. It returns a `DemTileDownload` receipt with the file name, byte count, SHA-256, a copy of the TNM product record, the UTC retrieval time and `qualification: NOT_EVALUATED`.

The catalogue gives 1/3 arc-second (about 10 m) resolution in 1 x 1 degree tiles. Its 2026-07-10 verification of tile `n30w096` reported 487,781,914 bytes, which is why the tile route has an explicit byte budget.

## Refusals

- A box outside ±180 degrees longitude or ±90 degrees latitude, or with a minimum not below its maximum, is refused. So is a pixel size that is not a positive integer.
- A catalogue entry that is not `status: verified`, or that lacks the endpoint the call needs, is refused (`TerrainFetchError`).
- The image service reports errors as HTTP 200 JSON. `fetch_dem` therefore checks the TIFF signature and refuses any other body.
- A TNM page with an `error` member, a non-integer or negative `total`, or more items than the page allows is refused rather than read as "no coverage".
- `download_dem_tile` refuses a product that is not a GeoTIFF or whose download address is not a direct TIFF under the catalogue's staged-products root. It also refuses redirects and compressed transfer, and a size above the caller's budget or different from the advertised size. A file that already exists is never replaced. The file appears only after the complete stream passes these checks.

## Use

- Onshore terrain for field-development layout and screening. The catalogue's consumers are the onshore tracer and the field-development layout work in the companion engineering repository.
- Provenance: `DemTileDownload.to_manifest()` records the source ID, file name, size, SHA-256, the TNM product record and the retrieval time, without a machine-specific path.

## Limits

- This page describes the services and how the library reads them. It publishes no elevations. Cite the box, the size and the retrieval time with any value taken from a clip.
- A successful download establishes byte transport only. The module states that TIFF structure, coordinate reference system, vertical datum, coverage, NoData and suitability for engineering use are not evaluated.
- 3DEP covers the onshore US. Offshore depths need a bathymetry source; see the [NOAA NCEI Coastal Relief Model](../noaa/ncei-coastal-relief-model.md) page.
- The resolution, coverage and verification figures above are the library catalogue's record of 2026-07-10. They were not re-read from the USGS pages for this page.

## Cross-references

- Agency page: [USGS](../usgs/index.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `src/worldenergydata/field_development/` (`terrain.py`, `terrain_tiles.py`, `terrain_sources.yml`)
