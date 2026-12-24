# Patent Workflow Adoption Monitor

A read-only, local BI dashboard for the USPTO CIO take-home demonstration. It measures adoption of **one patent examiner’s Patent Review Bottleneck Resolver workflow**, using a department-scale synthetic fixture. The existing examiner app is a separate companion and has not been changed.

## Open it

Open **http://127.0.0.1:4174** while the local server is running. If it is unavailable, double-click `Start Monitor.command`, or run from this directory:

```sh
python3 server.py --port 4174
```

Keep the terminal open. Stop with Ctrl+C. Python 3.9+ is required. No package installs, API keys, external services, or model charges are required. The server binds only to loopback and serves the `public/` directory plus aggregate reporting endpoints. Do not start a generic file server from the repository root: it would expose raw fixtures.

## What was built

Seven views: executive overview; adoption and enablement; workflow outcomes; quality and governance; cost and reliability; support and reinforcement; evidence and data health.

Interactions include cohort and period filters, source-aggregate tables, unit heat shading, metric evidence dialogs, an explanatory examiner journey, recorded synthetic gate decisions, a 30/60/90-day engagement roadmap, a briefing guide, and CSV exports preserving the active filters and definitions. There are no simulation sliders, fabricated live connections, automated approvals, or gamification.

The dashboard links to the companion workflow at https://patent-examiner-briefing-demo.return-recor-9116.chatgpt.site/. It does not modify that app, its identity, data, or operations. ChatGPT remains the required live workflow demonstration; this monitor supports the adoption story.

## Dataset

Regenerated from the supplied handoff generator, without changing its assumptions:

- Dataset `SYN-USPTO-ROLLOUT-V1`, version `1.0.0`, seed `20261023`.
- 300 fictional examiners, 6,000 fictional applications, 12 fictional units, 3 fictional centers.
- 30-day baseline plus 90-day rollout, June 26–October 23, 2026.
- Fixture cutoff October 23, 2026, 23:59 UTC (19:59 America/New_York). This is a scenario cutoff, not evidence of live collection.
- 23 relational tables, CSV extracts, SQLite database, manifest hashes, and validation output in `data/`.
- Source passages are fictional. No real patent application, confidential record, agency system, or employee data was used.

These cohort sizes are scenario assumptions, not verified USPTO staffing or licensing counts. The fixture’s wave invitation totals are 20, then 100, then 300 cumulatively across synthetic units. The proposed pilot plan (20 in 2 units, then 100 in 4 units) is deliberately labeled separately.

## Headline arithmetic at the full fixture cutoff

| Measure | Synthetic result | Interpretation |
|---|---:|---|
| Enabled seats | 272 / 300 | Approved access is not separately recorded |
| Latest complete-week reviewed adoption | 101 / 272 = 37.13% | Week of October 12; opportunity-adjusted |
| Repeat use | 150 / 272 = 55.15% | Reviewed cycles in at least two opportunity weeks |
| Observed competence | 199 / 226 = 88.05% | Assessed participants; 300 invited |
| Completed reviewed cycles | 2,420 | Not official patent transitions |
| Comparable task pairs | 1,882 | Synthetic matched observations, not a causal trial |
| Median paired effort difference | 5.4 minutes | Median of within-pair baseline minus workflow |
| Summed paired difference | 197.747 hours | Includes negative pairs; no agency extrapolation |
| Tasks requiring more effort | 574 | Retained in all paired calculations |
| Supported sampled claims | 4,609 / 4,770 = 96.62% | 477 sampled reviews; not a patent-quality score |
| Missed critical issues | 16 | Counter-evidence to inspect alongside speed |
| Uncontained high-severity disclosure | 1 | Deliberate fictional scenario requiring a pause signal |

The latest partial week has zero completed cycles in the supplied fixture. It remains visible and is marked partial. Do not interpret the generator’s bursts and gaps as an observed real-world engagement pattern.

## Calculation and filter decisions

