# worldenergydata-wiki

Public-domain US federal energy data wiki — derived knowledge pages for BSEE / NOAA / USGS / MMS data corpora.

**Companion repo**: [`vamseeachanta/worldenergydata`](https://github.com/vamseeachanta/worldenergydata) — the Python library that fetches and processes these data sources. This wiki holds the derived knowledge surface (concept pages, methodology notes, dataset-summary pages, cross-references); the library holds the raw data + scrapers.

## License

- **Prose / wiki content**: CC-BY-4.0 ([LICENSE](LICENSE))
- **Any code (scripts, CI, tooling)**: MIT ([LICENSE-CODE](LICENSE-CODE))

The underlying data sources are US federal public-domain works (17 USC §105). Their public-domain status is preserved through derivation.

This wiki publishes summaries and methods for public federal datasets. Keep licensed standards, restricted inputs and private notes separate.

## Domain coverage

| Domain | Source authority | Status |
|---|---|---|
| [BSEE](wiki/bsee/index.md) | Bureau of Safety and Environmental Enforcement (US DOI) | scaffolded |
| [NOAA](wiki/noaa/index.md) | National Oceanic and Atmospheric Administration (US DOC) | scaffolded |
| [USGS](wiki/usgs/index.md) | US Geological Survey (US DOI) | scaffolded |
| [MMS](wiki/mms/index.md) | Minerals Management Service (US DOI legacy, reorganized 2010–2011 → BSEE / BOEM / ONRR) | scaffolded |

## Page-shape contract

All wiki pages use YAML frontmatter with these fields:

```yaml
---
title: "Page title"
tags: [domain, topic, concept-class]
added: YYYY-MM-DD
last_updated: YYYY-MM-DD
domain: bsee | noaa | usgs | mms
source_authority: "Full agency name"
visibility: public-federal-data
license: public-domain
contribution_status: us_federal_only | mixed_private_contributors
last_license_check: YYYY-MM-DD
sources:
  - https://www.data.bsee.gov/  # use the specific public dataset URL when available
---
```

- Use `visibility: public-federal-data` for all published pages.
- `contribution_status: mixed_private_contributors` flags datasets like NDBC ship-of-opportunity reports or wind-farm SCADA contributions; mixed entries route private with a redacted public summary on this side.
- `last_license_check` supports the quarterly license-drift audit per [#429](https://github.com/vamseeachanta/worldenergydata/issues/429).

Cite the public dataset by agency, product identifier, release and source URL. Omit local storage paths.

## Contributing

Public-domain status verification is required before any new data source lands. Confirm via the source's terms of use OR by 17 USC §105 inheritance, and stamp `last_license_check` on the page.

See [MIGRATION_MANIFEST.md](MIGRATION_MANIFEST.md) for the post-2026-05-20 migration policy.

## Related

- Issue: [vamseeachanta/worldenergydata#429](https://github.com/vamseeachanta/worldenergydata/issues/429) — the routing-decision issue that created this repo
