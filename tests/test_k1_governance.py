"""K1 documents cite the right clauses, stay in our words, and tie back to the inventory."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

POLICY = DOCS / "03-ai-policy-excerpt.md"
SCOPE = DOCS / "04-aims-scope.md"
IMPACT = DOCS / "05-ai-system-impact-assessment.md"


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_k1_docs_name_the_cast_and_the_inventory():
    for path in (POLICY, SCOPE, IMPACT):
        text = _text(path)
        assert "Fabledesk" in text
        assert "Acme Health" in text
        assert "TicketScribe" in text
        assert "01-ai-system-inventory.md" in text
        assert "The organization shall" not in text


def test_policy_covers_the_policy_controls():
    text = _text(POLICY)
    for control_id in ("5.2", "A.2.2", "A.2.3", "A.2.4", "A.3.3"):
        assert control_id in text


def test_scope_covers_context_clauses():
    text = _text(SCOPE)
    for clause in ("4.1", "4.2", "4.3"):
        assert clause in text
    assert "AI user" in text


def test_impact_assessment_links_at_least_three_risks():
    text = _text(IMPACT)
    for control_id in ("6.1.4", "A.5.2", "A.5.3", "A.5.4", "A.5.5"):
        assert control_id in text
    linked = [risk_id for risk_id in ("R-01", "R-08", "R-03", "R-02", "R-04") if risk_id in text]
    assert len(linked) >= 3
    assert "Do not launch" in text
