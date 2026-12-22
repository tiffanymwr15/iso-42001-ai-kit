"""Check that risks, controls, evidence, and decisions still point at each other.

    .venv\\Scripts\\python tools/validate_traceability.py

It prints each broken link and exits with an error, so GitHub stops on it.
It checks that links exist. It cannot judge whether the evidence is good.
"""

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LOG = "data/synthetic/ticketscribe_log_2027-02.json"


def _split(value):
    return [part for part in value.split(";") if part]


def problems(root=ROOT):
    """Return one plain sentence for each broken link."""
    def rows(path):
        with open(root / path, encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))

    found = []
    soa = rows("data/soa.csv")
    evidence = rows("data/evidence_register.csv")
    risks = {row["risk_id"]: row for row in rows("data/risk_register.csv")}
    actions = {row["action_id"]: row for row in rows("data/treatment_actions.csv")}

    catalog = yaml.safe_load((root / "data/annex_a_controls.yaml").read_text(encoding="utf-8"))
    counts = Counter(row["control_id"] for row in soa)
    expected = {row["id"] for row in catalog["controls"]}
    for control in sorted(expected | set(counts)):
        if control not in expected:
            found.append(f"{control} is in the SoA but is not an Annex A control.")
        elif counts[control] != 1:
            found.append(f"{control} appears {counts[control]} times in the SoA. It should appear once.")

    covered = {control for row in evidence for control in _split(row["controls"])}
    registered = {(row["location"], control) for row in evidence for control in _split(row["controls"])}
    for row in soa:
        if row["applicable"] != "Yes":
            continue
        if row["control_id"] not in covered:
            found.append(f"{row['control_id']} applies but has no entry in the evidence register.")
        elif row["evidence"] and (row["evidence"], row["control_id"]) not in registered:
            found.append(f"{row['control_id']} cites {row['evidence']}, which the evidence register does not list for it.")
    for row in evidence:
        if row["location"] and not (root / row["location"]).is_file():
            found.append(f"{row['evidence_id']} points to {row['location']}, which does not exist.")
        if not row["location"] and row["action_id"] not in actions:
            found.append(f"{row['evidence_id']} has no file and no action that will produce it.")

    for risk_id, risk in risks.items():
        if not risk["owner"].strip():
            found.append(f"{risk_id} has no owner.")
        if not risk["treatment_option"].strip() or not _split(risk["actions"]):
            found.append(f"{risk_id} has no treatment.")
        for action in _split(risk["actions"]):
            if action not in actions:
                found.append(f"{risk_id} points to {action}, which is not in the treatment plan.")

    memo = (root / "docs/00-readiness-decision.md").read_text(encoding="utf-8")
    cells = [[cell.strip() for cell in line.split("|")] for line in memo.splitlines() if re.match(r"\| T-\d\d \|", line)]
    conditions = [(row[1], row[3], row[4]) for row in cells]  # ID, risks, owner
    if not conditions:
        found.append("The readiness decision lists no conditions.")
    for condition, linked, owner in conditions:
        if condition not in actions:
            found.append(f"Condition {condition} is not in the treatment plan.")
        linked = re.findall(r"R-\d\d", linked)
        if not linked:
            found.append(f"Condition {condition} has no linked risk.")
        found += [f"Condition {condition} names {risk}, which is not in the risk register." for risk in linked if risk not in risks]
        if not owner.strip():
            found.append(f"Condition {condition} has no owner.")
    for action_id, action in actions.items():
        if action["launch_condition"] == "Yes" and action_id not in {row[0] for row in conditions}:
            found.append(f"{action_id} is a launch condition but is missing from the readiness decision.")

    events = {event["event_id"] for event in json.loads((root / LOG).read_text(encoding="utf-8"))}
    for row in rows("monitoring/findings-review-log.csv"):
        if row["event_id"] not in events:
            found.append(f"{row['finding_id']} names event {row['event_id']}, which is not in the log.")
    return found


def main():
    found = problems()
    for problem in found:
        print(f"BROKEN: {problem}")
    if found:
        sys.exit(f"{len(found)} broken link(s).")
    print("All links hold: controls, evidence, risks, launch conditions, and findings.")


if __name__ == "__main__":
    main()
