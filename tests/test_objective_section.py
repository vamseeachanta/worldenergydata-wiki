"""The owner's Objective section (#29) stands word for word near the top of AGENTS.md and README.md."""

from __future__ import annotations

from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

OBJECTIVE = """\
## Objective

What each public dataset and field means, for users and their AI.

- Serves: Reach; Fast, clean flow
- Measure: Datasets documented / datasets used by tools.
- Ecosystem objective: watch real-world work, help with the Deckhand MCP, reach people, do the work, offer paid support, and improve every cycle.
- Seamless rule: each repository states what it hands to the next layer and one measure. Work that moves neither this repository's measure nor an ecosystem objective's measure waits.
"""


@pytest.mark.parametrize("name", ["AGENTS.md", "README.md"])
def test_objective_section_is_first_and_word_for_word(name: str) -> None:
    text = (REPO_ROOT / name).read_text(encoding="utf-8")
    headings = [line for line in text.splitlines() if line.startswith("## ")]
    assert headings.count("## Objective") == 1
    assert headings[0] == "## Objective"
    assert OBJECTIVE in text
