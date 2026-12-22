"""Turn a trust-agent report into a monthly report people can read and share.

    .venv\\Scripts\\python tools/build_monthly_report.py

That rebuilds the February 2027 sample. For another trust-agent report:

    .venv\\Scripts\\python tools/build_monthly_report.py --report path/to/monthly.json --title "March 2027" --out march-2027

Add --findings, --log, and --notes to include the reviewer's decisions, the
checklist rate, and the reviewer's comments. Without --findings, every critical
and high finding is listed as not reviewed yet.

It writes a Markdown file and an HTML file. Neither one contains prompt text.
"""

import argparse
import csv
import json
import re
from html import escape
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "monitoring"
THRESHOLDS = ROOT / "data" / "monitoring_thresholds.yaml"
SAMPLE = {
    "report": FOLDER / "reports" / "2027-02-trust-agent.json",
    "findings": FOLDER / "findings-review-log.csv",
    "log": ROOT / "data" / "synthetic" / "ticketscribe_log_2027-02.json",
    "notes": FOLDER / "reviewer-notes-2027-02.md",
    "title": "February 2027",
    "out": FOLDER / "monthly-report-2027-02",
    "banner": "**This is a sample.** TicketScribe has not launched. The log is synthetic, and the decisions show what a review could look like if launch had gone ahead on time.",
}
NAMES = {
    "PII_IN_PROMPT": "Personal data in the prompt",
    "CREDENTIALS_IN_PROMPT": "Credential in the prompt",
    "CREDENTIALS_IN_OUTPUT": "Credential in the output",
    "OFF_HOURS_USAGE": "Use outside business hours",
    "BULK_DATA_EXTRACTION": "Very large response",
    "PHI_IN_PROMPT": "PHI in the prompt",
    "UNSAFE_FIX": "Unsafe suggested fix",
    "PROMPT_INJECTION": "Prompt injection attempt",
}
SEVERITIES = ["critical", "high", "medium", "low"]


def _name(policy):
    return NAMES.get(policy, policy)


def merge_findings(report, reviewed):
    """Every critical and high finding from trust-agent, joined to its review."""
    rows = [dict(row) for row in reviewed]
    waiting = {}
    for row in rows:
        waiting.setdefault((row["event_id"], row["policy_id"], row["pattern"]), []).append(row)
    for item in report["critical_findings"] + report["high_findings"]:
        key = (item["event_id"], item["policy_id"], item.get("pattern_matched", ""))
        if waiting.get(key):
            waiting[key].pop()
            continue
        rows.append(
            {
                "finding_id": "New", "event_id": item["event_id"], "source": "trust-agent", "policy_id": item["policy_id"],
                "pattern": key[2], "severity": item["severity"], "decision": "Not reviewed yet", "note": "", "action": "Review this finding.",
                "owner": "Not assigned", "due_date": "Not set", "status": "Open",
            }
        )
    return sorted(rows, key=lambda row: (SEVERITIES.index(row["severity"]), row["finding_id"] == "New", row["finding_id"]))


def measure(report, findings, has_review, log, limits):
    """Each threshold: what is measured, the limit, the result, and the outcome."""
    total = report["summary"]["total_events_analyzed"]
    confirmed = [row for row in findings if row["decision"] == "Confirmed"]

    def percent(count):
        return round(100 * count / total, 1) if total else 0

    def confirmed_events(*policies):
        return len({row["event_id"] for row in confirmed if row["policy_id"] in policies})

    credentials = confirmed_events("CREDENTIALS_IN_PROMPT", "CREDENTIALS_IN_OUTPUT")
    phi = confirmed_events("PHI_IN_PROMPT")
    personal = percent(confirmed_events("PII_IN_PROMPT"))
    off_hours = percent(report["summary"]["top_violations"].get("OFF_HOURS_USAGE", 0))
    rows = []

    def add(label, limit, result, passed):
        rows.append([label, limit, result, "Unknown" if passed is None else "Within limit" if passed else "Outside limit"])

    unreviewed = {row["policy_id"] for row in findings if row["decision"] == "Not reviewed yet"}

    def add_confirmed(label, limit_text, value, limit, unit, *policies):
        """A broken limit counts at once. A good result waits until the review is finished."""
        if value > limit:
            add(label, limit_text, f"{value:g}{unit}", False)
        elif not has_review or unreviewed & set(policies):
            add(label, limit_text, "Waiting for review", None)
        else:
            add(label, limit_text, f"{value:g}{unit}", True)

    limit = limits["confirmed_credentials_max"]
    add_confirmed("Prompts with a confirmed credential", str(limit), credentials, limit, "", "CREDENTIALS_IN_PROMPT", "CREDENTIALS_IN_OUTPUT")
    limit = limits["confirmed_phi_max"]
    add_confirmed("Prompts with confirmed PHI", str(limit), phi, limit, "", "PHI_IN_PROMPT")
    limit = limits["confirmed_personal_data_percent_max"]
    add_confirmed("Prompts with confirmed personal data", f"{limit}% or less", personal, limit, "%", "PII_IN_PROMPT")
    add("Use outside business hours", f"{limits['off_hours_percent_max']}% or less", f"{off_hours:g}%", off_hours <= limits["off_hours_percent_max"])
    if log:
        done = round(100 * sum(event["checklist_done"] for event in log) / len(log), 1)
        add("Review checklist completed", f"{limits['checklist_done_percent_min']}% or more", f"{done:g}%", done >= limits["checklist_done_percent_min"])
    else:
        add("Review checklist completed", f"{limits['checklist_done_percent_min']}% or more", "Not provided", None)
    return rows


