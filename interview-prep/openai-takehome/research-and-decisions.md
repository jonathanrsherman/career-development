# OpenAI take-home — research and decisions

Research date: October 22, 2026. Deadline supplied by Jonathan: Monday, October 26, 1 p.m.; Eastern time assumed, not independently confirmed from recruiter email.

## Preparation ledger

- Jonathan reports approximately 15 minutes already spent.
- Focused initial research began October 22 at 12:08:54 p.m. Eastern. Reserve 5 minutes for this research and synthesis block (rounded up).
- Conservative total after this block: 20 minutes; remaining ceiling: 220 minutes.
- All further preparation, including research, design, rehearsal, recording and review, must fit the remaining budget. Track actual blocks; do not treat the estimate as proof of recruiter policy on accounting.

## Selected direction

Jonathan confirmed USPTO leadership briefing preparation. Proposed title: From program updates to a leadership briefing you can verify.

Assignment facts: hypothetical ChatGPT Enterprise rollout to 15,000 staff; 60-minute workshop; five-minute sponsor video with an artifact (deck maximum three slides); fifteen-minute workshop-opening video with live ChatGPT demonstration. Jonathan personally presents with face visible throughout both recordings.

15,000 is an exercise assumption, not a verified USPTO staffing figure. No actual USPTO ChatGPT Enterprise deployment is established by this research. Codex supports preparation; live instruction uses ChatGPT.

## Verified agency context

USPTO grants patents and registers trademarks. Copyright registration belongs to the U.S. Copyright Office at the Library of Congress. USPTO also has copyright policy responsibilities; do not confuse policy with registration.
Source: https://www.uspto.gov/trademarks/basics/trademark-patent-copyright

Patent workflow, simplified: filing/completeness review → technology-center assignment → examiner review and prior-art search → office action → applicant response/amendment → further examination, allowance or other disposition. Appeals and continued examination create additional branches. Examiners determine whether applications meet requirements.
Source: https://www.uspto.gov/patents/basics/apply

Trademark workflow, simplified: application → examining-attorney review and conflicting-mark search → office action/resolution as needed → publication/opposition and registration requirements. Exact path depends on filing basis. This is background, not the selected demo.
Source: https://www.uspto.gov/trademarks/basics/trademark-process

The patent dashboard reports application inventory, first-office-action pendency, total pendency, staffing and other operating indicators. Unexamined inventory differs from total pending inventory. First-action pendency differs from time to final disposition. Preserve metric definitions and reporting periods; do not combine them as a single “backlog” number.
Source: https://www.uspto.gov/dashboard/patents/

## Documented AI examples

- PE2E includes More Like This and Similarity Search. DesignVision provides AI image-based prior-art search for design patent examiners; its notice describes search recordation and security controls. This is specialized search assistance, not evidence of autonomous patent grants.
  Source: https://www.uspto.gov/sites/default/files/documents/og-designvision-2025-07-16.pdf
- ASAP explored automated pre-examination searches and earlier prior-art notices. The current page explicitly says the program is closed. Do not describe it as accepting applications. The page contains differing historical cutoff references; omit exact cutoff dates from the presentation.
  Source: https://www.uspto.gov/patents/initiatives/automated-search-pilot-program
- An April 2, 2026 USPTO announcement describes trademark image-search beta and Class ACT, which assigns international classes, design-search codes and pseudo marks to support preprocessing/searchability. The same announcement scheduled a mark-description/color-claim generator; that announcement alone is not confirmation of its subsequent launch.
  Source: https://www.uspto.gov/subscription-center/2026/trademarks-introduces-ai-features-make-your-experience-easier

## Proposed workshop scenario — fictional, not observed agency practice

Audience: managers and cross-functional leaders supporting patent operations.

Three short fictional inputs:
1. Operations update: workload, progress, and an unresolved dependency.
2. Workforce/training update: readiness, capacity, and an owner/date.
3. Technology update: search-tool rollout readiness, including a status that conflicts with another update.

Workflow: select approved inputs → extract facts with source labels → surface gaps/conflicts → draft leadership briefing → verify claims against inputs → obtain owner clarification → approve for circulation.

Output: one-page draft containing progress, risks, decisions requested, owners, dates, source references and unresolved questions. ChatGPT must not invent missing owners, deadlines or causal explanations.

Human validation moment: compare conflicting statements side by side, preserve the uncertainty, and request clarification rather than silently choosing a version. If the model flags the conflict correctly, demonstrate verification; do not depend on the model making a mistake.

Core responsible-adoption consideration: a polished summary can hide unsupported assertions or unresolved contradictions. Require claim-to-source review before circulation. Use explicitly fictional materials in training; real deployment requires approved inputs and the agency-approved environment.

Value hypothesis: less briefing preparation effort with equal or better factual traceability. No measured productivity improvement is claimed. Pilot measures: end-to-end preparation time including review, unsupported-claim count, critical-issue coverage, and manager usefulness rating.

Observable learning outcomes: participants can supply bounded source material, request a structured briefing, trace a claim to a source, identify a contradiction or missing fact, and revise/approve a draft.

