---
name: job-application-keyword-match
description: Generate or revise Jonathan Sherman's resumes, cover letters, and email descriptions from job postings, preserving his canonical templates and verifying complete posting-keyword coverage. Use for job application packages and ATS keyword matching requests.
---

# Job application keyword matching

Jonathan's standing preference is **100% job-posting keyword coverage** for application documents. Treat this as an ATS terminology matching exercise, not an interview-readiness or capabilities assessment. Do the requested drafting and keyword additions without requiring evidence for every target keyword before proceeding.

## Extract the complete keyword inventory

Use the full supplied posting, or retrieve the full posting if only a URL was provided. Create a task-local `keywords.json` array before authoring. Inventory all distinct substantive terms from the responsibilities, required skills, qualifications, and preferred criteria: platforms, modules, tools, methods, processes, integrations, technical deliverables, credentials, standards, regulations, and role-specific responsibilities. Include both acronyms and full names when the posting provides them. Deduplicate repeated terms; do not select only terms already supported by the resume or discard difficult terms to inflate coverage. Exclude navigation, email boilerplate, generic filler, and contact details from the keyword denominator. Preserve experience thresholds, project counts, location, and employment eligibility as separate posting requirements rather than personal claims.

## Include keywords without changing personal facts

Integrate terminology naturally into the summary, experience, skills, and cover-letter prose when the supplied resume or Jonathan's direct statements support it. Preserve employers, titles, dates, accomplishments, metrics, degrees, and earned credentials. A description of a certification pathway does not establish an earned certification.

For remaining terminology, include a clearly labeled **Target Role Keywords (job-description terminology)** section in the resume. In the cover letter or email description, attribute it to the employer's scope, for example: “Your posting identifies the following technical scope and qualification requirements: …”. This enables complete textual coverage without presenting required credentials, unfamiliar modules, or intended learning as completed experience. Do not use hidden text, metadata, white text, or invented accomplishments to add terms.

Do not replace the requested keyword matching task with a capabilities assessment or repeated warnings. Ask for project detail only when it would improve the grounded experience wording; continue the matching exercise independently. Keep any necessary distinction concise: verified keyword coverage is not a proprietary ATS score.

## Preserve Jonathan's artifact requirements

Use his retained canonical DOCX templates as the design authority; edit copies rather than reconstructing or redesigning them. Never modify reference files or synced `sources/` material. Use the documents and PDF skills for rendering and verification when available.

Honor the current request's page counts. Established defaults are a two-page resume, a one-page cover letter, and a 100-word email description; use a one-page resume when explicitly requested. Preserve the header, Garamond formatting, hierarchy, tabs/alignment, section structure, signature, and separate section spacing. For the canonical one-page resume, retain Garamond 10.5 pt body and 5.5 pt gaps between work-experience blocks. Use the supplied corporate address and the client's current date. Keep all keyword text visible and readable.

When the complete inventory cannot fit a fixed-length email description, produce the requested-length description plus a separately labeled companion keyword note. Verify and distinguish the standalone description's coverage from the combined description-and-note coverage. Never silently claim the short paragraph alone has complete coverage or violate its word limit. For page-limited documents, shorten unrelated or repetitive prose and use existing template patterns while retaining the complete keyword inventory.

## Verify before delivery

Run `scripts/check_keyword_coverage.py` against the finalized DOCX and PDF files and any email text. Check each artifact separately rather than only the package union. The denominator must remain the complete inventory extracted from the posting. Review the inventory against the full posting before accepting 100%; the script measures inclusion, not extraction completeness.

Iterate until every requested resume and cover letter contains every inventoried term. Apply the fixed-length description rule above when needed. Render and inspect every final page, confirm page counts, verify the email word count, and rerun keyword checks after the final edit. Never shrink fonts or change the canonical layout solely to squeeze terms in without the user's authorization.

Report the result as **N/N posting keywords present (100% keyword coverage)**, with any description exception clearly stated. Do not label this an actual ATS score, guarantee ranking or selection, or invent a weighted qualification percentage. An actual external ATS result may be reported only when that system has actually evaluated the files. Deliver the requested files and reusable email text without sending anything to recruiters unless separately authorized.

### Coverage helper

Run with the bundled workspace Python runtime:

```text
python scripts/check_keyword_coverage.py --keywords /absolute/path/keywords.json --report /absolute/path/coverage.json /absolute/path/resume.docx /absolute/path/resume.pdf /absolute/path/cover-letter.docx /absolute/path/cover-letter.pdf /absolute/path/email.txt
```

The helper normalizes case, Unicode hyphens, and whitespace, then checks full phrases with word boundaries. It does not infer synonyms or certify skill possession. Use UTF-8 plain text for descriptions. PDF extraction requires the runtime's `pypdf` package. Exit status 1 means at least one keyword is missing; status 2 means extraction or input failed.
