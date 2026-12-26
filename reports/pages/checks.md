# Published page disclosure check

## Summary

Revision 2. 17 published pages checked; 17 passed all live disclosure checks.

## Revision history

| Revision | Date | What changed and why |
|---|---|---|
| 1 | 2026-10-14 | Record live disclosures and source corrections so deployment gaps can be checked after rebuilding. |
| 2 | 2026-12-26 | Repeat the live check after the badge, provenance and data-limits builder and the dataset pages deployed (Refs #10). |

## Results

Source metadata read at `b0c900e7e3d241d829baa6139abd2c46a399ecb6`.

The inventory is the page list used by the site builder, including its home page.

| Page | HTTP | Visibility | License | Check date | Authority | Provenance | Data limits | Retrieved UTC |
|---|---|---|---|---|---|---|---|---|
| index.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:25Z |
| bsee.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:27Z |
| bsee-deepwater-qualified-fields.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:28Z |
| bsee-incidents.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:29Z |
| bsee-permitted-structures.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:30Z |
| bsee-pipelines.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:31Z |
| bsee-platform-structures.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:32Z |
| bsee-production.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:34Z |
| bsee-wells.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:35Z |
| noaa.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:36Z |
| noaa-coops-tides-and-currents.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:37Z |
| noaa-ncei-coastal-relief-model.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:38Z |
| noaa-ndbc-standard-meteorological.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:39Z |
| usgs.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:41Z |
| usgs-3dep-elevation.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:42Z |
| usgs-earthquake-events.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:43Z |
| mms.html | 200 | present | present | present | present | present | present | 2026-12-26T14:57:44Z |

| Disclosure | Present | Missing |
|---|---|---|
| visibility | 17 | 0 |
| license | 17 | 0 |
| last_license_check | 17 | 0 |
| source_authority | 17 | 0 |
| provenance | 17 | 0 |
| data_limits | 17 | 0 |

## Local source correction

The builder now renders visibility, license, check date and authority badges, provenance and a data-limits note on every published page. The home page uses domain frontmatter rather than inventing an aggregate license-check date. CSS is embedded so each generated page is self-contained.

| Page | Bytes | SHA-256 |
|---|---|---|
| index.html | 8452 | `0d3afe99557fde2e53047fadfcc7d167ea4be3fe9db50cb5689ab37fe755a804` |
| bsee.html | 8458 | `3dfcdbc2cbf96fe32fbb883a4e8bfd557aa976ad860d0445094a18f9269c0fa1` |
| bsee-deepwater-qualified-fields.html | 9166 | `1a0a6cd323c4d670b2ac7ec0f0f529d5420631a2847787dc01c6d66349862cec` |
| bsee-incidents.html | 10881 | `371ef24057c7c34daa2759750deb4fdd11dc1e418d17cf9fc6e1ee124e8cd647` |
| bsee-permitted-structures.html | 9257 | `47b5ae7e43e3f8004c1727a1594001fe5e5af1bd9a6701b18b3d104fc987b052` |
| bsee-pipelines.html | 9826 | `5b868c352e9739066d084ce52993d4078aea9206b3d923a33ade4906b2304895` |
| bsee-platform-structures.html | 8501 | `14b1704101b5de5908f5aaa32b6e699398d901bf2c580c15391c4ae5cb2ba5e4` |
| bsee-production.html | 7693 | `6c29970bf1ffc9950acbacad1920b32d75a95b5f367b188cea08e8e8ffb0067d` |
| bsee-wells.html | 19704 | `69c6cc56a7fbe66716703c02cf39ff5a4b0f60c7445546f25abffbd6a60edcef` |
| noaa.html | 9772 | `b5897061297198ce55d1641c91776e4dec9c3164d613cc46fe8990b0f15d0572` |
| noaa-coops-tides-and-currents.html | 21463 | `dd7a0bcd11552278cd4271e001653ae7665634989f7a569c9f71911cc500919f` |
| noaa-ncei-coastal-relief-model.html | 18141 | `8a19d2408553c46058125a13b3838fb2893f2ad71b24ccee7e30c88068c3df1b` |
| noaa-ndbc-standard-meteorological.html | 15359 | `e65f5fc9cbc0550caad07c54456e60d66560b1a08d6be7007592585888666617` |
| usgs.html | 6795 | `4a1ae7981cc51b7b53b70851204d17e29f5e9360463ca1615744d4ee119b9001` |
| usgs-3dep-elevation.html | 17660 | `34eb620758377e18fbcbbea2ede13b6634d31b42f99f29c386d8b739c37fbf66` |
| usgs-earthquake-events.html | 9656 | `a30d8cb66368468c4d7e7aeb4798c4aa63ac0773fd8e1e93e99a5a9b8c893aa2` |
| mms.html | 6798 | `48f167be78291e54aa4984f50199a72393885a553a86bfd46d1578d27541037b` |

## Known limits

17 of 17 live page bodies are byte-identical to the local build of `b0c900e7e3d241d829baa6139abd2c46a399ecb6`. The live results therefore describe that build.

Site commit and build time are recorded only when explicitly stated in page metadata. An HTTP Last-Modified header is retained separately and is not a build time. No new source-license audit, data validation or quarterly audit was performed. The check detects structural disclosure elements and simple hidden attributes; it does not evaluate CSS layout or legal validity.

## Reproduction

Run `python scripts/check_pages.py --site <public-site-url> --source-commit <metadata-commit> --evidence-dir <evidence-folder> --record <record.json> --report <report.md> --revisions reports/pages/revisions.json --local-build <built-pages-folder>`.

After deployment, add `--require-pass`. For offline regeneration use `--from-record reports/pages/checks.json --report <report.md> --revisions reports/pages/revisions.json` instead of the live retrieval arguments.
