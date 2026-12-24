# Dentsu AI Governance Briefing and ITSM Model

Nov 17, 2026 · Prep for a whiteboard session. Built from public sources and a proposed model.

## 1. Dentsu in 60 seconds

- **Who:** Tokyo-listed holding company (TSE 4324), roughly 67,000 people in 120+ countries. Media (Carat, dentsu X, iProspect), Creative, CXM, Data and Technology (Merkle heritage).

- **Leader:** Takeshi Sano, Global CEO since 27 March 2026. Previously ran the profitable Japan business. Replaced Hiroshi Igarashi after the group abandoned its plan to sell the international business.

- **Americas:** Beth Ann Kaminkow, CEO Americas and Global Chief Client Officer. Americas is framed as the group's growth engine.

- **Shape of the business:** Japan is the profit core; international (EMEA, APAC, Americas) has been the drag.

## 2. Where the business stands (H1 2026 and mid-term plan update, Aug 2026)

- **Growth is flat:** H1 2026 organic net revenue growth of 0.3%; full-year guide around 1%. Q1 was 0.8%.

- **Profit is improving on cost, not growth:** H1 underlying operating profit up 6.6% to about ¥72bn, driven by SG&A control and the cost reform program.

- **Weak spots:** Creative and CXM soft in most international markets; APAC ex-Japan the weakest region. Some markets expected to stay loss-making in FY2026.

- **Restructuring:** about 900 roles cut in H1 2026 (after 3,400 announced in Aug 2025). Plans to remove 70 to 80 international entities in 2026 and potentially 50 to 80 more by 2028, cut Global HQ costs about 30% by FY2028. ¥26bn restructuring spend in 2026 for about ¥42bn in annual savings.

- **Strategy language:** simplify the organisation, optimise the portfolio, rebuild the financial foundation, then grow. A Right to Win approach replaces uniform global scale. Regions: Japan core, Americas growth engine, EMEA turnaround (7 clusters collapsed to 3 from July 2026), APAC next growth base.

- **Fewer layers:** more global leadership reports directly to the CEO; ambition to own end-to-end client outcomes from strategy to measurable impact.

- **Q3 2026 results:** due mid-November. Check the latest numbers before the session.

## 3. Dentsu and AI: what is live and what it implies

- **dentsu.Connect 4.0 (April 2026):** pitched as the industry's first agentic AI operating system across creative, production, media and experience. Agents as coworkers, humans in control. Built on custom small models plus frontier models such as Gemini and Llama; links internal and external partner agents (Amazon, MIQ).

- **Newton Research partnership (June 2026):** agentic analytics scaled across Carat, dentsu X and iProspect in the US after a pilot; agents surface insights, traders approve actions.

- **BranchLab (Feb 2026):** privacy-first AI for healthcare advertising. Regulated-sector exposure.

- **AI For Growth 3.0 (Japan, May 2026):** marketing-specialised AI agents, a target of 1,000 client AI transformation projects. Governance stated explicitly: all systems follow the Dentsu Group AI Principles, humans make final decisions, risk managed by an AI Governance Committee.

- **Investment:** ¥3.7bn invested in Media, AI and Data and Technology in H1 2026; part of HQ savings redirected to AI. Open ecosystem model: own capabilities plus external platforms and partners.

- **CEO stance:** Sano frames AI as a productivity and speed tool, not a substitute for human judgment and consensus building.

## 4. The governance problem this team is solving

- **Agent sprawl:** agentic platforms, partner agents and vendor tools multiply faster than anyone can inventory them. No register means no answer to what AI is touching client work right now.

- **Client trust:** advertisers already worry about agency transparency; AI adds questions about data use, model training and who approved an output.

- **Regulation now in force:** EU AI Act Article 50 transparency duties applied from 2 Aug 2026; agencies are usually deployers of AI used in ads. Providers of generative tools on the market before Aug 2 must mark outputs machine-readably by 2 Dec 2026. AI product imagery, synthetic people, voice-overs and testimonials are the hot spots.

- **Regulated clients:** healthcare and finance work raises privacy and accuracy stakes.

- **Lean organisation:** after restructuring, governance cannot be a heavy committee process. It has to run on existing IT and service tools and give low-risk work a fast lane.

- **Global and federated:** fewer entities but still many markets; one model with regional owners.

## 5. ITSM and ITIL principles to anchor on

ITIL 4 guiding principles, and what each means for AI governance:

- **Focus on value:** govern to protect client value and speed, not to say no.

- **Start where you are:** reuse the ITSM tool, CAB habits and CMDB dentsu already runs.

- **Progress iteratively with feedback:** pilot in one region or practice, then scale.

- **Collaborate and promote visibility:** one register everyone can see.

- **Think and work holistically:** people, process, tech and partners (vendors, partner agents).

- **Keep it simple and practical:** three tiers, one front door.

- **Optimize and automate:** let agents triage; keep humans on approvals.

Service value chain mapping: Engage (intake) → Plan (tiering) → Design and transition (control checks) → Obtain or build (release) → Deliver and support (operate) → Improve (reviews, control library updates).

## 6. The proposed end-to-end governance model

### Six stages

1.  **Request (Engage):** every AI tool, model, agent or client use case enters as a service request in one portal. Owner, purpose, data and client named; duplicate check against the register. Gate: request ID issued.

2.  **Triage (Plan):** short questionnaire assigns a risk tier. Gate: tier and approval path confirmed.

3.  **Assess (Design and transition):** privacy impact, legal, IP and client contract terms, security, vendor and model risk, bias, accuracy and disclosure labeling, run in parallel against one control library. Gate: controls mapped, evidence attached.

4.  **Approve (Change enablement):** T1 standard change, pre-approved. T2 normal change at a weekly AI CAB. T3 to the AI Governance Committee. Gate: approve, conditional or reject.

