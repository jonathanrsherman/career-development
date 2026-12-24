# USPTO patent workflow and CIO dashboard handoff

Prepared for Jonathan Sherman and the Codex implementation owner

23 October 2026 | Version 1 | Examiner workflow to department wide adoption measurement

## 1 Executive decision and business need

Recommend a gated 90 day learning and adoption engagement for Patent Review Bottleneck Resolver. Preserve the examiner workspace as the place to review one assigned application and build a separate CIO dashboard to understand adoption, barriers, quality, effort, cost and operational follow through across participating units. Begin with synthetic data; introduce agency data only after the designated authorities approve the environment, access, use case and operating procedures.

The business problem is examination delay combined with the need for reliable, consistent examination. This tool addresses a narrower operational problem: the examiner has to reconcile claim changes, source records, review dependencies and handoffs before determining the next appropriate action. It makes those dependencies visible and records human follow through. It does not perform a complete patent examination or establish that an invention is patentable.

**Business solution.** ChatGPT provides the conversation and accesses the tool through its MCP service. Codex is the development agent that builds the website, service, tests, synthetic data and future BI dashboard. The deployed website runs on Sites infrastructure; Codex is not itself the website frontend or a production database. The CIO dashboard consumes governed event and operational data rather than scraping ChatGPT conversations.

**Why now.** A working demonstration now exists and gives staff a concrete task to evaluate. Public USPTO material describes existing AI search assistance and search recordation requirements [1, 2]. GAO documents continuing examination and quality challenges [3]. Those sources motivate a measured pilot; they do not establish that this particular tool reduces pendency or that USPTO has approved ChatGPT for these records.

**Risk posture.** The present demonstration uses a fictional examiner persona and three synthetic applications. It has no connection to authoritative USPTO case systems. Real application confidentiality, employee information, federal security requirements and consequential examination decisions make production deployment a separate authorization decision. Human confirmation does not by itself establish a low risk or non high impact AI classification.

**Success criteria.** Show reliable source tracing, useful next actions, repeat use, improved comparable task effort and manageable support demand, without unacceptable quality or data exposure. Reduced application pendency is a longer term outcome requiring authoritative records and a credible evaluation design. More logins, more tokens or more completed checklists alone are insufficient.

**Government ask.** Name a CIO sponsor and Patent Operations owner; nominate a bounded examiner cohort and supervisors; authorize appropriate inputs and environment; provide data stewards, security, privacy, records, legal, acquisition and accessibility reviewers; protect training time; approve baseline definitions, evaluation criteria, cost limits and day 30, 60 and 90 decisions. This is a proposed ask, not a recorded agency commitment.

## 2 The examiner tool that exists today

Live demonstration: https://patent-examiner-briefing-demo.return-recor-9116.chatgpt.site/

The interface represents Jonathan Sherman as a demonstration examiner with three assigned synthetic applications. The selected application controls records, findings, checklists, review cycles, measurements, journey and ChatGPT prompts. It is not an actual USPTO assignment or employment record.

| Workspace view | Examiner task | Output and boundary |
| --- | --- | --- |
| Patent Overview | Inspect bottlenecks, exact source passages and proposed next actions | Briefing, Source records and Action checklist subviews; no official case change |
| Patent Analytics | Record review effort and comparable measurements; inspect repeat use and issues addressed | Selected patent metrics, saved history and a small personal docket overview |
| Patent Journey | Locate the application within seven examination stages | Source recorded stage, mapped findings, completed and outstanding work, next possible handoff |
| Tool Runbook | Learn the process and resolve usage problems | Instructions, glossary, troubleshooting, training exercise and public process references |

The demonstration docket contains DEMO-014 Adaptive water sensor at search follow through; DEMO-027 Modular cooling assembly at assessment and action preparation; and DEMO-031 Optical alignment fixture at response verification. These show three classes of friction: current claims versus recorded search coverage; review evidence and accepted signature handoffs; and conflicting receipt status or missing reassessment inputs.

Existing AI search is not presumed incapable of detecting these issues. The demonstration adds an explicit follow through workflow around supplied evidence. A mismatch can justify verification; it does not prove an inadequate search. Missing from the supplied package does not mean missing from the official record. An ordinary applicant response interval is not automatically an internal bottleneck.

**Separate the status meanings.** Verified means an examiner confirmed that a finding is supported by the cited records. A checklist completion records an examiner reported action. Addressed means the examiner explicitly reports resolution after the required checklist steps. A completed review cycle means every finding received a human review disposition and reported effort was supplied; held findings may remain open. None of these means a patent was allowed, issued, rejected or officially advanced.

**New optional features.** The assistant panel prepares a selected patent question with evidence context and observed metrics. The standalone site copies this for ChatGPT; its embedded host path sends a user message to ChatGPT. It does not run a model or generate live answers inside the standalone site. API key, MCP connection, app or plugin, email schedule and task reminder controls save setup descriptions in browser local storage only. They do not collect API keys, create plugins, connect external systems, subscribe inboxes or activate reminders. The four color footers use supplied artwork; logos and OpenAI Sans remain in the site.

## 3 Technical construction and operational handoff

