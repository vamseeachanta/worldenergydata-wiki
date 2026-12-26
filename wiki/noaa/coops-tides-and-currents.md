---
title: "NOAA CO-OPS tides and currents (water level, tide prediction and current API)"
tags: [noaa, coops, tides, water-level, currents, metocean, dataset]
added: 2026-12-25
last_updated: 2026-12-26
domain: noaa
source_authority: "Center for Operational Oceanographic Products and Services, National Ocean Service, National Oceanic and Atmospheric Administration (US DOC)"
visibility: public-federal-data
license: public-domain
contribution_status: mixed_private_contributors
last_license_check: 2026-12-26
sources:
  - https://api.tidesandcurrents.noaa.gov/api/prod/
  - https://api.tidesandcurrents.noaa.gov/api/prod/responseHelp.html
  - https://api.tidesandcurrents.noaa.gov/mdapi/prod/
  - https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations.json
  - https://tidesandcurrents.noaa.gov/disclaimers.html
---

# NOAA CO-OPS tides and currents (water level, tide prediction and current API)

The Center for Operational Oceanographic Products and Services (CO-OPS) serves observed water levels, tide predictions and current measurements from its station network through a data API and a metadata API. The worldenergydata source registry (`data/catalog/source-registry.yml`, group `metocean`, dataset `coops`) gives `https://api.tidesandcurrents.noaa.gov/api/prod` as the address, with a daily update frequency. The publisher's units, options and response fields below are from the [CO-OPS Data Retrieval API](https://api.tidesandcurrents.noaa.gov/api/prod/) page and its [Data API Response Help](https://api.tidesandcurrents.noaa.gov/api/prod/responseHelp.html) page, both read 26 December 2026. The station, sensor and bin fields are from the [CO-OPS Metadata API v1.0](https://api.tidesandcurrents.noaa.gov/mdapi/prod/) page, read the same day.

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

## Publisher's units, datums and fields

**Units** (Data API page, "Units"). The `units=` option takes `metric` or `english`. The page states for `metric`: "Celsius, meters, cm/s appropriate for the data", and "Currents data is in cm/s"; visibility is in kilometres. For `english`: "fahrenheit, feet, knots", and "Currents data is in knots"; visibility is in nautical miles. The library always sends `metric`.

**Time zone** (Data API page, "Time Zone"). `gmt` (Greenwich Mean Time), `lst` (local standard time, not corrected for daylight saving time) and `lst_ldt` (local standard time, corrected for daylight saving time when appropriate), local to the station. `monthly_mean` ignores the option, and the Great Lakes `daily_mean` needs `lst`.

**Datum** (Data API page, "Datum"). A datum is mandatory for every water level product except Air Gap. The options are:

| Option | Publisher's description (summary) | In the library's `DATUMS` |
|---|---|---|
| `CRD` | Columbia River Datum; certain Columbia River stations only | no |
| `IGLD` | International Great Lakes Datum; Great Lakes stations only | no |
| `LWD` | Great Lakes Low Water Datum (nautical chart datum for the Great Lakes); Great Lakes stations only | no |
| `MHHW` | Mean Higher High Water | yes |
| `MHW` | Mean High Water | yes |
| `MTL` | Mean Tide Level | yes |
| `MSL` | Mean Sea Level | yes |
| `MLW` | Mean Low Water | yes |
| `MLLW` | Mean Lower Low Water (nautical chart datum for all US coastal waters); subordinate tide prediction stations must use it | yes |
| `NAVD` | North American Vertical Datum; not available for all stations | yes |
| `STND` | Station Datum, the original reference of the station's data | yes |

The page also states that the `datums` product is no longer on the Data API and points to the CO-OPS Metadata API, which is the endpoint `fetch_datums` uses.

**Response fields** (Response Help page). Preliminary water level: `t` time of the observation; `v` measured water level height; `s` Sigma, the standard deviation of the 1 second samples used to compute the height; `f` data flags, in the order O (count of 1 second samples outside a 3-sigma band about the mean), F (flat tolerance limit exceeded), R (rate of change tolerance limit exceeded) and L (maximum or minimum expected height exceeded); `q` Quality Assurance/Quality Control level, `p` preliminary or `v` verified. Currents: `t` time; `s` measured current speed; `d` current direction in degrees; `b` Bin number; then echo intensity and correlation magnitude per beam, in counts. The currents field list has no `f`.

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

## Metadata API: sensors, affiliations and bins

**Station list** (Metadata API page, "Station Collection Types"). The `type=` option selects a collection, for example `waterlevels` ("Stations that actively measure water levels"), `currents` ("Real-time current meter stations that are presently deployed and are actively measuring currents"), `historiccurrents` and `tcoon`. The client sends no `type`. The page does not state which collection a request without `type` returns. On 26 December 2026 that request returned 302 stations, all with numeric IDs. The same day `type=currents` returned 84 stations, and current meter IDs such as `cb0102` are not numeric. The client's station list therefore holds no current meter stations.

