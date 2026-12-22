"""Build the dashboard page and its README picture from the CSV files in data/.

Run it again after changing the risk register, actions, SoA, or crosswalk:

    .venv\\Scripts\\python tools/build_dashboard.py

docs/dashboard.html lets a reader pick any risk. docs/images/risk-dashboard.svg
is the preview, and follows the highest scored risk.
"""

import csv
import json
import textwrap
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMAGE = ROOT / "docs" / "images" / "risk-dashboard.svg"
PAGE = ROOT / "docs" / "dashboard.html"
TEMPLATE = ROOT / "tools" / "dashboard_template.html"

WIDTH = 860
LEFT, VALUE = 32, 170
INK, MUTED, LINE, TRACK = "#1f2328", "#59636e", "#d1d9e0", "#eaeef2"
# Level or status: (background, text, bar)
COLORS = {
    "High": ("#ffebe9", "#a40e26", "#cf222e"),
    "Severe": ("#ffebe9", "#a40e26", "#cf222e"),
    "Medium": ("#fff1c2", "#6f4400", "#bf8700"),
    "Low": ("#dafbe1", "#116329", "#1a7f37"),
    "Partial": ("#fff1c2", "#6f4400", ""),
    "Implemented": ("#dafbe1", "#116329", ""),
    "Neutral": ("#eaeef2", INK, ""),
}
# Short names for the picture. The full wording is in treatment_actions.csv.
SHORT = {
    "T-01": "Filter personal data and credentials",
    "T-02": "Exclude all Acme Health tickets",
    "T-03": "Agree terms with Supplier LLM-A",
    "T-04": "Notify customers",
    "T-05": "Agree terms with Acme Health",
    "T-06": "Write a safe prompt template",
    "T-07": "Train engineers and add a checklist",
    "T-08": "Test before launch",
    "T-09": "Set log contents, retention, and access",
    "T-10": "Approve the monthly monitoring procedure",
    "T-11": "Write the incident steps",
    "T-12": "Record resources and technical detail",
    "T-13": "Set roles, concern log, and change process",
}


