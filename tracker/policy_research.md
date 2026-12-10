# Policy intelligence and research — editions 1–7

The app's Research tab is a discovery directory. It includes a curated seed of publisher-page reviewed research, not an automated feed and does not assert that organizations endorse particular bills.

## Registry
`policy_sources.json` contains a versioned public source registry and a curated publications array. Each entry has a name, HTTPS link, source category, subject focus, proposed review cadence, and verification status. Source-checked means the source page was located and judged relevant on the stated date; it does not mean a full report or every assertion was checked. Candidate links are not yet validated. Keep those labels until evidence supports a change.

## Editorial rules for later editions
- Review primary official notices and regulations daily; research and stakeholder publications weekly; county and plan implementation sources monthly. These are proposed intervals, not a new automation or a guarantee of coverage.
- Use the existing Bill Watch Manager only after its scheduled execution and permissions are verified. Do not create a parallel writer or add a paid service.
- Follow official county and plan directories to expand coverage; verify individual source endpoints and distinguish official guidance, empirical studies, stakeholder positions, and journalism.
- For future publication records require title, publisher, original URL, publication date (not discovery date), source type, review date, evidence-based summary, limitations, geography and relevant topics. Link to bills only if a documented relationship exists. Do not infer endorsements.
- Preserve historical report years; never imply older estimates are current. Do not publish unreviewed search snippets as findings. Respect source licensing and avoid patient information.
- A future link audit should distinguish redirects, blocked requests and transient failures from broken links; do not silently remove a source.

## Validation
Run `python3 -m unittest discover -s tests -p 'test_policy_library.py'` and the existing project tests. Manually check the Research tab at mobile and desktop widths, keyboard navigation, deep link #research, filtering, retry, offline cache, and original tabs before promoting to production. No separate website is created in this edition.

## Legislative connections
Each curated link is scoped to a session and a stable bill identifier. Topic context is an editorial relevance judgment, not evidence of bill efficacy, causation, organizational endorsement, or direct discussion of the bill by the publisher. The bill link uses an existing tracker source; the source label is displayed. Links should be reviewed again after amendments. Do not match a bill number across different sessions. No automatic association or advocacy recommendation is generated.

## Implementation tracking
Separate administrative milestones from observed service outcomes. Every milestone requires a date, type, description and primary agency link; future dates must be labeled scheduled. Approval, effective dates, rollout, compliance and impact are not interchangeable. Track what to watch next rather than promising coverage or clinic readiness. Retain original milestone dates when adding new developments and reverify changed deadlines. The seed records are curated, not automatically monitored.

## Policy synthesis
Curated briefs reference stable publication and implementation IDs. Observations must reference the specific records that support them, and each brief must state unknowns. Distinguish evidence type, geography, dates, agency actions and outcomes. A source-page check may be scoped to an organization homepage, publication page or data portal; it is not a full report audit. Publication filtering by evidence type and geography is available. Do not infer causal effects or endorsements. These briefs are not systematic reviews.

## Monitoring and freshness (Build 7)
The read-only `scripts/policy_review_queue.py` generates a dated queue of candidate, scope-follow-up, and cadence-due sources, plus scheduled implementation deadlines within 90 days (including overdue dates, without inferring completion). Weekly GitHub Actions runs create a private-to-the-run artifact / public repository job summary, not an editorial write. No network or AI service is invoked. The UI reports directly scoped checks, directory confirmations, earlier checks with missing scope, and candidates separately. Directory confirmations establish the organization and listed destination, not live destination availability or research validity. The existing Bill Watch Manager must remain the sole editorial manager; automated publication is gated under management.md. Research discovery and source-level content review require actual retrieval, not just a calculated due date. Never mark a source reviewed based only on queue or link status.

## Browse by topic (Build 8)
The six-group policy navigator is a single-select, cross-library keyword filter with explicit synonyms, normalized word boundaries, count shortcuts and a clear action. It does not infer authoritative classifications or imply completeness. Selecting a topic clears local filters; opening research from a specific bill clears the topic and preserves exact session-scoped matching. No source data or existing bill workflows are altered.

The full six-group navigator is rendered on Today without opening any panel, and mirrored in Research. Policy topic controls use a separate attribute from legislative topic filters to avoid cross-view interference. Choosing a Today topic opens the filtered library; both copies retain the selected state.

## Focused topic destination
Choosing a topic on Today or Research opens a titled topic overview, with the six-category map hidden until All policy topics is selected. It previews matching briefs, implementation, publications and sources from existing registry data (no generated claims), opens relevant full collections, and provides direct links to full records. Counts are keyword matches, not reviewed topic classifications. Existing bill-specific research continues using session-scoped matching. Browser checks verify visible overview, immediate content and return path.

## Research-only navigation
The topic explorer is now restricted to Research; Today returns to its original at-a-glance and daily readout layout. Topic summaries appear directly in view, and Read full record expands in place rather than jumping down the page. Explicit result-count shortcuts still provide access to the complete matching collections. Landing-page navigation redesign is deferred. Browser checks verify a visible focused heading, inline record expansion and return to the topic map at three viewport sizes.

## Inline topic selection
Research topics remain visible in their original groups. Selecting a topic places its results directly beneath its group without calling scrollIntoView, moving focus, or changing tabs. When switching between groups, a scroll-anchor correction compensates for the previous pane shrinking above the tapped control, preserving its visual position rather than navigating to a different location. Selecting another topic in the same group updates the same panel in place. All matching records can be revealed in that panel; individual records expand inline. The selected topic's purple heading distinguishes results from controls. The lower unfiltered library is available again when the topic is cleared. Landing-page behavior is unchanged.

## Stationary topic panels
Replaces the single moving pane with an independent permanent result container for each group. Topic selection does not change the page hash, move focus, hide the ordinary library, collapse other categories, or call any scroll API. A repeated tap clears only that group; switching within a group replaces its results directly below the controls. Full records and show-all lists expand locally, using the original registry fields, with source links and caveats. Browser tests cover delayed scroll measurements, same-group and cross-group interactions, and mobile WebKit as an iOS-engine approximation (not a physical iPhone test).
