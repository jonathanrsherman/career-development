# Patent Workflow Adoption Monitor

Version 2 adds a **15,000-person access plan**: 14,000 employees plus 1,000 of 2,000 contractors, using Jonathan’s planning assumptions. Access includes monitoring, evaluation and analytics. Detailed workflow measurement remains a 300-examiner pilot with 6,000 applications. These populations use separate denominators.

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

The original handoff fixture is preserved in `data/`. Version 2 in `data-v2/` preserves its task observations, remaps pilot memberships to sourced examination-group names, and adds a 15,000-person workforce access roster:

- Dataset `SYN-USPTO-ROLLOUT-V1`, version `1.0.0`, seed `20261023`.
- 300 fictional examiners, 6,000 fictional applications, nine Technology Centers plus the Central Reexamination Unit; 30 pilot examiners per group is a scenario allocation.
- 30-day baseline plus 90-day rollout, June 26–October 23, 2026.
- Fixture cutoff October 23, 2026, 23:59 UTC (19:59 America/New_York). This is a scenario cutoff, not evidence of live collection.
- 23 relational tables, CSV extracts, SQLite database, manifest hashes, and validation output in `data-v2/`.
- Source passages are fictional. No real patent application, confidential record, agency system, or employee data was used.

The 14,000 employee / 2,000 contractor staffing figures are user-provided planning assumptions, not verified current headcounts. All 14,000 employees and half the contractors are in the access plan. The remaining employee roles are unspecified; this does not classify all staff as patent examiners. Current enabled access is modeled separately from the target. The fixture’s wave invitation totals are 20, then 100, then 300 cumulatively across examination groups. The proposed pilot plan (20 in 2 units, then 100 in 4 units) is deliberately labeled separately.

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

The CIO and analyst views expose aggregates. The simulated supervisor view is fixed to TC 1600. The examiner’s own-docket experience remains in the companion app; this monitor has no examiner identity picker, raw employee rows, or leaderboards.

**This is not real authorization or formal privacy protection.** The selector is explicitly simulated. Repeated-query reconstruction protections, real identities, approved scopes, immutable audit trails, retention controls, and deployment security require separate production engineering.

## Files and validation

- `build-kit/`: untouched generator, validator, schema, configuration, dictionary, and metric contract copied from the handoff.
- `data/`: preserved original fixture.
- `data-v2/`: current SQLite/CSV fixture, workforce access roster and updated manifest.
- `reference/`: rollout assumptions and sourced Technology Center / subject labels.
- `revisions/v1/`: previous application files for comparison.
- `data/kpi_checks.json`: evaluator answer file; read by tests only, never by the app or charts.
- `analytics.py`: deterministic source-table calculations and suppression.
- `server.py`: local static assets and read-only aggregate/report exports.
- `public/`: interface, supplied logos, and OpenAI Sans.
- `tests/test_analytics.py`: arithmetic, temporal, privacy, and export tests.
- `validation/`: combined checks and browser verification notes.
- `BRIEFING_STORY.md`: the three-slide executive narrative and focused demonstration outline.

```sh
python3 build-kit/validate_dataset.py data-v2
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

## Version 2 branding and source reference

Assets were copied from `Downloads/OpenAI Government - AI Enablement Lead`: OpenAI (Black).webp, USPTO Logo #2.svg (the existing seal treatment), and the OpenAI Sans font family. The approved neutral/sage theme is retained. No separate color specification was supplied in that asset folder.

The UI uses one sidebar disclosure: “Illustrative scenario / Not live USPTO data.” Repeated synthetic labels and the footer disclaimer have been removed. Machine-readable source provenance remains intact.

The group hierarchy follows the [USPTO Office of the Commissioner for Patents](https://www.uspto.gov/about-us/organizational-offices/office-commissioner-patents), reviewed October 23, 2026. It covers nine Technology Centers and CRU. Subject labels are abbreviated summaries; they are not art-unit numbers. Names are sourced; adoption rates, staffing allocations and access progress are modeled.

`prepare_rollout_v2.py` reproduces the group remapping and workforce roster from preserved v1 data. It intentionally refuses to overwrite `data-v2/`. The analytics engine reads v2 by default. The original global paired-effort and review calculations are unchanged; center-level breakdowns reflect the new membership mapping.

## Journey-first dashboard update

The first section of Executive Overview and Adoption & Enablement implements the seven-stage [Figma journey](https://www.figma.com/design/eUb8hFPneDmZGMTXQXfW9H/My-Diagrams?node-id=243-2): docket/intake, claims, search, assess/action, response/reassessment, allowance/signing, and issuance. Conditional routes retain the direct allowance path and reassessment loop.

Stage measures are reviewed-use coverage among current case owners, not opportunity-adjusted weekly adoption or authoritative stage-transition rates. The map excludes design and CRU cohorts because the supplied map is scoped to utility patents. People can own cases in multiple stages; stage headcounts must not be summed. Current stage can postdate a recorded review. Stage dialogs expose the numerator, denominator, window, work, records, owner, applicant touchpoint and review boundary. Small stage cohorts suppress the entire breakdown.

Executive headlines now show people in the access plan, enabled access, distinct workflow users and applications reviewed. Adoption headlines show repeated use, its nonadopter complement, median invitation-to-first-reviewed-use observed within the window, and examination groups meeting the illustrative 70% repeat-use target. These groups are Technology Centers/CRU, not geographic offices. No unsupported time-to-full-adoption forecast is provided; the 90-day plan is presented separately. Support & reinforcement begins with that plan.

The supplied USPTO wordmark replaces the seal. Original v2 UI and analytics files are preserved in `revisions/v2/`. The task data is unchanged. There are 29 analytical tests after this update.
