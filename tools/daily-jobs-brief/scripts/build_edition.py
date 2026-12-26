#!/usr/bin/env python3
"""Build one edition from the day's roles, then put it in the month file the page reads.
Usage: python3 build_edition.py day.json folder
folder holds editions/, site/ and record/record.json. day.json holds:
  {"date": "YYYY-MM-DD",
   "keep": ["role id", ...]          ids from the last edition, checked today and still open
   "change": {"role id": {...}}      only the fields that changed on a kept role
   "roles": [ ... ]                  new roles, written in full, without id, status or past
   "pick": {"role": "Title at Company as text", "text": "..."}, "show_record": true or false,
   "note": ""}
It sorts by fit, then by interview chance, keeps the top ones (most, in site/config.json), marks New or Still open, and counts earlier applications.
"""
import glob, json, os, re, sys

day, root = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]
norm = lambda s: re.sub(r"[^a-z0-9]+", "", re.sub(r"\(.*?\)", "", s or "").lower())
rid = lambda r: norm(r["company"])[:24] + "-" + norm(r["title"])[:40]
old = [f for f in sorted(glob.glob(os.path.join(root, "editions", "*.json"))) if os.path.basename(f)[:10] < day["date"]]
last = {r["id"]: r for r in json.load(open(old[-1], encoding="utf-8")).get("roles", [])} if old else {}
cfg = json.load(open(os.path.join(root, "site", "config.json"), encoding="utf-8"))
rec = json.load(open(os.path.join(root, "record", "record.json"), encoding="utf-8"))


def past(company):
    n = norm(company)
    return sum(c for k, c in rec["firms"].items() if k == n or min(len(k), len(n)) >= 4 and (k.startswith(n) or n.startswith(k)))


roles = []
for i in day.get("keep", []):
    if i not in last:
        sys.exit(f"{i} is not in the last edition")
    roles.append({**last[i], **day.get("change", {}).get(i, {}), "status": "open"})
for r in day.get("roles", []):
    i = rid(r)
    was = last.get(i)
    roles.append({**r, "id": i, "status": "open" if was else "new", "since": was["since"] if was else day["date"]})
for r in roles:
    r["past"] = past(r["company"])
roles = sorted({r["id"]: r for r in roles}.values(), key=lambda r: (-r["fit"], -r["chance"], r["company"]))[:cfg["most"]]
ed = {"date": day["date"], "roles": roles, "note": day.get("note", "")}
for k in ("pick",):
    if day.get(k):
        ed[k] = day[k]
if day.get("show_record", True):
    ed["record"] = {k: rec[k] for k in ("as_of", "sent", "answered", "kinds")}
json.dump(ed, open(os.path.join(root, "editions", day["date"] + ".json"), "w"), ensure_ascii=False, indent=1)
m = os.path.join(root, "site", "data", day["date"][:7] + ".json")
month = json.load(open(m, encoding="utf-8")) if os.path.exists(m) else {"month": day["date"][:7], "editions": []}
eds = [e for e in month["editions"] if e["date"] not in (day["date"], "end")]
month["editions"] = sorted(eds + [ed], key=lambda e: e["date"], reverse=True) + [{"date": "end"}]
json.dump(month, open(m, "w"), ensure_ascii=False)
print(len(roles), "roles,", sum(r["status"] == "new" for r in roles), "new. Wrote", m)
