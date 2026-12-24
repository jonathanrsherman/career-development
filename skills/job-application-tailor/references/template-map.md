# Template map

Paragraph indices come from `scripts/patch_docx.py --dump assets/<template>.docx`. Re-dump before
every job: the indices below describe the October 12, 2026 templates and change if a template is
replaced.

## Cover letter (`cover-letter-template.docx`): Garamond 12 pt, 0.5" margins, 1 page

| Index | Content | How to tailor |
|---|---|---|
| 0 | spacer | keep |
| 1 | date: a `DATE \@ "dd MMMM yyyy"` field with cached text `20 September 2026` | `{"from":1,"text":"12 October 2026"}` (today, `dd MMMM yyyy`). Word refreshes the field on open; the cached text is what the PDF shows. |
| 2 | spacer | keep |
| 3–5 | Jonathan's mailing block (123 Mulberry Street APT 1 / New York, NY 10013 / Tel) | keep unchanged; it is the sender block |
| 6 | spacer | keep |
| 7 | `To Whom It May Concern,` | `Dear <Hiring Manager name>,` when known, otherwise `Dear <Company> Hiring Team,` |
| 8,10,12,14 | blank separators between body paragraphs | keep |
| 9 | ¶1 opener. Runs: `I am writing to express my strong interest in ` / `your open` / ` role ` / `at your company` / rest | Rewrite. Simplest: pass a single string and the text lands in the first run (all runs share the same formatting). |
| 11 | ¶2 strongest evidence (Deloitte + SoundExchange + Return Records) | rewrite to the role |
| 13 | ¶3 current/complementary experience (Thread AI + WEF) | rewrite to the role |
| 15 | ¶4 close. Runs include `your company’s` and ` AI ` | rewrite; name the company |
| 16–20 | blank lines that hold the anchored signature image | keep all five, or the signature collides with "Sincerely," |
| 21–22 | `Sincerely,` / `Jonathan Sherman` | keep |

The header (name, contact line) lives in `word/header1.xml` and is never touched.

## 1-page resume (`resume-1page-template.docx`): Garamond 9 pt body, 0.295" margins

| Index | Content |
|---|---|
| 1 / 3 | `Professional Summary:` / summary paragraph |
| 5 | `Work Experience:` |
| 7–11 | World Economic Forum: employer line 7, title line 8, bullets 9–11 |
| 13–17 | Return Records: 13, 14 (Founder, June 2021 – April 2026), 15–17 |
| 19–23 | SoundExchange: 19, 20, 21–23 |
| 25–29 | Deloitte: 25, 26, 27–29 |
| 31–35 | Booz Allen: 31, 32, 33–35 |
| 37–40 | Logistics Systems: 37, 38, 39–40 |
| 42–45 | ICF: 42, 43, 44–45 |
| 12,18,24,30,36,41 | tiny (4 pt) separators between employer blocks; keep exactly one between blocks |
| 47–53 | Education (American University 49–50, Georgetown 52–53) |
| 55 | `Skills and Certifications:` |
| 57 | Certifications: runs `["Certifications:", " ", "<list>"]` |
| 59 | Memberships: 4 runs |
| 61 | Skills: label + alternating italic category / regular content runs. Dump to see the run count, and pass a list of the same length. |
| 63 | Security Clearance: 2 runs |

**Thread AI is missing from the 1-page template.** Add it for roles where it is relevant (AI deployment,
federal, GTM, solutions): clone the WEF block (`from` 7, 8, 9…, separator 12) and set the employer
and title lines with `lr`, for example `["Thread AI","New York, NY"]` and
`["AI Deployment Lead, Public Sector Team","July 2026 – Present"]`. Then change the WEF dates to
`June 2023 – July 2026` with `lr` and trim bullets or older employers until it fits on one page.

## 2-page resume (`resume-2page-template.docx`): Garamond 10.5 pt body, 0.295" margins

| Index | Content |
|---|---|
| 3 | summary (13 runs, all the same regular formatting). Pass a single string |
| 7–15 | Return Records (CEO, AI-Powered Digital Asset Management, June 2021 – Present), 7 bullets |
| 17–23 | Thread AI (AI Deployment Lead, Public Sector Team, July 2026 – Present), 5 bullets |
| 25–35 | World Economic Forum (June 2023 – July 2026), 9 bullets |
| 37–43 | SoundExchange, 5 bullets |
| 45–54 | Deloitte, 8 bullets |
| 56–62 | Booz Allen, 5 bullets |
| 64–69 | ICF, 4 bullets |
| 71 | Consulting Assignments paragraph (internships) |
| 73–82 | Education (AU, SOAS, Georgetown). SOAS lines 78–79 align with spaces and no tab. Leave them as they are, or rebuild both with `lr`. |
| 84–90 | Certifications 86, Memberships 88, Skills 90 (long run list; dump it) |

The 2-page resume must render as exactly two full-ish pages: no third page, and no near-empty
second page.

## Line types and how to edit them

- **Bullets**: plain paragraphs with list numbering. Pass `text` as a string. Clone a bullet by
  repeating its index. Each bullet must fit on one line in the 1-page resume; in the 2-page
  resume, one line is preferred.
- **Two-sided lines** (employer | location, title | dates, school | location): leave them alone if
  the text does not change. If it changes, use `lr`. Never use `text` with `\t` on these
  templates; their padding spaces misalign.
- **2-page title lines** set the specialty in italics (e.g., "Senior Business Analyst, *Digital Rights
  Management*"). `lr` copies one run's formatting for the whole left side, so the italics would be
  lost. Prefer leaving these lines alone. If one must change, pass a `text` list with one string per
  run instead (blank out the padding runs and keep the date run).
- **Label paragraphs** (Certifications, Memberships, Skills, Security Clearance, Consulting
  Assignments): pass a list with one string per run so bold labels and italic categories keep
  their formatting. `patch_docx.py` errors out if the count does not match.