def _rows(name):
    with open(ROOT / "data" / f"{name}.csv", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _level(score):
    return "Low" if score <= 4 else "Medium" if score <= 9 else "High" if score <= 15 else "Severe"


def _day(value):
    day = date.fromisoformat(value)
    return f"{day.day} {day:%b %Y}"


def _text(x, y, value, size=15, color=INK, weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(value)}</text>'


def _box(x, y, width, height, color, radius=6):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{color}"/>'


def _chip(x, y, label, kind):
    """A small label. Returns the drawing and the x where the next one starts."""
    background, color, _ = COLORS[kind]
    width = round(len(label) * 7.3) + 18
    return _box(x, y - 16, width, 23, background) + _text(x + 9, y, label, 13, color), x + width + 8


def _summary(risks, actions, soa):
    """The four headline tiles: label, value, and whether it is an alert."""
    blocking = [row for row in actions if row["launch_condition"] == "Yes"]
    still_open = [row for row in blocking if row["status"] != "Closed"]
    high = [row for row in risks if int(row["current_score"]) >= 10]
    applicable = [row for row in soa if row["applicable"] == "Yes"]
    gaps = [row for row in applicable if row["gap_id"]]
    return [
        # The launch decision is a committee record, not something this script can work out.
        ("Launch decision", "Do not launch", True),
        ("High risks", f"{len(high)} of {len(risks)}", False),
        ("Launch conditions open", f"{len(still_open)} of {len(blocking)}", False),
        ("Controls with gaps", f"{len(gaps)} of {len(applicable)}", False),
    ]


def render_page():
    risks, actions, soa = _rows("risk_register"), _rows("treatment_actions"), _rows("soa")
    nist = {row["item_id"]: row["nist_ai_rmf"].replace(";", ", ") for row in _rows("crosswalk")}
    controls = {row["control_id"]: {"id": row["control_id"], "title": row["title"], "status": row["status"]} for row in soa}
    data = {
        "tiles": [{"label": label, "value": value, "alert": alert} for label, value, alert in _summary(risks, actions, soa)],
        "risks": [
            {
                "id": risk["risk_id"],
                "title": risk["title"],
                "description": risk["description"],
                "affected": risk["affected_parties"],
                "today": int(risk["current_score"]),
                "today_level": _level(int(risk["current_score"])),
                "target": int(risk["target_score"]),
                "target_level": _level(int(risk["target_score"])),
                "owner": risk["owner"],
                "impacts": risk["linked_impacts"].replace(";", ", ") or "None. This is a risk to the program.",
                "actions": [
                    {
                        "id": row["action_id"],
                        "action": row["action"],
                        "owner": row["owner"],
                        "due": _day(row["due_date"]),
                        "status": row["status"],
                        "before_launch": row["launch_condition"] == "Yes",
                    }
                    for row in actions
                    if risk["risk_id"] in row["risks"].split(";")
                ],
                "controls": [controls[control] for control in risk["controls"].split(";")],
                "nist": nist[risk["risk_id"]],
            }
            for risk in sorted(risks, key=lambda row: (-int(row["current_score"]), row["risk_id"]))
        ],
    }
    # Escaping "<" keeps text in the data from closing the script tag.
    payload = json.dumps(data, indent=1).replace("<", "\\u003c")
    return TEMPLATE.read_text(encoding="utf-8").replace("__DATA__", payload)


def render_image():
    risks, actions, soa = _rows("risk_register"), _rows("treatment_actions"), _rows("soa")
    nist = {row["item_id"]: row["nist_ai_rmf"].split(";") for row in _rows("crosswalk")}
    status = {row["control_id"]: row["status"] for row in soa}
    top = max(risks, key=lambda row: int(row["current_score"]))
    risk_id = top["risk_id"]
    chain = [row for row in actions if risk_id in row["risks"].split(";")]

    out = [
        _text(LEFT, 48, "TicketScribe readiness at a glance", 22, INK, 600),
        _text(LEFT, 72, "Fictional system, synthetic data. Drawn from the CSV files in data/.", 14, MUTED),
    ]
    for index, (label, value, alert) in enumerate(_summary(risks, actions, soa)):
        x = LEFT + index * 202
        background, color, _ = COLORS["High" if alert else "Neutral"]
        out += [_box(x, 94, 190, 72, background, 8), _text(x + 14, 119, label, 13, color if alert else MUTED), _text(x + 14, 149, value, 21, color, 600)]

    out.append(_text(LEFT, 208, f"One risk, start to finish: {risk_id} {top['title']}", 18, INK, 600))
    y = 226

    def section(label):
        out.append(f'<line x1="{LEFT}" y1="{y}" x2="{WIDTH - LEFT}" y2="{y}" stroke="{LINE}"/>')
        out.append(_text(LEFT, y + 28, label, 14, MUTED))

    section("Risk")
    for line in textwrap.wrap(top["description"], 85):
        out.append(_text(VALUE, y + 28, line))
        y += 22
    y += 20

    section("Score out of 25")
    for label, field in (("Today", "current_score"), ("Target", "target_score")):
        score = int(top[field])
        level = _level(score)
        out += [
            _text(VALUE, y + 28, label),
            _box(VALUE + 62, y + 17, 450, 13, TRACK, 3),
            _box(VALUE + 62, y + 17, score * 18, 13, COLORS[level][2], 3),
            _text(VALUE + 526, y + 28, f"{score} {level.lower()}", 15, COLORS[level][1], 600),
        ]
        y += 26
    y += 16

    for label, value in (("Owner", top["owner"]), ("From impact", top["linked_impacts"].replace(";", ", ") or "None")):
        section(label)
        out.append(_text(VALUE, y + 28, value))
        y += 42

    section("Actions")
    for row in chain:
        out.append(_text(VALUE, y + 28, f"{row['action_id']}  {SHORT[row['action_id']]}"))
        out.append(_text(VALUE + 350, y + 28, f"Due {_day(row['due_date'])}", 14, MUTED))
        before = row["launch_condition"] == "Yes"
        out.append(_chip(VALUE + 480, y + 28, "Before launch" if before else "After launch", "High" if before else "Neutral")[0])
        y += 29
    y += 13

    section("Annex A controls")
    x = VALUE
    for control in top["controls"].split(";"):
        label = f"{control} {status[control].lower()}"
        kind = status[control] if status[control] in COLORS else "Neutral"
        drawing, following = _chip(x, y + 28, label, kind)
        if following > WIDTH - LEFT:
            y += 30
            drawing, following = _chip(VALUE, y + 28, label, kind)
        out.append(drawing)
        x = following
    y += 44

    section("NIST AI RMF")
    out.append(_text(VALUE, y + 28, ", ".join(nist[risk_id])))
    height = y + 54

    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" '
        "font-family=\"-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif\">\n"
        f"<title>TicketScribe readiness dashboard, following {risk_id}</title>\n"
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="12" fill="#ffffff" stroke="{LINE}"/>\n'
    )
    return head + "\n".join(out) + "\n</svg>\n"


if __name__ == "__main__":
    IMAGE.parent.mkdir(parents=True, exist_ok=True)
    for path, content in ((IMAGE, render_image()), (PAGE, render_page())):
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"Wrote {path.relative_to(ROOT)}")
