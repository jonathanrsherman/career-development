# Build the USPTO CIO adoption dashboard

Read ../USPTO_CIO_Handoff.md first. Implement a new synthetic BI application named Patent Workflow Adoption Monitor. Do not replace or modify the examiner site, use its private data as fixtures, create keys, activate schedules or connect real agency systems. The current examiner site is the companion operational workflow, not the CIO dashboard.

## Deliverables

Build an executive overview, adoption and enablement funnel, workflow outcomes, quality and governance, cost and reliability, support and reinforcement, and evidence and data health views. Use the provided relational data; do not invent optimistic KPI constants. Preserve explicit synthetic labels, cutoff, source method, sample sizes and missingness. Exports must retain selected filters, suppression and metric definitions.

Start with the standard library generator and SQLite or an equivalent deterministic analytical layer. Run:

    python3 generate_dataset.py --out regenerated
    python3 validate_dataset.py regenerated

Use scenario_config.json to change the seed or size. Use a new output directory for every generation; existing database outputs are deliberately not overwritten. The generator is an offline engineering fixture and has no API or billing dependency. The SQL contract is not a migration to run against the existing examiner database.

## Data and calculations

Use enterprise_schema.sql as the exact field contract. Treat CSV empty values as null. Load the manifest before tables and reject unsupported dataset IDs or schema versions. Restrict every join to the chosen dataset and historical membership or assignment interval. Use event IDs for deduplication, not aggregate counts. Separate reported, instrumented, authoritative and synthetic provenance; all supplied values are synthetic.

Start by reproducing generated/kpi_checks.json from source tables. These are fixture answers for calculations, not a source for chart constants. Show meaningful weekly adoption only after joining eligible enabled users to opportunities for the same window. Distinct eligible examiners are the base denominator. Training attendance, observed competence, an assigned seat and a completed reviewed cycle are separate stages.

Compute paired effort difference as median of per-pair differences. Do not substitute difference of aggregate medians. Total paired time recovered is sum of differences divided by 60 for included nonoverlapping scope; it is not predicted agency capacity. Do not multiply by 6000 applications. Current generator pairs are declared synthetic comparable task observations, not a causal experiment.

The generator covers skewed docket sizes, multiple rollout waves, incomplete access and training, nonusers, first and repeated use, source mismatches, ordinary external waiting, reopened findings, pending barriers, missing tokens, negative effort pairs and incidents. Additional isolated acceptance fixtures must cover reassignment, revocation, late events, duplicate deliveries, actual zero tokens and complementary privacy suppression. Do not claim the generator alone tests those cases.

All source and snapshot records use stable versioned references. Evidence in a finding must be a member of its input snapshot. Keep evaluator answer files outside any ChatGPT retrieval pack. The fixture provides incident failures so the UI cannot simply show a green rollout success.

## UI and roles

Use the established OpenAI Sans typography and supplied logos, quiet neutral surfaces, accessible text labels for status colors and optional short color footer artwork. Prioritize readable decision information over decorative charts. Provide drill through from a metric to its definition, filters, denominator, provenance and supporting rows.

Roles are proposed: examiner own docket, supervisor authorized unit, analyst deidentified data, and CIO aggregated cohorts. A demo role picker must be labeled simulated, never described as real authorization. Do not expose employee leaderboards, confidential application text, raw conversations or small groups in executive exports. Suppress groups below the proposed 10-examiner threshold and complementary cells that could reveal them; this threshold needs privacy owner confirmation.

## Controls and acceptance

Every card shows observation window, value and unit, denominator or sample, comparator, freshness and missingness. Unknown, zero and not applicable differ. Normal applicant waiting is not counted as established internal delay. Source current stage, examiner attestation and authoritative transition are separate concepts. Checklist completion does not create an official transition.

Quality and safety can override adoption targets. Cost cards must identify simulated pricing and missing license allocations. Token reductions require actual comparable counters in production. Do not sum all chart medians or average rates without denominators.

Build tests for dataset isolation, role and case boundaries, temporal membership, idempotency, missingness, paired metrics, reopened episodes, zero denominators, stale feeds, suppression and export consistency. Verify both positive and unfavorable trends. Keep an explicit gate decision log with evidence and decision owner; do not autoapprove rollout gates.

Production readiness requires a separate authorization boundary, approved identities and sources, privacy and records review, accessibility testing, incident response, observed load and recovery tests, and an authenticated incremental data export. The current demo's bounded queries and browser-only setup drafts are not an enterprise ingestion service. Document integration gaps rather than implying an existing PE2E API or agency ChatGPT license deployment.