The source checkout is `uspto-briefing` in this project. Source commit at handoff is `48979a111873becda3e49a03bf10d29f4b2002e3`. The current published version includes the optional setup controls and footers. Preserve the existing site identity and private audience when updating it.

| Component | Source location | Responsibility |
| --- | --- | --- |
| Website document | lib/briefing/page.ts | Logos, four navigation views, assistant and sidebar controls; shared standalone and embedded document |
| Interaction and styling | lib/briefing/workspace.js and workspace.css | Atomic case selection, evidence exploration, dialogs, setup drafts, assistant handoff and rendering |
| Synthetic evidence | lib/briefing/examiner.mjs | Three case packages, findings, stages, exact references, human review checks and metric calculations |
| Legacy evidence | lib/briefing/focus.mjs | Retained version 2 packages for earlier saved reviews; do not silently rewrite old references |
| Persistence and identity | lib/briefing/store.ts and app/chatgpt-auth.ts | Signed in user scope, case scope, stored reviews, action and measurement writes |
| HTTP routes | app/api/cases, briefing and workflow | Authenticated docket and case reads; same origin checks on browser writes |
| MCP service | lib/briefing/mcp.mjs and app/mcp/route.ts | Tool discovery, authenticated data tools and the embedded UI resource |
| Database | db/schema.ts and drizzle migrations | D1 tables and additive migration history |
| Deployment | .openai/hosting.json and scripts | Sites identity, MCP capability, Worker build, source synchronization and private publication |

The browser retrieves a case brief and saved activity concurrently. It renders them only when both match the selected case. Changing the patent clears the prior content and closes the assistant while loading. Completed review cycles freeze their reviews. Writes require the signed in account; source inspection remains distinct from mutation.

Four durable tables exist: briefing_runs stores user, case, evidence pack, snapshot, timestamps and reported effort; finding_reviews stores run and finding dispositions, rationale and exact references; adoption_records stores case specific baseline, practice, feedback and barrier notes; patent_activity stores append only action, resolution and comparison measurement events. Current metric queries are bounded demonstration queries, not a department scale warehouse. Browser setup drafts are not in D1 and must never be counted as connected integrations or active subscriptions.

The MCP service exposes 14 tools, including docket listing, exact case evidence, source reading, opening the briefing, selected patent analytics, journey, starting and completing review cycles, saving evidence reviews, checklist actions, resolutions, measurements and feedback. `get_cio_dashboard` is a legacy compatibility alias for selected patent analytics. It is not an existing enterprise CIO dashboard. Preserve the alias or migrate old callers explicitly.

To work locally, use Node 22 or later and the supplied project scripts, restore dependencies, run the additive D1 migrations against a local database and start `scripts/run-framework.mjs dev`. Use local sign in for local QA only. Run `node --test tests/*.test.mjs` and the local HTTP persistence checks in `tests/examiner-http.mjs`. Do not run test fixture writes against the published user database. Build with the Sites build helper and publish through the existing source helper and project ID; never replace production migrations or embed credentials in source, output or browser storage.

Sixteen unit tests passed in the last implementation pass; local HTTP checks covered user ownership, origin enforcement, case isolation, retries, dynamic finding counts, frozen reviews, checklist resolution gates and missing versus zero measurements. Browser checks verified published views, case selection, setup draft labeling, assistant copying and footer rendering. Live ChatGPT embedded rendering and a real end to end assistant conversation have not been verified in this session. There is no production load test, federal authorization or agency acceptance implied by these checks.

## 4 Demonstrate the workflow in 15 minutes

| Time | Examiner activity | What the audience should see |
| --- | --- | --- |
| 0 to 2 minutes | Select Jonathan and DEMO-014 | One examiner, one application, a clear current stage and three grounded follow through checks |
| 2 to 5 minutes | Open the current and prior claim references and search note | Exact source versions; distinguish a coverage question from a patentability conclusion |
| 5 to 8 minutes | Inspect a handoff conflict and open Action checklist | Named contact, unknown target date and concrete verification steps; preserve unresolved facts |
| 8 to 11 minutes | Start a review cycle, record a hold or supported finding, and explain a completion attestation | Human disposition, rationale and source confirmation; no invented action completion |
| 11 to 13 minutes | Open Patent Analytics and Patent Journey | Reported effort and missing baseline remain distinct; review work maps to the application stage |
| 13 to 15 minutes | Open the assistant and runbook; switch to another patent | Case specific ChatGPT handoff, troubleshooting help and isolated application records |

The complete simplified journey is docket and intake, understand claims, search and verify art, assess and act, respond and reassess, allow and sign, and issue patent. Replies and amendments can return a case to interpretation or search. RCE, appeal, abandonment and other paths are conditional. The diagram is not a linear promise of issuance. Authoritative legal procedures control.

In a connected ChatGPT demonstration, ask it to retrieve the selected case and exact sources before interpreting a finding. Require the examiner to provide the disposition, rationale and confirmation before saving. Refresh saved metrics after confirmed writes. If the host integration is unavailable, demonstrate the private site and the copied prompt without presenting the copy action as a live chatbot response.

Do not mark fictional work complete solely to make the screen green. If demonstrating resolution, announce that it is an examiner attestation within a synthetic scenario. The original source package remains unchanged. A reviewed finding that remains on hold is a useful outcome because the unresolved dependency is visible.

