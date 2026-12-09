# News intelligence — Build 1B

## Three separate feeds (no paid API)
- news.json: the daily GitHub Actions collector owns this file. Direct bill headlines plus California policy-topic searches. RSS candidates are labeled automated headlines, not source-reviewed reporting.
- news_curated.json: legacy curated coverage, preserved without edits. It is not a current-session authority.
- news_intelligence.json: source-reviewed research. Keep separate from the legacy writer and automated collector. The owner authorized interactive publication on December 9. The first independent scheduled run remains read-only; unattended publication requires verification and authorization.

## Every scheduled management run
1. Read the latest data.json, news.json (including log and context_log), and news_intelligence.json. Report the two distinct freshness dates, failed searches, current bill coverage, and any suspicious matches, duplicate articles or stale sessions.
2. Search public web sources for new and amended bills, hearings, emerging proposals, health access and payment, professional and licensing developments, AI and privacy, social determinants, forensic policy and crisis care. Search by policy subject, author, legislation name, topic and California jurisdiction, not just bill number.
3. On every run prioritize meaningful recent items; Sundays expand to agency guidance, implementation, research evidence and documented stakeholder positions. Check primary sources such as LegInfo, Legislature offices, Board of Psychology, Board of Behavioral Sciences, DHCS, DMHC, CDPH, official regulator notices and stakeholder publications, then reputable reporting. Treat press releases and advocacy as attributed positions, not independent evidence.
4. Open the original source and verify title, publication date (null if unavailable), URL, California relevance, and the claimed relationship. Do not fabricate a date or infer that an article refers to a specific bill from a number alone. Use official bill ID plus session; context articles do not imply an endorsement, amendment or legal status. If the original source cannot be read, do not mark reviewed.
5. Deduplicate by publisher URL and normalized title, prioritize original reporting, and preserve genuinely distinct perspectives. Include a short original summary and why it matters to psychologists or mental health. Note limitations of research and distinguish findings from policy recommendations.
6. During the first independent scheduled run return proposed entries, including links, with no production data writes. For owner-authorized publication use an isolated PR; validate before merging, preserving previous reviewed articles and accurate dates. Never write the automated file or introduce paid APIs.

## Reviewed record schema
Each record in news_intelligence.json articles has title, source, HTTPS url (original publisher), date (YYYY-MM-DD or null), verifiedAt (YYYY-MM-DD), verification ("reviewed"), kind ("direct", "context", "emerging"), category (care/access/regulation/technology/crisis/social/forensic/emerging/stakeholder/research/professional), relevance ("High", "Medium", "Low"), summary (brief original description and relevance), and billIds (array of official LegInfo IDs, empty for unlinked policy news). Direct requires at least one verified bill ID. Set updated to the date of the latest completed source review only. Historical records can remain but do not attach them to reused bill IDs.

Run python3 -m unittest discover -s tests -p 'test_news*.py' and python3 scripts/validate_news.py before publishing a curated change.
