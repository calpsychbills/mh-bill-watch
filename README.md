# California Mental Health Bill Watch

An installable web app that tracks California legislation affecting psychologists and other mental health professionals.

**Open the app:** https://calpsychbills.github.io/mh-bill-watch/

## Install it
- **iPhone / iPad:** open the link in Safari → Share → **Add to Home Screen**
- **Android:** open in Chrome → menu (⋮) → **Install app**
- **Mac / Windows:** open in Chrome or Edge → click the install icon in the address bar

## How it stays current
The app loads `data.json` every time it opens. GitHub Actions provide official data ingestion and separate editorial review:

- **Daily update** (every morning, no paid AI API): `scripts/tracker.py` downloads the Legislature's official bulk data ([downloads.leginfo.legislature.ca.gov](https://downloads.leginfo.legislature.ca.gov/)) and updates status, stage, hearings and final actions for every tracked bill. It also scores every bill in the session with `scripts/matcher.py` (code sections amended plus mental-health terms in the subject, digest and text, across all versions) and queues likely-relevant ones. A separate editorial reviewer handles judgment work: deciding which queued bills to add (writing their analysis), or updating the analysis of tracked bills whose text was amended. Decisions are remembered in `tracker/state.json`, so a bill is reviewed once unless it is later amended.
- **Weekly research sweep** (Sundays): ChatGPT reviews news and public sources for what official data can't show, such as announced bills not yet filed, guidance and regulations, committee chairs, supporters and opponents, and the leaders list.
- **Recall test** (run by hand): checks the matcher against bills independently tracked in 2025–26 and 2023–24 by the Board of Psychology, the Board of Behavioral Sciences, the California Behavioral Health Planning Council and the California Psychological Association. Last result: 100% of core mental-health bills caught in both sessions (67/67 and 46/46).

The daily official ingestion workflow now runs without paid AI API steps. Editorial research happens separately; do not add a paid AI API.

## AI management handoff (Build 1)
ChatGPT is the designated editorial manager. The owner confirmed the previous reviewer is no longer involved and authorized the initial interactive publication on December 9, 2026. Independent scheduled execution is still being verified. See [AGENTS.md](AGENTS.md) and [management handoff](tracker/management.md). Run `python3 scripts/management_audit.py` for a read-only health report.

## News intelligence (Build 1B)
The free daily Google News RSS collector searches bill numbers and seven broader California policy topics. The News tab distinguishes direct bill coverage, related policy and emerging legislation, and source-reviewed articles. Automated headlines are not verified bill-status evidence. The historical curated feed is retained, and the new `news_intelligence.json` is reserved for reviewed research under [the news research protocol](tracker/news_research.md). Run `python3 -m unittest discover -s tests -p 'test_news*.py'` and `python3 scripts/validate_news.py` to check the news code and reviewed data.

## Reliability safeguards (Build 2)
Amendments remain pending until explicitly reviewed against the exact official version. Candidate decisions also require exact bill ID and version, and partial completion keeps the queue. The daily ingestion job runs regression tests, validates official sources and rejects conflicting concurrent changes rather than silently overwriting them. See [management handoff](tracker/management.md) for the remaining cutover requirements.

Impact ratings and suggested actions are analysis based on public sources, not legal advice.

## Weekly bill evidence cache
The free Sunday GitHub Actions job persists session-specific bill evidence and a prioritized unresolved-review queue in tracker/. It reuses daily tracker/news data, downloads one official bulk snapshot and retains prior evidence when a source fails. The manager reviews changes and stale evidence rather than restarting every search. See [cache contract](tracker/bill_evidence_cache.md). This does not automatically verify endorsements or alter published editorial positions.

## Key People explorer
Choose a current bill to explore authors, organizational sponsors, supporters, opponents, decision-makers and implementation actors. Results change inline; absent evidence is marked as missing, not as absence of a relationship. All tracked bills shows the automatically derived current-author directory and separate editorial profiles with independent review dates. Current official/coauthor and reviewed actor records are read from the weekly evidence cache only after matching the current tracker version. The UI does not write the cache or editorial ledger.
