# Policy intelligence and research — editions 1–3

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
