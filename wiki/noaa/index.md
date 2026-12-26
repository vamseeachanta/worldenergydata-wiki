---
title: "NOAA — National Oceanic and Atmospheric Administration"
tags: [noaa, metocean, wave, wind, current, public-domain]
added: 2026-05-20
last_updated: 2026-12-26
domain: noaa
source_authority: "National Oceanic and Atmospheric Administration (US DOC)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://www.noaa.gov/
  - https://www.weather.gov/disclaimer
  - https://polar.ncep.noaa.gov/waves/wavewatch/
  - https://polar.ncep.noaa.gov/waves/hindcasts/
  - https://rapidrefresh.noaa.gov/hrrr/
  - https://www.ncei.noaa.gov/products/weather-climate-models/global-forecast
  - https://www.ncei.noaa.gov/products/weather-climate-models/climate-forecast-system
  - https://www.nco.ncep.noaa.gov/pmb/products/rtofs/
  - https://uscode.house.gov/view.xhtml?req=%28title:17%20section:105%20edition:prelim%29
---

# NOAA — National Oceanic and Atmospheric Administration

US Department of Commerce agency providing oceanographic, meteorological, and climate data. For offshore energy work, the relevant agency products are wave (WaveWatch III, NDBC buoy data), wind (HRRR, GFS forecasts; NDBC), and current (RTOFS; CO-OPS tidal currents).

## Data corpus scope (agency scope, not library coverage)

- **Wave**: NDBC buoy stations (significant wave height, peak period, wind speed); WaveWatch III forecasts and archived hindcasts
- **Wind**: NDBC station wind speed/direction; HRRR / GFS gridded forecasts; CFSR reanalysis
- **Current**: National Ocean Service tidal currents; RTOFS (Real-Time Ocean Forecast System)

Each product above was checked against its NOAA page on 26 December 2026:

| Product | NOAA page | What the page states |
|---|---|---|
| WAVEWATCH III | [WAVEWATCH III Model Description](https://polar.ncep.noaa.gov/waves/wavewatch/) (NCEP) | A third-generation wave model developed at NOAA/NCEP. The page states that its site graphics are not official NWS products. |
| HRRR | [High-Resolution Rapid Refresh (HRRR)](https://rapidrefresh.noaa.gov/hrrr/) (NOAA Global Systems Laboratory) | The HRRR model product pages, with Alaska, Hawaii and Caribbean domains listed. |
| GFS | [Global Forecast System (GFS)](https://www.ncei.noaa.gov/products/weather-climate-models/global-forecast) (NCEI) | The GFS data product page. |
| CFSR | [Climate Forecast System (CFS)](https://www.ncei.noaa.gov/products/weather-climate-models/climate-forecast-system) (NCEI) | Lists the CFS Reanalysis (CFSR) for 1 January 1979 to 31 March 2011, in GRIB2 and BUFR. |
| RTOFS | [NCEP Data Products RTOFS](https://www.nco.ncep.noaa.gov/pmb/products/rtofs/) (NWS Central Operations) | The Real Time Ocean Forecast System (RTOFS) global model files (HYCOM, 1/12 degree). |

NCEP's hindcast directory ([`polar.ncep.noaa.gov/waves/hindcasts/`](https://polar.ncep.noaa.gov/waves/hindcasts/), read 26 December 2026) holds two archived WAVEWATCH III hindcasts: `nww3/`, with GRIB files for 1997-01 to 2007-11 (131 months), and `multi_1/`, with monthly folders for 2005-02 to 2019-05 (172 months; for example `multi_1/200502/gribs/` holds GRIB2 wave height, peak period and direction files). The directory's former index page is named `index.php.shutdown.29Aug2023`. Whether NOAA still generates new hindcasts is not established; the archives themselves are listed.

The library wrapper is `worldenergydata.metocean.cli_fetch`. Of the NOAA products above, the worldenergydata source registry currently lists NDBC buoy data and CO-OPS (Tides and Currents) water level and current data; the other products are agency scope, not library coverage.

## Contribution-status carve-out

NDBC includes ship-of-opportunity reports. Per-page `contribution_status: mixed_private_contributors` flags those datasets — when in doubt, route the summary public and keep full data outside this wiki.

## Public-domain status

Verified 2026-12-18: the [NWS disclaimer](https://www.weather.gov/disclaimer) (NDBC is part of the National Weather Service) states "The information on National Weather Service (NWS) Web pages are in the public domain, unless specifically noted otherwise". US federal government work, [17 USC §105](https://uscode.house.gov/view.xhtml?req=%28title:17%20section:105%20edition:prelim%29). `last_license_check: 2026-12-18`.

## Pages

- [NOAA NDBC standard meteorological archive (stdmet yearly files)](../noaa/ndbc-standard-meteorological.md): the yearly station files, the 19 columns and their library names, the two parsers and the analysis helpers
- [NOAA CO-OPS tides and currents](../noaa/coops-tides-and-currents.md): the data and metadata endpoints, the source register record, the water-level, current and prediction parsers, and the current-unit question
- [NOAA NCEI U.S. Coastal Relief Model](../noaa/ncei-coastal-relief-model.md): the CRM volume endpoints, the terrain catalog verification record, and the library's volume discovery, bounded subset planner and fetch receipt

## Cross-references

- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-metocean/src/worldenergydata/metocean/`
- [Agency data source](https://www.noaa.gov/)
