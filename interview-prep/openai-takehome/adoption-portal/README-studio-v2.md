# USPTO Briefing & Adoption Studio — version 2

An interactive adaptation of Jonathan Sherman's five Figma maps. The specific workflow is preparing a source-grounded CIO operational briefing, verifying it and establishing recurring reviewed use.

## Open and run

Open http://127.0.0.1:4173.

```sh
cd /Users/jonathanrsherman/Documents/cursor/openai-takehome/adoption-portal
npm start
```

Python 3 serves localhost only. No build dependencies, API keys or package install are required. Refresh an already-open tab to load version 2.

```sh
npm run generate
npm test
```

The generator copies only `../uspto-briefing-demo/sources/`, retains source bytes and creates a manifest, snapshot and normalized reference registry. It does not import the scenario configuration or evaluation answer key. `npm test` checks the active version; `npm run test:legacy` retains the earlier prototype's tests. Earlier files (`app.js`, `content.js`, `metrics.js`, `styles.css`, original `data/dataset.json`) remain on disk for reference but are not loaded by index.html.

## Eight connected views

1. **Briefing dashboard:** unit/week filters, queue and aging changes, quality freshness, calculation pop-up and evidence-linked issue cards.
2. **Customer journey:** seven examination stages with owners, outputs, applicant context and alternate routes.
3. **Current-state AI:** examiner-led search assistance, search recordation, separate design-patent lane and documented evidence limitations.
4. **Future-state briefing:** seven proposed steps, review/correction loops, Codex build lane and implementation boundaries.
5. **Change & adoption plan:** eight steps across three phases, 30/60/90 gates, ownership/RACI, champions, office hours, communications, reinforcement and workshop schedule.
6. **Pilot scorecard:** separate illustrative ten-manager/two-cycle telemetry, support barriers, total-effort measures and editable cost/value assumptions.
7. **Data & evidence:** interactive logical model, source-file pop-ups, record search, exact references, hashes and a source-only download.
8. **Live briefing lab:** copy sources and prompt, open ChatGPT, audit the live response, then record a local approve/revise/hold disposition with reviewer role and rationale.

Every map node opens a keyboard-accessible dialog. Escape closes dialogs; focus returns to the opening control. Maps scroll horizontally on smaller screens. Tables preserve readable column widths. The supplied logos are unchanged, with open space on white. Local OpenAI Sans WOFF2 files provide Regular, Medium and Semibold weights.

## Presentation modes

Use the sidebar selector and **Start presentation**.

- **5-minute sponsor briefing:** three chapters, 90 + 120 + 90 seconds: need/recommendation, workflow/human review, pilot ask.
- **15-minute walkthrough:** six chapters, 120 + 120 + 240 + 240 + 120 + 60 seconds: workflow, inputs, live ChatGPT, verification, reinforcement, commitment.

Cues, timer and previous/next controls remain visible while interacting. Arrow keys change chapters outside form fields; Escape exits the tour. The timer keeps running during a separate ChatGPT tab. Start a tour to reset dashboard filters to all units/latest week. Hide cues when recording if preferred.

The required model execution is live in ChatGPT. The prepared example is explicitly labeled and should only be used as an identified fallback. Keep Jonathan's face visible. The three-chapter sponsor route is a presentation aid; use the agreed executive artifact for the assignment submission. The full studio is a preparation/demo library, not a claim that the entire library fits a three-slide submission.

## Data boundaries

- Operational pack: version 1.0.0, seed 42, three fictional units, weeks ending October 16 and 23, 2026. “Items” are internal briefing-support requests, **not patent applications**.
- All nine sources are copied byte-for-byte and hash-checked. The issues table lacks common source fields by design; the app's normalization assigns `ISSUES_AND_ACTIONS:v1` without modifying that CSV.
- The reference registry holds 41 rows/paragraphs; reference JSON files are retained in the snapshot file manifest.
- `data/chatgpt-sources-only.zip` contains only the nine original source files. Extract it before uploading if needed, or use Copy sources + briefing prompt. No evaluation answers or scenario configuration are included.
- Separate adoption telemetry is invented for a fixed ten-manager pilot. It is not derived from operational workload and is not part of the ChatGPT source pack. The operational workforce example's 20-person cohort is distinct from the illustrative ten-manager adoption pilot.
- Repeat use requires a reviewed output in both cycles. Median effort compares the completed matched task baselines and assisted totals, including review/correction. Work spent on uncompleted attempts is not supplied and is not silently estimated.
- Capacity value is not realized cash savings. Cost fields are fictional editable assumptions, not OpenAI prices. No patent-pendency improvement is claimed.
- Review state is in memory, resets on reload, and can be exported. Approving a briefing is not approving a pilot or a patent. No authentication, live APIs/MCP, scheduled runs, real agency connections, persistent audit service or external writes are implemented.

