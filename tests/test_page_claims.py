"""Claims on the wiki pages carry a source (issue #10)."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_pages

STATUTE = "https://uscode.house.gov/view.xhtml?req=%28title:17%20section:105%20edition:prelim%29"
PAGES = sorted((ROOT / "wiki").glob("*/index.md"))


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.parent.name)
def test_statute_cited_pages_list_the_statute(page):
    meta, body = build_pages.split_frontmatter(page.read_text(encoding="utf-8"))
    if "17 USC §105" in body:
        assert STATUTE in meta["sources"], f"{page.parent.name}: 17 USC §105 without its source"


@pytest.mark.parametrize("claim", [
    "wind-farm SCADA",  # no source names NDBC SCADA contributions
    "ERA5",             # ECMWF reanalysis, not a NOAA product
    "NCOM",             # US Navy model, not a NOAA product
    "worldenergydata/issues/429",  # closed tracker cited as a live audit
])
def test_unsourced_noaa_claims_removed(claim):
    assert claim not in (ROOT / "wiki/noaa/index.md").read_text(encoding="utf-8")
