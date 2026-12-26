# Daily jobs brief

A private, magazine style page of the best open roles of the day. A scheduled Claude session finds the roles, scores them against a resume and adds an edition each morning.

Everything here is example data. The companies, people, numbers and resume lines are made up.

## What the page does

- **Title page:** sums up the day's roles by fit score, interview chance, people to connect with, pay, locations, titles, industries, skills and certificates. Every figure is counted from the roles below it, and pressing one shows those roles.
- **Insights:** where to start, history with these employers, strengths they ask for most, gaps that keep coming up, and which kinds of title reached interviews.
- **Roles:** up to 20, with sort, filters and details that open in place: why it fits, where it falls short, what to highlight, who to connect with and the link to apply.

## Try it

```
cd tools/daily-jobs-brief
python3 scripts/build_edition.py day-example.json .
python3 scripts/check_edition.py editions/2027-01-04.json
python3 -m http.server 8000 --directory site
```

Then open `http://localhost:8000/#2027-01-04`. The scripts need Python 3 and nothing else.

## Files

| File | What it is |
|---|---|
| `site/index.html` | The page. It never changes from day to day |
| `site/config.json` | Everything personal: job lanes, cities, score bar, resume lines and gap advice |
| `site/data/` | One file a month, read by the page |
| `day-example.json` | What a run writes by hand for one day |
| `scripts/build_edition.py` | Sorts the roles, marks new or still open, and updates the month file |
| `scripts/check_edition.py` | Checks an edition before it goes on the page |
| `scripts/history.py` | Turns a CSV of past applications into counts |
| `routine-prompt.md` | Instructions for the scheduled run, with blanks to fill in |

## Make it yours

1. Fill in `site/config.json` and the blanks in `routine-prompt.md`.
2. Delete the example edition and month file.
3. Keep your own config, record, editions and data out of a public repo. They name people and show where you apply.

Fit scores and interview chances are estimates. Not made or endorsed by Anthropic.
