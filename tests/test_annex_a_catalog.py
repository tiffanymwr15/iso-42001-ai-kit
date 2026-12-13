"""The Annex A catalog matches the 38 control IDs in ISO/IEC 42001:2023 Table A.1.

Short titles only. The test also refuses control-statement wording, so a later
edit cannot paste the standard's text into the catalog.
"""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "data" / "annex_a_controls.yaml"

# IDs and short titles checked against a licensed copy on 13 December 2026.
EXPECTED = {
    "A.2.2": "AI policy",
    "A.2.3": "Alignment with other organizational policies",
    "A.2.4": "Review of the AI policy",
    "A.3.2": "AI roles and responsibilities",
    "A.3.3": "Reporting of concerns",
    "A.4.2": "Resource documentation",
    "A.4.3": "Data resources",
    "A.4.4": "Tooling resources",
    "A.4.5": "System and computing resources",
    "A.4.6": "Human resources",
    "A.5.2": "AI system impact assessment process",
    "A.5.3": "Documentation of AI system impact assessments",
    "A.5.4": "Assessing AI system impact on individuals or groups of individuals",
    "A.5.5": "Assessing societal impacts of AI systems",
    "A.6.1.2": "Objectives for responsible development of AI system",
    "A.6.1.3": "Processes for responsible AI system design and development",
    "A.6.2.2": "AI system requirements and specification",
    "A.6.2.3": "Documentation of AI system design and development",
    "A.6.2.4": "AI system verification and validation",
    "A.6.2.5": "AI system deployment",
    "A.6.2.6": "AI system operation and monitoring",
    "A.6.2.7": "AI system technical documentation",
    "A.6.2.8": "AI system recording of event logs",
    "A.7.2": "Data for development and enhancement of AI system",
    "A.7.3": "Acquisition of data",
    "A.7.4": "Quality of data for AI systems",
    "A.7.5": "Data provenance",
    "A.7.6": "Data preparation",
    "A.8.2": "System documentation and information for users",
    "A.8.3": "External reporting",
    "A.8.4": "Communication of incidents",
    "A.8.5": "Information for interested parties",
    "A.9.2": "Processes for responsible use of AI systems",
    "A.9.3": "Objectives for responsible use of AI system",
    "A.9.4": "Intended use of the AI system",
    "A.10.2": "Allocating responsibilities",
    "A.10.3": "Suppliers",
    "A.10.4": "Customers",
}


def _controls():
    catalog = yaml.safe_load(CATALOG_PATH.read_text(encoding="utf-8"))
    return catalog["controls"]


def test_catalog_has_each_annex_a_control_once():
    controls = _controls()
    ids = [row["id"] for row in controls]
    assert len(ids) == 38
    assert len(set(ids)) == 38
    assert set(ids) == set(EXPECTED)


def test_short_titles_match_the_licensed_copy():
    controls = _controls()
    for row in controls:
        assert row["title"] == EXPECTED[row["id"]]
        assert row["area"]
        assert row["area_title"]


def test_catalog_does_not_store_control_statements():
    text = CATALOG_PATH.read_text(encoding="utf-8").lower()
    assert "shall" not in text
    for row in _controls():
        assert set(row) == {"id", "area", "area_title", "title"}
