# worldenergydata-wiki

Edit pages under `wiki/`. Run `python -m pytest tests` and `python scripts/build_pages.py`. Inspect the generated pages in `public/` for internal links and private paths.

PUBLIC wiki of derived knowledge from US federal public-domain energy data (BSEE / NOAA / USGS / MMS).
- Only public-domain federal material, except (a) supporting SPE/OTC/JPT source pages per MIGRATION_MANIFEST.md (DOI-only, fair-use quotes ≤ 50 words) and (b) mixed-contributor datasets (`contribution_status: mixed_private_contributors`, e.g. NDBC ship-of-opportunity, wind-farm SCADA): the redacted summary stays public here, the full data stays out of this repo (README.md, MIGRATION_MANIFEST.md).
- Page frontmatter: follow the full schema in [README.md § Page-shape contract](README.md#page-shape-contract).
- Companion library: worldenergydata. Routing: README.md, MIGRATION_MANIFEST.md, wiki/.