5.  **Release and register (Build and deliver):** ship through release management into the tool catalog; record model card, owner, tier, guardrails and disclosure settings in the AI asset register (the CMDB for AI). Gate: live with a service owner.

6.  **Operate, review, retire (Support and improve):** monitor drift, accuracy, cost, usage; review T3 quarterly, T2 semiannually, T1 annually; retire or re-tier on material change.

**Exceptions:** Rejected or conditional returns to intake with the same ID and tracked conditions. AI incident (fabricated claim in client work, data leak, IP claim, unlabeled synthetic media) is logged with severity within 24 hours, the service pauses until the failed control is named, root cause goes to problem management and the fix ships as a change. Operating evidence feeds back into the control library.

### Risk tiers (proposed)

| Tier       | Typical use                                                                 | Path                          | Target time to decision |
|------------|-----------------------------------------------------------------------------|-------------------------------|-------------------------|
| T1 Low     | Internal productivity on approved tools, no client or personal data         | Standard change, pre-approved | 2 days                  |
| T2 Medium  | Client deliverables, generated creative, new vendor models                  | AI CAB, weekly                | 10 days                 |
| T3 High    | Personal data, automated decisions, EU audiences, health or finance clients | AI Governance Committee       | 30 days                 |
| Prohibited | Client data in public models, undisclosed synthetic people                  | Blocked with reason           | n/a                     |

### Decision rights (RACI sketch)

- Requester: R for the request. Business owner: A for value and use.

- AI Governance team: R for triage, register and reporting.

- Legal, Privacy, InfoSec, Procurement: C on control checks.

- AI CAB: A for T2. AI Governance Committee: A for T3 and policy.

- Service owner: R for operations, incidents and reviews. Client lead: I, owns client consent and disclosure.

### Evidence record per AI asset

Request ID and owner · tier and rationale · model, vendor, version · data classes and client scope · control results and approvals · disclosure and content credentials · service owner, SLA, review date · incident history and change log.

### Service measures (proposed)

100% of AI assets in the register · T2 decisions inside 10 days · AI incidents logged within 24 hours · zero unregistered tools in client work · share of requests cleared as standard changes (higher is healthier).

### External anchors

EU AI Act Article 50 · NIST AI RMF (Govern, Map, Measure, Manage) · ISO/IEC 42001 AI management system · GDPR, CCPA and client MSA AI clauses · Dentsu Group AI Principles and AI Governance Committee.

## 7. How to run the session

- **Open (5 min):** confirm the goal: one operating model the team can pilot, not a policy document.

- **Walk the flow (15 min):** six stages on the placemat; ask where today's process breaks.

- **Whiteboard the decisions (30 min):**

  - Scope: Americas first or global with regional owners?

  - System of record: existing ITSM tool for intake and register, or a dedicated AI inventory?

  - Tier thresholds: what moves T2 to T3, and who can override?

  - Decision rights: who chairs the AI CAB and how it escalates to the AI Governance Committee?

  - dentsu.Connect: do platform agents inherit platform approval or get registered one by one?

  - Client side: how client AI clauses and EU disclosure duties flow into the control library?

- **Close (10 min):** agree a 30-day pilot scope, owners and the first metric to report.

## 8. Positioning lines for you

- Governance that runs as a service gets used. A fast lane for low risk keeps people coming through the front door, which keeps the register complete.

- We are not inventing a process. We are reusing ITIL practices dentsu already runs and pointing them at AI.

- dentsu already promises humans make the final decision. This model is how that promise gets proven, asset by asset.

## Sources

- [Edison: Fixing the foundations for growth (H1 2026)](https://www.edisongroup.com/research/fixing-the-foundations-for-growth/BM-3821/)

- [exchange4media: entity cuts and HQ cost plan](https://www.exchange4media.com/advertising-news/dentsu-to-slash-up-to-160-overseas-entities-cut-global-hq-costs-30-by-fy2028-157326.html)

- [Campaign: up to 160 overseas entities by 2028](https://campaignlive.com/article/dentsu-weighs-cutting-160-overseas-entities-2028/1967585)

- [exchange4media: H1 2026 results](https://www.exchange4media.com/advertising-news/dentsu-groups-h1-underlying-operating-profit-rises-66-india-bucks-apac-downturn-157327.html)

- [dentsu: dentsu.Connect 4.0](https://www.dentsu.com/news-releases/dentsu-unveils-next-evolution-of-dentsu-connect-industrys-first-truly-agentic-ai-powered-operating-system-for-modern-marketing)

- [Adweek: Dentsu revamps its AI platform](https://www.adweek.com/?p=1940301)

- [Newton Research partnership](https://lbbonline.com/news/Newton-Research-and-Dentsu-Launche-Expanded-Partnership)

- [AI For Growth 3.0 and AI Governance Committee](https://aeo.washinmura.jp/ai/ignitionpoint-inc-com/en/news/2026-05-25-dentsu-japan-launches-new-ai-for-growth?lang=en)

- [Digiday: Dentsu agentic ambitions](https://digiday.com/media-buying/media-buying-briefing-dentsus-agentic-ambitions-and-how-it-plays-out-in-the-upfronts/)

- [PPC Land: Sano named CEO](https://ppc.land/dentsu-abandons-international-sale-appoints-japan-chief-as-global-ceo-after-2-18-billion-loss/)

- [Davis+Gilbert: EU AI Act disclosure rules for advertisers](https://www.dglaw.com/eu-ai-act-guidance-expands-ai-disclosure-rules-for-advertisers-and-pr-teams/)

- [Papirfly: EU AI Act timeline](https://www.papirfly.com/blog/brand-management/eu-ai-act-marketing/)
