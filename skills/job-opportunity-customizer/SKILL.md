---
name: job-opportunity-customizer
description: >
  Customize Jonathan Sherman's Cover Letter and 1-Page and 2-Page Resumes for any job opportunity using his original DOCX templates.
  ALWAYS trigger this skill when the user wants to tailor, customize, update, or build a cover letter or resume for a job posting,
  company, role, or URL. Trigger phrases: "customize my resume for", "tailor my resume to", "make me a cover letter for",
  "build a job application package", "apply for this role", "paste a job description", "ATS score", "match my resume to",
  "cover letter and resume for [Company]", or when provided with a job description and asked to adapt Jonathan Sherman's materials.
---

# Job Opportunity Customizer — Jonathan Sherman

Customizes Jonathan Sherman's official application materials — **Cover Letter**, **1-Page Resume**, and **2-Page Resume** — for any specific job opening, producing tailored, formatted `.docx` documents and matching validated `.pdf` files.

---

## 1. Authoritative Templates and Evidence

The bundled templates in `assets/` define the canonical visual layout, margins, typography, and section styling:

1. **Cover Letter**: `assets/Jonathan Sherman's Cover Letter [TEMPLATE].docx`
   - Formatted in 11pt Garamond, 0.5" (720 twip) margins, 1.15 line spacing.
   - Header with Jonathan's contact details and small-caps name.
   - Embedded digital ink signature (`word/ink/ink1.xml`) above closing.
   - Strict target length: **1 page** (250–300 body words).
2. **1-Page Resume**: `assets/Jonathan Sherman's Resume (1 Page) [TEMPLATE].docx`
   - Formatted in 10.5pt Garamond, compact 0.295" (425 twip) margins.
   - Targeted summary (3–4 sentences) + prioritized high-impact roles and concise skills.
   - Strict target length: **exactly 1 page**.
3. **2-Page Resume**: `assets/Jonathan Sherman's Resume (2 Pages) [TEMPLATE].docx`
   - Formatted in 10.5pt Garamond, 0.5" (720 twip) margins, small-caps section headers with bottom rule.
   - Complete executive work history (Thread AI, Return Records, WEF, SoundExchange, Deloitte, Booz Allen, ICF, Consulting assignments).
   - Strict target length: **exactly 2 pages**.

### Evidence & Integrity Rules
- **Canonical Fact Bank**: Always consult [career-evidence-library.md](references/career-evidence-library.md) and [template-notes.md](references/template-notes.md).
- **Never Fabricate**: Do not invent metrics, tools, certifications, clearance levels, or leadership responsibilities.
- **Preserve Official Titles**: Keep official corporate titles intact. Functional subtitles (e.g. "AI Adoption & Transformation") may be emphasized or framed, but official roles must remain accurate.
- **Preserve Metrics**: 400+ agent beta versions tested, 200+ trained employees, 59M+ musical works, $800K+ CRM capability assessment, 700+ practice members, 40M+ livestream viewers. Do not inflate or conflate these figures.

---

## 2. End-to-End Customization Workflow

```
[Job Opportunity Ingested]
         │ (JD text / URL / Role details)
         ▼
[Step 1: Role Extraction & Keyword Mapping]
         │ (Identify core deliverables, ATS terms, culture, senior level)
         ▼
[Step 2: Evidence Alignment & Strategy Plan]
         │ (Map 2–3 proof points from Career Evidence Library)
         ▼
[Step 3: Document Customization (DOCX)]
   ├── Cover Letter: Opening hook + 2-3 tailored evidence stories + closing
   ├── 1-Page Resume: Focused summary + highest-relevance bullets + targeted tools
   └── 2-Page Resume: Comprehensive executive summary + prioritized depth across all roles
         │
         ▼
[Step 4: OOXML Patching & Formatting Preservation]
         │ (scripts/patch_docx.py — preserves styles, runs, ink signature, bullets)
         ▼
[Step 5: PDF Export & Page Audit]
         │ (scripts/export_pdf.py — native macOS Word rendering, verifies 1P / 2P limits)
         ▼
[Step 6: ATS Coverage Analysis & Delivery]
         │ (scripts/check_coverage.py — match score %, missing keywords, final links)
         ▼
[Deliverables to User]
```

---

## 3. Step-by-Step Instructions

### Step 1 — Ingest and Analyze Opportunity
1. Accept the job description via pasted text, URL, or document. If a URL is provided, fetch and read the posting directly.
2. Extract:
   - **Target Company & Exact Role Title**
   - **Seniority & Mission Mandate** (why this role exists right now)
   - **Top 5 Deliverables** (the 30/60/90-day outcomes expected)
   - **ATS Keywords & Technical Stack** (tools, frameworks, methodologies, certifications)

### Step 2 — Evidence Mapping
Select the primary narrative angle based on the opportunity type:
- **AI / Enterprise Transformation**: Lead with Thread AI (public sector GTM & Lemma AI) and World Economic Forum (400+ beta agents, 30+ custom workflows, OpenAI/Copilot training for 200+).
- **Media, Music & Entertainment Technology**: Lead with Return Records (Founder/CEO, 50+ albums, 3M+ streams) + SoundExchange (59M+ works migration) + Deloitte Music Practice (700+ practitioners, RightsLine).
- **Consulting, Strategy & Public Sector**: Lead with Deloitte Consulting ($50M USPTO BPA, $800K assessment, FBI RPA CoE) + Booz Allen Hamilton ($4B Fourth Estate audit, FedRAMP, Top Secret clearance).

### Step 3 — Tailor the Documents

