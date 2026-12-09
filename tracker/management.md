# Management handoff — Build 1

Status: shadow pilot; no paid API. The existing official GitHub ingestion remains the sole mechanical writer. The existing Claude external scheduled review is not assumed disabled.

## Editorial interface (provider-neutral contract)
The existing tracker/claude_task.md is a legacy filename, not a dependency on an AI provider. It contains official digests and review instructions. Read it as the current editorial queue, together with tracker/state.json (pending decisions and versions), tracker/last_run.json (download/run summary), tracker/inclusion_rules.md (owner policy) and data.json (published data). Do not rename the legacy file while the existing worker may still read it. Never infer a successful review merely from absence of the task file.

For each candidate record bill ID (leginfoId), measure, session, version, include/exclude, rationale and primary source. For an amendment, preserve prior analysis until replacement has been verified. A new included bill needs all existing schema fields, correct current status and official source; distinguish facts from analysis. For future write-mode integration the legacy finalize command expects tracker/decisions.json with leginfoId, measure, decision and reason; it currently has limitations and should not be relied on for transactional publication.

## Pilot operating procedure
- Daily, after the GitHub morning ingestion, inspect main and report review proposals, amendments, hearing changes, and data health.
- Daily: follow tracker/news_research.md, check automated news collection and propose source-reviewed news entries. Sunday: expand to regulatory guidance, documented stakeholder positions, leadership and research evidence.
- Run python3 scripts/management_audit.py from a repository checkout when available; otherwise reproduce the checks from the three JSON files. Treat warnings as investigation leads, not proof of a data error.
- Scheduled access is not guaranteed by interactive connector access. A successful pilot must show actual source reads and a dated report. Never pretend a missing connector worked.
- No writes by the scheduled manager in shadow mode. No overlapping editorial writers. No new paid API.

## Cutover gates
1. Successful scheduled read-only run with current commit and verifiable results.
2. Owner confirms external Claude schedule is paused (and optional paid Claude workflow is not active).
3. Add durable amendment queue keyed by bill/version, explicit acknowledgement of review completion, stronger schema/identity/source validation and stale-write protection. Test with fixtures including interrupted review, partial queue, amendment and concurrent update.
4. Test one isolated editorial PR with source-backed changes and passing checks. Owner approves production write policy.
5. Publish only after verifying current main and tests. Keep GitHub ingestion intact; roll back editorial changes via a normal revert, never force push. Record the transition and date here.

## Escalation and maintenance
Report stale downloads, missing pending tasks, inconsistent decision totals, missing sources, conflicting bill identifiers, failed checks, or contradictory evidence. Do not alter official status based on news. Weekly report should include data freshness, review backlog, notable changes, corrections and unresolved risks.

## Known limitations from initial inspection (2026-12-09)
- tracker.py advances version fingerprints before editorial amendment review completes; failed reviews can be lost.
- finalize checks a small subset of fields; decisions use measure strings rather than exact identity/version for inclusion verification.
- Task file may be removed after partial decisions; pending entries are retained and should be re-queued.
- data.json updated timestamp describes mechanical update, not necessarily editorial verification.
- matcher threshold is zero, so recall alone no longer measures editorial quality.
- Do not add a paid AI API to resolve these issues.