The knowledge management pattern is a versioned source registry, a controlled prompt and checklist library, a use case register, and an accountable feedback loop. Skills and plugins can package these methods; they do not grant data access or approval. Autonomous activity should initially be restricted to approved read only retrieval and preparation. A human owns review, resolution attestation and consequential official actions.

## 5 Enterprise context and baseline register

The CIO view measures the rollout across participating patent organizations. It must not reinterpret the demo persona as a real employee or assume every USPTO employee is a patent examiner. A licensed account, an eligible examiner and an application assignment are different denominators.

| Baseline item | Authoritative owner and requested data | Treatment until supplied |
| --- | --- | --- |
| Employees and offices | HR and organizational data steward; effective dated employee and office roster | Unknown for this engagement; do not reuse the earlier exercise assumption of 15000 staff |
| Eligible patent examiners | Patent Operations; role, unit, available workdays and rollout eligibility | Required denominator for reach and adoption |
| Active licenses | Enterprise license administrator; assigned, enabled, revoked and product dates | Count enabled seats at the reporting cutoff, not all historical assignments |
| Current user adoption | Governed application events plus eligible opportunities | Unknown in the real agency; the three case demo is not a baseline |
| Incidents and data exposure | Security and privacy incident system; severity, confirmation, containment and disposition | Distinguish no incidents from no feed and from suspected events |
| Adoption gap | Eligibility, access, training and use data joined by date | Show not reached, blocked access, not trained, first use only and lapsed use separately |
| Existing integrations and data risks | System owner, authorization boundary, access policy, data categories, retention and permitted uses | No assumed PE2E or official case system API access |
| Legal and policy applicability | Counsel, privacy, records, CAIO designee, CISO, acquisition and accessibility owners | Decision register with evidence and expiry dates, not a blanket compliant badge |

For the department scale demonstration, use 300 synthetic examiners, 6000 synthetic applications, 12 synthetic examination units grouped under three synthetic centers, and 120 days of observations consisting of 30 baseline days and a 90 day rollout. These are scenario sizes only. They are not estimates of the entire USPTO workforce or inventory. The data design must allow authorized production counts to replace them.

The present state is fragmented operational context and a working, bounded demonstration with no real agency adoption results. The proposed future state is an approved examiner workflow with auditable events, trusted references and a separate CIO view of adoption and outcomes. Initial targets are hypotheses to ratify after baseline measurement, not claimed benefits or recruiter requirements.

Alternatives to compare include existing approved search and case management capabilities, a standardized manual checklist, ordinary BI reporting and other agency approved workflow tools. Do not claim ChatGPT replaces mandatory examination systems or is uniquely capable without comparison evidence. This engagement uses ChatGPT and Codex for the demonstration; no competing model deployment is required.

## 6 Change management model

Use the eight stage sequence in the supplied change figure [11], adapted from leadership briefing preparation to examiner case follow through. Its earlier 10 manager scope is a design reference, not the cohort or target for this proposed examiner rollout.

| Stage | What Jonathan leads | Evidence and support when blocked |
| --- | --- | --- |
| Earn commitment | Agree the examination friction, user benefit, permitted use and sponsor ask with CIO and Patent Operations | Signed charter, scope, protected practice time and clear statement that adoption measures are not employee ranking |
| Listen and baseline | Observe representative case preparation, source checks, handoffs and barriers across experience and units | Comparable effort samples, quality rubric, interview themes and a categorized barrier register |
| Set ownership | Assign workflow, data, risk, training, support and metric owners | RACI, escalation routes, approved data boundaries and named decision authorities |
| Make first use easy | Confirm access and accessibility; provide selected patent examples, runbook and starter prompts | Readiness checklist; resolve access, material or accommodation issues before independent use |
| Teach and practice | Demonstrate source tracing, conflict preservation, checklist actions and honest measurement | Observed learning check; targeted coaching and reassessment rather than attendance alone |
| Coach two cycles | Support first use, then repeat a comparable review with less assistance | Two separately reviewed work samples, feedback and support demand; held issues remain visible |
| Embed the routine | Integrate the briefing and next action review into existing supervisory and case routines | Weekly issue review, maintained libraries, accountable support owner and refreshed guidance |
| Decide the next step | Review benefit, quality, risks, cost and remaining barriers with sponsor and operations owner | Explicit expand, revise, pause or stop decision with conditions, owner and follow up date |

**Onboarding.** Invite only the approved cohort, explain what is recorded, confirm access and permitted data, demonstrate one case, conduct a supported practice, observe a source check and record a first use commitment. Do not send real case material in invitations or general email briefings.

**Champions community and office hours.** Nominate a champion per pilot unit, budget time for peer support, hold weekly office hours and publish approved examples. Record questions as product or training issues; do not grant champions elevated case access merely because they coach peers.

**Prompt library and use case repository.** Version each prompt, skill and checklist; record owner, allowed data, tested tool versions, examples, known limitations and review date. Register each use case by business task and approval status. Retire unsafe or stale versions with a migration note.

