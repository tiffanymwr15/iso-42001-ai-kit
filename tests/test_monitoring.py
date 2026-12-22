"""The synthetic log, trust-agent's report, the findings log, and the monthly report agree."""

import csv
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_monthly_report as monthly  # noqa: E402
import build_synthetic_log as synthetic  # noqa: E402

PROCEDURE = ROOT / "docs" / "13-monitoring-procedure.md"
SAMPLE = monthly.SAMPLE
REPORT, FINDINGS, LOG, NOTES = monthly.load(*(SAMPLE[key] for key in ("report", "findings", "log", "notes")))
RISKS = {row["risk_id"] for row in csv.DictReader(open(ROOT / "data" / "risk_register.csv", encoding="utf-8"))}


def _cases():
    with open(synthetic.CASES, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _outcomes(report, reviewed, log=None):
    text = monthly.build(report, reviewed, log, "", "Test")
    return text, dict(re.findall(r"^\| ((?:Prompts|Use|Review) [^|]+) \|.*\| (\w+(?: limit)?) \|$", text, re.M))


def test_log_matches_its_builder_and_the_trust_agent_format():
    assert synthetic.LOG.read_text(encoding="utf-8") == synthetic.render_log()
    assert len({event["event_id"] for event in LOG}) == len(LOG) == 100
    for event in LOG:
        assert {"event_id", "user", "user_role", "team", "timestamp", "prompt", "output", "token_count"} <= set(event)
        when = datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
        assert (when.year, when.month) == (2027, 2)


def test_log_is_obviously_synthetic():
    text = synthetic.LOG.read_text(encoding="utf-8")
    for address in re.findall(r"@([\w.-]+\w)", text):
        assert address.endswith(".example"), address
    for number in re.findall(r"\d{3}\)?[-. ]\d{3}-\d{4}", text):
        assert "555-01" in number, number


def test_trust_agent_found_what_was_planted_for_it():
    found = {item["event_id"] for item in REPORT["critical_findings"] + REPORT["high_findings"]}
    assert found == {case["event_id"] for case in _cases() if case["found_by"] == "trust-agent"}
    assert REPORT["summary"]["total_events_analyzed"] == len(LOG)
    # Counted in New York time. Without time zone data this would be 40.
    assert REPORT["summary"]["top_violations"]["OFF_HOURS_USAGE"] == len(synthetic.OFF_HOURS) == 9


def test_manual_read_finds_only_what_its_sample_covers():
    sampled = {event["event_id"] for number, event in enumerate(LOG, 1) if number % 5 == 3}
    assert len(sampled) == 20
    problems = [case for case in _cases() if case["kind"] == "problem"]
    assert {c["event_id"] for c in problems if c["found_by"] == "manual read"} == {
        row["event_id"] for row in FINDINGS if row["source"] == "manual read"
    } <= sampled
    assert not sampled & {c["event_id"] for c in problems if c["found_by"] == "nothing"}
    counts = [sum(c["found_by"] == who for c in problems) for who in ("trust-agent", "manual read", "nothing")]
    assert counts == [7, 3, 2]
    assert "holds 12 planted problems. trust-agent found 7. The manual read found 3. **Both missed 2:**" in NOTES


def test_every_critical_and_high_finding_has_a_decision_and_an_owner():
    merged = monthly.merge_findings(REPORT, FINDINGS)
    assert len(merged) == len(FINDINGS), "A trust-agent finding is missing from the findings log"
    events = {event["event_id"] for event in LOG}
    for row in FINDINGS:
        assert row["event_id"] in events
        assert row["decision"] in {"Confirmed", "False positive", "Duplicate", "Expected use"}
        assert row["owner"] and row["action"] and row["due_date"] and row["reviewer"]
        assert row["linked_risk"] in RISKS
        assert row["status"] == ("Closed" if row["closed_date"] else "Open")


def test_sample_report_matches_its_sources():
    text = monthly.build(REPORT, FINDINGS, LOG, NOTES, SAMPLE["title"], SAMPLE["banner"])
    message = "Run tools/build_monthly_report.py to rebuild the report"
    assert Path(f"{SAMPLE['out']}.md").read_text(encoding="utf-8") == text, message
    assert Path(f"{SAMPLE['out']}.html").read_text(encoding="utf-8") == monthly.to_html(text, SAMPLE["title"]), message
    assert "3 of 5 limits were broken" in text


def test_report_without_a_review_does_not_claim_a_good_result():
    text, outcomes = _outcomes(REPORT, None)
    assert text.count("Not reviewed yet") == 14
    assert outcomes["Prompts with a confirmed credential"] == "Unknown"
    assert outcomes["Prompts with confirmed PHI"] == "Unknown"


def test_half_finished_review_stays_unknown():
    harmless = [row for row in FINDINGS if row["decision"] != "Confirmed"]
    _, outcomes = _outcomes(REPORT, harmless, LOG)
    assert outcomes["Prompts with a confirmed credential"] == "Unknown"
    assert outcomes["Prompts with confirmed personal data"] == "Unknown"


def test_shared_report_has_no_prompt_text_and_escapes_markup():
    page = Path(f"{SAMPLE['out']}.html").read_text(encoding="utf-8")
    for event in LOG:
        assert event["prompt"] not in page
    for secret in ("not-a-real", "northpier", "555-0142"):
        assert secret not in page
    rows = [dict(FINDINGS[0], note="<script>x</script> a | b")]
    unsafe = monthly.to_html(monthly.build(REPORT, rows, None, "", "T"), "T")
    assert "<script>" not in unsafe
    assert "a | b" in unsafe


def test_procedure_states_the_limits_and_the_blind_spots():
    text = PROCEDURE.read_text(encoding="utf-8")
    limits = yaml.safe_load(monthly.THRESHOLDS.read_text(encoding="utf-8"))
    assert f"| {limits['confirmed_personal_data_percent_max']}% or less |" in text
    assert f"| {limits['off_hours_percent_max']}% or less |" in text
    assert f"| {limits['checklist_done_percent_min']}% or more |" in text
    for phrase in ("batch review of a file", "confabulation", "Output quality", "PHI in ordinary prose", "not ISO requirements"):
        assert phrase in text
    assert "The organization shall" not in text
