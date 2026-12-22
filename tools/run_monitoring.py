"""Run trust-agent on the synthetic log, at the commit this kit is pinned to.

    git clone https://github.com/tiffanymwr15/trust-agent.git ../trust-agent
    git -C ../trust-agent checkout 8e99c57
    .venv\\Scripts\\python tools/run_monitoring.py ../trust-agent

Add --check to compare a fresh run with the saved report and change nothing.
trust-agent is not modified. It writes its own copy under its reports/ folder.
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

ROOT = Path(__file__).resolve().parents[1]
PINNED = "8e99c5723eed09e82274e8f7b723f1f76737e2e2"
LOG = ROOT / "data" / "synthetic" / "ticketscribe_log_2027-02.json"
REPORT = ROOT / "monitoring" / "reports" / "2027-02-trust-agent.json"


def _git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True, check=True).stdout.strip()


def run(trust_agent):
    commit = _git(trust_agent, "rev-parse", "HEAD")
    if commit != PINNED:
        sys.exit(f"trust-agent is at {commit[:7]}. This kit is pinned to {PINNED[:7]}.")
    if _git(trust_agent, "status", "--porcelain"):
        sys.exit("trust-agent has local changes, so the result would not be reproducible.")
    try:
        ZoneInfo("America/New_York")
    except ZoneInfoNotFoundError:
        # Without this data trust-agent falls back to UTC and miscounts off-hours use.
        sys.exit("Time zone data is missing. Run: python -m pip install -r requirements.txt")
    result = subprocess.run(
        [sys.executable, "run_batch.py", str(LOG), "--report-type", "monthly"],
        cwd=trust_agent, capture_output=True, text=True, check=True,
    )
    saved = result.stdout.rsplit("Saved: ", 1)[1].strip()
    return json.loads((Path(trust_agent) / saved).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("trust_agent", type=Path, help="Folder holding a trust-agent checkout")
    parser.add_argument("--check", action="store_true", help="Compare with the saved report and write nothing")
    args = parser.parse_args()
    report = run(args.trust_agent.resolve())
    if args.check:
        saved = json.loads(REPORT.read_text(encoding="utf-8"))
        for item in (report, saved):
            item.pop("generated_at")
        if report != saved:
            sys.exit("The fresh report differs from the saved one.")
        print("The fresh report matches the saved one.")
        return
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report["summary"], indent=2))
    print(f"Wrote {REPORT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