**Sensors** (Metadata API page, "Sensor"). Each sensor record carries `status` ("1 if enabled, 0 if disabled"), `refdatum`, `sensorID` ("An alphanumeric designation for the sensor type"), `name`, `elevation`, `message` (the CORMS quality control status message) and `dcp`. The page gives no table of `sensorID` codes. Its only `A1` is an example record for station 1611400 with an empty `name`. On 26 December 2026 the sensor list of station 1611400 had no `A1`: its water level sensors were `U1` "Tsunami WL" and `Y1` "Microwave WL". Test station 8761724 had the same two. That a station has water level data is therefore not established from an `A1` sensor.

The client looks for `A1` with `s.get("sensor")` and for currents with `"current"` in the same key, within `sensors["sensors"]`. The station list returns `sensors` as a link (`self` only), and the expanded sensor list names the field `sensorID`, not `sensor`. Neither test can match, so `has_currents` is always false and `has_water_level` comes from the station's `tidal` flag alone.

**Affiliations** (Metadata API page, station fields). `affiliations` is "A comma separated list of programs or partnerships the station is affiliated with", and `portscode` is a two character code for a station in a Physical Oceanographic Real-Time System (PORTS). The client copies `affiliations` into `COOPSStation.metadata` and does not read `portscode`. On 26 December 2026 the 302 listed stations were affiliated with NWLON (149), PORTS (53), NWLORTS (49), TCOON (18), PORTS and TCOON (10), COASTAL (8) and smaller groups that include Global, USACE and NWS. The page defines `tcoon` only as a station type: "Stations that are affiliated with the Texas Coastal Ocean Observation Network (TCOON)". It does not define the other affiliation codes.

**Bins** (Metadata API page, "Bins"). The bin collection of a current meter station carries `nbr_of_bins`, `units`, `bin_size`, `center_bin_1_dist` and `real_time_bin` ("Main bin used for observations and predictions for real-time applications such as PORTS, text and voice products"). Each bin carries `num` (bin number), `depth` ("Depth of bin. Only applicable if sensor orientation is up or down"), `distance` (for a sideways sensor), `qc_flag`, `ping_int` and `is_pics`. The bins of station `cb0102` (`units=metric`) on 26 December 2026: 15 bins of 1.0 m, centre of bin 1 at 1.4 m, real-time bin 4; bin 1 at 3.51 m depth and bin 2 at 4.51 m. The Metadata API page shows an older example for the same station, with 20 bins and a field `bin` for the bin number. A currents `b` value is a bin number. The client has no bins request, so the depth of a current record is not established from the client.

## Limits

- This page describes the endpoints and how the library reads them. It publishes no station observations, statistics, tidal datums or design values.
- **Current speed is in cm/s, stored under a m/s name.** The client sends `units=metric`, for which the publisher gives currents in cm/s, and stores the `s` value unconverted in `COOPSCurrent.speed_ms`. A value read from that field as m/s is 100 times too large.
- **Bin number stored as a depth.** The publisher defines the currents `b` field as the bin number. The client stores it in `COOPSCurrent.bin_depth_m`, a field named for a depth in metres. The bin depth is not established from this client. The Metadata API `bins` resource gives a depth per bin for an up- or down-looking sensor (see above), and the client has no request for it.
- **Flags.** The client stores the `f` data-flag string in `quality_flag` and documents that field as "v=verified, p=preliminary", which is the publisher's meaning of `q`, a field the client does not read. Whether a water level is preliminary or verified is therefore not established from the record. For currents, which have no `f` field, `quality_flag` is always the default `v`.
- **Datums.** The client's `DATUMS` list lacks `CRD`, `IGLD` and `LWD`. `fetch_water_level` therefore replaces a Columbia River or Great Lakes datum with MLLW, which the publisher gives as the chart datum for US coastal waters, not the Great Lakes.
- **Sensor test never matches.** The client reads a `sensor` key that the Metadata API does not return (`sensorID` is the field), so its water level and current meter tests from sensors are always false (see above).
- Times are requested and parsed in GMT; the parsed timestamps carry no time zone.
- The client keeps `affiliations` in `COOPSStation.metadata` but filters nothing by it. The affiliations include partner programs such as TCOON and USACE. Terms for partner-operated stations and each station's `disclaimers` resource were not checked, so the page is marked `mixed_private_contributors`.

## Public-domain status

The source register quotes the [CO-OPS disclaimers page](https://tidesandcurrents.noaa.gov/disclaimers.html): "The information on government servers are in the public domain, unless specifically annotated otherwise". The quotation was re-checked by the register on 14 October 2026 (HTTP 200) and re-read on the page, section "Use of Data and Products", on 26 December 2026. The same sentence continues "and may be used freely by the public".

## Cross-references

- Agency page: [NOAA](../noaa/index.md)
- Related: [NOAA NDBC standard meteorological archive](../noaa/ndbc-standard-meteorological.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-metocean/src/worldenergydata/metocean/clients/coops_client.py`
