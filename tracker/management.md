# Management handoff — Build 4

Status: owner-authorized interactive editorial publication; no paid API. On December 9, 2026 the owner confirmed Claude is no longer involved. ChatGPT is the editorial manager. The first independent scheduled run must still be verified before unattended publication. GitHub ingestion remains the mechanical writer.

## Editorial interface (provider-neutral contract)
The existing tracker/claude_task.md is a legacy filename, not a dependency on an AI provider. It contains official digests and review instructions. Read it as the current editorial queue, together with tracker/state.json (pending decisions and versions), tracker/last_run.json (download/run summary), tracker/inclusion_rules.md (owner policy) and data.json (published data). Retain this filename for existing tracker compatibility. Never infer a successful review merely from absence of the task file.

For each candidate record bill ID (leginfoId), measure, session, version, include/exclude, rationale and primary source. For an amendment, preserve prior analysis until replacement has been verified. A new included bill needs all existing schema fields, correct current status and official source; distinguish facts from analysis. For write-mode integration the finalize command expects tracker/decisions.json with leginfoId, exact version, decision and nonempty reason. Candidate decisions are include/exclude; tracked amendments require reviewed_amendment. Only matching pending versions are accepted. Acknowledgements are retained in decision_history. This validates identities and version, not substantive legal accuracy.

## Pilot operating procedure
- Daily, after the GitHub morning ingestion, inspect main and report review proposals, amendments, hearing changes, and data health.
- Daily: follow tracker/news_research.md, check automated news collection and propose source-reviewed news entries. Sunday: expand to regulatory guidance, documented stakeholder positions, leadership and research evidence.
- Run python3 scripts/management_audit.py from a repository checkout when available; otherwise reproduce the checks from the three JSON files. Treat warnings as investigation leads, not proof of a data error.
- Scheduled access is not guaranteed by interactive connector access. A successful pilot must show actual source reads and a dated report. Never pretend a missing connector worked.
- No unattended production writes until the independent scheduled test passes and publication is enabled. Interactive owner-authorized PRs are permitted. No overlapping editorial writers or paid API.

## Cutover gates
1. Successful scheduled read-only run with current commit and verifiable results.
2. Completed December 9: owner confirms Claude is no longer involved; paid daily and weekly workflow paths are retired.
3. Build 2 introduces durable amendment and candidate queues, explicit version-matched acknowledgements, identity/source validation and a daily writer conflict guard. Verify pull-request checks and test actual scheduled access before cutover. External editors must follow the new versioned protocol; older acknowledgements remain pending rather than being guessed.
4. Completed test: draft PR #4 passed automated checks on actual proposed bill and news records. Owner authorized the first interactive production publication on December 9.
5. Publish only after verifying current main and tests. Keep GitHub ingestion intact; roll back editorial changes via a normal revert, never force push. Record the transition and date here.

## Escalation and maintenance
Report stale downloads, missing pending tasks, inconsistent decision totals, missing sources, conflicting bill identifiers, failed checks, or contradictory evidence. Do not alter official status based on news. Weekly report should include data freshness, review backlog, notable changes, corrections and unresolved risks.

## Remaining limitations and Build 2 safeguards
- New amendments remain pending independently of the last observed fingerprint. Amendments missed before Build 2 still need a one-time historical audit.
- Finalization checks exact IDs, source URLs and versions; semantic accuracy still requires source review.
- Partial completion preserves the task and pending state; the next ingestion regenerates the work list. The daily workflow rejects concurrent changes to tracked paths. External editors must use isolated PRs and check current versions before publication.
- data.json updated timestamp describes mechanical update, not necessarily editorial verification.
- matcher threshold is zero, so recall alone no longer measures editorial quality.
- Do not add a paid AI API to resolve these issues.

## Evidence packet (Build 9)
The daily read-only GitHub workflow `.github/workflows/editorial-packet.yml` is scheduled for 14:20 UTC (06:20 PST / 07:20 PDT). It generates a bounded JSON artifact and a machine-readable log line from the existing official bill state, ingestion summary, headline cache, reviewed news, and source registry. No paid API, external fetch, editorial write or additional service is introduced. The packet records a source commit, input SHA-256 hashes, dates, count discrepancies, search failures, full-queue pointers and remaining work. It shows up to 25 candidates and 25 amendments, 12 headline leads, 10 source-review leads, and 10 near/overdue deadline checks; omitted work remains in authoritative files. Deduplication is a planning heuristic, not proof of article identity. A missing artifact, stale source commit, or failed workflow requires direct current-main reads; never substitute a previous packet for current version checks. The first scheduled ChatGPT pilot remains read-only regardless of this workflow. Daily official ingestion and headline gathering remain unchanged. Timing is intended to precede the existing 08:00 Pacific editorial run; verify actual completion and the official ingestion schedule before relying on it.
