# Handoff: AI Governance Prep for Dentsu

- **Owner:** Jonathan Sherman, AI Governance Analyst (started November 30, 2026)
- **Work dates:** November 19 to December 1, 2026
- **Changed here:** colleagues are described by role, and internal launch timing was left out.

## 1. The job in one view
- **Service:** the AI governance service reviews generative AI tools and use cases that come in through a service desk, from submission to approval.
- **System:** an internal app routes submissions through AI, Legal and CIO review.
- **First asks:** the ServiceNow CSDM process for new and existing apps, and a review of Claude as a tool under assessment.

## 2. The regimes that matter most
Dentsu is a global advertising business with client data, creative production and EU operations.

| Regime | Why it matters | What a review should check |
|---|---|---|
| **EU AI Act Art 50 (transparency)** | AI-generated ads, images, voice and video must be disclosed or labeled. This is the obligation most directly tied to creative work. | Does the output need labeling? Is synthetic content watermarked or disclosed? |
| **EU AI Act risk tiers** | Most marketing uses are limited or minimal risk. Hiring tools, credit-style scoring or profiling can move a use case into high risk. | Classify each use case's tier at intake |
| **GDPR and UK GDPR** | Client and consumer personal data used in targeting, personalization or training | Lawful basis, a data protection impact assessment for high-risk processing, human review of automated decisions (Art 22), cross-border transfers |
| **CCPA and CPRA** | California consumer data, plus rules on automated decision-making, risk assessments and audits phasing in 2026 to 2027 | Opt-out and notice duties; risk assessment for significant decisions |
| **ISO/IEC 42001** | The first certifiable AI management system | Is the evidence audit-ready? Treat 42001 as the target structure. |
| **NIST AI RMF and GenAI Profile** | A common, voluntary risk vocabulary (Govern, Map, Measure, Manage) that clients recognize | Map each review question to one of the four functions |
| **ISO 27001, SOC 2** | Vendor assurance for every AI tool that comes through intake | Ask for a SOC 2 Type II or ISO certificate; check whether the vendor's own LLM providers are covered by it |
| **OWASP LLM Top 10** | Prompt injection, sensitive data disclosure, excessive agency | Can the tool take actions? What data can it reach? |
| **NYC Local Law 144, BIPA** | AI in hiring (bias audits) and biometric data such as face or voice | Flag any HR or biometric use case |
| **Client contract terms** | Clients increasingly set their own AI rules: no training on their data, region pinning, disclosure | Check client restrictions before approval |

## 3. A review workflow
1. **Intake:** the requester describes the tool, the use case, the data involved and the client.
2. **Classify the data:** PII, client confidential, biometrics, minors, card data.
3. **Classify the risk:** the EU AI Act tier plus the internal rating.
4. **Vendor assurance:** SOC 2 or ISO evidence, data retention terms, whether customer data is used for training, and the vendor's own subprocessors and LLM providers.
5. **Legal check:** lawful basis, client contract terms, IP and copyright exposure for generated output, and labeling duties under Art 50.
6. **Controls:** access scope, redaction, human review for anything client-facing, and logging.
7. **Approve:** AI, Legal and CIO sign off, with conditions recorded.
8. **Register:** add the tool to the AI inventory and the CMDB through ServiceNow CSDM.
9. **Monitor:** re-review when the vendor changes models or terms, and run an annual recertification.

**Core line:** Control, not autonomy. The AI recommends, credentialed humans decide, and every step is logged. Implement controls once, prove them many times.

## 4. ServiceNow CSDM primer
CSDM is ServiceNow's Common Service Data Model: a standard way to structure records in the CMDB, ServiceNow's configuration management database.

- **Business Application:** each approved AI tool gets a record with its owner, vendor and risk rating.
- **Application Service:** the deployed instance, such as an enterprise AI workspace for one division.
- **Business Capability and Service Offering:** connects each tool to the work it supports, such as creative production or media planning.
- **Why it matters for governance:** the approval becomes the gate that creates or updates the CSDM record. The CMDB then becomes the AI inventory, which ISO 42001 and the NIST AI RMF both expect.
- **Existing apps:** add the AI features already built into tools in use today, so the inventory covers shadow AI, not just new requests.

Check exact CSDM table names with the ServiceNow owners before presenting.

## 5. Value angles
- **ISO 42001 readiness:** review evidence is the core of a future certification, which clients increasingly ask for.
- **Client trust product:** a clear AI review record and labeling policy can go into proposals and client security reviews.
- **One control set:** map questions once to GDPR, CPRA, the EU AI Act and ISO 42001 so each review produces reusable evidence.
- **Measurable service:** track intake volume, time to decision, approval rate, conditions imposed and re-reviews.

## 6. Assets
- **Figma design map:** My Diagrams, page AI Governance Models and Templates. Boards: Placemat (551:2), Governance Stack and Crosswalk (551:467), Commercial Trust (551:1018), Privacy and Sector Data (551:1154), AI Specific Governance (551:1293).
- **Governance Trivia Map:** in the learning-and-development repo, stations 00, 04, 05 and 06, plus the Boss Round.

## 7. Open items
- [ ] Draft the CSDM mapping for approved tools and confirm table names.
- [ ] Map the current intake questions to the regimes in section 2.
- [ ] Learn how vendor records connect to the review app and ServiceNow.
- [ ] Recheck EU AI Act dates before client use: Art 50 transparency, Annex III high risk from December 2, 2027, Annex I from August 2, 2028.

Working reference, not legal advice. Confirm rule text and Dentsu policy with Legal before client use.