**Feedback and management reinforcement.** Route access barriers to IT, evidence issues to the data steward, procedural questions to Patent Operations and incidents to the approved response channel. Supervisors ask what changed, what supports the next action and what remains blocked. Recognize useful issue detection and correction rather than token volume or speed alone. Close the loop with the reporting examiner and track whether the fix helped on the next cycle.

## 7 Governance and operating model

The CIO sponsors technology and investment. Patent Operations owns the examination workflow and operational acceptance. Jonathan acts as proposed enablement lead, not as an agency decision authority. Confirm actual titles and delegations during discovery.

| Activity | Accountable | Responsible | Consulted and informed |
| --- | --- | --- | --- |
| Scope and funding | CIO sponsor | Program manager | Patent Operations, finance, acquisition and workforce representatives |
| Workflow and quality rubric | Patent Operations owner | Examiner SME and quality lead | Supervisors, champions, counsel and Jonathan |
| Environment authorization | Authorizing official | CISO and system owner | Privacy, records, CAIO designee, acquisition and counsel |
| Data definitions and access | Designated data owner | Data steward and IAM engineer | Patent Operations, security, privacy and BI lead |
| Training and reinforcement | Patent Operations owner | Jonathan, supervisors and champions | Accessibility and training teams; examiners informed |
| KPI definitions and evaluation | Patent Operations owner | BI lead and evaluation analyst | CIO, data stewards, quality team and workforce representatives |
| Incident containment | Designated incident authority | Security response lead | System owner, privacy, counsel and affected business owner |
| Release and rollback | System owner | Codex development owner and release engineer | Security, quality, operations and help desk |
| Day 90 investment decision | CIO sponsor | Program manager | Patent Operations acceptance and required risk approvals remain separate gates |

Hold a weekly operating review for barriers, quality, support and data health; a monthly sponsor review for outcomes and spend; and formal day 30, 60 and 90 gates. Maintain a decision log with owner, evidence, conditions, date and next review. Do not display a green gate merely because its date arrived.

CIO default views aggregate participating cohorts and units. Examiner identity and case documents require a separate role and purpose; supervisors see only their permitted organization. The examiner sees their own authorized docket. Analysts use deidentified row data where possible. Proposed suppression threshold is fewer than 10 examiners per displayed cohort, including complementary suppression to prevent reconstruction. This threshold is a design proposal for privacy review, not a statutory standard.

## 8 Ninety day engagement plan

| Period | Work and proposed cohort | Deliverables | Exit decision |
| --- | --- | --- | --- |
| Days 1 to 15 | Charter, stakeholder interviews, data inventory, current process and baseline plan | Scope, risk classification, data contract, RACI, metric register and barrier backlog | Owners accept the task and evidence needs; no live data before required authorization |
| Days 16 to 30 | Configure a synthetic pilot for 20 examiners across 2 units; train and assess readiness | Working demo, runbook, accessibility checks, observed learning results, sample baseline and support route | Day 30 ready to apply gate; resolve access or learning gaps before independent use |
| Days 31 to 45 | Guided first cycle, then second comparable review; capture quality and effort | Two cycle evidence, adoption funnel, incident and support reporting, instrumented telemetry where approved | Continue only with credible evidence coverage and acceptable quality |
| Days 46 to 60 | Expand to 100 examiners across 4 units only if authorized; test integration and support capacity | Unit comparisons, cost and quality review, revised prompts and data validation reports | Day 60 ready to continue gate; revise or pause affected units if controls or quality fail |
| Days 61 to 75 | Embed supervisor routines; assess repeat use, lapse, accessibility and support patterns | Maintained knowledge library, cohort evidence and operating ownership transfer | Expansion remains conditional; never treat a rollout invitation as actual adoption |
| Days 76 to 90 | Evaluate department scale synthetic scenario of 300 examiners and 6000 applications; reconcile authorized pilot results separately | CIO scorecard, uncertainty and quality report, cost case, remaining risks and next cohort proposal | Day 90 expand, revise, pause or stop decision with named owner and funded next step |

All cohort sizes and targets are proposals. The 300 examiner dataset tests dashboard scale; it is not proof that 300 people were onboarded. A live rollout must not bypass security review or staff capacity because a synthetic scenario shows a large cohort.

Proposed gate thresholds, subject to baseline review: at least 80 percent of enabled participants demonstrate the source tracing and uncertainty check; at least 70 percent of eligible enabled pilot examiners complete reviewed work in two separate weeks by day 60; at least 95 percent event and required field completeness; and a target 20 percent reduction in median paired preparation plus review effort, provided quality does not worsen. These are decision aids, not automatic approvals.

A confirmed material unauthorized disclosure, failed isolation control, uncontained high severity incident or a critical unsupported recommendation escaping review pauses the affected use until the accountable authority accepts remediation. Near misses remain reportable. A zero incident count with a missing feed is unknown, not evidence of safe operation. Failure to meet an adoption target first triggers diagnosis of access, usability, workload and support barriers.

## 9 CIO dashboard requirements

Build a separate dashboard with the working name Patent Workflow Adoption Monitor. Its opening question is whether the approved workflow is being used reliably, by whom and where it helps or needs intervention. Do not turn it into a patentability decision engine, individual productivity leaderboard or employee performance scoring system.