## Figma fidelity and scope

The web layouts adapt the supplied maps for interactive reading rather than embedding screenshots. Exact design sources:

- Journey: https://www.figma.com/design/eUb8hFPneDmZGMTXQXfW9H/My-Diagrams?node-id=243-2
- Current AI: https://www.figma.com/design/eUb8hFPneDmZGMTXQXfW9H/My-Diagrams?node-id=245-2
- Future briefing: https://www.figma.com/design/eUb8hFPneDmZGMTXQXfW9H/My-Diagrams?node-id=249-22
- Change: https://www.figma.com/design/eUb8hFPneDmZGMTXQXfW9H/My-Diagrams?node-id=252-52
- Data: https://www.figma.com/design/eUb8hFPneDmZGMTXQXfW9H/My-Diagrams?node-id=257-119
- Brand book: https://www.figma.com/design/rHu9YvPmSyu1FTFE4Jk3gl/Claude-Designs?node-id=61-245

Palette: Ink #111111, Paper #FFFFFF, Secondary #595959, Surface #F3F3F1, Human review #DDF5E5, Unresolved #FFF0CB, AI assistance #E9E4FF. USPTO navy is used sparingly for data and links. These are project colors, not a comprehensive official brand specification.

Current-state facts retain source links from the Figma maps. The October 2025 Similarity Search memorandum, OPQA page and ASAP pilot status were rechecked during implementation. The proposed future map is not evidence of deployed USPTO integrations. No Figma files were modified for this update.

## Implementation

- `studio.js`, `studio.css`, `studio-content.js`: active app and content.
- `briefing-metrics.js`: pure metric and review-gate logic.
- `build_briefing.py`: source bundle and illustrative pilot fixture.
- `studio-tests.mjs`: active automated checks.
- `data/briefing.json`, `data/snapshot.json`, `data/briefing-sources/`: reproducible inputs.

Track preparation time against the four-hour take-home limit before expanding scope. Prior total preparation time remains unconfirmed.

## Verification record

Eight active automated tests pass. Browser checks covered source pop-ups, nested record drill-down, unit/week filters, phase selection, cost recalculation, review gating and a held review, source search, and both presentation routes. Mobile layout checked at 390 × 844 with no page-level horizontal overflow; map/table scrolling is intentional. No browser console errors were observed. The source-only ZIP was byte-compared with all nine originals.

## CIO decision challenge

Open `#challenge` or select **CIO decision challenge**. This 3–4 minute audience activity replaces the verification chapter within the 15-minute tour, preserving its total duration.

- Adjust demand, completion capacity, horizon, reviewer coverage and coaching. Queue and adoption illustrations recalculate immediately.
- Add a week-two workload surge or completion shortfall. Inspect the chart and exact weekly arithmetic.
- Save up to three plans for side-by-side comparison and export the scenario record.
- Open original evidence and answer three decision questions. Earn one evidence-check badge per correct decision, with explanatory retry feedback and no speed scoring.
- Reset controls while keeping comparisons, or restart the challenge. All state is session-only and resets on page refresh.

All simulation assumptions are exposed in the interface. No actual sources, dashboard observations or review decisions change. The model does not forecast aging, quality or patent pendency and does not assert that ChatGPT changes throughput. Coaching-to-capability relationships and the eight-hour support allowance are invented teaching assumptions; workload capacity costs are not modeled. Eleven automated tests pass, including recurrence, week-two shocks, nonnegative queues, reviewer constraints and support budgets. Browser checks confirmed live slider changes, plan comparison and mission scoring.
