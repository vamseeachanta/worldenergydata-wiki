---
title: "USGS earthquake events (FDSN event service)"
tags: [usgs, earthquakes, geohazard, dataset, fdsn, geojson]
added: 2026-12-25
last_updated: 2026-12-25
domain: usgs
source_authority: "US Geological Survey (US DOI)"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only
last_license_check: 2026-12-18
sources:
  - https://earthquake.usgs.gov/fdsnws/event/1/
  - https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php
  - https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits
---

# USGS earthquake events (FDSN event service)

USGS serves its earthquake catalogue through the [FDSN event web service](https://earthquake.usgs.gov/fdsnws/event/1/). The library reads it at query time and stores nothing: the source freshness register (`config/source_freshness_register.yml`, entry "USGS earthquake catalog (FDSN)") records the newest data as "none in repo (runtime query)", with publisher and repository cadence unknown.

| Item | Value in the library |
|---|---|
| Module | `worldenergydata.safety_analysis.geohazard.usgs` |
| Service address | `https://earthquake.usgs.gov/fdsnws/event/1/` (`SERVICE_URL`) |
| Requests | `count?` without a limit, then `query?` with `format=geojson`, `eventtype=earthquake` and the caller's limit |
| Event limit | 1 to 20,000 per query (`MAX_EVENTS`) |
| Response cap | 5,000,000 bytes (`MAX_BYTES`) |
| Pause between requests | at least 2 s (`REQUEST_INTERVAL_SECONDS`) |
| Credit line | `Credit: U.S. Geological Survey` |

The module README states that the protocol parameters, formats and the 20,000-event limit were read in the USGS event-service documentation on 2026-10-11 UTC, and the field order in the [GeoJSON summary specification](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php).

## Queries

`USGSClient` has two queries. Both take timezone-aware `start` and `end` times, a finite `min_magnitude` and an integer `limit`:

| Method | Selection |
|---|---|
| `query_box` | latitude and longitude minima and maxima; longitudes outside ±180 (up to ±360) express a rectangle across the date line |
| `query_radius` | centre latitude and longitude and a radius in km, sent as the service's `maxradiuskm` filter; no local geospatial approximation |

A count above the caller's limit is refused with `TooManyEvents`. A zero count skips the download.

## Event fields

Each row is an `EarthquakeEvent`:

| Field | Content |
|---|---|
| `event_id` | USGS event identifier (text; blank or repeated identifiers refuse the whole response) |
| `time_utc` | event time, from the integer millisecond time in the GeoJSON |
| `latitude`, `longitude` | degrees, from the point coordinates |
| `depth_km` | depth in km; `None` when the service gives none |
| `magnitude`, `magnitude_type` | as reported; scales are not converted; unknown magnitude is `None` |
| `place`, `event_url` | text as reported |
| `source_url` | the query address that returned the row |
| `citation` | the credit line above |

`QueryResult` keeps the exact response bytes, the query address, the UTC retrieval time, the earlier count (`matched_count`) and the caller's limit. Its `count_mismatch` and `limit_reached` flags expose a changed catalogue or a possible truncation; neither certifies completeness.

## Refusals

- HTTP 403 or 429, or an HTML challenge page: `AccessRefused`; the caller must stop using the source. There are no retries and redirects are refused.
- HTTP 400 naming the event ceiling: `TooManyEvents`. Other failures: `ServiceError`.
- Duplicate JSON members, non-finite numbers, non-integer event times, or a `metadata.count` that differs from the number of features: the whole response is refused; partial rows are not returned.

## Use

- Event tables near offshore assets: the freshness register describes the use as "Earthquake events near offshore assets".
- Provenance: `emit_manifest` records the SHA-256 digest and size of each saved response, with its source address, retrieval time, terms quote and terms address. Synthetic inputs must be marked `kind='synthetic'`.

## Limits

- This page describes the service and how the library reads it. It publishes no event counts or magnitudes; cite the query and its retrieval time with any count.
- The library does not decide whether a point is offshore and does not calculate seismic hazard, exposure or risk. The National Seismic Hazard Maps and ShakeMap have no library wrapper.
- The date-line handling of returned longitudes has not been exercised against the live service (module README).

## Cross-references

- Agency page: [USGS](../usgs/index.md)
- Library: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) → `packages/worldenergydata-safety_analysis/src/worldenergydata/safety_analysis/geohazard/`
