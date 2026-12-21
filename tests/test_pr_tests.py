"""Keep CI changes and unmapped paths on the full suite."""
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from pr_tests import targets


def test_root_docs_smoke_test_the_builder_and_checker():
    selected = targets(["README.md", "MIGRATION_MANIFEST.md"])
    assert selected[:2] == ["tests/test_pages.py", "-k"]
    assert "builder" in selected[2] and "complete_disclosures" in selected[2]


@pytest.mark.parametrize("path", [
    "wiki/bsee/index.md", "scripts/check_pages.py", "scripts/build_pages.py",
    "tests/test_pages.py",
])
def test_page_edits_run_every_page_test(path):
    assert targets(["README.md", path]) == ["tests/test_pages.py"]


@pytest.mark.parametrize("paths", [
    [], [""], ["scripts/pr_tests.py"], ["wiki/noaa/index.md", "tests/new.py"],
])
def test_unknown_or_missing_changes_run_everything(paths):
    assert targets(paths) == ["tests"]
