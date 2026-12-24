# job-application-tailor (shared by Codex and Claude Code)

Tailors Jonathan Sherman's three Word templates (cover letter, 1-page resume, 2-page resume) to a
job posting and outputs verified DOCX + PDF files.

- Canonical folder: `~/Documents/Skills/job-application-tailor`
- Codex: `~/.codex/skills/job-application-tailor` → symlink to this folder
- Claude Code: `~/.claude/skills/job-application-tailor` → symlink to this folder

Edit files here once and both tools see the change.

## Requirements
macOS, Microsoft Word (PDF export), Python 3. Run `./setup.sh` once to create `.venv`.

## Use in Codex
Open Codex in your home folder and say, for example:
> Use the job-application-tailor skill to tailor my cover letter, 1-page resume, and 2-page resume to
> <job link or pasted posting>. Address: <recipient>. Save to Downloads.

Codex needs permission to run Microsoft Word through `osascript` and to write to `~/Downloads`.
If it runs sandboxed, approve those commands when asked (or use `/permissions`).

## Layout
- `SKILL.md`: the workflow
- `references/`: template paragraph map, fact guardrails, standing preferences
- `assets/`: the three master templates (never edited in place)
- `scripts/`: `patch_docx.py` (apply a JSON plan), `render.sh` (Word → PDF → PNGs), `verify.py` (gate)
- `examples/openai-enablement-lead-government/`: the full plans from the Nov 17, 2026 OpenAI package