| View | Questions answered | Required displays and drill through |
| --- | --- | --- |
| Executive overview | Are we ready to continue or expand | Cohort and cutoff, adoption funnel, repeat use, paired effort, quality, unresolved risks, budget and gate decisions |
| Adoption and enablement | Where do staff drop out and why | Eligible to licensed to trained to assessed ready to first meaningful use to repeat use; access and training barriers by permitted cohort |
| Workflow outcomes | Which dependencies remain and where | Findings opened, reported addressed, reopened and evidence verified; internal versus external waiting; resolution survival and aging by stage |
| Quality and governance | Can we trust the observed use | Sampled source fidelity, unsupported claims, missed critical issues, incidents, access reviews, policy exceptions and overdue controls |
| Cost and reliability | Are costs and processing proportionate | Actual or simulated token counts labeled separately; model and tool cost; cache hit rate, failures, retries, latency, loop stops and budget burn |
| Support and reinforcement | What must change in training or product | Barrier themes, support resolution, office hours, prompt and skill versions, competency observations and feedback response rates |
| Evidence and data health | How was this number calculated | Formula version, numerator, denominator, sample size, provenance, missingness, freshness, source coverage and export audit trail |

Global filters must include observation window, rollout wave, organizational unit, experience band, case complexity, application stage, baseline or workflow condition, data mode and telemetry coverage. Apply filters consistently to metrics and drill throughs. Preserve selected filters in exports. Use UTC event time and show the selected business time zone for reporting boundaries.

Each KPI card must show value, unit, as of date, sample or denominator, trend comparator and data quality status. Use Unknown and Not applicable distinctly. Red, amber and green statuses require text labels and a threshold definition. Avoid truncated chart axes, blended synthetic and real totals, averages of unit medians and misleading percentages from small samples.

Narrative insights should use a controlled template: observation, comparison and sample, plausible interpretation, uncertainty, recommended action, owner and evidence link. An observed association between training and faster review is not a causal claim. A recommendation such as coach a unit on source tracing should link to quality or support evidence, not merely low login volume.

## 10 Enterprise data architecture and event contract

Use a versioned dataset ID to isolate synthetic fixtures from operational records. Preserve the supplied data model principle: source versions and exact record references lead to frozen snapshots, briefing runs, findings, human decisions and approved follow through [12]. Do not join different grains directly and multiply counts.

The included `build-kit/enterprise_schema.sql` is a proposed relational contract, not a production database migration. It models organization units, examiners, license intervals, application assignments, sources, snapshots and membership, runs, findings and evidence, events, measurements, training, feedback invitations and responses, barriers, quality reviews, incidents and governance decisions. The SQL and its column names are the implementation contract; the descriptions here explain meaning.

| Entity group | Grain and relationship | Owner and source |
| --- | --- | --- |
| Organization and examiner | One effective membership record per examiner interval; distinguish unit from physical office | HR and Patent Operations roster |
| License and assignment | One seat interval or examiner application assignment interval | Enterprise license and case assignment systems |
| Source and snapshot | One immutable source version; one frozen input snapshot with explicit members | Approved case record source or synthetic registry |
| Run and finding | One review run for a snapshot; one stable finding episode with evidence bridge | Workflow event service and versioned rule output |
| Workflow event | One event ID, occurred time and recorded time, actor, case, run, type, status and provenance | Authenticated tool service or approved operational feed |
| Measurement | One observation per case, task, comparison pair and condition | Reported effort, instrumented usage or authoritative system measurement; never intermixed silently |
| Training and support | One learning observation or support barrier episode | Learning system, observed assessment and service desk |
| Quality and incident | One sampled review or security event with classification and disposition | Quality reviewer or incident system; independent from model output |
| Governance decision | One signed decision or control assessment with evidence and next review date | Designated accountable authority |

Use stable IDs for dataset, organization, examiner, application, assignment, snapshot, source, run, finding episode, comparison pair and event. Reassignment must preserve historical ownership. Distinguish the actor performing an event from the examiner assigned to the application. Resolve membership at event time rather than joining every historical event to the examiner’s current unit.

Every event should carry schema_version, event_id, request_id or idempotency key, dataset_id, occurred_at, recorded_at, actor_id, application_id, run_id when applicable, source_system, provenance, synthetic flag and a minimal typed payload. Required types include run started, evidence reviewed, checklist completed or reopened, finding reported addressed or reopened, cycle completed, measurement recorded, feedback, barrier and official transition observed. An official transition is a separately sourced event; a workflow completion must not manufacture it.

Keep raw events immutable; create curated current state and daily aggregate views. Deduplicate by source plus event ID before joins. Support late events and corrections through recorded time, watermarks and versioned restatements. Store both wall clock and explicit active effort. Retrieval and caches must enforce the same permissions as their sources. Keep application content out of executive aggregates and notification messages.

## 11 Department scale dataset generation

The build kit provides a reproducible standard library generator and validator. It creates a synthetic SQLite dataset, CSV tables, a scenario manifest, KPI checks and an aggregate validation report. It makes no network calls or model requests and requires no API key. It does not export any real user’s saved workflow activity.

Generate identities, licenses and assignments before activities. Generate coherent sources and snapshots before findings and decisions. Create baseline and workflow effort observations from declared scenario parameters and comparison IDs; do not reverse engineer them from desired KPI cards. The output is an engineering fixture for Codex, not evidence of realized agency benefits.

