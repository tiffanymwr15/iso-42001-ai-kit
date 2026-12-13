"""The inventory is the Fabledesk / Acme Health story, and the doc matches it."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
INVENTORY_PATH = ROOT / "data" / "inventory.yaml"
DOC_PATH = ROOT / "docs" / "01-ai-system-inventory.md"
CLASSIFICATION_PATH = ROOT / "docs" / "02-eu-ai-act-classification.md"


def _inventory():
    return yaml.safe_load(INVENTORY_PATH.read_text(encoding="utf-8"))


def test_organization_and_customer():
    inventory = _inventory()
    assert inventory["fictional"] is True
    assert inventory["organization"]["name"] == "Fabledesk"
    assert inventory["organization"]["domain"] == "fabledesk.example"
    assert inventory["customer"]["name"] == "Acme Health"
    assert inventory["customer"]["relationship"] == "customer"


def test_ticketscribe_purpose_and_limits():
    system = _inventory()["system"]
    assert system["id"] == "AI-001"
    assert system["name"] == "TicketScribe"
    assert system["lifecycle_stage"] == "pre-launch readiness review"
    assert system["model"]["supplier"] == "Supplier LLM-A"
    scope = " ".join(system["out_of_scope"]).lower()
    assert "customer-facing" in scope
    assert "intake api" in scope
    assert "engineer performance" in scope
    assert "clinical" in scope
    categories = " ".join(system["data_categories"]).lower()
    assert "phi" in categories


def test_docs_name_the_same_cast():
    inventory_doc = DOC_PATH.read_text(encoding="utf-8")
    classification = CLASSIFICATION_PATH.read_text(encoding="utf-8")
    for text in (inventory_doc, classification):
        assert "Fabledesk" in text
        assert "Acme Health" in text
        assert "TicketScribe" in text
        assert "AI-001" in text
    assert "not a high-risk" in classification
    assert "Supplier LLM-A" in inventory_doc
