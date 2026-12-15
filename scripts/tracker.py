"""Daily Bill Watch tracker: official CA Legislature data -> data.json, no AI needed.

Steps (all free):
  fetch     download the newest pubinfo daily file (whole current session)
  run       update tracked bills (status, stage, hearings, final actions), find new
            candidate bills with matcher.py, write today's readout skeleton, and write
            tracker/claude_task.md if (and only if) there is work that needs judgment:
            new candidates to triage, or tracked bills whose text was amended.
  finalize  after Claude: record its triage decisions in tracker/state.json and validate.

Usage:
  python3 scripts/tracker.py fetch --dest /tmp/pubinfo.zip
  python3 scripts/tracker.py run --zip /tmp/pubinfo.zip [--today YYYY-MM-DD] [--max-candidates 40]
  python3 scripts/tracker.py finalize
"""
from __future__ import annotations

import argparse
from collections import Counter
import datetime as dt
import email.utils
import json
import os
import re
import sys
from urllib.parse import urlsplit, parse_qs
import urllib.request
import zipfile
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(__file__))
from build_corpus import iter_records  # noqa: E402
from matcher import score_bill  # noqa: E402

ROOT = os.environ.get("BILLWATCH_ROOT") or os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA = os.path.join(ROOT, "data.json")
TDIR = os.path.join(ROOT, "tracker")
STATE = os.path.join(TDIR, "state.json")
TASK = os.path.join(TDIR, "claude_task.md")
RUN = os.path.join(TDIR, "last_run.json")
DECISIONS = os.path.join(TDIR, "decisions.json")
BASE = "https://downloads.leginfo.legislature.ca.gov/"
LEGINFO = "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id="
PT = ZoneInfo("America/Los_Angeles")
UA = {"User-Agent": "mh-bill-watch tracker (github.com/calpsychbills/mh-bill-watch)"}
MONTHS = ["Jan.", "Feb.", "March", "April", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]


# ----------------------------------------------------------------------------- utils
def today_pt() -> dt.date:
    return dt.datetime.now(PT).date()


def ap_date(d: dt.date, year=True) -> str:
    s = f"{MONTHS[d.month - 1]} {d.day}"
    return f"{s}, {d.year}" if year else s


def load_json(path, default):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return default


def save_data(d):
    # Keep the file's existing formatting so diffs stay small.
    with open(DATA, "w", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False, indent=1))


def save_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")


def leginfo_id(number: str, session: str) -> str | None:
    """("SB 903", "2025–26") -> "202520260SB903"."""
    m = re.match(r"\s*([A-Z]+)\s*0*(\d+)", number or "")
    y = re.match(r"\s*(\d{4})", session or "")
    if not (m and y):
        return None
    start = int(y.group(1))
    return f"{start}{start + 1}0{m.group(1)}{int(m.group(2))}"


def session_label(session_year: str) -> str:
    return f"{session_year[:4]}–{session_year[6:8]}"


