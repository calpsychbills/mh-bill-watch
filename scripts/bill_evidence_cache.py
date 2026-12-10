"""Weekly mechanical evidence cache. No AI, no editorial decisions, no web search.
Input: published tracker files, optionally one official Legislature bulk zip.
Output: persistent bill-keyed cache plus a compact unresolved-review queue.
"""
from __future__ import annotations
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import zipfile
from urllib.parse import urlsplit
from stakeholder_discovery import discover, stable_evidence, analysis_document

ROOT = Path(__file__).resolve().parents[1]
CACHE = "tracker/bill_evidence_cache.json"
QUEUE = "tracker/bill_evidence_queue.json"
REVIEWS = "tracker/bill_people_reviews.json"
INPUTS = ("data.json", "tracker/state.json", "tracker/last_run.json", "news.json", "news_intelligence.json")
LEGINFO = "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id="


def read(root, path, default=None):
    p = root / path
    if not p.exists() and default is not None:
        return default
    return json.loads(p.read_text(encoding="utf-8"))


def digest(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def valid_url(url):
    try:
        p = urlsplit(url)
        return p.scheme == "https" and bool(p.hostname)
    except (TypeError, ValueError):
        return False


def age_days(value, today):
    try:
        return (dt.date.fromisoformat(today) - dt.date.fromisoformat(str(value)[:10])).days
    except ValueError:
        return None


def valid_age(value, today, maximum):
    age = age_days(value, today)
    return age is not None and 0 <= age <= maximum


def load_official(zip_path, ids):
    from build_corpus import iter_records
    from capublic import read_table
    meta = json.loads(Path(str(zip_path) + ".meta.json").read_text())
    if not valid_url(meta.get("url")) or urlsplit(meta["url"]).hostname != "downloads.leginfo.legislature.ca.gov":
        raise ValueError("Unexpected bulk source")
    if not meta.get("modified"):
        raise ValueError("Missing source modification date")
    with zipfile.ZipFile(zip_path) as zf:
        records = {x["bill_id"]: x for x in iter_records(zf, only=ids, max_body=0)}
        analyses = {}
        for a in read_table(zf, "BILL_ANALYSIS_TBL"):
            if a["bill_id"] in ids:
                analyses.setdefault(a["bill_id"], []).append({
                    **{k: a[k] for k in ("analysis_id", "house", "analysis_type", "committee_name", "analysis_date", "amendment_date")},
                    **analysis_document(zf, a.get("source_doc"))
                })
    if not records:
        raise ValueError("No current tracked measures in bulk source")
    result = {}
    for lid, x in records.items():
        result[lid] = {
            "source_url": meta["url"], "source_modified": meta["modified"],
            "version": x["latest_version_id"], "authors": x["authors"],
            "current_location": x["current_location_name"],
            "hearings": x["hearings"], "analysis_committees": x["analysis_committees"],
            "analyses": sorted(analyses.get(lid, []), key=lambda a: (a.get("analysis_date") or "", a.get("analysis_id") or "")),
            "bill_url": LEGINFO + lid,
        }
    return result


def headline_key(a):
    # URL and title/publisher identity are both used, not bill number alone.
    return re.sub(r"\W+", " ", (str(a.get("title", "")) + " " + str(a.get("source", ""))).casefold()).strip()


def build(root, today, commit, official=None, official_error=None, search_stakeholders=False):
    inputs = {p: read(root, p) for p in INPUTS}
    data, state, run, news, reviewed = [inputs[p] for p in INPUTS]
    old = read(root, CACHE, {"schema": 1, "bills": {}})
    ledger = read(root, REVIEWS, {"schema": 1, "bills": {}})
    if old.get("schema") != 1 or ledger.get("schema") != 1:
        raise ValueError("Unsupported cache or review-ledger schema")
    bills = data["bills"]
    ids = [b.get("leginfoId") for b in bills]
    local = [b.get("id") for b in bills]
    if not bills or len(set(ids)) != len(ids) or len(set(local)) != len(local) or any(not isinstance(i, str) or not re.fullmatch(r"\d{9}[A-Z]+\d+", i) for i in ids) or any(not i for i in local):
        raise ValueError("Missing or duplicate bill identity; refusing refresh")
    old_bills = old["bills"]
    discovery = discover(bills, state.get("tracked", {}), {k:v.get("stakeholder_discovery", {}) for k,v in old_bills.items()}, today, enabled=search_stakeholders)
    result = dict(old_bills)  # retain inactive/session history
    for lid in result:
        if lid not in ids:
            result[lid] = {**result[lid], "active": False}
    warnings = []
    if official_error:
        warnings.append("Official bulk refresh unavailable: " + str(official_error)[:300])
    if not valid_age(run.get("date"), today, 2):
        warnings.append("Official ingestion date missing, future or older than two days")
    if not valid_age(news.get("updated"), today, 2):
        warnings.append("News collection date missing, future or older than two days")
    prior_local = {v.get("bill_id"): lid for lid, v in old_bills.items() if v.get("active")}
    queue = []
    for b in bills:
        lid = b["leginfoId"]
        prev = old_bills.get(lid, {})
        version = state.get("tracked", {}).get(lid, {}).get("version")
        pending = lid in state.get("amendments_pending", {})
        facts = {k: b.get(k) for k in ("number", "title", "author", "session", "status", "stage", "topics", "nextStep")}
        snap = (official or {}).get(lid)
        previous_official = prev.get("official")
        # Never replace a newer retained snapshot with an older download.
        if snap and previous_official and str(snap.get("source_modified") or "") < str(previous_official.get("source_modified") or ""):
            snap = None
        last_official = snap or previous_official
        official_current = bool(snap and snap.get("version") and snap["version"] == version and valid_age(snap.get("source_modified"), today, 2))
        if not snap and last_official:
            official_current = False
        # Source dates reflect the underlying record, never the cache-build date.
        linked = [a for a in reviewed["articles"] if lid in a.get("billIds", []) and a.get("verification") == "reviewed" and valid_url(a.get("url"))]
        reviewed_by_url = {a["url"]: a for a in prev.get("reviewed_articles", [])}
        reviewed_by_url.update({a["url"]: a for a in linked})
        linked = sorted(reviewed_by_url.values(), key=lambda a: (a.get("date") or "", a["url"]))
        headlines = {headline_key(a): a for a in prev.get("headlines", [])}
        # A reused app ID cannot inherit a different session's automated headlines.
        reused = prior_local.get(b["id"]) not in (None, lid)
        log = news.get("log", {}).get(b["id"])
        news_usable = not reused and valid_age(news.get("updated"), today, 2)
        if news_usable:
            for a in news.get("bills", {}).get(b["id"], []):
                if not a.get("title") or not valid_url(a.get("url")):
                    continue
                key = headline_key(a)
                if key not in headlines:
                    headlines[key] = {**a, "first_seen": news["updated"], "verification": "headline_candidate"}
        # Preserve older leads for 90 days; verified evidence is retained separately.
        leads = sorted([a for a in headlines.values() if valid_age(a.get("first_seen"), today, 90)], key=lambda a: (a.get("date") or "", a["url"]), reverse=True)[:100]
        claims = {"supporters": b.get("supporters", []), "opponents": b.get("opponents", []), "sources": b.get("sources", []),
                  "bill_updated_at": b.get("updatedAt"), "qualification": "Published tracker claims; not reverified by cache"}
        claim_history = list(prev.get("published_claim_history", []))
        if not claim_history or claim_history[-1]["claims"] != claims:
            claim_history.append({"observed_on": today, "version_observed": version, "claims": claims})
        evidence = {"version": version, "facts": facts, "official": last_official,
                    "published_claims": claims, "headline_keys": sorted(headline_key(a) for a in leads),
                    "reviewed_articles": linked, "stakeholder_lead_keys": stable_evidence(discovery[lid])}
        # Exclude source download timestamps so unchanged facts don't create false churn.
        stable_official = {k: v for k, v in (last_official or {}).items() if k not in ("source_modified", "source_url")}
        fingerprint = digest({**evidence, "official": stable_official})
        review = ledger.get("bills", {}).get(lid, {})
        review_sources = review.get("sources", [])
        reviewed_current = bool(version and review.get("version") == version and review.get("evidence_fingerprint") == fingerprint
                                and valid_age(review.get("reviewed_on"), today, 30) and isinstance(review_sources, list)
                                and review_sources and all(valid_url(u) for u in review_sources))
        reasons = []
        if pending:
            reasons.append("pending_amendment")
        if not version:
            reasons.append("missing_tracker_version")
        if not official_current:
            reasons.append("official_snapshot_missing_stale_or_version_mismatch")
        if reused:
            reasons.append("reused_local_id_news_withheld")
        if not news_usable or not log or log.get("failed") or not log.get("searches"):
            reasons.append("news_collection_incomplete")
        if not reviewed_current:
            if not review:
                reasons.append("never_people_reviewed")
            elif review.get("version") != version:
                reasons.append("review_version_changed")
            elif review.get("evidence_fingerprint") != fingerprint:
                reasons.append("review_evidence_changed")
            else:
                reasons.append("review_due_or_invalid")
        changed = [k for k in ("version", "facts", "headline_keys", "published_claims", "reviewed_articles", "stakeholder_lead_keys") if prev.get("evidence", {}).get(k) != evidence[k]]
        if (prev.get("evidence_fingerprint") != fingerprint and not changed):
            changed.append("official_metadata")
        result[lid] = {"active": True, "bill_id": b["id"], "session": b["session"], "bill_url": LEGINFO + lid,
                       "version": version, "evidence_fingerprint": fingerprint, "evidence": evidence,
                       "official": last_official, "official_current_at_build": official_current,
                       "headlines": leads, "reviewed_articles": linked, "published_claim_history": claim_history[-24:],
                       "news_scan": {"updated": news.get("updated"), "usable": news_usable, "log": log},
                       "people_review": {"reviewed_on": review.get("reviewed_on"), "current_at_build": reviewed_current,
                                         "editor_record": review or None},
                       "review_reasons": reasons, "stakeholder_discovery": discovery[lid]}
        if reasons:
            queue.append({"leginfoId": lid, "number": b["number"], "title": b["title"], "version": version,
                          "evidence_fingerprint": fingerprint, "reasons": reasons, "changed_fields": changed,
                          "headline_count": len(leads), "stakeholder_lead_count": len(discovery[lid]["leads"]), "stakeholder_scans": discovery[lid]["scans"], "analysis_count": len((last_official or {}).get("analyses", [])),
                          "bill_url": LEGINFO + lid})
    queue.sort(key=lambda x: (0 if "pending_amendment" in x["reasons"] else 1 if x["changed_fields"] and "never_people_reviewed" not in x["reasons"] else 2 if x["analysis_count"] or x["headline_count"] else 3, x["leginfoId"]))
    authors = {}
    for lid in ids:
        x = result[lid]
        names = [{"name": x["evidence"]["facts"]["author"], "role": "published_lead_author"}]
        if x["official_current_at_build"]:
            names = x["official"]["authors"] or names
        for a in names:
            if a.get("name"):
                authors.setdefault(a["name"], []).append({"leginfoId": lid, "role": a.get("role"), "house": a.get("house")})
    discovery_stats = {"attempted_today": sum(x.get("last_attempt") == today for x in discovery.values()), "leads": sum(len(x["leads"]) for x in discovery.values()), "failed_scans": sum(s.get("status") == "failed" for x in discovery.values() for s in x["scans"].values())}
    if discovery_stats["failed_scans"]:
        warnings.append("Stakeholder search failures remain in the discovery records; prior leads retained")
    meta = {"schema": 1, "stakeholder_discovery_stats": discovery_stats, "as_of": today, "source_commit": commit,
            "input_hashes": {p: digest(v) for p, v in inputs.items()},
            "review_ledger_hash": digest(ledger), "bill_data_updated": data.get("updated"),
            "ingestion_date": run.get("date"), "news_updated": news.get("updated"), "reviewed_news_updated": reviewed.get("updated"),
            "warnings": warnings, "active_count": len(ids), "retained_inactive_count": len(result)-len(ids),
            "official_current_count": sum(result[i]["official_current_at_build"] for i in ids),
            "review_due_count": len(queue), "qualification": "Mechanical evidence index; not new verified stakeholder positions."}
    cache = {**meta, "bills": result, "author_index": authors}
    return cache, {**meta, "queue": queue}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--today", required=True)
    p.add_argument("--commit", required=True)
    p.add_argument("--official-zip", type=Path)
    p.add_argument("--search-stakeholders", action="store_true")
    p.add_argument("--output-dir", type=Path, required=True)
    a = p.parse_args()
    dt.date.fromisoformat(a.today)
    official, error = None, None
    if a.official_zip and a.official_zip.exists():
        try:
            ids = {b["leginfoId"] for b in read(a.root, "data.json")["bills"]}
            official = load_official(a.official_zip, ids)
        except Exception as exc:
            error = str(exc)
    else:
        error = "No official bulk file supplied"
    cache, queue = build(a.root, a.today, a.commit, official, error, search_stakeholders=a.search_stakeholders)
    a.output_dir.mkdir(parents=True, exist_ok=True)
    for name, obj in ((CACHE, cache), (QUEUE, queue)):
        (a.output_dir / Path(name).name).write_text(json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in queue.items() if k != "queue"}, ensure_ascii=False))
    print("BILL_EVIDENCE_QUEUE=" + json.dumps(queue, ensure_ascii=False, separators=(",", ":")))
    if queue["warnings"]:
        for warning in queue["warnings"]:
            print("Warning: " + warning)


if __name__ == "__main__":
    main()
