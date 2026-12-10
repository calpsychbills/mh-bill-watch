"""Build a bounded, read-only editorial packet from existing public tracker data."""
import argparse, json, re, subprocess
from pathlib import Path
from datetime import datetime, timezone, date
from zoneinfo import ZoneInfo
from policy_review_queue import review_queue, report

ROOT = Path(__file__).resolve().parents[1]

def title_key(value):
    return re.sub(r"\W+", " ", str(value or "").casefold()).strip()

def take(rows, limit):
    return {"total": len(rows), "shown": rows[:limit], "remaining": max(0, len(rows)-limit)}

def packet(state, last, news, reviewed, registry, task_exists, commit, today, inputs=None):
    candidates = [dict(v, leginfoId=k) for k,v in state.get("triage", {}).items() if v.get("decision") == "pending"]
    candidates.sort(key=lambda x: (-(x.get("score") or 0), x.get("since") or "", x["leginfoId"]))
    amendments = [dict(v, leginfoId=k) for k,v in state.get("amendments_pending", {}).items()]
    amendments.sort(key=lambda x: (x.get("since") or "", x["leginfoId"]))
    warnings = []
    if last.get("candidates_pending") != len(candidates):
        warnings.append("Ingestion summary and current pending state differ; inspect finalization history and source commit. Do not infer missing decisions.")
    if last.get("date") != today.isoformat():
        warnings.append("Official ingestion summary is not dated today; check run status before reporting no changes.")
    if (candidates or amendments) and not task_exists:
        warnings.append("Pending work exists but official editorial task file is missing.")
    reviewed_titles = {title_key(x.get("title")) for x in reviewed.get("articles", [])}
    reviewed_urls = {x.get("url") for x in reviewed.get("articles", []) if x.get("url")}
    by_title = {}
    for bill, items in news.get("bills", {}).items():
        for x in items:
            k = title_key(x.get("title"))
            if not k or k in reviewed_titles or x.get("url") in reviewed_urls or not str(x.get("url","")).startswith("https://"):
                continue
            item = by_title.setdefault(k, {**{a:x.get(a) for a in ("title","source","url","date")}, "bill_ids":[], "categories":[], "verification":"headline only"})
            if bill not in item["bill_ids"]:
                item["bill_ids"].append(bill)
    for x in news.get("context", []):
        k = title_key(x.get("title"))
        if not k or k in reviewed_titles or x.get("url") in reviewed_urls or not str(x.get("url","")).startswith("https://"):
            continue
        item = by_title.setdefault(k, {**{a:x.get(a) for a in ("title","source","url","date")}, "bill_ids":[], "categories":[], "verification":"headline only"})
        if x.get("category") and x["category"] not in item["categories"]:
            item["categories"].append(x["category"])
    headlines = sorted(by_title.values(), key=lambda x: (x.get("date") or "", bool(x["bill_ids"])), reverse=True)
    queue = review_queue(registry,today)
    policy = report(registry,today)
    failed_bills = [k for k,v in news.get("log",{}).items() if v.get("failed")]
    failed_context = news.get("context_log",{}).get("failed",[])
    if failed_bills or failed_context:
        warnings.append("News searches reported failures; coverage may be incomplete.")
    return {"schema":1,"as_of":today.isoformat(),"source_commit":commit,"mode":"mechanical planning only; not a source review or editorial decision",
            "input_hashes": inputs or {}, "freshness":{"official_ingestion":last.get("date"),"headline_cache":news.get("updated"),"reviewed_news":reviewed.get("updated"),"policy_registry":registry.get("updated")},
            "warnings":warnings,"legislation":{"state_pending":len(candidates),"ingestion_summary_pending":last.get("candidates_pending"),"task_present":task_exists,"candidates":take(candidates,25),"amendments":take(amendments,25),"full_queue":"tracker/state.json","official_digests":"tracker/claude_task.md"},
            "news":{"candidates":take(headlines,12),"failed_bill_searches":failed_bills,"failed_context_searches":failed_context,"full_cache":"news.json","reviewed":"news_intelligence.json"},
            "policy":{"source_review":take(queue,10),"deadline_checks":take(policy["implementation_deadline_checks"],10),"full_registry":"policy_sources.json"},
            "instructions":"Read current AGENTS.md and management.md. Reconcile source_commit and current versions; retrieve originals before factual claims. The bounded packet is not the full queue, and omitted work remains pending. Do not publish based on this packet alone."}

def main():
    import hashlib
    parser=argparse.ArgumentParser()
    parser.add_argument("--as-of",type=date.fromisoformat,default=datetime.now(ZoneInfo("America/Los_Angeles")).date())
    args=parser.parse_args()
    paths=["tracker/state.json","tracker/last_run.json","news.json","news_intelligence.json","policy_sources.json"]
    blobs={p:(ROOT/p).read_bytes() for p in paths}
    commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    task=ROOT/"tracker/claude_task.md"
    hashes={p:hashlib.sha256(v).hexdigest() for p,v in blobs.items()}
    if task.exists(): hashes["tracker/claude_task.md"]=hashlib.sha256(task.read_bytes()).hexdigest()
    result=packet(*(json.loads(blobs[p]) for p in paths),task.exists(),commit,args.as_of,hashes)
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
