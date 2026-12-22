"""Evidence, audit findings, corrective actions, and the launch decision point at each other."""

import csv
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def _rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _split(value):
    return [part for part in value.split(";") if part]


def _doc(name):
    return (DOCS / name).read_text(encoding="utf-8")


def _doc_row(name, item_id):
    found = [line for line in _doc(name).splitlines() if line.startswith(f"| {item_id} |")]
    assert len(found) == 1, (name, item_id)
    return found[0]


SOA = {row["control_id"]: row for row in _rows("data/soa.csv")}
RISKS = {row["risk_id"] for row in _rows("data/risk_register.csv")}
ACTIONS = {row["action_id"]: row for row in _rows("data/treatment_actions.csv")}
EVIDENCE = _rows("data/evidence_register.csv")
CORRECTIVE = _rows("data/corrective_actions.csv")
CONDITIONS = {k: v for k, v in ACTIONS.items() if v["launch_condition"] == "Yes"}


def test_every_applicable_control_is_in_the_evidence_register():
    applicable = {control for control, row in SOA.items() if row["applicable"] == "Yes"}
    assert {control for row in EVIDENCE for control in _split(row["controls"])} == applicable


def test_register_agrees_with_the_soa_about_what_exists():
    exists = {c for row in EVIDENCE if row["location"] for c in _split(row["controls"])}
    assert exists == {c for c, row in SOA.items() if row["applicable"] == "Yes" and row["evidence"]}
    held = {(row["location"], c) for row in EVIDENCE for c in _split(row["controls"])}
    for control, row in SOA.items():
        if row["applicable"] == "Yes" and row["evidence"]:
            assert (row["evidence"], control) in held, control


def test_evidence_either_exists_or_is_owed_by_an_open_action():
    assert len({row["evidence_id"] for row in EVIDENCE}) == len(EVIDENCE)
    for row in EVIDENCE:
        assert row["owner"].strip(), row["evidence_id"]
        if row["location"]:
            assert (ROOT / row["location"]).is_file(), row["location"]
            assert row["date"] and row["status"] in {"Current", "Draft", "Sample"}
        else:
            action = ACTIONS[row["action_id"]]
            assert action["status"] != "Closed" and row["status"] == "Not produced"
            assert (row["title"], row["review_due"], row["controls"], row["owner"]) == (
                action["closing_evidence"], action["due_date"], action["controls"], action["owner"])
    owed = {row["action_id"] for row in EVIDENCE if row["action_id"]}
    assert owed == {k for k, v in ACTIONS.items() if v["status"] != "Closed"}


def test_evidence_document_matches_the_data():
    for row in EVIDENCE:
        line = _doc_row("10-evidence-register.md", row["evidence_id"])
        for field in ("title", "owner", "review_due"):
            assert row[field] in line, (row["evidence_id"], field)


def test_every_audit_finding_has_a_corrective_action():
    report = _doc("11b-internal-audit-report-sample.md")
    findings = re.findall(r"^### (AF-\d\d):", report, re.M)
    assert 2 <= len(findings) <= 3
    assert [row["finding_id"] for row in CORRECTIVE] == findings
    assert set(re.findall(r"AF-\d\d", _doc("11-internal-audit-checklist.md"))) == set(findings)
    for row in CORRECTIVE:
        line = _doc_row("11b-internal-audit-report-sample.md", row["corrective_action_id"])
        for field in ("finding_id", "root_cause", "action", "owner", "due_date", "verification", "status"):
            assert row[field].strip() and row[field] in line, (row["corrective_action_id"], field)
        assert set(_split(row["risks"])) <= RISKS and row["risks"]
        for condition in _split(row["launch_conditions"]):
            assert row["due_date"] <= CONDITIONS[condition]["due_date"], (row["corrective_action_id"], condition)


def test_readiness_conditions_match_the_plan_and_link_to_risks():
    memo = _doc("00-readiness-decision.md")
    assert re.findall(r"^\| (T-\d\d) \|", memo, re.M) == list(CONDITIONS)
    for action_id, action in CONDITIONS.items():
        line = _doc_row("00-readiness-decision.md", action_id)
        assert _split(action["risks"]), action_id
        for value in (", ".join(_split(action["risks"])), action["owner"], action["due_date"], action["closing_evidence"]):
            assert value in line, (action_id, value)
        needed = [r["corrective_action_id"] for r in CORRECTIVE if action_id in _split(r["launch_conditions"])]
        assert re.findall(r"CA-\d\d", line) == needed, action_id


def test_nothing_says_launch_is_cleared():
    assert any(row["status"] != "Closed" for row in CONDITIONS.values())
    for name in ("docs/00-readiness-decision.md", "README.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert re.search(r"launch with conditions", text, re.I) and "Do not launch today." in text, name


def test_minutes_use_the_monitoring_results_and_every_audit_finding():
    minutes = _doc("12b-management-review-minutes-sample.md")
    report = (ROOT / "monitoring" / "monthly-report-2027-02.md").read_text(encoding="utf-8")
    limits = re.findall(r"^\| (.+?) \| (.+?) \| (\d+%?) \| (Outside|Within) limit \|", report, re.M)
    assert len(limits) == 5
    for name, limit, result, outcome in limits:
        assert f"| {name} | {limit} | {result}, {outcome.lower()} limit |" in minutes, name
    for row in CORRECTIVE:
        assert row["finding_id"] in minutes and row["corrective_action_id"] in minutes


@pytest.mark.parametrize("name", ["12-management-review-template.md", "12b-management-review-minutes-sample.md"])
def test_review_covers_the_same_seven_inputs(name):
    assert [int(n) for n in re.findall(r"^(?:\| |\*\*)(\d)\. ", _doc(name), re.M)] == list(range(1, 8))