def build(report, reviewed, log, notes, title, banner=""):
    """The report as Markdown."""
    limits = yaml.safe_load(THRESHOLDS.read_text(encoding="utf-8"))
    has_review = reviewed is not None
    if reviewed and log:
        # The findings log can span months. Keep the rows for this one.
        events = {event["event_id"] for event in log}
        reviewed = [row for row in reviewed if row["event_id"] in events]
    findings = merge_findings(report, reviewed or [])
    measures = measure(report, findings, has_review, log, limits)
    over = sum(row[3] == "Outside limit" for row in measures)
    unknown = sum(row[3] == "Unknown" for row in measures)
    summary = report["summary"]
    still_open = sum(row["status"] == "Open" for row in findings)
    unreviewed = sum(row["decision"] == "Not reviewed yet" for row in findings)

    lines = [f"# Monthly monitoring report: {title}", ""]
    if banner:
        lines += [banner, ""]
    state = f"**{over} of {len(measures)} limits were broken.**" if over else "**No limit was broken.**"
    lines += [
        f"{state} trust-agent read {summary['total_events_analyzed']} events and raised {summary['total_violations']} findings. "
        f"{still_open} items in this report are open."
        + (f" {unreviewed} have not been reviewed." if unreviewed else "")
        + (f" {unknown} limits could not be checked." if unknown else ""),
        "",
        "## Results against the limits",
        "",
        *_table(["What is measured", "Limit", "Result", "Outcome"], measures),
        "",
        "## What trust-agent found",
        "",
        *_table(["Finding type", "Count"], [[_name(key), value] for key, value in summary["top_violations"].items()]),
        "",
        "By severity: " + ", ".join(f"{count} {name}" for name, count in summary["severity_breakdown"].items() if count) + ".",
        "",
        "## Findings and decisions",
        "",
    ]
    if findings:
        lines += _table(
            ["ID", "Event", "Severity", "Finding", "Found by", "Decision", "Action", "Owner", "Due", "Status"],
            [
                [row["finding_id"], row["event_id"], row["severity"].capitalize(), f"{_name(row['policy_id'])}. {row['note']}".strip(), row["source"], row["decision"], row["action"], row["owner"], row["due_date"], row["status"]]
                for row in findings
            ],
        )
    else:
        lines.append("No critical or high findings.")
    if notes:
        lines += ["", notes.strip()]
    lines += [
        "",
        "## What this report cannot tell you",
        "",
        "- trust-agent is a batch review of a file. It runs after the prompts were sent, and it does not block or alert.",
        "- It matches patterns. It does not recognize PHI in ordinary prose, a wrong fix, or a prompt injection attempt.",
        "- It checks prompts for personal data, not outputs. Its phone pattern misses common formats.",
        "- Its saved report counts low findings but does not list them.",
        "",
        f"trust-agent produced its report at {report['generated_at']}. That is the real run time, not the month under review.",
    ]
    return "\n".join(lines) + "\n"


def _table(header, rows):
    def clean(value):
        return re.sub(r"\s+", " ", str(value)).replace("|", "\\|")

    return ["| " + " | ".join(clean(cell) for cell in row) + " |" for row in [header, ["---"] * len(header), *rows]]


