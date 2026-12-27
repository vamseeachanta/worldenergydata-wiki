---
title: "USGS 3DEP elevation (dynamic image service and staged tiles)"
tags: [usgs, 3dep, elevation, dem, terrain, dataset, geotiff]
added: 2026-12-25
last_updated: 2026-12-27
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
  - https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/keyProperties?f=json
  - https://www.sciencebase.gov/catalog/item/6a427cc51ba49b09ad1760c5
  - https://thor-f5.er.usgs.gov/ngtoc/metadata/waf/elevation/1-3_arc-second/TX_Houston_B24/USGS_13_n30w096_20260623.xml
  - https://geodesy.noaa.gov/GEOID/GEOID18/geoid18_tech_details.shtml
---

# USGS 3DEP elevation (dynamic image service and staged tiles)

The USGS 3D Elevation Program (3DEP) publishes bare-earth digital elevation models (DEMs) of the onshore US. The library has two routes to them. Small clips come from the 3DEP dynamic image service. Whole 1-degree tiles are found through The National Map (TNM) Access API and downloaded from the staged-products store. The library stores no rasters. The terrain catalogue (`terrain_sources.yml`) says the rasters are fetched on demand and must never be committed.

| Item | Value in the library |
|---|---|
| Modules | `worldenergydata.field_development.terrain` (`fetch_dem`, `find_dem_tiles`) and `worldenergydata.field_development.terrain_tiles` (`download_dem_tile`) |
| Catalogue | `src/worldenergydata/field_development/terrain_sources.yml`, entries `usgs_3dep_dem` and `usgs_3dep_staged_tiles` (both `status: verified`, `verified_on: 2026-12-26` on library main; first verified 2026-07-10) |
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

## Publisher metadata (re-read 26 Dec 2026)

The values below were read from USGS on 26 Dec 2026, about 11:05 UTC. They describe the service and one tile on that date; the service is republished as new 3DEP data appear.

**Image service** (`ImageServer?f=json` and `keyProperties?f=json`):

| Item | Publisher value |
|---|---|
| Description | bare-earth DEM "based on multi-resolution USGS DEM sources"; data "published as of December 21, 2026" |
| Copyright text | "USGS National Map 3D Elevation Program (3DEP). December 22, 2026." |
| Data type, pixel type, bands | `Elevation`, `F32`, 1 band |
| Service spatial reference | WKID 102100 (EPSG:3857, Web Mercator); `exportImage` reprojects to the `imageSR` the library sends |
| Service extent | longitude -180 to 180, latitude about -15.002 to 84.002 (the Web Mercator extent converted); this is the mosaic's bounding box, not a statement of data coverage |
| Cell sizes | `LowCellSize` 0.9999999900119095 (about 1 m); `HighCellSize` 16 |
| Statistics over the mosaic | minimum -60.304, maximum 3,922.473 |
| Mosaic rule | `ByAttribute`, sorted by the catalogue field `Best`; resampling `Bilinear` |
| Catalogue fields | include `DEM_Type`, `Source`, `VerticalDatum`, `Resolution_X`, `Resolution_Y`, `AcquisitionDate`, `pubdate` |

The service metadata names no elevation unit. A query of the catalogue at 29.75 N, 95.35 W returned seven 3DEP items: the 1 arc-second and 1/3 arc-second tiles `n30w096` (`pubdate` 20260623), two 1/9 arc-second 2007-2009 county DEMs, and two 1 m lidar projects (`TX_Houston_B24`, `TX_CoastalRegion_2018_A18`). Each gives `VerticalDatum` "North American Vertical Datum of 1988 (NAVD 88)". The remaining items were overview rasters with no datum. The `Best` order picks among these items per pixel, so one clip can mix sources and resolutions. The same catalogue query, limited to `ProductName` `USGS_3DEP`, was run at one point in each area outside CONUS. The FGDC metadata of the newest 1/3 arc-second tile there was also read:

