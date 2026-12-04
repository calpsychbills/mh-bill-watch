"""Measure the matcher against independent 2025-26 lists.

Usage: python3 scripts/dev/recall_test.py CORPUS.jsonl.gz scripts/dev/gold_2025.json [--show-misses] [--sample-flagged N]

Gold = bills tracked by the Board of Psychology, Board of Behavioral Sciences, California
Behavioral Health Planning Council, California Psychological Association, and Bill Watch.
"core" = mental-health policy; "admin" = board housekeeping (meeting law, exam interpreters...).
"""
import argparse
import gzip
import json
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from matcher import score_bill  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("corpus")
ap.add_argument("gold")
ap.add_argument("--show-misses", action="store_true")
ap.add_argument("--sample-flagged", type=int, default=0)
a = ap.parse_args()

gold = json.load(open(a.gold))
bills = {}
for line in gzip.open(a.corpus, "rt"):
    r = json.loads(line)
    key = r["measure"] if r["session_num"] == "0" else r["measure"] + " (X)"
    bills[key] = r

scores = {k: score_bill(r) for k, r in bills.items()}
flagged = [k for k, m in scores.items() if m.candidate]
regular = [k for k in bills if not k.endswith("(X)")]
print(f"bills in session: {len(regular)}  flagged as candidates: {len(flagged)} "
      f"({len(flagged)/len(regular):.1%}); high band: {sum(1 for k in flagged if scores[k].band=='high')}")
for tier in ("core", "admin"):
    g = [k for k, v in gold.items() if v["tier"] == tier and k in bills]
    hit = [k for k in g if scores[k].candidate]
    print(f"recall {tier}: {len(hit)}/{len(g)} = {len(hit)/max(1,len(g)):.0%}")
src_names = sorted({s for v in gold.values() for s in v["sources"]})
for s in src_names:
    g = [k for k, v in gold.items() if s in v["sources"] and v["tier"] == "core" and k in bills]
    hit = [k for k in g if scores[k].candidate]
    print(f"   core from {s:8}: {len(hit)}/{len(g)}")
if a.show_misses:
    print("\nMISSES (gold, not flagged):")
    for k, v in sorted(gold.items()):
        if k in bills and not scores[k].candidate:
            m = scores[k]
            print(f"  [{v['tier']}] {k:8} score={m.score:5} {bills[k]['subject'][:60]} | {'; '.join(m.reasons[:4])}")
if a.sample_flagged:
    random.seed(1)
    nongold = [k for k in flagged if k not in gold]
    print(f"\nSAMPLE of {a.sample_flagged} flagged non-gold bills (of {len(nongold)}):")
    for k in random.sample(nongold, min(a.sample_flagged, len(nongold))):
        m = scores[k]
        print(f"  {k:9} {m.score:5} {m.band:6} {bills[k]['subject'][:70]} | {'; '.join(m.reasons[:3])}")
