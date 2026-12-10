"""Read-only policy research review queue; no API keys or network required."""
import argparse
import json
from datetime import date, timedelta, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
INTERVAL = {"daily": 1, "weekly": 7, "monthly": 30, "quarterly": 90}

def review_queue(registry, today):
    rows = []
    for s in registry["sources"]:
        last = s.get("checked_on")
        scope = s.get("verification_scope", "")
        pending = s["status"] != "source-checked" or not last
        directory = scope.startswith("directory-confirmed")
        unknown = not scope or scope.startswith("Earlier source check")
        due = date.fromisoformat(last) + timedelta(days=INTERVAL[s["cadence"]]) if last else today
        if pending or directory or unknown or due <= today:
            reason = "candidate" if pending else "directory destination follow-up" if directory else "record verification scope" if unknown else "review interval reached"
            rows.append({"name": s["name"], "url": s["url"], "category": s["category"], "cadence": s["cadence"], "reason": reason, "due": due.isoformat(), "checked_on": last})
    rows.sort(key=lambda x: (INTERVAL[x["cadence"]], x["due"], x["name"].casefold()))
    return rows

def report(registry, today):
    queue = review_queue(registry, today)
    scheduled = []
    for item in registry.get("implementation", []):
        for m in item["milestones"]:
            if m["kind"].startswith("Scheduled"):
                days = (date.fromisoformat(m["date"]) - today).days
                if days <= 90:
                    scheduled.append({"program": item["title"], "date": m["date"], "days_from_today": days, "url": m["url"], "note": "Recheck agency source; no completion inferred."})
    return {"as_of": today.isoformat(), "mode": "read-only review planning; not link or publication verification", "source_count": len(registry["sources"]), "queue_count": len(queue), "queue": queue, "implementation_deadline_checks": sorted(scheduled, key=lambda x:x["date"])}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--as-of", type=date.fromisoformat, default=datetime.now(ZoneInfo("America/Los_Angeles")).date())
    args = parser.parse_args()
    data = json.loads((ROOT / "policy_sources.json").read_text())
    print(json.dumps(report(data, args.as_of), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
