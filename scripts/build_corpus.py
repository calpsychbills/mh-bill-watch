"""Turn a pubinfo zip into one JSON record per bill (gzip JSONL).

Usage: python3 build_corpus.py PUBINFO.zip OUT.jsonl.gz [--all-versions] [--max-body N]

Each record: bill_id, measure ("SB 903"), session_year, session_num, measure_state,
status/location fields, chapter, subject, title, digest, body (truncated), sections,
authors, history [[date, action]], hearings, analysis_committees, vetoed, versions
(subject + sections of every version, so gut-and-amends are visible).
"""
import argparse
import gzip
import json
import zipfile
from collections import defaultdict

from capublic import (code_sections, history_by_bill, measure_label, parse_bill_xml,
                      read_lob, read_table)


def iter_records(zf, all_versions=False, max_body=200_000, only=None):
    """Yield one corpus record per bill in an open pubinfo ZipFile.

    only: optional set of bill_ids to restrict to (skips XML parsing for the rest).
    """
    bills = {r["bill_id"]: r for r in read_table(zf, "BILL_TBL")}
    versions = defaultdict(list)
    for v in read_table(zf, "BILL_VERSION_TBL"):
        versions[v["bill_id"]].append(v)
    hist = history_by_bill(zf)
    hearings = defaultdict(list)
    for h in read_table(zf, "COMMITTEE_HEARING_TBL"):
        hearings[h["bill_id"]].append([(h["hearing_date"] or "")[:10], h["location_code"]])
    loc = {}
    for r in read_table(zf, "LOCATION_CODE_TBL"):
        loc[r["location_code"]] = r["description"] or r["long_description"]
    analyses = defaultdict(set)
    for a in read_table(zf, "BILL_ANALYSIS_TBL"):
        if a["committee_name"]:
            analyses[a["bill_id"]].add(a["committee_name"])
    vetoed = {r["bill_id"] for r in read_table(zf, "VETO_MESSAGE_TBL")}

    for bid, b in bills.items():
        if only is not None and bid not in only:
            continue
        vs = sorted(versions.get(bid, []), key=lambda v: (v["bill_version_action_date"] or "", -int(v["version_num"] or 0)))
        latest = next((v for v in vs if v["bill_version_id"] == b["latest_bill_version_id"]),
                      vs[-1] if vs else None)
        parsed = parse_bill_xml(read_lob(zf, latest["bill_xml"])) if latest else parse_bill_xml("")
        vrecs = []
        for v in vs:
            rec = {"id": v["bill_version_id"], "date": (v["bill_version_action_date"] or "")[:10],
                   "action": v["bill_version_action"], "subject": v["subject"]}
            if all_versions and v is not latest:
                p = parse_bill_xml(read_lob(zf, v["bill_xml"]))
                rec["sections"] = code_sections(p["title"])
                rec["digest"] = p["digest"][:4000]
            vrecs.append(rec)
        h = hist.get(bid, [])
        yield {
            "bill_id": bid,
            "measure": measure_label(b["measure_type"], b["measure_num"]),
            "measure_type": b["measure_type"],
            "session_year": b["session_year"],
            "session_num": b["session_num"],
            "measure_state": b["measure_state"],
            "current_status": b["current_status"],
            "current_location": b["current_location"],
            "current_location_name": loc.get(b["current_location"]) if b["current_location"] else None,
            "current_secondary_loc": b["current_secondary_loc"],
            "current_house": b["current_house"],
            "chapter": f"{b['chapter_year']} ch. {b['chapter_num']}" if b["chapter_num"] else None,
            "latest_version_id": b["latest_bill_version_id"],
            "subject": (latest or {}).get("subject") or parsed["subject"],
            "title": parsed["title"],
            "digest": parsed["digest"],
            "body": parsed["body"][:max_body],
            "sections": code_sections(parsed["title"]),
            "authors": parsed["authors"],
            "history": [[(r["action_date"] or "")[:10], r["action"]] for r in h],
            "hearings": [[d, c, loc.get(c)] for d, c in sorted(hearings.get(bid, []))],
            "analysis_committees": sorted(analyses.get(bid, [])),
            "vetoed": bid in vetoed,
            "versions": vrecs,
        }


def build(zip_path, out_path, all_versions=False, max_body=200_000):
    zf = zipfile.ZipFile(zip_path)
    n = 0
    with gzip.open(out_path, "wt", encoding="utf-8") as out:
        for rec in iter_records(zf, all_versions, max_body):
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            n += 1
    return n


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("zip")
    ap.add_argument("out")
    ap.add_argument("--all-versions", action="store_true")
    ap.add_argument("--max-body", type=int, default=200_000)
    a = ap.parse_args()
    print(build(a.zip, a.out, a.all_versions, a.max_body), "bills")
