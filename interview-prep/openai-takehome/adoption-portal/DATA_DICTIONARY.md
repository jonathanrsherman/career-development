# Synthetic data dictionary

All rows are invented. This is a teaching dataset, not USPTO operational data, a statistical sample, an ODP-compatible export, or measured OpenAI performance. Seed: `20261026`. Regenerate with `python3 generate_data.py`.

## Scope and provenance

- 180 cases: 120 fictional utility patent applications, 40 trademark applications, 20 copyright examples.
- 60 fictional participants, with eligibility beginning on day 1 (10), day 31 (20 more), and day 61 (30 more). Expansion is a scenario assumption, not a proposed automatic authorization.
- A 90-day scenario beginning 26 October 2026. Future-dated events are simulated.
- Patent case fields are informed by the public USPTO Open Data Portal description of bibliographic/application data and transactions. No individual public application rows were downloaded or anonymized. Titles, dates, statuses, classifications and distributions are independently invented; CPC-like categories are illustrative, not classified inventions.
- Patent/trademark stages use simplified official process vocabulary. Copyright belongs to the U.S. Copyright Office and is excluded from USPTO adoption metrics.
- Users, adoption activity, effort, outcomes, issues, surveys and cost values are entirely synthetic.
- The A–C source pack in the briefing lab is a separate fictional teaching exercise dated 22 October 2026; it is not generated from this dashboard dataset.

## Tables

### users.csv

`id`: fictional stable participant key. `name`: generic participant label. `team`: fictional organizational grouping. `role`: manager/reviewer label. `eligibleDay`: day entering the modeled cohort. `activatedDay`: simulated account activation. `trainedDay`: simulated training completion. `champion`: fictional champion designation.

### cases.csv

`id`: visibly synthetic case key. `kind`: Patent, Trademark or Copyright. `agency`: USPTO or U.S. Copyright Office. `title`, `applicant`: invented descriptions. `applicationType`: Utility, Trademark or Visual arts. `filingDate`: invented historical date. `stage`: synthetic snapshot status, not historical case status as of the dashboard day. `classification`: illustrative CPC category for patents; null otherwise. `transactions`: simplified dated fictional events. `source`: SYNTHETIC.

### tasks.csv

One fictional briefing attempt per participant/reporting day when an event occurs. `userId` joins users. `caseId` associates fictional patent context; it does not mean an individual case is adjudicated by the briefing workflow. `day`, `date`: simulated event time. `team`: inherited grouping. `baselineMinutes`: matched manual effort assumption. `draftMinutes`, `reviewMinutes`, `correctionMinutes`: assisted total effort components. `status`: Approved, Needs review, Rejected. `unsupportedFinalClaims`: synthetic issue count; approved fixtures have zero. `criticalIssueCovered`, `sourceCheckComplete`: synthetic review indicators. `reviewerId`: fictional reviewer identifier. `simulatedApiCost`: invented illustrative cost, not a vendor price or actual expenditure.

### issues.csv

`day`: opened day. `closedDay`: resolved day or null. `type`: source conflict, near miss or prompt quality. `severity`, `team`, `summary`, `resolution`: invented incident context. One blocked near miss is not a confirmed exposure. There are no confirmed exposures in the fixture; that is not evidence of safety in a real system.

### surveys.csv

`userId`, `team`, `day`: respondent and timing. `clarity`, `usefulness`: fictional 1–5 ratings. Only surveys at or before the reporting day enter metrics.

## Dashboard formulas

- Eligible = participants with eligibleDay ≤ selected day, after team filter.
- Activated/trained = eligible participants whose corresponding date has occurred.
- Recent activity = distinct participants with an attempt during the trailing 14 days, including reporting day.
- Repeat use = participants with Approved attempts on at least two distinct reporting days ÷ eligible participants. This denominator can increase as the cohort expands.
- Approved output rate = approved attempts ÷ all attempts through reporting day.
- Total assisted effort = draft + review + correction, across all attempts, including rejected/pending attempts. This avoids dropping unsuccessful work from the effort denominator.
- Effort reduction = (sum matched baseline − sum assisted effort) ÷ sum matched baseline. This differs from the ratio of medians.
- Net time recovered = (sum baseline − sum assisted effort) / 60. Negative values remain negative. Does not include training, implementation, office hours or program administration; it is task effort, not net program ROI or cash savings.
- Median effort = middle value (mean of middle two for even sample sizes).
- Governance clarity = eligible survey respondents rating clarity ≥4 ÷ eligible respondents who have responded by the reporting day. Display sample size.
- Resolution time = arithmetic mean closedDay − day for issues closed by the reporting day. Open issues are excluded from the mean and reported separately.
- Metered cost = sum simulatedApiCost; cost/attempt = that sum ÷ all attempts. Excludes subscription and labor. No real API calls are made.
- Missing observations display as an em dash, not a fabricated zero.

## Source references

- https://catalog.data.gov/dataset/open-data-portal-odp-patent-file-wrapper-pfw-api-search-application-data-continuity-docume
- https://data.uspto.gov/apis/patent-file-wrapper/application-data
- https://www.uspto.gov/patents/basics/patent-process-overview
- https://www.uspto.gov/trademarks/basics/trademark-process
- https://www.copyright.gov/registration/
- https://www.uspto.gov/sites/default/files/documents/MPEP-similarity-search.pdf
- https://www.uspto.gov/sites/default/files/documents/og-designvision-2025-07-16.pdf

Source pages consulted 22 October 2026. They support process context, not the invented activity or numerical outcomes.
