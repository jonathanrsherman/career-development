# career-development

Job search tools, interview prep, instructions and scheduled task prompts.

## Layout
- `automations/`: prompts for scheduled tasks. The live task in Claude is the source of truth until it is moved.
- `dashboards/`: job search web apps with sample data only.
- `instructions/`: assistant instructions that can be pasted into any chat app.
- `handoffs/`: dated summaries for starting a new session.
- `interview-prep/`, `notes/`, `resumes/`, `tools/`, `reports/`, `snapshots/`: supporting work.
- `skills/`: three job application skills. The other skills are in ai-skills.


## Facts
- Never invent a role, date, number or credential. Check `skills/job-application-tailor/references/fact-guardrails.md` first.
- Real application records go in `dashboards/jobs-application-dashboard/applications.json`, which Git ignores.

## Writing style
- No quotation marks and no em dashes in anything Jonathan reads. Jonathan uses voice notes and finds them distracting.
- Executive style, low density. Lead with the answer.
- Draft outreach for Jonathan to review. Never send it.
- When asked to change part of a design or document, change only that part.

## Workflow
- Work on a branch and open a pull request. Do not push to main.
- Skills live in the ai-skills repo. Do not start a second copy here.

## Never commit
- Passwords, keys, tokens or client secret files.
- Contact books, email exports or anything with other people's personal details.
- Material covered by a confidentiality agreement with a former employer.
