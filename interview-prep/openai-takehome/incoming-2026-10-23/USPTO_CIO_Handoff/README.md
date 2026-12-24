# USPTO workflow and CIO dashboard handoff

Start with USPTO_CIO_Handoff.docx for the complete narrative, or USPTO_CIO_Handoff.md for the editable Codex version. Then give Codex build-kit/BUILD_BRIEF.md and the entire build-kit directory.

## Included

- Complete examiner workflow and technical handoff
- CIO business context, controls, RACI and eight stage change plan
- Ninety day engagement with readiness and decision gates
- Dashboard pages, filters, role boundaries and acceptance criteria
- Sixteen metric definitions and a machine readable metric contract
- Proposed SQL contract and field level data dictionary
- Offline seeded synthetic dataset generator and validator
- Prebuilt synthetic SQLite and CSV fixture with 300 examiners and 6000 applications
- Manifest, hashes, KPI calculation checks and validation report

## Use the supplied fixture

The generated directory already contains validated data. Load its manifest and SQLite or CSV tables; preserve the synthetic labels. kpi_checks.json is a test answer file, not a chart data source or assistant input. The 12 synthetic units and three synthetic centers are not an official USPTO organization inventory.

## Rebuild without overwriting

From build-kit, run:

    python3 generate_dataset.py --out regenerated
    python3 validate_dataset.py regenerated

Use a new output directory if regenerated already exists. Generation and validation use Python standard libraries only and make no network or AI calls. scenario_config.json controls dimensions, seed and illustrative rates. The pricing parameters are not actual provider prices.

## Boundaries

This package builds context for a future dashboard. It does not create or deploy that dashboard, modify the examiner site, connect agency systems, create API keys or activate reminders. No actual personnel information or private saved user activity is included. Real headcount, licenses, adoption, incident rates and legal approvals must come from designated owners. Proposed targets and cohort sizes require sponsor validation.

The standalone examiner assistant is a ChatGPT handoff, not an in-site live model. Setup controls are browser-only drafts. Enterprise ingestion, authorization and the real ChatGPT host conversation need separate implementation and verification.
