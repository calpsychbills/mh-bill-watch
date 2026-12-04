"""Read California Legislature "pubinfo" bulk data (downloads.leginfo.legislature.ca.gov).

The zip files hold tab-delimited .dat tables (fields optionally enclosed in backticks,
NULL for missing values) plus .lob files that hold large text columns (bill XML).
Column order follows capublic.sql from pubinfo_load.zip.
"""
from __future__ import annotations

import csv
import io
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict

csv.field_size_limit(sys.maxsize)

COLUMNS = {
    "BILL_TBL": ["bill_id", "session_year", "session_num", "measure_type", "measure_num",
                 "measure_state", "chapter_year", "chapter_type", "chapter_session_num",
                 "chapter_num", "latest_bill_version_id", "active_flg", "trans_uid",
                 "trans_update", "current_location", "current_secondary_loc",
                 "current_house", "current_status", "days_31st_in_print"],
    "BILL_VERSION_TBL": ["bill_version_id", "bill_id", "version_num", "bill_version_action_date",
                         "bill_version_action", "request_num", "subject", "vote_required",
                         "appropriation", "fiscal_committee", "local_program",
                         "substantive_changes", "urgency", "taxlevy", "bill_xml",
                         "active_flg", "trans_uid", "trans_update"],
    "BILL_HISTORY_TBL": ["bill_id", "bill_history_id", "action_date", "action", "trans_uid",
                         "trans_update_dt", "action_sequence", "action_code", "action_status",
                         "primary_location", "secondary_location", "ternary_location",
                         "end_status"],
    "COMMITTEE_HEARING_TBL": ["bill_id", "committee_type", "committee_nr", "hearing_date",
                              "location_code", "trans_uid", "trans_update_date"],
    "LOCATION_CODE_TBL": ["session_year", "location_code", "location_type",
                          "consent_calendar_code", "description", "long_description",
                          "active_flg", "trans_uid", "trans_update", "inactive_file_flg"],
    "BILL_ANALYSIS_TBL": ["analysis_id", "bill_id", "house", "analysis_type", "committee_code",
                          "committee_name", "amendment_author", "analysis_date",
                          "amendment_date", "page_num", "source_doc", "released_floor",
                          "active_flg", "trans_uid", "trans_update"],
    "VETO_MESSAGE_TBL": ["bill_id", "veto_date", "message", "trans_uid", "trans_update"],
}


def read_table(zf: zipfile.ZipFile, name: str):
    """Yield dict rows for table NAME (e.g. "BILL_TBL"); empty if not in this zip."""
    member = f"{name}.dat"
    if member not in zf.namelist():
        return
    cols = COLUMNS[name]
    with zf.open(member) as raw:
        text = io.TextIOWrapper(raw, encoding="utf-8", errors="replace", newline="")
        reader = csv.reader(text, delimiter="\t", quotechar="`", doublequote=False,
                            strict=False)
        for rec in reader:
            if not rec:
                continue
            row = {}
            for i, c in enumerate(cols):
                v = rec[i] if i < len(rec) else None
                row[c] = None if v in (None, "NULL") else v
            yield row


def read_lob(zf: zipfile.ZipFile, ref: str | None) -> str:
    if not ref:
        return ""
    try:
        with zf.open(ref) as f:
            return f.read().decode("utf-8", errors="replace")
    except KeyError:
        return ""


NS = {"caml": "http://lc.ca.gov/legalservices/schemas/caml.1#"}


def _text(el) -> str:
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""