Required scenario coverage includes consistent evidence, claim version mismatch, missing search history, conflicting handoff status, normal applicant waiting, incomplete package, low access despite training, first use without repeat use, reopened issue, missing token telemetry, increased effort despite adoption, a stale source and an incident or near miss. Retain nonusers and inaccessible participants in the correct denominators. Do not make every trend improve.

Use skewed rather than uniform assignment and effort distributions, different case complexities and units, and explicit access and training barriers. Generate unresolved episodes that are censored at the cutoff. Report the age of still open findings separately from resolution time among addressed episodes. If generating an evaluation answer key, keep it outside the assistant’s retrieval inputs so it cannot leak expected conclusions into the demonstration.

Null represents unavailable measurement; zero is an observed zero. Baseline model tokens are not automatically zero when no baseline token source exists. Synthetic cost parameters must be dated and explicitly marked illustrative. Do not embed a claimed current OpenAI price list. Agency headcount, actual licenses, real incidents, real ATO status and employee identities are outside this fixture.

**Run contract.** From the build kit directory, run `python3 generate_dataset.py --out regenerated`, then `python3 validate_dataset.py regenerated`. The supplied configuration creates a 300 examiner and 6000 application scenario and is editable. Preserve the seed, configuration, generator version and output hashes in the manifest. Validate key integrity, counts, timestamp order, source membership, comparison pairing, missing values and denominator behavior before building charts. A separate smoke fixture can reduce counts for rapid development.

**Migration from the current app.** Keep current case and evidence references unchanged. Map briefing_runs to enterprise runs and snapshots; finding_reviews to evidence review events; patent_activity to typed checklist, resolution and measurement events; and adoption_records to baseline, practice, feedback or barrier observations. Add a governed organization and examiner identity map instead of interpreting user_id as an agency employee ID. Do not ingest local storage setup drafts as adoption telemetry. Build an authenticated incremental export with a watermark and deduplication; no such department export is implemented today.

## 12 KPI dictionary and evaluation design

The following definitions govern the future dashboard. The current app uses simpler selected case medians and self reported baselines. Do not relabel those existing calculations as matched causal estimates. The build kit metric contract states calculation rules, sources, null handling and decision use.

| KPI | Definition | Interpretation and owner |
| --- | --- | --- |
| Rollout reach | Invited eligible examiners divided by all eligible examiners at cutoff | Include uninvited users in the gap; operations owner |
| Access readiness | Eligible examiners with active enabled seat and approved access divided by eligible examiners | Access is not adoption; IAM and license owner |
| Meaningful weekly adoption | Eligible enabled examiners completing at least one human reviewed cycle in the week divided by eligible enabled examiners with a review opportunity | Show denominator exclusions and opportunity coverage; operations owner |
| Repeat use | Enabled eligible examiners with completed reviewed cycles in two distinct weeks divided by enabled eligible examiners with at least two observed opportunity weeks | Do not treat multiple clicks in one session as habit |
| Competency readiness | Observed passes on source tracing and uncertainty tasks divided by assessed participants | Show assessed coverage of invited cohort; training owner |
| Preparation and review effort | Median total active preparation plus source verification, correction and review minutes for comparable completed tasks | Report condition, distribution, sample size and source; evaluator |
| Paired effort difference | Median of baseline minutes minus workflow minutes within each valid task pair | Positive is less effort; never subtract aggregate medians and call it a paired effect |
| Time recovered | Sum of observed paired minute differences divided by 60 for included nonoverlapping task scopes | May be negative; no extrapolation to all applications or salary savings |
| Resolution time | Median episode duration from verified finding opening to reported addressed, with evidence verified resolution shown separately | Show unresolved count, age bands, reopen rate and censoring; operations owner |
| Quality | Independently sampled supported material claims divided by sampled material claims, plus missed critical issue and correction counts | Sampling plan, reviewer method and denominator required; quality owner |
| Data exposure | Confirmed unauthorized disclosure incidents, near misses, severity and containment time | Counts are not rates without covered activity denominator; security owner |
| Governance satisfaction | Positive clarity and usability responses divided by valid respondents, plus response rate | Sentiment does not demonstrate compliance; enablement owner |
| Token and step differences | Paired baseline minus workflow counts only when comparable actual counters exist | Show telemetry coverage; fewer tokens are not necessarily better quality |
| Manual effort and automation | Paired manual minutes and count of instrumented automated steps by task | Avoid counting a proposed automatic step as executed; engineering owner |
| Cost per completed cycle | Attributable model, tool and allocated platform cost divided by completed cycles in the same window | Include failed and retried work in numerator; separate license allocation assumptions |
| Operational transition time | Authoritative next stage event minus authoritative readiness or stage entry event, per defined interval | Separate internal processing, external waiting and end to end application pendency |

Segment comparisons by unit, complexity, stage, experience and training wave. Use paired tasks or a staggered pilot with a documented comparison group, pre period and case mix checks. Bootstrap confidence intervals for medians where sample sizes support them; show uncertainty and missingness. Do not average unit percentages without their denominators or sum repeated snapshots of inventory.

