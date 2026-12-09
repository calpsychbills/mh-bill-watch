"""Read-only management checks for Bill Watch; Python standard library only.

Run from any directory: python3 scripts/management_audit.py [--root PATH].
Reports warnings as investigation leads; returns 2 for unreadable/invalid inputs.
No network access, credentials, writes or paid API.
"""
import argparse
import collections
import datetime
import json
from pathlib import Path


def audit(root):
    def load(path):
        with (root / path).open(encoding="utf-8") as f:
            return json.load(f)

    data = load("data.json")
    state = load("tracker/state.json")
    run = load("tracker/last_run.json")
    bills = data["bills"]
    triage = state["triage"]
    counts = collections.Counter(t.get("decision", "missing") for t in triage.values())
    pending = sorted(k for k, t in triage.items() if t.get("decision") == "pending")
    warnings = []
    ids = collections.Counter(b.get("id") for b in bills)
    official_ids = collections.Counter(b.get("leginfoId") for b in bills if b.get("leginfoId"))
    if any(k is None or n > 1 for k, n in ids.items()):
        warnings.append("Missing or duplicate application bill IDs.")
    if any(n > 1 for n in official_ids.values()):
        warnings.append("Duplicate official bill IDs.")
    missing_sources = [b.get("number") for b in bills if not any(
        "leginfo.legislature.ca.gov/" in (s.get("url") or "") for s in b.get("sources", [])
    )]
    if missing_sources:
        warnings.append("Bills missing an official LegInfo URL: " + ", ".join(map(str, missing_sources)))
    task_exists = (root / "tracker/claude_task.md").is_file()
    amendment_pending = state.get("amendments_pending", {})
    if (pending or amendment_pending) and not task_exists:
        warnings.append("Pending editorial decisions exist without a task file.")
    if run.get("candidates_pending") != len(pending):
        warnings.append("Last ingestion pending count differs from persistent triage; review timing may explain this.")
    if amendment_pending:
        warnings.append("Latest ingestion detected amendments; confirm editorial review completion separately.")
    try:
        age = (datetime.datetime.now(datetime.timezone.utc).date() -
               datetime.date.fromisoformat(run["date"])).days
        if age > 1:
            warnings.append("Last ingestion date is more than one UTC calendar day old.")
    except (KeyError, TypeError, ValueError):
        warnings.append("Invalid or missing ingestion date.")
    return {
        "mode": "read-only",
        "last_ingestion_date": run.get("date"),
        "published_updated_label": data.get("updated"),
        "measures_in_download": run.get("measures_in_file"),
        "sessions": run.get("sessions", []),
        "published_bills": len(bills),
        "tracked_fingerprints": len(state.get("tracked", {})),
        "triage_decisions": dict(counts),
        "pending_bill_ids": pending,
        "latest_amendments": run.get("amended", []),
        "pending_amendments": amendment_pending,
        "reviewed_amendments": state.get("amendments_reviewed", {}),
        "decision_history_count": len(state.get("decision_history", [])),
        "legacy_task_exists": task_exists,
        "warnings": warnings,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.root), indent=2))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(json.dumps({"error": str(exc), "mode": "read-only"}))
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
