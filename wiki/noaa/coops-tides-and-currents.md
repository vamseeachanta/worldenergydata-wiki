---
title: "NOAA CO-OPS tides and currents (water level, tide prediction and current API)"
tags: [noaa, coops, tides, water-level, currents, metocean, dataset]
added: 2026-12-25
last_updated: 2026-12-25
domain: noaa
source_authority: "Center for Operational Oceanographic Products and Services, National Ocean Service, National Oceanic and Atmospheric Administration (US DOC)"
visibility: public-federal-data
license: public-domain
contribution_status: mixed_private_contributors
last_license_check: 2026-10-14
sources:
  - https://api.tidesandcurrents.noaa.gov/api/prod/
  - https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations.json
  - https://tidesandcurrents.noaa.gov/disclaimers.html
---

# NOAA CO-OPS tides and currents (water level, tide prediction and current API)

The Center for Operational Oceanographic Products and Services (CO-OPS) serves observed water levels, tide predictions and current measurements from its station network through a data API and a metadata API. The worldenergydata source registry (`data/catalog/source-registry.yml`, group `metocean`, dataset `coops`) gives `https://api.tidesandcurrents.noaa.gov/api/prod` as the address, with a daily update frequency. The publisher's API page was not read for this page; its content is reported here only as the library's source register records it.

## Endpoints

| Item | Value in the library |
|---|---|
| Data API | `https://api.tidesandcurrents.noaa.gov/api/prod/datagetter` (`COOPSClient.DATA_URL` in `worldenergydata.metocean.clients.coops_client`) |
| Station list | `https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations.json` (`STATIONS_URL`) |
| One station | `.../mdapi/prod/webapi/stations/{station_id}.json` (`STATION_DETAIL_URL`) |
| Station datums | `.../mdapi/prod/webapi/stations/{station_id}/datums.json` (`fetch_datums`) |
| Example request | station 9414290, product `water_level`, datum MLLW, English units, XML (`example_url` of `coops` in `worldenergydata/metocean/data/source_register.json`) |
| Test stations | 8761724 (Grand Isle, LA) and 8760922 (Pilots Station East, LA) (`TEST_STATIONS` in `worldenergydata.metocean.constants`) |

The client sends `units=metric`, `time_zone=gmt`, `format=json` and `application=WorldEnergyData` with every data request. It names eight products (`PRODUCTS`): `water_level`, `hourly_height`, `predictions`, `currents`, `currents_predictions`, `daily_mean`, `monthly_mean` and `high_low`. Only `water_level`, `currents` and `predictions` have fetch methods.

## Source register record

The metocean source register (`source_register.json`, entry `coops`) records:

- variables: water level, tide predictions, currents, wind and temperature (locator "Data Products" of the API page);
- units: "metric: Celsius, meters, cm/s as appropriate; currents are cm/s" (locator "Units");
- cadence: water level verification monthly; preliminary water level and current products at six-minute intervals;
- coverage: "station-dependent; individual station history not verified";
- access check of 14 October 2026: HTTP 200, 2,178 bytes for the example request, no account required, `content_validated: false`; station list HTTP 200, 777,394 bytes;
- status `pending_data_probe`, update disabled: "this source is not integrated into the normalized update workflow".

## Parsers

| Method | Product and fields read | Record kept |
|---|---|---|
| `fetch_water_level` | `water_level`; `t` (time, `%Y-%m-%d %H:%M`), `v` (value), `s` (sigma), `f` (flag) | `COOPSWaterLevel`: `water_level_m`, `sigma`, `quality_flag`, `datum` |
| `fetch_currents` | `currents`; `t`, `s` (speed), `d` (direction), `b` (bin), `f` | `COOPSCurrent`: `speed_ms`, `direction_deg`, `bin_depth_m`, `quality_flag` |
| `fetch_tide_predictions` | `predictions`; `t`, `v`, `type` (H or L); interval `hilo` by default | `COOPSTidePrediction`: `water_level_m`, `tide_type`, `datum` |
| `fetch_stations` | station list; `id`, `name`, `lat`, `lng`, `state`, `tidal`, `reference_datum`, sensors | `COOPSStation`, optionally filtered by a bounding box |

- A response carrying `error` raises `DataNotFoundError`. A record with an empty value, speed or direction is skipped and counted in the result's error messages.
- In `fetch_water_level` an unknown datum is replaced by MLLW with a warning; `fetch_tide_predictions` passes the datum unchecked. The accepted datums are MLLW, MSL, NAVD, MHHW, MHW, MTL, MLW and STND (`DATUMS`).
- `fetch_historical` splits a water-level request longer than 31 days into 31-day requests and sorts the joined result by time.
- `fetch_realtime` fetches the last 48 hours of water level. The command `worldenergydata fetch coops <station>` calls it and refuses the `--params` and `--datum` options; `--hours` limits only the rows shown, not the period fetched.

## Limits

- This page describes the endpoints and how the library reads them. It publishes no station observations, statistics, tidal datums or design values.
- **Current units.** The source register records metric currents in cm/s. The client stores the speed field unconverted in `COOPSCurrent.speed_ms`, a field named for m/s. Current speeds from this client are therefore not established in m/s until the publisher's units are re-read; the API page was not reachable from the run that wrote this page.
- The meanings of the `f` flag string, the sensor code `A1` that the client takes as a water-level sensor, and the `s` field of the current records are the library's reading. They were not checked against the publisher's documentation.
- Times are requested and parsed in GMT; the parsed timestamps carry no time zone.
- The station metadata include `affiliations`, which the client keeps unread. Partner-operated stations and any station-specific terms were not checked, so the page is marked `mixed_private_contributors`.

## Public-domain status

The source register quotes the [CO-OPS disclaimers page](https://tidesandcurrents.noaa.gov/disclaimers.html): "The information on government servers are in the public domain, unless specifically annotated otherwise". The quotation was re-checked by the register on 14 October 2026 (HTTP 200); it was not re-read for this page.

## Cross-references

- Agency page: [NOAA](../noaa/index.md)
- Related: [NOAA NDBC standard meteorological archive](../noaa/ndbc-standard-meteorological.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-metocean/src/worldenergydata/metocean/clients/coops_client.py`
