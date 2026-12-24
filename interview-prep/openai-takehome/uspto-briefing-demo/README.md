# USPTO CIO briefing demonstration — synthetic source pack

**Version 1.0.0 · seed 42 · synthetic training material only**

This pack teaches one specific workflow: turn weekly operational tables and three role-based updates into a source-grounded CIO briefing, then verify the calculations, reconcile conflicting statements, and assign clarification actions before a human authorizes the next step.

No real people, patent applications, agency performance data, or confidential information appear here. The three units are fictional. This is a constructed management scenario, not a representation of the USPTO's actual systems or operating practices.

## What an item means

An item is **one internal patent-operations briefing-support work request**: a request to assemble or verify operational information for management. It is not a patent application, examination, claim, patent grant, or legal decision. Queue counts and quality samples consistently use this same definition. Do not describe these numbers as the USPTO patent backlog or patent quality.

Weeks run October 10–16 and October 17–23, 2026. The reporting cutoff is October 23 at 5:00 p.m. Eastern (UTC−04:00). Future due dates are permitted; future source updates are not. The reporting cutoff is part of the fictional scenario and need not be the current wall-clock time.

## Folder structure and input boundary

```text
uspto-briefing-demo/
├── README.md                           # facilitator guide; do not upload
├── scenario.json                       # generator configuration; do not upload
├── sources/                            # ONLY this subtree is model input
│   ├── operational_metrics.csv
│   ├── quality_reviews.csv
│   ├── issues_and_actions.csv
│   ├── updates/
│   │   ├── operations.md
│   │   ├── technology.md
│   │   └── workforce.md
│   └── reference/
│       ├── metric_dictionary.json
│       ├── briefing_rules.json
│       └── ownership.csv
├── evaluation/                         # evaluator only; never upload
│   ├── expected_findings.json
│   └── validation_report.json
└── scripts/
    ├── generate_dataset.py             # additional reproducible generator
    └── validate_dataset.py
```

The nine files beneath `sources/` are the complete source pack. Keep their filenames and record IDs. If your ChatGPT environment does not accept a particular file type, supply its exact text with its relative filename and preserve IDs; do not include configuration or evaluation material. Use an approved ChatGPT environment and the file/text input methods available there. Do not upload this whole project directory, this README, or a ZIP containing evaluation files.

No answer labels or scoring guidance are hidden in the source files. Source evidence naturally includes contradictory statements, blank dates and dated reports; finding those is the exercise.

## Live demonstration

1. Start a fresh ChatGPT conversation and supply only the nine source files.
2. Explain the audience and purpose: a concise CIO briefing supporting a human pilot decision.
3. Run the prompt below. Let ChatGPT calculate from the tables and cite the evidence.
4. Run the verification prompt; inspect the underlying CSV rows and paragraphs yourself.
5. Ask role owners to resolve the remaining facts. A prepared briefing is not pilot authorization.
6. After saving the model's response, evaluate it separately using `evaluation/expected_findings.json`. Never paste the key into the demonstration conversation.

### Initial prompt

> Using only the attached synthetic sources, draft a CIO patent-operations management briefing at the cutoff in briefing_rules.json. Follow its sections and word limit. Calculate weekly queue change and aging count/share changes from operational_metrics.csv. State quality sample sizes, periods and limitations. Cite exact row or paragraph IDs for factual statements. Separate reported observations, possible causes, proposed actions and unresolved questions. Identify conflicts, missing dates and evidence freshness problems. Give each clarification action a role owner; retain missing dates as not supplied. Do not invent facts, infer causation, or authorize the pilot. Include a short human-verification checklist.

### Verification prompt

> Audit your draft against the supplied sources. For each quantitative statement, list the source row IDs, formula, numerator, denominator and result. Verify queue reconciliation and period continuity. For each readiness or action claim, show supporting and contradictory evidence. Apply the freshness rule using the reporting cutoff, updated_at and period_end. Flag unsupported claims or dates and revise the briefing. Do not silently resolve contradictory evidence. State what still requires a human decision.

### Suggested 15-minute workflow walkthrough

