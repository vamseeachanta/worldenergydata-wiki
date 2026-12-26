---
title: "NOAA NDBC standard meteorological archive (stdmet yearly files)"
tags: [noaa, ndbc, buoys, waves, wind, metocean, dataset, stdmet]
added: 2026-12-25
last_updated: 2026-12-26
domain: noaa
source_authority: "National Data Buoy Center, National Weather Service, National Oceanic and Atmospheric Administration (US DOC)"
visibility: public-federal-data
license: public-domain
contribution_status: mixed_private_contributors
last_license_check: 2026-12-18
sources:
  - https://www.ndbc.noaa.gov/
  - https://www.ndbc.noaa.gov/docs/ndbc_web_data_guide.pdf
  - https://www.ndbc.noaa.gov/faq/measdes.shtml
  - https://www.ndbc.noaa.gov/view_text_file.php?filename=42001h1976.txt.gz&dir=data/historical/stdmet/
  - https://www.weather.gov/disclaimer
---

# NOAA NDBC standard meteorological archive (stdmet yearly files)

The National Data Buoy Center (NDBC) publishes one standard meteorological ("stdmet") text file per station and year on [www.ndbc.noaa.gov](https://www.ndbc.noaa.gov/). The worldenergydata source registry (`data/catalog/source-registry.yml`, group `metocean`, dataset `ndbc`) gives `https://www.ndbc.noaa.gov` as the address, with a daily update frequency. The publisher's format guide is the [NDBC web data guide](https://www.ndbc.noaa.gov/docs/ndbc_web_data_guide.pdf) (Version 2.0, June 2023; read 26 December 2026). Its section 4 gives the historical files by calendar year from `station_history.php?station={station}`, and its section 5 gives the active station list with the station owner and program per station. The field units and definitions below are from the publisher's [Measurement Descriptions and Units](https://www.ndbc.noaa.gov/faq/measdes.shtml) page, read 26 December 2026.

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

The publisher's page gives this header and units row for the standard meteorological group (Measurement Descriptions and Units, "Standard Meteorological Data"):

```
#YY MM DD hh mm WDIR WSPD GST WVHT DPD APD MWD PRES ATMP WTMP DEWP VIS PTDY TIDE
#yr mo dy hr mn degT m/s m/s m sec sec degT hPa degC degC degC nmi hPa ft
```

The same page states that the realtime and historical files are "generally in metric units" as listed, cannot be changed, and give times in UTC only. The library maps the headers as follows (`NDBC_COLUMNS` in `worldenergydata.metocean.constants`). Every library unit agrees with the publisher's unit.

| Header | Publisher unit | Publisher definition (summary) | Library name |
|---|---|---|---|
| `YY` `MM` `DD` `hh` `mm` | yr mo dy hr mn | Observation time, UTC | year, month, day, hour, minute |
| `WDIR` | degT | Direction the wind comes from, clockwise from true north, over the WSPD period | `wind_direction_deg` |
| `WSPD` | m/s | Wind speed averaged over an eight-minute period for buoys and a two-minute period for land stations | `wind_speed_ms` |
| `GST` | m/s | Peak 5 or 8 second gust in the same eight- or two-minute period | `wind_gust_ms` |
| `WVHT` | m | Significant wave height: the average of the highest one-third of all wave heights in the 20-minute sampling period | `wave_height_m` |
| `DPD` | sec | Dominant wave period: the period with the maximum wave energy | `dominant_wave_period_s` |
| `APD` | sec | Average period of all waves in the 20-minute period | `average_wave_period_s` |
| `MWD` | degT | Direction the waves at the dominant period come from, clockwise from true north | `wave_direction_deg` |
| `PRES` | hPa | Sea level pressure; reduced to sea level for C-MAN sites and Great Lakes buoys (NWS Technical Procedures Bulletin 291); labeled BAR in Historical files | `pressure_hpa` |
| `ATMP` | degC | Air temperature | `air_temp_c` |
| `WTMP` | degC | Sea surface temperature; buoy depth referenced to the hull's waterline, fixed platforms to or near Mean Lower Low Water (MLLW) | `sea_surface_temp_c` |
| `DEWP` | degC | Dew point at the air temperature height | `dew_point_c` |
| `VIS` | nmi | Station visibility; buoys report 0 to 1.6 nmi only | `visibility_nm` (nautical miles) |
| `PTDY` | hPa | Pressure change over the three hours ending at the observation; not in Historical files | `pressure_tendency_hpa` |
| `TIDE` | ft | Water level above or below MLLW | `water_level_ft` |

The yearly stdmet files are historical files, and their header changes with the year. The first lines of three station 42001 files (read 26 December 2026 through the archive link above) were:

| Year | Header line | Units line | Columns |
|---|---|---|---|
| 1976 | `YY MM DD hh WD WSPD GST WVHT DPD APD MWD BAR ATMP WTMP DEWP VIS` | none | 16: no minute, no PTDY, no TIDE |
| 2005 | `YYYY MM DD hh mm WD WSPD GST WVHT DPD APD MWD BAR ATMP WTMP DEWP VIS TIDE` | none | 18: no PTDY |
| 2023 | `#YY MM DD hh mm WDIR WSPD GST WVHT DPD APD MWD PRES ATMP WTMP DEWP VIS TIDE` | `#yr mo dy hr mn degT m/s m/s m sec sec degT hPa degC degC degC mi ft` | 18: no PTDY |

None of the three has PTDY, as the publisher's page states for historical files. A reader that takes the 19 columns of the publisher's header by position therefore does not line up with these files after `VIS`, or after `hh` in the 1976 file. The 2023 units line gives VIS in `mi`, where the publisher's page gives `nmi`; which is right for that file is not established. Other years and stations were not checked.

The publisher marks missing data with `MM` in realtime files and with "a variable number of 9's" in historical files, depending on the data type (for example 999.0 and 99.0).

The library reads the tokens `MM`, `999`, `999.0`, `9999`, `9999.0`, `99.0` and `99.00` as missing (`NDBC_MISSING_VALUES`).

## Parsers

- **Validated archive parser.** `NDBCClient.parse_standard_archive` reads columns by header name and keeps only WVHT and DPD. It writes one row per field with the UTC time, value, unit, a quality flag (`source_valid` or `missing`), the source line number and the SHA-256 of the raw file. A missing token, a non-finite or negative value, the value 99, and a DPD of 0 become null and stay counted. A file with no header carrying WVHT and DPD is refused. Two-digit years are read as 1900 + YY.
- **Analysis parser.** `parse_stdmet_line` in `worldenergydata.metocean.ndbc_analysis` reads all 19 columns by position (0 to 18). It reads a two-digit year below 50 as 2000 + YY and any other as 1900 + YY. The two parsers therefore differ for two-digit years 00 to 49. Because it reads by position, in the 2005 and 2023 files above it takes the TIDE column as `ptdy` and returns no `tide`, and in the 1976 file, which has no minute column, every field from `WD` on is read one column early.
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