## Storyboard direction for subsequent Figma work

1. Need and value: recurring updates → a leadership briefing managers can verify.
2. Workflow in practice: three inputs → extraction and synthesis → source check → human approval; show one concrete conflict.
3. Enablement and sponsor ask: workshop outcomes, review rule, small pilot and measures.

Suggested remaining allocation (220 minutes): source pack/prompts/demo verification 45; compact visual reference and Figma storyboard/artifact 45; timed speaking outlines 25; rehearsal 25; Jonathan's recording/playback 60; contingency 20.

## Figma work completed October 22

- Design session measured 12:13:46–1:34:27 p.m. Eastern: approximately 81 minutes, exceeding the original 45-minute design allocation.
- Updated conservative preparation total: 15 minutes prior work + 5 minutes research + 81 minutes Figma = 101 minutes. Remaining: approximately 139 minutes (2 hours 19 minutes), less any additional user preparation not logged.
- Brand page 61:245 now contains five editable reference boards: identity, project palette, typography, presentation structure, logo reference. Official website wordmark vector and original Blossom spacing diagram included. OpenAI Sans is unavailable; Inter is explicitly disclosed as the working substitute. Public source does not establish a complete official palette or internal slide template; project choices are labeled.
- Workflow page 208:212 now contains eight editable boards: workflow map, fictional source pack, prompts, three sponsor storyboard panels, timed workshop plan, research/assumptions.
- AvePoint deck inspected for narrative sequence and visual hierarchy. Its company facts, metrics, claims and branding were not reused.
- Visual screenshots revealed clipped horizontal rows; corrected their auto-layout sizing and verified both pages afterward. All text is editable; logos are vectors. No flattened screenshot deliverables.
- Native Figma Slides presentation remains to be built. The three sponsor panels are storyboard content, not the final slide artifact. Live ChatGPT feature check and rehearsal remain outstanding.
- State/IDs: figma-state.json in this directory.
- Suggested remaining allocation: ChatGPT demo check 25 minutes; final three slides 25; speaking outline/rehearsal 25; Jonathan recording/playback 50; contingency 14. Reduce scope if elapsed time exceeds allocation.

## Design references and pending work

### Additional patent diagrams — October 22

- Added editable boards 09 customer journey (219:2), 10 documented current-state AI (219:114), and 11 proposed OpenAI review cycles (220:2), to the right of the original eight boards. Screenshot and text-bound checks passed.
- Typical U.S. utility journey includes filing, examination/response, allowance/issuance, RCE/appeal/abandonment and maintenance. Applicant needs are explicitly hypotheses.
- Current-state sources: USPTO October 24, 2025 Similarity Search memo; August 14, 2025 SimSearch article; July 2025 Design Vision notice. Distinguish utility/plant search requirement from design image search. Closed ASAP pilot excluded from active process.
- Future workflow is a proposal requiring authorization and engineered integrations. Human gates verify inputs, evidence and final action; Codex supports reviewed tooling and evaluations. Leadership briefing remains the selected take-home workflow.
- Diagram session started 18:03:35 UTC; approximately 6 minutes through creation and validation. Add to earlier 101-minute ledger; intervening font/motif work and other user preparation are not included, so remaining time is less than approximately 133 minutes.

- Brand reference target: https://www.figma.com/design/rHu9YvPmSyu1FTFE4Jk3gl/Claude-Designs?node-id=61-245
- Research/storyboard target: https://www.figma.com/design/eUb8hFPneDmZGMTXQXfW9H/My-Diagrams?node-id=208-212
- AvePoint reference: https://www.figma.com/slides/UCTcAZMFaOkrP30LUe95wK/AvePoint?node-id=1-152
- Figma destination pages were empty at inspection; existing content elsewhere was preserved. Completed frame IDs are recorded in figma-state.json.
- Verify the actual ChatGPT features available in Jonathan's recording workspace before scripting UI actions.
- Scope the brand reference to the assignment; an exhaustive brand book is deferred to preserve the four-hour cap.

### Workflow restyle — October 22
- Inspected reference nodes 153:5 and 186:682. Rebuilt the three diagrams in place with compact stage cards, owner labels, output/gate bars and routed review loops. Original details preserved at x6100 in reference boards 222:2, 222:193 and 222:329.
- Figma remote runtime could not load locally installed Sans Regular; revised diagrams use Inter. Originals retain their existing typography. Screenshots and text bounds checked.
- Restyle session approximately 3 minutes (18:48–18:51 UTC). Slides template not yet supplied; no slide deck created in this pass.

### Widescreen formatting — October 22
- All 14 boards on page 208:212 are now exactly 2560 × 1440 (16:9), ordered in a three-column grid. Existing frame links retained.
- First eight boards reflowed to wider layouts; three compact maps retain their layout; dense reference diagrams proportionally fitted without cropping. All content remains editable. Inter used for reflowed text because the remote runtime cannot load local Sans.
- Checked representative screenshots and text containment; expanded two reference cards to fix overflow. These are Design frames ready for Slides transfer, not native Slides objects. Approximately 3 minutes additional formatting work.