#### A. Cover Letter (`Jonathan Sherman's Cover Letter [TEMPLATE].docx`)
- **Word Count**: 250–300 words total across 3–4 body paragraphs.
- **Date**: Update date line to current date in `DD Month YYYY` format.
- **Salutation**: "Dear [Hiring Manager Name / Team Name]," or "To Whom It May Concern,".
- **Paragraph 1 (Hook)**: Name exact role and company. Articulate excitement for their specific mandate and present Jonathan's intersection of AI deployment and enterprise rigor.
- **Paragraph 2 (Proof Story 1 - AI & Transformation)**: Highlight WEF / Thread AI achievements using exact verified metrics.
- **Paragraph 3 (Proof Story 2 - Domain / Operator Track Record)**: Connect Deloitte or Return Records / SoundExchange to the employer's domain.
- **Paragraph 4 (Call to Action)**: Executive invitation to discuss value creation.
- **Closing**: Preserve "Sincerely,", the embedded ink signature (`word/ink/ink1.xml`), and `Jonathan Sherman`.
- **Sender Address**: Jonathan's contact details (`123 Mulberry Street APT 1, New York, NY 10013`) must remain intact as the sender address.

#### B. 1-Page Resume (`Jonathan Sherman's Resume (1 Page) [TEMPLATE].docx`)
- **Summary**: 3–4 punchy lines synthesizing AI deployment leadership tailored to the target JD's vocabulary.
- **Experience Curation**:
  - Prioritize recent and high-relevance roles (WEF, Return Records, SoundExchange, Deloitte).
  - Select 3 high-impact bullets per role that directly address JD requirements.
- **Skills Paragraph**: Front-load tools and technologies explicitly sought by the employer.
- **Pagination**: Must fit on **exactly 1 page** (retain 0.295" margins).

#### C. 2-Page Resume (`Jonathan Sherman's Resume (2 Pages) [TEMPLATE].docx`)
- **Summary**: Comprehensive executive summary framing 10+ years across AI orchestration, data strategy, and consulting.
- **Complete Work History**: Retain all roles (Return Records, Thread AI, WEF, SoundExchange, Deloitte, Booz Allen, ICF, Consulting Assignments).
- **Tailored Bullets**: Rephrase, reorder, or spotlight bullets to highlight JD keywords while keeping verified numbers.
- **Skills Section**: Comprehensive categorized list (Business Analysis, BI, Data Management, Coding, Enterprise Systems, AI/ML).
- **Pagination**: Must fit on **exactly 2 pages** (retain 0.5" margins).

---

## 4. Automation Scripts Reference

The skill includes dedicated Python utilities in `scripts/`:

### A. Inspect & Patch DOCX (`scripts/patch_docx.py`)
```bash
# 1. Inspect paragraph indices and styles
python scripts/patch_docx.py inspect "assets/Jonathan Sherman's Cover Letter [TEMPLATE].docx"

# 2. Update specific paragraphs by index (preserves run fonts and paragraph styles)
python scripts/patch_docx.py set-paragraphs \
  "assets/Jonathan Sherman's Resume (1 Page) [TEMPLATE].docx" \
  "output/Jonathan_Sherman_Resume_1_Page.docx" \
  --json '{"3": "New summary text...", "9": "New bullet text..."}'

# 3. Replace exact text substrings
python scripts/patch_docx.py replace-text \
  "assets/Jonathan Sherman's Cover Letter [TEMPLATE].docx" \
  "output/Jonathan_Sherman_Cover_Letter.docx" \
  --json '{"your open role": "Head of Enterprise AI", "your company": "Acme Corp"}'

# 4. Dump plain text for inspection
python scripts/patch_docx.py dump-text "output/Jonathan_Sherman_Cover_Letter.docx"
```

### B. Convert to PDF & Audit Pages (`scripts/export_pdf.py`)
Uses macOS Microsoft Word via AppleScript for 100% faithful font rendering and audits page counts:
```bash
# Convert Cover Letter (validates 1 page)
python scripts/export_pdf.py "output/Jonathan_Sherman_Cover_Letter.docx" --expected-pages 1

# Convert 1-Page Resume (validates 1 page)
python scripts/export_pdf.py "output/Jonathan_Sherman_Resume_1_Page.docx" --expected-pages 1

# Convert 2-Page Resume (validates 2 pages)
python scripts/export_pdf.py "output/Jonathan_Sherman_Resume_2_Pages.docx" --expected-pages 2
```

### C. ATS Keyword Match Analysis (`scripts/check_coverage.py`)
```bash
python scripts/check_coverage.py --jd "job_description.txt" --doc "output/Jonathan_Sherman_Resume_2_Pages.docx"
```

---

## 5. Output Deliverables and Naming Standard

Always output files into a dedicated directory named after the company or role:
- Directory: `tailored_applications/[Company]_[Role]/`
- Filenames:
  - `Jonathan_Sherman_[Company]_[Role]_Cover_Letter.docx`
  - `Jonathan_Sherman_[Company]_[Role]_Cover_Letter.pdf`
  - `Jonathan_Sherman_[Company]_[Role]_Resume_1_Page.docx`
  - `Jonathan_Sherman_[Company]_[Role]_Resume_1_Page.pdf`
  - `Jonathan_Sherman_[Company]_[Role]_Resume_2_Pages.docx`
  - `Jonathan_Sherman_[Company]_[Role]_Resume_2_Pages.pdf`

Accompany deliveries with a concise report:
1. **Target Summary**: Role, company, and positioning angle selected.
2. **Key Adaptations**: Proof points emphasized, keywords integrated.
3. **ATS Coverage Score**: % match and any deliberate gaps noted.
4. **File Links**: Direct links to both `.docx` and `.pdf` files.