Readiness to expand requires acceptable quality and controls as well as useful adoption and effort. No unsupported material claims escaping the reviewed pilot sample is a proposed quality gate, not a claim that all outputs are error free. For any noninferiority analysis, predefine the measure, margin, sample and independent review plan with the quality team. A 90 day pilot may be underpowered to establish a change in patent pendency.

## 13 Governance controls and constraints

This is an applicability and implementation checklist for designated agency authorities, not a legal approval. Verify current Commerce and USPTO policy, statutory duties, delegations and procurement terms before production deployment. Security authorization of a platform does not automatically approve this application, data flow or use case.

| Area | Control to implement and decision evidence |
| --- | --- |
| Patent confidentiality | Apply 35 USC 122 and relevant agency procedures to unpublished applications and related information. Classify sources before ingestion; authorize recipients and suppress protected content from CIO views and email [4] |
| Federal AI governance | Assess scope, inventory, responsible ownership and high impact use under applicable OMB guidance, including M-25-21. Do not assume a briefing is exempt merely because a human reviews it [5] |
| Acquisition and current policy | Acquisition and counsel review M-25-22 and applicable later guidance including M-26-04, contracts, data use terms, evaluation, portability and exit rights. Log which requirements actually apply [6, 7] |
| Security and privacy | Determine applicability of FISMA, the Privacy Act, the E Government Act privacy assessment provisions, and the FedRAMP and agency authorization processes [13, 14, 15]. Define the system boundary, security categorization, approved cloud services and treatment of records about individuals. Enforce least privilege, encryption, retention, monitoring and incident response |
| Records and disclosure | Records officer applies the Federal Records Act and current NARA guidance to determine which AI materials are records, then defines schedules, holds and disposition for sources, prompts, decisions, logs and generated briefs [16]. Counsel handles disclosure and FOIA questions; do not promise blanket exemption or public access |
| Accessibility and workforce | Include Section 508 testing and accommodations; explain telemetry purpose and access. Engage appropriate workforce representatives before any change in employment monitoring or performance use [8] |
| Evidence quality | Exact source versions, cutoff times, missingness, independent sampling, reviewer rationale and correction history. Preserve contradictions and prevent answer key leakage |
| Human responsibility | No autonomous allowance, rejection, abandonment finding, signing, dispatch, assignment or official deadline decision. Confirm scope and authority for every consequential external action |

**Workflow orchestration.** Approved read only retrieval precedes a frozen evidence bundle, bounded checks, cited briefing and human review. Optional skills define repeatable instructions; MCP tools and APIs expose narrowly scoped capabilities; plugins and apps package integrations. An integration name or stored draft is not proof of execution or permission. Permit new tools through an allowlist and tested release, not free form arbitrary endpoints.

**Spending and processing controls.** Set per request, per case and per cohort budgets. Initial engineering test defaults may use 8 tool calls, 2 retrieval refinement rounds and a 90 second request timeout, all configurable and explicitly proposed. Apply token and output limits, concurrency controls and bounded retries. Stop repeated identical calls or no progress loops. Track request ID, model and version, input, cached and output tokens when available, tool invocations, latency, cost basis, failures and stop reason. Model choice follows evaluation for the task and approved deployment, not the cheapest nominal token price.

Cache only approved immutable versions using tenant, permission scope, case, source version and prompt version in the key; invalidate on permission or source changes. Never cache across unauthorized cases or users. Batch read only reporting where freshness permits; do not batch away urgent barriers or incidents. Include retry, retrieval, storage, support and license allocation in cost analysis. No current API cost or token telemetry exists in this standalone demo.

**Agent identity and access.** Use an identifiable service principal per integration, short lived scoped credentials, delegated user context where appropriate, an approved audience and expiry, and auditable tool grants. Do not reuse a human password or trust an agent name as identity. Restrict outbound destinations and external actions; isolate any code execution and validate tool output as untrusted data. Redact secrets and protected content from logs. Review permissions regularly, rotate credentials and test prompt injection and cross user access failures.

Central policy enforcement must support budget limits, deny rules, alerts, audit logs, emergency stop and rollback. A kill switch must actually disable relevant execution paths, not merely display a red indicator. Test revocation, containment, restoration and notification handling before activation. Email notifications should contain a minimal status and secure link; recipient changes and task activation require explicit authorization. The current optional setup forms activate none of these services.

## 14 Codex implementation instructions and acceptance

Start a separate CIO dashboard workspace. Read this handoff, `build-kit/BUILD_BRIEF.md`, the SQL contract, metric contract and generated manifest. Reuse the examiner app only as a source of domain behavior and visual conventions. Keep its private audience and existing data intact. Do not deploy a new dashboard, create API keys, connect agency systems, activate tasks or send notifications as part of interpreting this handoff.

Build the synthetic BI version first with deterministic SQL or equivalent calculations. Use the supplied data directly; do not generate more optimistic replacement numbers. Provide an explicit synthetic mode banner and a cutoff. All insights should link to supporting aggregates and source rows. A narrative assistant can be a later optional feature; it must not be required to calculate deterministic metrics.