# ----------------------------------------------------------------------------- fetch
def cmd_fetch(a):
    """Pick the newest pubinfo_daily_<Day>.zip (each holds the whole current session)."""
    best = None
    for day in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]:
        url = f"{BASE}pubinfo_daily_{day}.zip"
        try:
            req = urllib.request.Request(url, method="HEAD", headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                lm = email.utils.parsedate_to_datetime(r.headers["Last-Modified"])
                size = int(r.headers.get("Content-Length") or 0)
        except Exception as e:  # noqa: BLE001
            print("skip", url, e)
            continue
        if best is None or lm > best[0]:
            best = (lm, url, size)
    if not best:
        sys.exit("No pubinfo daily file reachable")
    print(f"newest: {best[1]} ({best[2]:,} bytes, modified {best[0]})")
    req = urllib.request.Request(best[1], headers=UA)
    with urllib.request.urlopen(req, timeout=900) as r, open(a.dest, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    with open(a.dest + ".meta.json", "w") as f:
        json.dump({"url": best[1], "modified": best[0].isoformat()}, f)


# ----------------------------------------------------------------------------- status
SESSION_END_DAY = (11, 30)  # bills not enacted die when the two-year session ends


def infer_status(r: dict, today: dt.date) -> tuple[int, str]:
    """Map official data to the app's (stage, status label)."""
    hist = [h[1] or "" for h in r["history"]]
    alltext = "\n".join(hist)
    origin = "Assembly" if r["measure_type"].startswith("A") else "Senate"
    other = "Senate" if origin == "Assembly" else "Assembly"
    if r.get("chapter") or "Chaptered by Secretary of State" in alltext:
        return 7, "Signed into law"
    if r.get("vetoed") or re.search(r"Vetoed by (?:the )?Governor", alltext):
        return 7, "Vetoed"
    if (r.get("current_status") or "").startswith(("Died", "Failed")):
        return 7, "Died"
    end_year = int(r["session_year"][4:8])
    if today > dt.date(end_year, *SESSION_END_DAY):
        return 7, "Died"
    if re.search(r"Enrolled and presented to the Governor", alltext):
        return 6, "On the Governor's desk"
    passed_first = bool(re.search(rf"In {other}\.\s+Read first time", alltext))
    loc = r.get("current_location_name") or ""
    house = r.get("current_house") or ""
    status = r.get("current_status") or ""
    if passed_first:
        if house == origin:
            return 5, f"Back in the {origin} for concurrence"
        if "Appropriations" in loc:
            return 5, f"In {other} Appropriations"
        if status == "In Committee Process":
            return 5, f"In {other} committee"
        if status == "In Floor Process":
            return 5, f"On the {other} floor"
        return 4, f"Passed {origin}"
    if "Appropriations" in loc:
        return 3, f"In {origin} Appropriations"
    if status == "In Floor Process":
        return 3, f"On the {origin} floor"
    if status == "In Committee Process":
        return 2, "In committee"
    return 1, "Introduced"


def next_hearing(r: dict, today: dt.date):
    for d, code, name in r.get("hearings") or []:
        try:
            day = dt.date.fromisoformat(d)
        except ValueError:
            continue
        if day >= today:
            return day, name or code
    return None


def fingerprint(r: dict) -> dict:
    return {
        "history_len": len(r["history"]),
        "last_action": r["history"][-1] if r["history"] else None,
        "version": r.get("latest_version_id"),
        "hearings": [h[0] + " " + (h[2] or h[1] or "") for h in r.get("hearings") or []],
    }


def clean_action(t: str) -> str:
    return re.sub(r"\s+", " ", t or "").strip()


# ----------------------------------------------------------------------------- run
def cmd_run(a):
    today = dt.date.fromisoformat(a.today) if a.today else today_pt()
    data = load_json(DATA, None)
    state = load_json(STATE, {"tracked": {}, "triage": {}})
    print("reading official data ...")
    if a.zip.endswith(".jsonl.gz"):  # test input: a prebuilt corpus
        import gzip
        recs = {r["bill_id"]: r for r in map(json.loads, gzip.open(a.zip, "rt", encoding="utf-8"))}
    else:
        recs = {r["bill_id"]: r for r in iter_records(zipfile.ZipFile(a.zip), all_versions=True, max_body=60_000)}
    if not recs:
        raise ValueError("Official download contains no measures; refusing to publish")
    sessions = sorted({r["session_year"] for r in recs.values()})
    print(f"{len(recs)} measures in file; sessions {sessions}")

    # map tracked bills -> official ids
    tracked = {}
    for b in data["bills"]:
        lid = b.get("leginfoId") or leginfo_id(b.get("number"), b.get("session"))
        if lid:
            tracked[lid] = b

    changes = []      # mechanical changes applied (for readout and log)
    amended = []      # durable editorial backlog, not just today's changes
    pending_amendments = state.setdefault("amendments_pending", {})
    state.setdefault("amendments_reviewed", {})
    for lid, b in tracked.items():
        r = recs.get(lid)
        if r is None:
            continue  # other session; nothing in today's file
        fp = fingerprint(r)
        prev = state["tracked"].get(lid)
        stage, status = infer_status(r, today)
        hearing = next_hearing(r, today) if stage < 6 else None
        notes = []
        if prev is None:
            # first sight: record baseline, but still correct status/stage if wrong
            pass
        else:
            if fp["history_len"] > prev.get("history_len", 0):
                new = r["history"][prev.get("history_len", 0):]
                notes += [clean_action(h[1]) for h in new if h[1]]
            if prev.get("version") and fp["version"] and fp["version"] != prev.get("version"):
                pending_amendments[lid] = {
                    "version": fp["version"], "measure": r["measure"],
                    "since": pending_amendments.get(lid, {}).get("since", today.isoformat()),
                    "detected": today.isoformat(),
                }
        # Only explicit version-matched acknowledgement removes a pending amendment.
        if lid in pending_amendments and fp["version"] == pending_amendments[lid]["version"]:
            amended.append(lid)
        if hearing and (not prev or hearing[0].isoformat() + " " + str(hearing[1]) not in prev.get("hearings", [])):
            notes.append(f"Set for hearing in {hearing[1]} on {ap_date(hearing[0], False)}")
        changed = False
        if b.get("stage") != stage or b.get("status") != status:
            # Don't overwrite a hand-written final label like "Signed into law" with the same meaning
            if not (b.get("stage") == 7 and stage == 7 and b.get("status") in ("Signed into law", "Vetoed", "Died")
                    and status == b.get("status")):
                b["stage"], b["status"] = stage, status
                changed = True
        if hearing:
            ns = f"Hearing: {hearing[1]}, {ap_date(hearing[0])}"
            if b.get("nextStep") != ns:
                b["nextStep"] = ns
                changed = True
        elif (changed or (b.get("nextStep") or "").startswith("Hearing: ")) and 2 <= stage <= 5 and r.get("current_location_name"):
            b["nextStep"] = f"Pending in {r['current_location_name']}"
            changed = True
        elif (b.get("nextStep") or "").startswith("Hearing: "):
            b["nextStep"] = "No upcoming hearing in current official records."
            changed = True
        if notes and prev is not None:
            changed = True
        if changed:
            note = "; ".join(notes[-2:]) if notes else f"Status: {status}."
            b["changeNote"] = note[:240]
            b["updatedAt"] = today.isoformat()
            if not any("leginfo" in (s.get("url") or "") for s in b.get("sources") or []):
                b.setdefault("sources", []).append({"label": "Bill status (leginfo)", "url": LEGINFO + lid})
            changes.append({"billId": b["id"], "number": b["number"], "status": status,
                            "stage": stage, "notes": notes, "amended": lid in amended})
        state["tracked"][lid] = fp

    # -------- candidates
    tracked_ids = set(tracked)
    queue = []
    skipped_reason = {}
    for lid, r in recs.items():
        if (lid in tracked_ids and state["triage"].get(lid, {}).get("decision") != "pending") or not re.match(r"^(AB|SB)", r["measure_type"] or ""):
            continue
        stage, _ = infer_status(r, today)
        m = score_bill(r)
        if not m.candidate:
            skipped_reason[lid] = "matcher_not_candidate"
            continue
        t = state["triage"].get(lid)
        if t:
            if t.get("decision") == "pending":
                pass
            elif t.get("version") == r.get("latest_version_id"):
                continue  # already decided on this text
            # Every changed version of an excluded bill gets another review.
            # A low matcher score must never suppress a changed bill under the owner's policy.
        if stage == 7 and not t:
            skipped_reason[lid] = "final_at_first_sight"
            continue  # don't queue bills that are already dead/final at first sight
        queue.append((m.score, lid, r, m))
    queue.sort(key=lambda x: -x[0])
    batch = queue[: a.max_candidates]
    for score, lid, r, m in queue:
        state["triage"].setdefault(lid, {}).update(
            {"decision": "pending", "score": score, "version": r.get("latest_version_id"),
             "measure": r["measure"], "since": state["triage"].get(lid, {}).get("since", today.isoformat())})

    # -------- readout skeleton (Python-only days get a complete readout)
    remaining_candidates = sum(t.get("decision") == "pending" for t in state["triage"].values())
    write_readout(data, today, changes, remaining_candidates, bool(remaining_candidates or pending_amendments))
    data["updated"] = f"{MONTHS[today.month - 1]} {today.day}, {today.year}"
    validate_data(data)
    save_data(data)
    save_json(STATE, state)

    need = bool(batch or pending_amendments or any(t.get("decision") == "pending" for t in state["triage"].values()))
    if need:
        write_task(data, today, batch, [recs[x] for x in amended], tracked, remaining_candidates, pending_amendments)
    elif os.path.exists(TASK):
        os.remove(TASK)
    # Reconcile the official denominator: resolutions and other non-bill measures
    # are not part of the Assembly/Senate bill triage queue.
    eligible = {lid for lid, r in recs.items()
                if re.match(r"^(AB|SB)", r.get("measure_type") or "")}
    covered = eligible & (set(state["triage"]) | tracked_ids)
    coverage = {
        "measure_types": dict(Counter(r.get("measure_type") or "unknown" for r in recs.values())),
        "eligible_bill_count": len(eligible),
        "non_bill_count": len(recs) - len(eligible),
        "eligible_represented_count": len(covered),
        "eligible_unrepresented": [
            {"leginfoId": lid, "reason": skipped_reason.get(lid, "unexplained")}
            for lid in sorted(eligible - covered)
        ],
    }
    summary = {"date": today.isoformat(), "measures_in_file": len(recs), "sessions": sessions,
               "coverage": coverage,
               "tracked_changes": changes, "amended": [recs[x]["measure"] for x in amended],
               "candidates_pending": sum(t.get("decision") == "pending" for t in state["triage"].values()), "candidates_in_task": len(batch),
               "amendments_pending": len(pending_amendments), "amendment_ids_pending": sorted(pending_amendments),
               "needs_editorial_review": need,
               "needs_claude": need}
    save_json(RUN, summary)
    print(json.dumps({k: v for k, v in summary.items() if k != "tracked_changes"}, indent=1))
    print(f"{len(changes)} tracked-bill updates applied")
    if a.github_output:
        with open(a.github_output, "a") as f:
            f.write(f"needs_claude={'true' if need else 'false'}\n")


def parse_lead_date(s: str, today: dt.date):
    """Leading date of a readout 'next' item, e.g. 'Dec. 7, 2026: ...' or 'January 2027: ...'."""
    full = ["january", "february", "march", "april", "may", "june", "july", "august",
            "september", "october", "november", "december"]
    m = re.match(r"\s*([A-Za-z]+)\.?\s+(\d{1,2})?,?\s*(\d{4})?", s)
    if not m:
        return None
    word = m.group(1).lower()
    mon = next((i + 1 for i, f in enumerate(full) if f.startswith(word[:3])), None)
    if not mon:
        return None
    year = int(m.group(3)) if m.group(3) else today.year
    day = int(m.group(2)) if m.group(2) else 28
    try:
        return dt.date(year, mon, day)
    except ValueError:
        return None


def write_readout(data, today, changes, pending, claude_will_edit):
    iso = today.isoformat()
    rd = next((r for r in data.get("readouts", []) if r.get("date") == iso), None)
    items = []
    for c in changes:
        text = "; ".join(c["notes"][-2:]) if c["notes"] else f"Now: {c['status']}."
        if c.get("amended"):
            text = "Bill text amended. " + text
        items.append({"billId": c["billId"], "number": c["number"], "title": c["status"], "text": text[:300]})
    prev = next((r for r in data.get("readouts", []) if r.get("date") != iso), None)
    nxt = []
    for s in (prev or {}).get("next", []):
        d = parse_lead_date(s, today)
        if d is None or d >= today:
            nxt.append(s)
    for b in data["bills"]:
        ns = b.get("nextStep") or ""
        m = re.match(r"Hearing: (.+), ([A-Z][a-z]+\.? \d{1,2}, \d{4})$", ns)
        if m:
            d = parse_lead_date(m.group(2), today)
            if d and today <= d <= today + dt.timedelta(days=30):
                line = f"{m.group(2)}: {b['number']} in {m.group(1)}"
                if line not in nxt:
                    nxt.append(line)
    if rd is None:
        n = len(changes)
        rd = {
            "date": iso,
            "dateLabel": f"{today.strftime('%A')}, {ap_date(today)}",
            "headline": (f"{n} update{'s' if n != 1 else ''} on tracked bills" if n
                         else "No new action on tracked bills"),
            "summary": (("Official legislative records show new action on tracked bills; details below. "
                         if n else "Official legislative records show no new action on tracked bills since the last update. ")
                        + ("New bills are being reviewed for the tracker." if claude_will_edit or pending else "")).strip(),
            "items": items,
            "next": nxt[:8],
        }
        data.setdefault("readouts", []).insert(0, rd)
    else:
        known = {(i.get("billId"), i.get("text")) for i in rd.get("items", [])}
        rd["items"] = [i for i in items if (i["billId"], i["text"]) not in known] + rd.get("items", [])
        if not rd.get("next"):
            rd["next"] = nxt[:8]
    data["readouts"] = sorted(data["readouts"], key=lambda r: r["date"], reverse=True)[:60]


def write_task(data, today, batch, amended_recs, tracked, total_pending, pending_amendments=None):
    existing_ids = {b["id"] for b in data["bills"]}
    lines = [f"# Bill Watch tasks for {today.isoformat()}", ""]
    lines.append("Python has already applied every status, stage, hearing and final-action change from "
                 "official records, and written today's readout skeleton. Your job is only the judgment work below.")
    unavailable = set(pending_amendments or {}) - {r["bill_id"] for r in amended_recs}
    if unavailable:
        lines += ["", "Pending amendments not available in the latest download: " + ", ".join(sorted(unavailable)) + ". Do not acknowledge without verifying the exact version.", ""]
    if amended_recs:
        lines += ["", "## A. Tracked bills whose text was amended", "",
                  "For each: read the new digest, then update overview, psychImpact, otherMhImpact, mhImpact, "
                  "healthImpact, psychImpactLevel, topics and actions in data.json *only where the amendment changes "
                  "them*. Put one sentence on what the amendment did in changeNote, and improve that bill's item "
                  "in today's readout. Record explicit completion in tracker/decisions.json with decision "
                  "'reviewed_amendment', leginfoId, exact version, and a nonempty reason, even if no analysis change was needed.", ""]
        for r in amended_recs:
            b = tracked[r["bill_id"]]
            lines += [f"### {r['measure']} (data.json id `{b['id']}`) — amended {r['versions'][-1]['date'] if r['versions'] else ''}",
                      f"Official page: {LEGINFO}{r['bill_id']}", f"Version: `{r.get('latest_version_id')}`", "", "New Legislative Counsel's digest:", "",
                      "> " + (r["digest"][:6000] or "(none)"), ""]
    if total_pending > len(batch):
        lines += ["", f"{total_pending-len(batch)} additional candidates remain pending outside this batch; do not treat them as reviewed.", ""]
    if batch:
        lines += ["", f"## B. Candidate bills to triage ({len(batch)} of {total_pending} pending, highest-scoring first)", "",
                  "Every new bill is listed here, so many will be off-topic. "
                  "For each, decide `include` or `exclude` by following tracker/inclusion_rules.md exactly. Read "
                  "it first, including its calibration examples: they are the site owner's own decisions. Mental "
                  "health is read broadly there (care, AI and technology, the legal system, and people's safety, "
                  "rights, belonging and basic security). When unsure, include and rate Low.",
                  "",
                  "For every `include`, add a full bill entry to data.json, or verify/update the existing entry without duplicating it (all fields in the schema; status/stage "
                  "as given below; `updatedAt` today; sources must include the official page) and add it to "
                  "today's readout. Bills not yet heard can have short impact text; say what is known.",
                  "",
                  "Record EVERY decision in tracker/decisions.json as a JSON list: "
                  '[{"leginfoId": "...", "version": "exact version below", "measure": "AB 1", "decision": "include"|"exclude", "reason": "short"}]. '
                  "Anything you don't decide stays queued for the next run.", ""]
        for score, lid, r, m in batch:
            stage, status = infer_status(r, today)
            num = r["measure"]
            base = num.lower().replace(" ", "")
            sid = tracked[lid]["id"] if lid in tracked else (base if base not in existing_ids else f"{base}-{r['session_year'][:4]}")
            lead = next((x["name"] for x in r.get("authors") or [] if x.get("role") == "LEAD_AUTHOR"), "")
            house = next((x["house"] for x in r.get("authors") or [] if x.get("role") == "LEAD_AUTHOR"), "")
            lines += [f"### {num} — {r.get('subject') or ''}",
                      f"- leginfoId: `{lid}` · suggested id: `{sid}` · session: {session_label(r['session_year'])}",
                      f"- version: `{r.get('latest_version_id')}`",
                      f"- lead author: {('Asm. ' if house.startswith('ASSEMBLY') else 'Sen. ' if house.startswith('SENATE') else '')}{lead}",
                      f"- status: {status} (stage {stage}) · matcher score {score} ({m.band}) · suggested topics: {', '.join(sorted(m.topics)) or '-'}",
                      f"- why flagged: {'; '.join(m.reasons[:5])}",
                      f"- official page: {LEGINFO}{lid}", "",
                      "> " + ((r.get("digest") or "")[:20000] or "(no digest)"), ""]
    with open(TASK, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


# ----------------------------------------------------------------------------- finalize
def validate_data(data):
    """Reject corrupt current-session records before state or publication changes."""
    if not isinstance(data, dict) or not isinstance(data.get("bills"), list):
        raise ValueError("data.json must contain a bills array")
    seen, official = set(), set()
    for b in data["bills"]:
        for k in ("id", "number", "title", "session", "status", "overview", "psychImpact"):
            if not isinstance(b.get(k), str) or not b[k].strip():
                raise ValueError(f"Invalid {k}: {b.get('number')}")
        lid = leginfo_id(b["number"], b["session"])
        if not lid or b.get("leginfoId") != lid or lid in official or b["id"] in seen:
            raise ValueError(f"Invalid or duplicate bill identity: {b['number']}")
        seen.add(b["id"])
        official.add(lid)
        if type(b.get("stage")) is not int or not 1 <= b["stage"] <= 7:
            raise ValueError(f"Invalid stage: {lid}")
        if b.get("psychImpactLevel") not in ("High", "Medium", "Low"):
            raise ValueError(f"Invalid impact level: {lid}")
        for k in ("topics", "supporters", "opponents", "actions", "sources"):
            if not isinstance(b.get(k), list):
                raise ValueError(f"Invalid {k}: {lid}")
        matched = False
        for source in b["sources"]:
            if not isinstance(source, dict) or not isinstance(source.get("url"), str):
                raise ValueError(f"Invalid source: {lid}")
            u = urlsplit(source["url"])
            if u.scheme != "https" or not u.hostname:
                raise ValueError(f"Non-HTTPS or invalid source: {lid}")
            if u.hostname == "leginfo.legislature.ca.gov" and lid in parse_qs(u.query).get("bill_id", []):
                matched = True
        if not matched:
            raise ValueError(f"Missing exact official bill source: {lid}")


def apply_decisions(data, state, decisions, date):
    """Acknowledge only pending work with matching official ID and version."""
    if not isinstance(decisions, list):
        raise ValueError("decisions.json must be a list")
    bills = {b["leginfoId"]: b for b in data["bills"]}
    pending = state.setdefault("amendments_pending", {})
    reviewed = state.setdefault("amendments_reviewed", {})
    audit = state.setdefault("decision_history", [])
    ok = 0
    for d in decisions:
        if not isinstance(d, dict):
            raise ValueError("Decision must be an object")
        lid, dec, version = d.get("leginfoId"), d.get("decision"), d.get("version")
        reason = d.get("reason")
        if not isinstance(reason, str) or not reason.strip() or not isinstance(version, str) or not version:
            print(f"warning: missing version/reason for {lid}; leaving pending")
            continue
        if dec == "reviewed_amendment":
            entry = pending.get(lid)
            if not entry or entry.get("version") != version or lid not in bills:
                print(f"warning: stale or unknown amendment {lid}; leaving pending")
                continue
            reviewed[lid] = {"version": version, "reviewedAt": date, "reason": reason[:500]}
            del pending[lid]
        elif dec in ("include", "exclude"):
            entry = state["triage"].get(lid)
            if not entry or entry.get("decision") != "pending" or entry.get("version") != version:
                print(f"warning: stale or unknown candidate {lid}; leaving pending")
                continue
            if (dec == "include") != (lid in bills):
                print(f"warning: decision conflicts with published data for {lid}; leaving pending")
                continue
            entry.update({"decision": dec, "reason": reason[:500], "reviewedAt": date})
        else:
            print(f"warning: unknown decision {dec} for {lid}; leaving pending")
            continue
        audit.append({"leginfoId": lid, "version": version, "decision": dec, "reason": reason[:500], "reviewedAt": date})
        ok += 1
    return ok


def cmd_finalize(a):
    data = load_json(DATA, None)
    state = load_json(STATE, {"tracked": {}, "triage": {}})
    decisions = load_json(DECISIONS, [])
    validate_data(data)
    ok = apply_decisions(data, state, decisions, today_pt().isoformat())
    remaining = sum(t.get("decision") == "pending" for t in state["triage"].values())
    amendments = len(state.get("amendments_pending", {}))
    save_json(STATE, state)
    # Preserve the task when any work remains, even on partial or stale decisions.
    # The next ingestion regenerates it with current versions.
    if os.path.exists(DECISIONS):
        os.remove(DECISIONS)
    if not remaining and not amendments and os.path.exists(TASK):
        os.remove(TASK)
    print(f"recorded {ok} decisions; {remaining} candidates and {amendments} amendments still pending")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch"); f.add_argument("--dest", required=True)
    r = sub.add_parser("run"); r.add_argument("--zip", required=True); r.add_argument("--today")
    r.add_argument("--max-candidates", type=int, default=40)
    r.add_argument("--github-output", default=os.environ.get("GITHUB_OUTPUT"))
    sub.add_parser("finalize")
    a = ap.parse_args()
    {"fetch": cmd_fetch, "run": cmd_run, "finalize": cmd_finalize}[a.cmd](a)
