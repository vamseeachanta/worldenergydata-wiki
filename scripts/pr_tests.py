"""Always smoke-test the page builder. Unknown changes run every test."""
from pathlib import Path
import sys

import pytest


def targets(paths):
    # The builder and checker share a test module. Page edits exercise both.
    pages = {"scripts/build_pages.py", "scripts/check_pages.py", "tests/test_pages.py"}

    def root_doc(p):
        return "/" not in p and p.endswith(".md")

    if not paths or any(
        p not in pages and not p.startswith("wiki/") and not root_doc(p)
        for p in paths
    ):
        return ["tests"]
    if any(p in pages or p.startswith("wiki/") for p in paths):
        return ["tests/test_pages.py"]
    return ["tests/test_pages.py", "-k", "builder or inventory or complete_disclosures"]


if __name__ == "__main__":
    changed = Path(sys.argv[1]).read_bytes().decode(errors="surrogateescape").rstrip("\0").split("\0")
    sys.exit(pytest.main(["-q", *targets(changed)]))