Implement the dashboard views, global filters, accessible charts, metric definitions, evidence drawer, quality and missingness warnings, decision log and exports. Model authorization roles explicitly even in a demo; a simulated role switch is not production authorization. Plan production identity, row access, audit and ingestion as a separate approved phase. Keep source application text out of default executive exports.

Acceptance requires: all joins respect dataset and event time scope; no duplicate event inflation; licensing and meaningful use remain distinct; unknown telemetry never becomes zero; paired and unpaired results are labeled correctly; reopen episodes and unresolved cases remain visible; quality and cost can counter an apparent adoption success; draft connections are excluded; suppressed groups cannot be reconstructed through totals or exports; filters reconcile to documented counts; and every sponsor gate has accountable evidence.

Test a first time user, blocked access user, trained nonuser, repeat user, reassigned application, stale source, held finding, resolved then reopened finding, missing token feed, real observed zero, negative effort difference, failed or retried tool call, late event, duplicate request, revoked access and open incident. Include independent fixture answers and integration tests for authorization and aggregation. Do not write superficial tests that only repeat implementation constants.

**Decision package at day 90.** Present what was approved and observed, what remains unknown, the effect on reviewed work, support and cost burden, quality and incident findings, staff feedback, and a recommendation with conditions. A credible recommendation can be revise or stop. The CIO and Patent Operations decide whether to fund the next cohort; authorized officials retain their own risk and operational approvals.

## 15 Three slide narrative for the next iteration

Slide one should state the business need, bounded solution, three specific workflow frictions and approval constraints. Lead with reducing avoidable follow through effort while preserving examination quality; do not promise a quantified pendency reduction.

Slide two should demonstrate the examiner task in ChatGPT and the companion site: select one patent, inspect a source backed finding, record the human assessment and next action, then locate it in the journey. Show one conflict and one unknown. Identify optional setup features as drafts.

Slide three should show the future CIO adoption monitor and the 30, 60 and 90 day decision path. Prioritize meaningful repeat use, paired effort with quality, unresolved barriers, governance readiness and cost. Include the sponsor ask and state that synthetic scale is a demonstration, not observed agency impact. This handoff does not itself revise the Figma slides.

## 16 Sources and reference status

Public sources were checked on 23 October 2026. Policy owners must confirm current applicability at implementation. Supplied Figma figures inform the change sequence and source lineage; their earlier managerial scope and assumptions are not adopted as real agency facts.

[1] USPTO Patents Dashboard. Public inventory, pendency and staffing context, not tool adoption data. https://www.uspto.gov/dashboard/patents/

[2] USPTO Similarity Search and recordation memorandum, 24 October 2025. https://www.uspto.gov/sites/default/files/documents/simsearchmemo-oct2025.pdf

[3] GAO 25 107218, Patent Office examination and quality challenges, 2025. https://files.gao.gov/reports/GAO-25-107218/index.html

[4] United States Code, 35 USC 122, confidentiality and publication. https://uscode.house.gov/view.xhtml?req=granuleid%3AUSC-prelim-title35-section122&num=0&edition=prelim

[5] OMB M-25-21, Accelerating Federal Use of AI through Innovation Governance and Public Trust, 3 April 2025. https://www.whitehouse.gov/wp-content/uploads/2025/02/M-25-21-Accelerating-Federal-Use-of-AI-through-Innovation-Governance-and-Public-Trust.pdf

[6] OMB M-25-22, Driving Efficient Acquisition of Artificial Intelligence in Government, 3 April 2025. https://www.whitehouse.gov/wp-content/uploads/2025/02/M-25-22-Driving-Efficient-Acquisition-of-Artificial-Intelligence-in-Government.pdf

[7] OMB M-26-04, Increasing Public Trust in Artificial Intelligence Through Unbiased AI Principles, 11 December 2025; consult the current OMB memorandum register for later guidance. https://www.whitehouse.gov/omb/information-resources/guidance/memoranda/

[8] Section508.gov, IT accessibility laws and policies. https://www.section508.gov/manage/laws-and-policies/

[9] NIST AI Risk Management Framework and Generative AI Profile. Voluntary risk framework, separate from binding agency requirements. https://www.nist.gov/itl/ai-risk-management-framework

[10] Current application source and observed implementation at commit 48979a111873becda3e49a03bf10d29f4b2002e3. Source paths are listed in section 3. No secrets or private user data are included in this package.

[11] Supplied Figma change plan, reviewed visually and structurally. https://www.figma.com/design/eUb8hFPneDmZGMTXQXfW9H/My-Diagrams?node-id=252-52

[12] Supplied Figma data governance model, reviewed visually and structurally. https://www.figma.com/design/eUb8hFPneDmZGMTXQXfW9H/My-Diagrams?node-id=257-119


[13] NIST FISMA topic and statutory background. https://csrc.nist.gov/topics/laws-and-regulations/laws/fisma

[14] Department of Justice Privacy Act overview. https://www.justice.gov/opcl/privacy-act-1974

[15] FedRAMP guidance on agency use of a certified cloud service. Confirm current terminology and process with the authorizing official. https://www.fedramp.gov/2026/agencies/use/

[16] NARA guidance on applying the Federal Records Act to AI materials, 21 August 2026. https://www.archives.gov/records-mgmt/memos/ac-11-2026
