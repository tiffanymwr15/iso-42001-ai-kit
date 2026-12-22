"""Risks, actions, controls, and gaps point at each other, and the scores hold together."""

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def _rows(name):
    with open(ROOT / "data" / name, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _split(value):
    return [part for part in value.split(";") if part]


RISKS = {row["risk_id"]: row for row in _rows("risk_register.csv")}
ACTIONS = {row["action_id"]: row for row in _rows("treatment_actions.csv")}
SOA = {row["control_id"]: row for row in _rows("soa.csv")}
CROSSWALK = {row["item_id"]: row for row in _rows("crosswalk.csv")}


def _level(score):
    return "Low" if score <= 4 else "Medium" if score <= 9 else "High" if score <= 15 else "Severe"


def test_scores_are_the_product_and_match_their_level():
    assert 6 <= len(RISKS) <= 10
    for risk in RISKS.values():
        inherent = int(risk["likelihood"]) * int(risk["impact"])
        target = int(risk["target_likelihood"]) * int(risk["target_impact"])
        assert int(risk["inherent_score"]) == inherent
        assert risk["inherent_level"] == _level(inherent)
        assert int(risk["target_score"]) == target <= int(risk["current_score"]) <= inherent
        assert risk["target_level"] == _level(target)


def test_register_does_not_lower_an_impact_assessment_score():
    text = (DOCS / "05-ai-system-impact-assessment.md").read_text(encoding="utf-8")
    scores = {m[0]: int(m[1]) for m in re.findall(r"^\| (I-\d\d) \|.*?\| \d \| \d \| (\d+)", text, re.M)}
    linked = {impact for risk in RISKS.values() for impact in _split(risk["linked_impacts"])}
    # I-07 (energy use) is noted in the assessment and deliberately has no risk.
    assert linked == set(scores) - {"I-07"}
    for risk in RISKS.values():
        for impact in _split(risk["linked_impacts"]):
            assert int(risk["inherent_score"]) >= scores[impact], (risk["risk_id"], impact)


def test_every_risk_has_an_owner_and_actions_that_point_back():
    for risk_id, risk in RISKS.items():
        actions = [a for a in ACTIONS.values() if risk_id in _split(a["risks"])]
        assert risk["owner"].strip() and risk["treatment_option"].strip()
        assert actions and _split(risk["actions"]) == [a["action_id"] for a in actions]
        assert risk["due_date"] == max(a["due_date"] for a in actions)
        assert set(_split(risk["controls"])) == {c for a in actions for c in _split(a["controls"])}


def test_every_high_risk_has_a_launch_condition():
    for risk_id, risk in RISKS.items():
        if int(risk["current_score"]) >= 10:
            assert any(
                a["launch_condition"] == "Yes" and risk_id in _split(a["risks"]) for a in ACTIONS.values()
            ), risk_id


def test_every_action_is_complete_and_uses_applicable_controls():
    for action in ACTIONS.values():
        assert action["owner"].strip() and action["closing_evidence"].strip()
        assert re.fullmatch(r"\d{4}-\d\d-\d\d", action["due_date"])
        assert set(_split(action["risks"])) <= set(RISKS)
        for control in _split(action["controls"]):
            assert SOA[control]["applicable"] == "Yes", (action["action_id"], control)


def test_every_soa_gap_is_closed_by_an_action_and_mapped_to_nist():
    gaps = {k: v for k, v in CROSSWALK.items() if v["item_type"] == "Gap"}
    from_soa = {c: row["gap_id"] for c, row in SOA.items() if row["gap_id"]}
    from_gaps = [(c, gap_id) for gap_id, gap in gaps.items() for c in _split(gap["annex_a_controls"])]
    assert len(from_gaps) == len(from_soa)
    assert dict(from_gaps) == from_soa
    for gap in gaps.values():
        covered = {c for a in _split(gap["actions"]) for c in _split(ACTIONS[a]["controls"])}
        assert set(_split(gap["annex_a_controls"])) <= covered, gap["item_id"]


def test_every_gap_and_risk_maps_to_nist():
    assert set(RISKS) == {k for k, v in CROSSWALK.items() if v["item_type"] == "Risk"}
    for item in CROSSWALK.values():
        mapped = _split(item["nist_ai_rmf"])
        assert mapped, item["item_id"]
        for subcategory in mapped:
            assert re.fullmatch(r"(GOVERN|MAP|MEASURE|MANAGE) \d\.\d{1,2}", subcategory)


def _doc_row(name, item_id, count=1):
    lines = (DOCS / name).read_text(encoding="utf-8").splitlines()
    found = [line for line in lines if line.startswith(f"| {item_id} |")]
    assert len(found) == count, (name, item_id)
    return found[0]


def test_documents_match_the_data():
    for risk_id, risk in RISKS.items():
        line = _doc_row("06-risk-register.md", risk_id, count=2)
        for field in ("title", "description", "owner", "due_date", "target_score"):
            assert risk[field] in line, (risk_id, field)
        line = _doc_row("09-nist-ai-rmf-crosswalk.md", risk_id)
        assert ", ".join(_split(CROSSWALK[risk_id]["nist_ai_rmf"])) in line
    for action_id, action in ACTIONS.items():
        line = _doc_row("07-risk-treatment-plan.md", action_id)
        for field in ("action", "owner", "due_date", "closing_evidence"):
            assert action[field] in line, (action_id, field)
    for item_id, item in CROSSWALK.items():
        if item["item_type"] == "Gap":
            line = _doc_row("09-nist-ai-rmf-crosswalk.md", item_id)
            for field in ("annex_a_controls", "actions", "nist_ai_rmf"):
                assert ", ".join(_split(item[field])) in line, (item_id, field)


def test_treatment_plan_has_a_management_approval_and_no_launch():
    text = (DOCS / "07-risk-treatment-plan.md").read_text(encoding="utf-8")
    assert "| Treatment plan | Support Operations Manager |" in text
    assert "do not launch" in text
    assert "No real person has approved this plan." in text
