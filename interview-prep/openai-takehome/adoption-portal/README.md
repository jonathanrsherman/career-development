# USPTO ChatGPT Engagement Dashboard

The active interface now has exactly three connected views:

1. **Executive dashboard** — adoption readiness, projected queue, cost, trajectory chart and clickable stage risk heat map.
2. **Interactive examiner journey** — seven selectable stages with capacity/rework controls, readiness levers, contextual risks, alternate paths, callout dialogs and human decision gates.
3. **Governance & approval roadmap** — proposed 30/60/90 engagement gates, responsible owners, evidence to obtain and hold/revise mechanisms. Checklist selections are planning notes, not official approvals.

Open http://127.0.0.1:4173 and refresh. Run `npm start` from this folder if the local server is not running. Run `npm test` for the active model checks.

## Suggested walkthrough

Start on the executive dashboard and identify the highest-pressure stage. Click **Allowance & review** in the heat map. Increase review capacity and inspect how its queue drops while pressure moves elsewhere and costs rise. Return to the executive dashboard to compare the connected effects. Select **Plan & intake** to adjust access, verification capability and reviewer coverage. Finally inspect the governance roadmap: name the decision owner and evidence needed before expansion.

## Model boundaries

Stage queues are new, explicitly invented planning fixtures; they are not derived from the versioned briefing source pack and must not be represented as real patent application volumes. The source pack remains unchanged on disk. Controls recompute immediately within the local browser; there is no live data feed or agency integration.

Each simulated week processes the stages sequentially, passing successful work downstream within that week. Returned work stays in its stage. Queue conservation is tested. Conditional appeal, abandonment, applicant waiting and cross-stage return paths are explanatory only, not modeled numerically. Queue/effective capacity is a pressure indicator, not a forecast completion time. Adoption readiness is the minimum of access, demonstrated capability and review coverage across ten fictional participants, not observed repeat use.

Cost includes modeled touch effort, support hours and a fictional tool allocation. Capacity changes do not automatically price staffing requirements; feasibility and actual costs need validation. Time-saving assumptions change modeled effort, not throughput. No causal claim is made that ChatGPT improves patent pendency.

Governance gates are a proposed review structure requiring agency validation, not a determination of legally required procedures or a substitute for authorized approval. ChatGPT supports management briefing and change enablement; official examination decisions stay with authorized people.

## Implementation and prior material

Active: `engagement.js`, `engagement-model.js`, `engagement-tests.mjs`, `studio.css`, `index.html`. The supplied logos and local OpenAI Sans remain in use. Prior studio, presentation and gamification code remains on disk for reference but is not loaded or linked in the active interface. There are no badges, missions or separate game screen.

Prior documentation is preserved as `README-studio-v2.md`. New UI state lasts only for the open page session; export a planning snapshot to retain it. Five active tests cover conservation, readiness denominators, downstream flow, cost/throughput separation and gate isolation. Browser verification confirms stage controls update executive metrics and governance checkboxes do not issue approvals.
