"""Validate source-reviewed news without external dependencies."""
import datetime as dt
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

CATEGORIES = set("care access regulation technology crisis social forensic emerging stakeholder research professional".split())

def valid_date(s):
    try:
        return isinstance(s, str) and dt.date.fromisoformat(s).isoformat() == s
    except ValueError:
        return False

def validate(data):
    errors = []
    if not isinstance(data, dict) or not isinstance(data.get("articles"), list):
        return ["Expected an articles array"]
    if data.get("updated") is not None and not valid_date(data["updated"]):
        errors.append("Invalid updated date")
    seen_urls, seen_titles = set(), set()
    for i, a in enumerate(data["articles"]):
        p = f"article {i+1}: "
        if not isinstance(a, dict):
            errors.append(p + "not an object")
            continue
        for k in ("title", "source", "url", "summary"):
            if not isinstance(a.get(k), str) or not a[k].strip():
                errors.append(p + "missing " + k)
        url = a.get("url")
        if isinstance(url, str):
            u = urlsplit(url)
            if u.scheme != "https" or not u.hostname or u.hostname == "news.google.com":
                errors.append(p + "expected original publisher HTTPS URL")
            key = u._replace(fragment="").geturl()
            if key in seen_urls:
                errors.append(p + "duplicate URL")
            seen_urls.add(key)
        title = re.sub(r"\W+", " ", str(a.get("title", "")).casefold()).strip()
        if title in seen_titles:
            errors.append(p + "duplicate title")
        seen_titles.add(title)
        if "date" not in a or (a["date"] is not None and not valid_date(a["date"])):
            errors.append(p + "invalid publication date")
        if not valid_date(a.get("verifiedAt")) or a.get("verification") != "reviewed":
            errors.append(p + "missing review provenance")
        elif valid_date(a.get("date")) and a["date"] > a["verifiedAt"]:
            errors.append(p + "publication date after verification")
        if a.get("kind") not in ("direct", "context", "emerging") or a.get("category") not in CATEGORIES or a.get("relevance") not in ("High", "Medium", "Low"):
            errors.append(p + "invalid coverage classification")
        ids = a.get("billIds")
        if not isinstance(ids, list) or any(not isinstance(x, str) or not re.fullmatch(r"\d{8}[0-9](AB|SB)\d+", x) for x in ids):
            errors.append(p + "invalid official bill IDs")
        elif a.get("kind") == "direct" and not ids:
            errors.append(p + "direct coverage requires official bill ID")
    if data["articles"] and not valid_date(data.get("updated")):
        errors.append("Nonempty feed must have updated date")
    return errors

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "news_intelligence.json").read_text(encoding="utf-8"))
    errors = validate(data)
    print("\n".join(errors) if errors else "Reviewed news schema valid")
    raise SystemExit(bool(errors))
