---
name: job-application-tailor
description: >
  Tailor Jonathan Sherman's three master templates (the cover letter, the 1-page resume, and the
  2-page resume) to any job opportunity. Output is DOCX + PDF files with the template formatting
  kept exactly (Garamond, margins, header, signature, bullets, right-aligned dates) and verified
  page counts. Use whenever Jonathan shares a job posting, job link, company + role, or asks to
  "customize my resume/cover letter for", "tailor my application to", "build my application
  package", "make my resume and cover letter for [Company]", "use my templates for this job", or
  wants any of the three documents adapted to an opening. Produces all three documents by default,
  or only the ones he asks for.
---

# Job application tailor

This skill turns Jonathan's three approved Word templates into a tailored package for one role.
The templates set the layout, and the layout does not change. Only the words change.

| Document | Template (bundled, never edited) | Pages |
|---|---|---|
| Cover letter | `assets/cover-letter-template.docx` (Garamond 12 pt, 0.5" margins, signature image) | exactly 1 |
| 1-page resume | `assets/resume-1page-template.docx` (Garamond 9 pt body) | exactly 1 |
| 2-page resume | `assets/resume-2page-template.docx` (Garamond 10.5 pt body) | exactly 2 |

Originals: `~/Downloads/Jonathan Sherman's … [TEMPLATE].docx` (copied in Oct 12, 2026; SHA-256 in
`assets/manifest.json`). If Jonathan supplies an updated template, copy it over the matching asset,
update the manifest, and re-dump the paragraph map.

Before you write anything, read `references/template-map.md` (paragraph indices and edit rules),
`references/fact-guardrails.md` (source authority and known fact conflicts between the templates), and
`references/preferences.md` (Jonathan's standing title, role, and layout preferences; these override
the templates). For a worked end-to-end example, see `examples/openai-enablement-lead-government/`.

## 1. Gather the opportunity

- Get the job posting. If you only have a link, fetch it. If the link is unreachable, ask
  Jonathan to paste the text.
- Get the exact role title, the company, and the hiring manager's name if one is given. Don't
  invent a hiring manager or an address.
- Deliver all three documents unless Jonathan asks for a subset.
- Pull out 8–12 must-have keywords: skills, tools, domain terms, and the deliverables the
  posting stresses. Note the 3 things the employer most needs. That list drives every edit below.

## 2. Tailor the content

Map each priority to real, supported accomplishments. Don't add an accomplishment that isn't
already in a template or a source listed in `fact-guardrails.md`.

**Resumes (both)**
- Rewrite the Professional Summary for the role. Open with a headline identity that matches the
  role family (e.g., "AI Deployment Leader", "Technical Program Manager", "Music-rights data
  analyst"). Weave in the top keywords in plain sentences, not as a keyword dump.
- Within each employer, reorder bullets so the most relevant come first. Rephrase bullets to use
  the posting's vocabulary where the meaning stays true. Cut low-relevance bullets before cutting
  relevant ones.
- Keep employers, titles, dates, education, and metrics real. Keep the template's employer order.
  The 2-page template deliberately puts Return Records first, so don't re-sort it unless
  Jonathan asks.
- Reorder Skills categories and items so the posting's tools come first. Only list tools Jonathan
  actually uses (anything already in a template is fair game).
- 1-page: every bullet fits on one line. Add Thread AI when the role is AI, federal, GTM, or
  deployment related (see template-map). Older employers (Logistics Systems, ICF, Booz Allen)
  are the first to trim when you need space.
- 2-page: it must fill two pages without spilling onto a third. Use the Consulting Assignments
  paragraph and older-employer bullets as the flex space.

**Cover letter**
- Today's date in `dd MMMM yyyy`, in paragraph 1.
- Salutation: `Dear <Name>,` or `Dear <Company> Hiring Team,`.
- Four body paragraphs, about 300–380 words in total so the letter stays on one page at 12 pt:
  1. The exact role title, the company, and a one-sentence value proposition tied to what the
     company needs most.
  2. The strongest proof: 2–3 quantified accomplishments that map to the top requirements.
  3. Complementary or current experience (usually Thread AI and/or WEF) that covers the remaining
     requirements.
  4. What Jonathan would do in the role (framed as intent, not as completed work), plus the close.
- Name the company specifically at least twice. Avoid generic lines that could go to any employer.
  After drafting, run the prose through the `humanizer` skill's checklist (no stock AI phrasing,
  no "not X but Y" constructions, no inflated adjectives).
- Keep the sender block (123 Mulberry Street…), the five blank signature lines, "Sincerely,", and
  the typed name exactly as they are.

## 3. Build the files

Use the skill's own Python environment. The skill folder is shared by Codex and Claude Code
(canonical copy: `~/Documents/Skills/job-application-tailor`, symlinked from `~/.codex/skills/` and
`~/.claude/skills/`), so always use these paths:
`PY=~/Documents/Skills/job-application-tailor/.venv/bin/python` and
`S=~/Documents/Skills/job-application-tailor/scripts`. If `.venv` is missing, run
`~/Documents/Skills/job-application-tailor/setup.sh`.

1. Dump each template you need: `$PY $S/patch_docx.py --dump $S/../assets/<template>.docx`.
2. Write one JSON plan per document in the scratchpad. A plan lists the final body paragraphs in
   order: `{"paragraphs":[{"from":0},{"from":1,"text":"12 October 2026"},...]}`.
   - Omitting `text` copies a paragraph unchanged. Omitting an index deletes that paragraph.
     Repeating an index clones it, which is how you add a bullet or an employer block.
   - `"text": "..."` replaces a paragraph's text and keeps its formatting.
   - `"text": [..]` passes one string per run, for the label paragraphs (Skills, Certifications,
     and so on).
   - `"lr": ["Left","Right"]` rebuilds a two-sided line with a true right-aligned tab. Use it for
     any employer, title/date, or school line whose text changes.
3. Apply each plan: `$PY $S/patch_docx.py <template> plan.json "<out>.docx"`. Write the output
   under `~/Downloads/Applications/<Company> - <Role>/`. Word can only export PDFs from inside
   `~/Downloads`.

File names (filesystem-safe; the exact title goes inside the documents):
- `JSherman_<Role>_<Company>_<YYYY-MM-DD>_Cover Letter.docx`
- `JSherman_<Role>_<Company>_<YYYY-MM-DD>_Resume (1 Page).docx`
- `JSherman_<Role>_<Company>_<YYYY-MM-DD>_Resume (2 Pages).docx`

## 4. Render and verify (required)

1. Render each DOCX: `$S/render.sh "<file>.docx" <scratchpad>/qa`. This exports the PDF next to
   the DOCX through Microsoft Word and writes one PNG per page.
2. Read every PNG. Check for: correct page count, no text spilling onto an extra page, all dates
   right-aligned on the same edge, one-line bullets in the 1-page resume, no orphaned section
   headers, the signature not overlapping "Sincerely,", and no leftover template text.
3. Run the structural gate:
   `$PY $S/verify.py --kind cover-letter CL.docx CL.pdf --kind resume-1page R1.docx R1.pdf --kind resume-2page R2.docx R2.pdf`
   It checks page counts, that only `word/document.xml` changed, that geometry is unchanged, that
   no new font or size appears, and it flags leftover placeholders. Fix any failure and re-render.
4. If a document is too long, shorten text: trim lower-priority bullets, tighten the summary, or
   drop an older employer. Never shrink fonts, margins, spacing, or the signature. If it is too
   short (2-page only), restore relevant bullets from the template.

## 5. Deliver

Report briefly:
- links to the files (DOCX + PDF for each document)
- the top keywords you targeted, and where each one landed
- any fact flags raised from `fact-guardrails.md`, and the choice you made for each
- confirmation of the page counts and that the verify gate passed

Don't paste whole documents into chat unless asked. Never submit an application or contact a
recruiter as part of this skill. Those need separate approval from Jonathan.