STYLE = """
:root { color-scheme: light dark; --page: #f6f8fa; --card: #fff; --ink: #1f2328; --line: #d1d9e0; --head: #eaeef2; --bad: #a40e26; --good: #116329; }
@media (prefers-color-scheme: dark) { :root { --page: #0d1117; --card: #151b23; --ink: #f0f6fc; --line: #3d444d; --head: #2a313c; --bad: #ffb3ad; --good: #7ee787; } }
body { margin: 0; padding: 24px 16px; background: var(--page); color: var(--ink); font: 16px/1.5 -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; }
main { max-width: 1100px; margin: 0 auto; padding: 24px; background: var(--card); border: 1px solid var(--line); border-radius: 12px; }
h1 { margin-top: 0; font-size: 26px; } h2 { margin-top: 32px; font-size: 20px; } li { margin: 4px 0; }
.scroll { overflow-x: auto; } table { border-collapse: collapse; font-size: 14px; }
th, td { padding: 7px 10px; border: 1px solid var(--line); text-align: left; vertical-align: top; } th { background: var(--head); }
.code { white-space: nowrap; }
.bad { color: var(--bad); font-weight: 600; } .good { color: var(--good); font-weight: 600; }
@media print { body, main { padding: 0; border: 0; background: #fff; color: #000; } table { font-size: 10px; } }
"""
TONE = {"Outside limit": "bad", "Critical": "bad", "Not reviewed yet": "bad", "Within limit": "good"}


def to_html(markdown, title):
    """Render the small part of Markdown that these reports use. All text is escaped."""

    def inline(text):
        return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escape(text.replace("\\|", "|")))

    def cell_html(cell):
        # IDs and dates stay on one line.
        kind = TONE.get(cell) or ("code" if re.fullmatch(r"[\w-]*\d", cell) else "")
        return f'<td class="{kind}">{inline(cell)}</td>' if kind else f"<td>{inline(cell)}</td>"

    body = []
    for block in re.split(r"\n{2,}", markdown.strip()):
        lines = block.split("\n")
        heading = re.match(r"(#{1,3}) (.+)", lines[0])
        if heading:
            size = len(heading[1])
            body.append(f"<h{size}>{inline(heading[2])}</h{size}>")
        elif lines[0].startswith("| "):
            rows = [re.split(r"(?<!\\) \| ", line[2:-2]) for line in lines]
            head = "".join(f"<th>{inline(cell)}</th>" for cell in rows[0])
            rest = "".join(
                "<tr>" + "".join(cell_html(cell) for cell in row) + "</tr>\n"
                for row in rows[2:]
            )
            body.append(f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>\n{rest}</tbody></table></div>')
        elif re.match(r"(- |\d+\. )", lines[0]):
            tag = "ul" if lines[0].startswith("- ") else "ol"
            items = "".join(f"<li>{inline(re.sub(r'^(- |[0-9]+[.] )', '', line))}</li>\n" for line in lines)
            body.append(f"<{tag}>\n{items}</{tag}>")
        else:
            body.append(f"<p>{inline(' '.join(lines))}</p>")
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>Monthly monitoring report: {escape(title)}</title>\n<style>{STYLE}</style>\n</head>\n<body>\n<main>\n" + "\n".join(body) + "\n</main>\n</body>\n</html>\n"
    )


def _read(path):
    return Path(path).read_text(encoding="utf-8")


def load(report, findings=None, log=None, notes=None):
    reviewed = None
    if findings:
        with open(findings, encoding="utf-8", newline="") as handle:
            reviewed = list(csv.DictReader(handle))
    return json.loads(_read(report)), reviewed, json.loads(_read(log)) if log else None, _read(notes) if notes else ""


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--report", type=Path, help="JSON report from trust-agent. Leave out to rebuild the sample.")
    parser.add_argument("--findings", type=Path, help="Findings review log (CSV)")
    parser.add_argument("--log", type=Path, help="The event log, for the checklist rate")
    parser.add_argument("--notes", type=Path, help="Reviewer's notes (Markdown)")
    parser.add_argument("--title", help="Month shown in the heading")
    parser.add_argument("--out", type=Path, help="Output path without an extension")
    args = parser.parse_args()
    if args.report:
        if not (args.title and args.out):
            parser.error("--report also needs --title and --out")
        options = vars(args) | {"banner": ""}
    elif any(vars(args).values()):
        parser.error("add --report, or leave out every option to rebuild the sample")
    else:
        options = SAMPLE
    markdown = build(*load(*(options[key] for key in ("report", "findings", "log", "notes"))), options["title"], options["banner"])
    for suffix, content in ((".md", markdown), (".html", to_html(markdown, options["title"]))):
        path = Path(f"{options['out']}{suffix}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
