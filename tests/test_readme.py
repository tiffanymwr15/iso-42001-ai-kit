"""The README and production notes match the data, link to real files, and do not overclaim."""

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
PAGES = [ROOT / "README.md", *(ROOT / "docs").glob("*.md"), *(ROOT / "monitoring").glob("*.md")]


def _rows(name):
    with open(ROOT / "data" / f"{name}.csv", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _readme_row(item_id):
    found = [line for line in README.splitlines() if line.startswith(f"| {item_id} |")]
    assert len(found) == 1, item_id
    return [cell.strip() for cell in found[0].strip("|").split("|")]


def test_conditions_match_the_treatment_plan():
    conditions = [row for row in _rows("treatment_actions") if row["launch_condition"] == "Yes"]
    assert re.findall(r"^\| (T-\d\d) \|", README, re.M) == [row["action_id"] for row in conditions]
    for row in conditions:
        assert _readme_row(row["action_id"])[2:] == [row["risks"].replace(";", ", "), row["owner"], row["due_date"]]


def test_gap_table_matches_the_crosswalk_and_the_register():
    owed = {row["action_id"]: row["evidence_id"] for row in _rows("evidence_register") if row["action_id"]}
    gaps = [row for row in _rows("crosswalk") if row["item_type"] == "Gap"]
    assert re.findall(r"^\| (G-\d\d) \|", README, re.M) == [row["item_id"] for row in gaps]
    for row in gaps:
        assert _readme_row(row["item_id"])[1:] == [
            row["title"], row["annex_a_controls"].replace(";", ", "), row["nist_ai_rmf"].replace(";", ", "),
            ", ".join(owed[action] for action in row["actions"].split(";") if action in owed)]


def test_monitoring_table_matches_the_sample_report():
    report = (ROOT / "monitoring" / "monthly-report-2027-02.md").read_text(encoding="utf-8")
    pattern = r"^\| .+ \| (?:Outside|Within) limit \|$"
    assert re.findall(pattern, README, re.M) == re.findall(pattern, report, re.M)


def test_every_relative_link_opens_a_file():
    for page in PAGES:
        for link in re.findall(r"\]\(([^)#]+)", page.read_text(encoding="utf-8")):
            if not link.startswith("http"):
                assert (page.parent / link).exists(), (page.name, link)


def test_nothing_claims_certification_or_live_monitoring():
    banned = r"42001[- ](?:certified|compliant)|certification-ready|audit-ready|real-time|automated (?:enforcement|compliance)|fully compliant"
    for page in PAGES:
        assert not re.findall(banned, page.read_text(encoding="utf-8"), re.I), page.name
    assert "not a certificate" in README and "Everything here is synthetic." in README
    assert "This kit does not claim to be ready for it." in (ROOT / "docs" / "PRODUCTION_NOTES.md").read_text(encoding="utf-8")