def parse_bill_xml(xml: str) -> dict:
    """Pull title, digest, body text and authors from a bill version's CAML XML."""
    out = {"title": "", "digest": "", "body": "", "subject": "", "authors": []}
    if not xml:
        return out
    try:
        root = ET.fromstring(xml.encode("utf-8"))
    except ET.ParseError:
        plain = re.sub(r"<[^>]+>", " ", xml)
        out["body"] = re.sub(r"\s+", " ", plain)
        return out
    desc = root.find("caml:Description", NS)
    if desc is not None:
        out["title"] = _text(desc.find("caml:Title", NS))
        out["digest"] = _text(desc.find("caml:DigestText", NS))
        out["subject"] = _text(desc.find("caml:GeneralSubject", NS))
        for leg in desc.findall("caml:Authors/caml:Legislator", NS):
            out["authors"].append({
                "role": _text(leg.find("caml:Contribution", NS)),
                "house": _text(leg.find("caml:House", NS)),
                "name": _text(leg.find("caml:Name", NS)),
            })
    parts = []
    for child in root:
        if child.tag.endswith("Description"):
            continue
        parts.append(_text(child))
    out["body"] = " ".join(p for p in parts if p)
    return out


CODE_NAMES = [
    "Business and Professions", "Civil", "Civil Procedure", "Corporations", "Education",
    "Elections", "Evidence", "Family", "Financial", "Fish and Game", "Food and Agricultural",
    "Government", "Harbors and Navigation", "Health and Safety", "Insurance", "Labor",
    "Military and Veterans", "Penal", "Probate", "Public Contract", "Public Resources",
    "Public Utilities", "Revenue and Taxation", "Streets and Highways",
    "Unemployment Insurance", "Vehicle", "Water", "Welfare and Institutions",
]
_CODE_RE = re.compile(r"(" + "|".join(re.escape(c) for c in sorted(CODE_NAMES, key=len, reverse=True)) + r") Code")
_SEC_RE = re.compile(r"\b(\d{1,5}(?:\.\d+)*)(?:\s*\([a-z0-9]+\))*")


def code_sections(title: str) -> list[str]:
    """Return ["BPC 2914", "HSC 1374.72", ...] for sections named in a bill's title clause.

    Titles read like: "An act to amend Sections 2914 and 2915 of, and to add Section
    2915.5 to, the Business and Professions Code, and to amend Section 14132 of the
    Welfare and Institutions Code, relating to ...". Section numbers belong to the
    next code named after them.
    """
    abbrev = {
        "Business and Professions": "BPC", "Civil": "CIV", "Civil Procedure": "CCP",
        "Education": "EDC", "Evidence": "EVID", "Family": "FAM", "Government": "GOV",
        "Health and Safety": "HSC", "Insurance": "INS", "Labor": "LAB",
        "Military and Veterans": "MVC", "Penal": "PEN", "Probate": "PROB",
        "Welfare and Institutions": "WIC", "Vehicle": "VEH", "Corporations": "CORP",
        "Public Utilities": "PUC", "Revenue and Taxation": "RTC",
        "Unemployment Insurance": "UIC",
    }
    out = []
    pos = 0
    t = re.split(r"\brelating to\b|\bmaking an appropriation\b", title or "")[0]
    tok = re.compile(r"(Sections?|Chapters?|Articles?|Parts?|Divisions?|Titles?)\b|(\d{1,5}(?:\.\d+)*)")
    for m in _CODE_RE.finditer(t):
        chunk = t[pos:m.start()]
        pos = m.end()
        code = abbrev.get(m.group(1), m.group(1).upper()[:6])
        kind = "Section"
        for tm in tok.finditer(chunk):
            if tm.group(1):
                kind = tm.group(1).rstrip("s") if tm.group(1) != "Sections" else "Section"
                if kind == "Section":
                    kind = "Section"
                continue
            n = tm.group(2)
            tag = f"{code} {n}" if kind == "Section" else f"{code} {kind} {n}"
            if tag not in out:
                out.append(tag)
    return out


def measure_label(measure_type: str, num) -> str:
    return f"{measure_type} {int(num)}"


def history_by_bill(zf):
    hist = defaultdict(list)
    for r in read_table(zf, "BILL_HISTORY_TBL"):
        hist[r["bill_id"]].append(r)
    for rows in hist.values():
        rows.sort(key=lambda r: (r["action_date"] or "", int(r["action_sequence"] or 0),
                                 r["bill_history_id"] or ""))
    return hist