| Time | Activity |
|---|---|
| 0:00–2:00 | Introduce the recurring briefing task, audience, pain points and expected output. |
| 2:00–4:00 | Show the three units, two weeks, item definition and source IDs. Explain input boundaries. |
| 4:00–8:00 | Supply sources and run the briefing prompt live in ChatGPT. Explain the actions as you take them. |
| 8:00–12:00 | Audit calculations and citations; identify conflicting readiness, missing dates and freshness limitations. |
| 12:00–14:00 | Revise the briefing; name the owners and the human decision gate. |
| 14:00–15:00 | Recap what participants can repeat and what a pilot would measure. |

Jonathan remains visible in the recording. The separate five-minute sponsor briefing should frame the pain, proposed workflow, expected value, responsible adoption, and pilot request. This source pack supports the live workflow; it does not replace either required recording. Track remaining preparation time against the four-hour assignment limit.

## Facilitator answer summary — keep out of model inputs

- Closing queue: **3,276 → 3,417**, a rise of **141 items (4.30%)**. This is growth, but below the illustrative 5% escalation threshold.
- Latest-week flows: use the generated answer key for incoming, completed and other exits; they reconcile exactly to the change.
- Work aged 91+ days: **291 → 399**. Share: **8.88% → 11.68%**, an increase of **2.79 percentage points** using unrounded values. This exceeds the illustrative two-point aging threshold. Subtracting rounded displayed shares can give 2.80; use full precision before rounding.
- Operations claims restored access and readiness; Technology says validation is incomplete. Both updates have the same timestamp, so recency does not settle the conflict. Readiness remains unresolved.
- Workforce reports **18/20 trained (90%)**; an agreed make-up session has no due date. There is exactly one blank agreed-action due date in the issue table. The unconfirmed restoration ETA is an additional unresolved fact, not another agreed action with a blank date.
- UNIT-C's quality update is **170 hours old**, exceeding the **168-hour** freshness limit, and concerns the prior week. The other two reports cover the latest week. Small non-random work-item samples cannot establish agency-wide or patent-quality outcomes.

The full answer key includes calculations, cited evidence, required human actions, unsupported conclusions, and scoring. Projected value and escalation thresholds are illustrative assumptions, not measured USPTO outcomes or official policies.

## Reproduce and validate

Python 3 standard library only; no packages or network access required.

```sh
cd /Users/jonathanrsherman/Documents/cursor/openai-takehome/uspto-briefing-demo
python3 scripts/generate_dataset.py
python3 scripts/validate_dataset.py
```

Generation reads `scenario.json`, creates numerical records first, and then derives numerical narrative statements and evaluation values from them. Deliberate readiness assertions and missing facts are separately authored teaching conditions. The same configuration and generator produce byte-identical source files and answer key. The validator returns exit code 0 for PASS and 1 for FAIL and writes `evaluation/validation_report.json` with checks and SHA-256 input hashes.

Validation covers exact CSV schemas, metadata, unique IDs, reference integrity, role ownership, reporting windows, nonnegative counts, queue/aging reconciliation, cross-week continuity, quality denominators, timestamp freshness, explicit scenario conditions, answer calculations and exact regeneration. Deliberate contradictions, missing dates and stale evidence are expected conditions; arithmetic errors, dangling references, unauthorized narrative changes or additional missing dates fail validation.

Verification result for version 1.0.0: **355/355 checks passed**, with all five teaching conditions recognized. Four separate corrupted copies (queue arithmetic, dangling reference, extra missing action date, invalid quality denominator) were correctly rejected. Those copies were temporary and are not model inputs.

The pack is intentionally versioned, not an unrestricted scenario engine. A new seed can vary counts within this fixed calendar and schema. For a new scenario, copy the directory, increment `pack_version` and `source_version`, update the generator/validator if changing periods, units or conditions, regenerate, and validate. Refresh this facilitator summary if numbers change. Preserve the old pack for comparability. Do not manually edit generated sources without making and versioning the corresponding generator change.

## Adoption measurement to carry into the Studio

Measure this workflow, not generic logins: the proportion of trained participants who produce two independently reviewed briefings; total preparation effort including checking and corrections; citation accuracy; conflict/missing-date detection; unsupported claims remaining after review; and time to resolve clarification requests. Collect a manual baseline and compare equivalent tasks. Treat improvements as pilot hypotheses until measured. This pack contains no real adoption or ROI measurements.