| Area, point | 3DEP items at the point | Catalogue `VerticalDatum` | FGDC `altdatum`, `altunits` of the newest 1/3 arc-second tile |
|---|---|---|---|
| Alaska, 61.20 N 149.90 W | 5 (1, 1/3 and 1/9 arc-second, 5 m IfSAR) | NAVD 88 on all | `USGS_13_n62w150_20130911`: NAVD 1988, meters |
| Hawaii, 21.30 N 157.85 W | 3 (1, 1/3 arc-second, 1 m lidar `HI_NOAAMauiOahu_2020_B20`) | NAVD 88 on all | `USGS_13_n22w158_20250611`: NAVD 1988, meters |
| Puerto Rico, 18.40 N 66.10 W | 10 (1, 1/3 arc-second, 1 m lidar) | NAVD 88 on all | `USGS_13_n19w067_20260722`: NAVD 1988, meters |
| US Virgin Islands, 18.34 N 64.93 W | 3 (1 arc-second, 1 m lidar) | NAVD 88 on all | not read |
| Guam, 13.45 N 144.75 E | 4 (1, 1/3 and 1/9 arc-second) | NAVD 88 on all | `USGS_13_n14e144_20130911`: NAVD 1988, meters |
| American Samoa, 14.28 S 170.70 W | 2 (1, 1/3 arc-second) | NAVD 88 on all | `USGS_13_s14w171_20130911`: NAVD 1988, meters |

The publisher labels every item NAVD 88, in island areas as well as in CONUS and Alaska. The National Geodetic Survey names other datums for three of these areas. Its [GEOID18 technical details](https://geodesy.noaa.gov/GEOID/GEOID18/geoid18_tech_details.shtml) page (last modified Jun 10 2020, read 27 December 2026) states that GEOID18 is the hybrid geoid for NAVD 88 in the conterminous United States, the Puerto Rico Vertical Datum of 2002 (PRVD02) and the Virgin Islands Vertical Datum of 2009 (VIVD09). The same page states that GEOID12B remains the official hybrid geoid for Alaska, Hawaii, Guam and Northern Mariana Islands, and that the American Samoa Vertical Datum of 2002 (ASVD02) has been deprecated after major earthquakes.

| Area | Catalogue and FGDC label | Datum named by NGS (GEOID18 technical details) |
|---|---|---|
| Puerto Rico | NAVD 88 | PRVD02 |
| US Virgin Islands | NAVD 88 | VIVD09 |
| American Samoa | NAVD 88 | ASVD02, deprecated |
| Alaska | NAVD 88 | not named; GEOID12B is the hybrid geoid |
| Hawaii, Guam | NAVD 88 | not named; GEOID12B is the hybrid geoid |

The NAVD 88 label therefore disagrees with the datum NGS names in Puerto Rico, the US Virgin Islands and American Samoa. Whether the source lidar there was processed to PRVD02, VIVD09 or ASVD02 and only labelled NAVD 88, or was processed to NAVD 88 through another geoid, is not established: the source-lidar reports were not read. The realised datum of the island-area source data in Hawaii, Guam and Alaska is also not established: the NGS page names a geoid model there but no vertical datum. An island-area elevation should carry the publisher's label, the datum NGS names for that area, and this caveat.

`identify` at 29.75 N, 95.35 W returned 13.2543. At 27.0 N, 92.0 W (Gulf of Mexico, offshore) it returned `NoData`: the service has no offshore depths there.

**Staged tile** (TNM products API and the tile's FGDC metadata):

- The products API lists five dated versions of `n30w096` for the box 95.4-95.3 W, 29.7-29.8 N, all under `historical/`. The newest, published 2026-06-23, is `USGS_13_n30w096_20260623.tif` with 487,781,914 bytes. The `current/` object `USGS_13_n30w096.tif` has the same byte count (HEAD request, `Last-Modified` 24 Jun 2026).
- FGDC metadata of that product: `altdatum` North American Vertical Datum of 1988, `altunits` meters, `altres` 1.000000; horizontal datum North American Datum of 1983 (`horizdn`), ellipsoid GRS 80, geographic coordinates in decimal degrees; cell size 9.259259e-05 degrees (1/3 arc-second); 10,812 by 10,812 cells, so each 1-degree tile overlaps its neighbours by six cells on every side.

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
- The publisher values above cover the service on 26 Dec 2026, the catalogue items at one point near Houston and one tile. The NoData value written into a clip or tile, and the realised vertical datum of the island-area source data, are not established on this page; the datums NGS names for those areas are in the table above.
- Elevations are NAVD 88 heights (orthometric, metres) at the point and tile read. A comparison with a bathymetry grid needs a datum transformation: the [NOAA NCEI Coastal Relief Model](../noaa/ncei-coastal-relief-model.md) page gives that grid's datums.

## Cross-references

- Agency page: [USGS](../usgs/index.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `src/worldenergydata/field_development/` (`terrain.py`, `terrain_tiles.py`, `terrain_sources.yml`)
