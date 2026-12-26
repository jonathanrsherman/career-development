#!/usr/bin/env python3
"""Turn a list of past applications into the counts the insights use. Counts only.
Usage: python3 history.py applications.csv record/record.json
The CSV has a header row with: date, company, title, status. status is one of
Applied, Rejected, Interview, Declined, Offer or Accepted. The title groups come from kinds in site/config.json.
One line a company and title, the furthest stage wins. Keep your own CSV and record.json out of a public repo.
"""
import collections, csv, json, os, re, sys

CFG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "config.json"), encoding="utf-8"))
KINDS, SINCE, OFF = CFG["kinds"], CFG["history"]["since"], CFG["history"]["leave_out"]
RANK = {"Applied": 1, "Rejected": 2, "Interview": 3, "Declined": 4, "Offer": 4, "Accepted": 5}
norm = lambda s: re.sub(r"[^a-z0-9]+", "", re.sub(r"\(.*?\)", "", s or "").lower())
best, firms, last = {}, collections.Counter(), ""
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")):
    if r["status"] not in RANK:
        continue
    last = max(last, r["date"])
    if norm(r["company"]):
        firms[norm(r["company"])] += 1
    if not r["title"] or r["date"] < SINCE or OFF and re.search(OFF, r["company"] + " " + r["title"], re.I):
        continue
    k = norm(r["company"]) + norm(r["title"])
    if k not in best or RANK[r["status"]] > RANK[best[k][0]]:
        best[k] = (r["status"], r["title"])
kinds = collections.OrderedDict((k, [0, 0]) for k in [k for k, _ in KINDS] + ["Everything else"])
for status, title in best.values():
    kind = next((k for k, p in KINDS if re.search(p, title, re.I)), "Everything else")
    kinds[kind][0] += 1
    kinds[kind][1] += RANK[status] >= 3
out = {"as_of": last, "sent": sum(v[0] for v in kinds.values()), "answered": sum(v[1] for v in kinds.values()),
       "kinds": [{"kind": k, "sent": v[0], "answered": v[1]} for k, v in kinds.items()], "firms": dict(sorted(firms.items()))}
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print({k: v for k, v in out.items() if k != "firms"})
