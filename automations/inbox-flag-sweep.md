# Inbox flag sweep

- **Schedule:** every two hours from 8:07 AM to 8:07 PM New York time
- **Needs:** Gmail (read only)
- **Exported from Claude:** December 24, 2026. The live scheduled task is still the source of truth.
- **Changed here:** the names of people and companies on open threads became a placeholder. Fill in `OPEN_THREADS` when you set it up. A one-week watch on a single employer that ends December 27, 2026 was left out.

## Prompt

Scheduled inbox sweep. Search all of Jonathan's Gmail (not just in:inbox; he archives fast) for mail received since the last sweep: -in:sent, skip promotions/social, job-alert blasts and newsletters. Flag only what's worth his attention: real people writing to him, interview/meeting invites or changes, replies on open threads (OPEN_THREADS), money/lease/housing, tickets, deadlines. Read-only: never label, archive, draft or send. If nothing new is worth flagging, end the turn without a message. Otherwise post one short message listing each flag with a Gmail link and why it matters.
