# California Mental Health Bill Watch

An installable web app that tracks California legislation affecting psychologists and other mental health professionals.

**Open the app:** https://calpsychbills.github.io/mh-bill-watch/

## Install it
- **iPhone / iPad:** open the link in Safari → Share → **Add to Home Screen**
- **Android:** open in Chrome → menu (⋮) → **Install app**
- **Mac / Windows:** open in Chrome or Edge → click the install icon in the address bar

## How it stays current
The app loads `data.json` every time it opens. GitHub Actions provide official data ingestion and optional editorial automation:

- **Daily update** (every morning, free unless there's new work): `scripts/tracker.py` downloads the Legislature's official bulk data ([downloads.leginfo.legislature.ca.gov](https://downloads.leginfo.legislature.ca.gov/)) and updates status, stage, hearings and final actions for every tracked bill. It also scores every bill in the session with `scripts/matcher.py` (code sections amended plus mental-health terms in the subject, digest and text, across all versions) and queues likely-relevant ones. Claude runs only when there is judgment work: deciding which queued bills to add (writing their analysis), or updating the analysis of tracked bills whose text was amended. Decisions are remembered in `tracker/state.json`, so a bill is reviewed once unless it is later amended into something more relevant.
- **Weekly research sweep** (Sundays): Claude searches news and public sources for what official data can't show, such as announced bills not yet filed, guidance and regulations, committee chairs, supporters and opponents, and the leaders list.
- **Recall test** (run by hand): checks the matcher against bills independently tracked in 2025–26 and 2023–24 by the Board of Psychology, the Board of Behavioral Sciences, the California Behavioral Health Planning Council and the California Psychological Association. Last result: 100% of core mental-health bills caught in both sessions (67/67 and 46/46).

The optional Claude API steps require `ANTHROPIC_API_KEY`; without it, daily official ingestion still runs and the editorial queue is available for a separate scheduled reviewer. The weekly GitHub AI sweep is currently manual; external scheduled review was used instead. Do not add a paid AI API.

## AI management handoff (Build 1)
ChatGPT is being introduced in read-only shadow mode without new paid services. See [AGENTS.md](AGENTS.md) and [management handoff](tracker/management.md). The existing external reviewer stays in place until scheduled access is verified and the owner confirms cutover. Run `python3 scripts/management_audit.py` for a read-only health report.

## News intelligence (Build 1B)
The free daily Google News RSS collector searches bill numbers and seven broader California policy topics. The News tab distinguishes direct bill coverage, related policy and emerging legislation, and source-reviewed articles. Automated headlines are not verified bill-status evidence. The historical curated feed is retained, and the new `news_intelligence.json` is reserved for reviewed research under [the news research protocol](tracker/news_research.md). Run `python3 -m unittest discover -s tests -p 'test_news*.py'` and `python3 scripts/validate_news.py` to check the news code and reviewed data.

Impact ratings and suggested actions are analysis based on public sources, not legal advice.