- Filter the dataset before joining. Resolve memberships and assignments at event time. Check case assignment on both runs and events. Reject unsupported dataset, generator, or event versions.
- Use America/New_York date and Monday–Sunday week boundaries. `occurred_at` determines activity time; `recorded_at` must also be within the selected cutoff. Late events require restatement after ingestion; the current fixture is frozen.
- Deduplicate source event IDs. Conflicting duplicate bodies fail; identical redelivery counts once.
- A completed reviewed cycle needs human-reviewed evidence, a completion event, and nonmissing effort. Held findings can remain; completion is not official progress.
- People readiness measures are as-of cutoff. Workflow activity is in the selected window. Baseline partners may precede that window; pairs are included through the completed workflow task and must share application and scope.
- Meaningful weekly adoption uses eligible enabled examiners with observed positive opportunities in that same week. Unknown opportunity rows are excluded and reported. Repeat use requires two separate opportunity weeks. Missing denominators produce unavailable, not zero.
- Complexity and current-stage filters apply to workflow task outcomes. Case-level opportunity data does not exist, so case-filtered adoption rates, funnels, and unit adoption breakdowns are unavailable. Current stage is a snapshot, not historical stage telemetry.
- Condition changes only the matched active-effort display. It does not remove a baseline partner from a paired comparison. Telemetry coverage changes only cost subtotals; missing calls remain in the coverage denominator.
- Resolution episodes start at a human-verified finding or reopening, not the unverified generator finding timestamp. They end at examiner-reported addressed. Reports without a verified start are excluded and counted in the metric details. Normal external waiting is excluded. Pending episodes are censored at cutoff. Independent resolution verification and authoritative reopening-rate denominators are unavailable.
- Quality is a ratio of supported to sampled claims, not an average of unit percentages. The fixture does not establish population representativeness; correction counts are absent.
- Incident registers and gate records have organization-level scope, independent of unit/case filters. A high-severity confirmed uncontained incident keeps the pause signal visible. No covered-activity denominator supports an exposure rate.
- Cost is a **partial known model-cost subtotal** at invented prices, including known calls on failed runs. Missing model/tool telemetry, license allocation, and separate retry billing prevent full-cost or ROI claims. Baseline token counts are missing, so token savings remain unavailable.
- Feedback is positive when both clarity and usefulness are at least 4/5. Valid responses and response rates remain visible. Sentiment is not compliance.

## Privacy and identity boundaries

All data is synthetic, but the UI demonstrates a proposed minimum 10-examiner cohort. Small cohorts are withheld; if a breakdown includes a small nonempty group, its whole breakdown is withheld to prevent simple complementary subtraction. Metric-specific sample cohorts can also be suppressed. Exports use the same suppression results.

The CIO and analyst views expose aggregates. The simulated supervisor view is fixed to Synthetic Unit 1. The examiner’s own-docket experience remains in the companion app; this monitor has no examiner identity picker, raw employee rows, or leaderboards.

**This is not real authorization or formal privacy protection.** The selector is explicitly simulated. Repeated-query reconstruction protections, real identities, approved scopes, immutable audit trails, retention controls, and deployment security require separate production engineering.

## Files and validation

- `build-kit/`: untouched generator, validator, schema, configuration, dictionary, and metric contract copied from the handoff.
- `data/`: generated SQLite/CSV fixture and source manifest.
- `data/kpi_checks.json`: evaluator answer file; read by tests only, never by the app or charts.
- `analytics.py`: deterministic source-table calculations and suppression.
- `server.py`: local static assets and read-only aggregate/report exports.
- `public/`: interface, supplied logos, and OpenAI Sans.
- `tests/test_analytics.py`: arithmetic, temporal, privacy, and export tests.
- `validation/`: combined checks and browser verification notes.
- `BRIEFING_STORY.md`: the three-slide executive narrative and focused demonstration outline.

```sh
python3 build-kit/validate_dataset.py data
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
node --check public/app.js
```

To regenerate reproducibly without overwriting data:

```sh
python3 build-kit/generate_dataset.py --out regenerated-v1
python3 build-kit/validate_dataset.py regenerated-v1
```

Evaluator answers are outside all browser assets and should never be included in the ChatGPT source pack. There is no need to upload the department-scale database to demonstrate one examiner’s workflow. Use the companion app’s approved synthetic case source pack for that exercise.

## Before production

The demo does not establish an existing agency ChatGPT deployment, PE2E API, or executed MCP connection. Production needs approved identity and source boundaries; privacy, records, and accessibility review; reliable incremental telemetry; incident response; observed load and recovery testing; and authorized human gate decisions. This build is intentionally a local, frozen reporting artifact.
