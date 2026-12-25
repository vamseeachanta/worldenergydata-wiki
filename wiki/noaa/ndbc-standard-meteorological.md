---
title: "NOAA NDBC standard meteorological archive (stdmet yearly files)"
tags: [noaa, ndbc, buoys, waves, wind, metocean, dataset, stdmet]
added: 2026-12-25
last_updated: 2026-12-25
domain: noaa
source_authority: "National Data Buoy Center, National Weather Service, National Oceanic and Atmospheric Administration (US DOC)"
visibility: public-federal-data
license: public-domain
contribution_status: mixed_private_contributors
last_license_check: 2026-12-18
sources:
  - https://www.ndbc.noaa.gov/
  - https://www.ndbc.noaa.gov/docs/ndbc_web_data_guide.pdf
  - https://www.ndbc.noaa.gov/view_text_file.php?filename=42001h1976.txt.gz&dir=data/historical/stdmet/
  - https://www.weather.gov/disclaimer
---

# NOAA NDBC standard meteorological archive (stdmet yearly files)

The National Data Buoy Center (NDBC) publishes one standard meteorological ("stdmet") text file per station and year on [www.ndbc.noaa.gov](https://www.ndbc.noaa.gov/). The worldenergydata source registry (`data/catalog/source-registry.yml`, group `metocean`, dataset `ndbc`) gives `https://www.ndbc.noaa.gov` as the address, with a daily update frequency. The publisher's format guide is the [NDBC web data guide](https://www.ndbc.noaa.gov/docs/ndbc_web_data_guide.pdf). It was not read for this page.

## Files

| Item | Value in the library |
|---|---|
| Yearly archive file | `/view_text_file.php?filename={station}h{year}.txt.gz&dir=data/historical/stdmet/` (`NDBCClient._fetch_historical_year` in `worldenergydata.metocean.clients.ndbc_client`) |
| Example | station 42001, year 1976 (`example_url` of `ndbc_archive` in `worldenergydata/metocean/data/source_register.json`) |
| Recent observations | `/data/realtime2/{station}.txt`; spectral `/data/realtime2/{station}.spec` |
| Station list | `/activestations.xml`, with an `owner` attribute per station |
| Local cache | parquet files under `~/.cache/worldenergydata/ndbc/` (`worldenergydata.metocean.ndbc`) |

The metocean source register (`source_register.json`) marks `ndbc_archive` as `verified_archive_parser`, the only source of the register whose update is enabled (`readiness: ndbc_archive_observations_only`). The register records the access check of 14 October 2026 (HTTP 200, 162,187 bytes for the 1976 example), no account required, coverage "station-dependent; full coverage not yet verified", and cadence "not verified". Its description states that no design conditions are established.

## Fields

The library maps the stdmet column headers as follows (`NDBC_COLUMNS` in `worldenergydata.metocean.constants`). The units are those of the library's names; the publisher's units were not read for this page, except that the source register records WVHT in metres and DPD in seconds from the response units header.

| Header | Library name | Header | Library name |
|---|---|---|---|
| `YY` `MM` `DD` `hh` `mm` | year, month, day, hour, minute | `PRES` | `pressure_hpa` |
| `WDIR` | `wind_direction_deg` | `ATMP` | `air_temp_c` |
| `WSPD` | `wind_speed_ms` | `WTMP` | `sea_surface_temp_c` |
| `GST` | `wind_gust_ms` | `DEWP` | `dew_point_c` |
| `WVHT` | `wave_height_m` (significant wave height) | `VIS` | `visibility_nm` |
| `DPD` | `dominant_wave_period_s` | `PTDY` | `pressure_tendency_hpa` |
| `APD` | `average_wave_period_s` | `TIDE` | `water_level_ft` |
| `MWD` | `wave_direction_deg` | | |

Tokens `MM`, `999`, `999.0`, `9999`, `9999.0`, `99.0` and `99.00` are read as missing (`NDBC_MISSING_VALUES`).

## Parsers

- **Validated archive parser.** `NDBCClient.parse_standard_archive` reads columns by header name and keeps only WVHT and DPD. It writes one row per field with the UTC time, value, unit, a quality flag (`source_valid` or `missing`), the source line number and the SHA-256 of the raw file. A missing token, a non-finite or negative value, the value 99, and a DPD of 0 become null and stay counted. A file with no header carrying WVHT and DPD is refused. Two-digit years are read as 1900 + YY.
- **Analysis parser.** `parse_stdmet_line` in `worldenergydata.metocean.ndbc_analysis` reads all 19 columns by position (0 to 18). It reads a two-digit year below 50 as 2000 + YY and any other as 1900 + YY. The two parsers therefore differ for two-digit years 00 to 49.
- **Analysis helpers.** The same module builds Hs-Tp scatter matrices (default bins 0 to 10 m by 1 m and 0 to 20 s by 2 s; records without a value are skipped), fits a 2- or 3-parameter Weibull distribution to Hs (`scipy.stats.weibull_min`, location fixed at zero for 2 parameters), filters by calendar month and builds wave roses from `MWD`. The command `worldenergydata ndbc --station <id> --years <YYYY-YYYY>` runs them and takes DPD as Tp.

## Limits

- This page describes the files and how the library reads them. It publishes no station observations, statistics or design values.
- The station list records an owner per station, and the library does not filter by owner. The page is therefore marked `mixed_private_contributors`. Station ownership and any owner-specific terms were not read for this page; the source register notes that dataset-specific annotations remain governing over the general NWS terms.
- A scatter matrix, Weibull fit or wave rose from one station describes that station's record only. Record length, gaps and coverage are station-dependent and are not verified by the register.
- NDBC ship-of-opportunity reports are a different product and are not read by these parsers.

## Public-domain status

The [NWS disclaimer](https://www.weather.gov/disclaimer) (NDBC is part of the National Weather Service) states that the information on NWS web pages is "in the public domain, unless specifically noted otherwise". The source register re-checked this quotation on 14 October 2026; the agency page re-read it on 18 December 2026.

## Cross-references

- Agency page: [NOAA](../noaa/index.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-metocean/src/worldenergydata/metocean/`
