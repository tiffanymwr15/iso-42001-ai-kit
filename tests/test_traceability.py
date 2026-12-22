"""The validator passes on the kit, and catches each kind of broken link."""

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from validate_traceability import problems  # noqa: E402


def test_every_link_holds():
    assert problems() == []


@pytest.mark.parametrize("path, old, new, expected", [
    ("data/soa.csv", "\nA.2.3,", "\nA.2.2,", "A.2.2 appears 2 times"),
    ("data/evidence_register.csv", "A.8.5;", "", "A.8.5 applies but has no entry"),
    ("data/evidence_register.csv", "docs/04-aims-scope.md", "docs/missing.md", "docs/missing.md, which does not exist"),
    ("data/risk_register.csv", ",Platform Engineering Lead,", ",,", "R-02 has no owner"),
    ("data/risk_register.csv", ",Modify,", ",,", "R-01 has no treatment"),
    ("docs/00-readiness-decision.md", "| R-07 |", "| |", "Condition T-09 has no linked risk"),
    ("docs/00-readiness-decision.md", "| R-07 | Privacy lead |", "| R-07 | |", "Condition T-09 has no owner"),
    ("monitoring/findings-review-log.csv", "TS-2702-022", "TS-2702-999", "TS-2702-999, which is not in the log"),
])
def test_a_broken_link_is_reported(tmp_path, path, old, new, expected):
    for folder in ("data", "docs", "monitoring"):
        shutil.copytree(ROOT / folder, tmp_path / folder)
    target = tmp_path / path
    text = target.read_text(encoding="utf-8")
    assert old in text
    text = text.replace(old, new)
    target.write_text(text, encoding="utf-8")
    assert any(expected in problem for problem in problems(tmp_path)), problems(tmp_path)
