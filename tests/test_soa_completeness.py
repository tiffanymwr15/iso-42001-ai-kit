"""The Statement of Applicability covers all 38 controls, each with a decision and a reason."""

import csv
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOA_DOC = ROOT / "docs" / "08-statement-of-applicability.md"


def _rows():
    with open(ROOT / "data" / "soa.csv", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_every_annex_a_control_appears_once_with_its_title():
    catalog = yaml.safe_load((ROOT / "data" / "annex_a_controls.yaml").read_text(encoding="utf-8"))
    expected = [(row["id"], row["title"]) for row in catalog["controls"]]
    assert len(expected) == 38
    assert [(row["control_id"], row["title"]) for row in _rows()] == expected


def test_every_control_has_a_decision_a_reason_and_an_owner():
    for row in _rows():
        assert row["applicable"] in {"Yes", "No"}, row["control_id"]
        assert row["justification"].strip(), row["control_id"]
        assert row["owner"].strip(), row["control_id"]
        if row["applicable"] == "No":
            assert row["status"] == "Not applicable"
            assert row["justification"].startswith("Excluded.")
        else:
            assert row["status"] in {"Implemented", "Partial", "Planned"}


def test_status_matches_the_evidence_and_the_gap():
    for row in _rows():
        has_gap = row["status"] in {"Partial", "Planned"}
        assert bool(row["gap_id"]) == has_gap, row["control_id"]
        assert bool(row["evidence"]) == (row["status"] != "Planned"), row["control_id"]
        if row["evidence"]:
            assert (ROOT / row["evidence"]).is_file(), row["control_id"]


def test_document_matches_the_data():
    lines = SOA_DOC.read_text(encoding="utf-8").splitlines()
    for row in _rows():
        matches = [line for line in lines if line.startswith(f"| {row['control_id']} |")]
        assert len(matches) == 1, row["control_id"]
        for field in ("title", "applicable", "justification", "status", "owner", "gap_id"):
            assert row[field] in matches[0], (row["control_id"], field)
    assert "The organization shall" not in "\n".join(lines)
