"""The dashboard page and its README picture are current with the data."""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_dashboard  # noqa: E402


def test_dashboard_files_match_the_data():
    image = build_dashboard.IMAGE.read_text(encoding="utf-8")
    page = build_dashboard.PAGE.read_text(encoding="utf-8")
    ET.fromstring(image)
    message = "Run tools/build_dashboard.py to rebuild the dashboard"
    assert image == build_dashboard.render_image(), message
    assert page == build_dashboard.render_page(), message


def test_page_carries_every_risk_and_loads_nothing_from_the_internet():
    page = build_dashboard.PAGE.read_text(encoding="utf-8")
    payload = re.search(r'type="application/json">(.*?)</script>', page, re.S).group(1)
    risks = json.loads(payload)["risks"]
    assert len(risks) == 8
    assert all(risk["actions"] and risk["controls"] and risk["nist"] for risk in risks)
    assert "http" not in page


def test_page_data_cannot_close_the_script_tag(monkeypatch):
    original = build_dashboard._rows

    def with_markup(name):
        rows = original(name)
        if name == "risk_register":
            rows[0]["description"] = "</script><b>text"
        return rows

    monkeypatch.setattr(build_dashboard, "_rows", with_markup)
    payload = re.search(r'type="application/json">(.*?)</script>', build_dashboard.render_page(), re.S).group(1)
    assert "</script><b>text" in [risk["description"] for risk in json.loads(payload)["risks"]]


def test_readme_links_the_dashboard():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "](docs/images/risk-dashboard.svg)](docs/dashboard.html)" in readme
