#!/usr/bin/env python3
"""Check one jobs edition, or a month file, before it goes on the page.
Usage: python3 check_edition.py editions/YYYY-MM-DD.json
"""
import json, os, re, sys

CFG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "config.json"), encoding="utf-8"))
LANES, CITIES, INDUSTRIES, SKILLS, GAPS = (CFG[k] for k in ("lanes", "cities", "industries", "skills", "gaps"))
TEXT = {"title": 10, "company": 8, "town": 3, "place": 14, "pay_note": 8, "posted_note": 6, "years": 12, "why": 28, "gap": 28, "team": 16, "check": 16, "site": 6}
KEYS = set(TEXT) | {"id", "status", "since", "past", "lane", "industry", "city", "pay_low", "pay_high", "posted", "closes", "skills", "certs", "gaps", "fit", "chance", "highlight", "person", "knows", "url"}
EMPTY_OK = {"pay_note", "posted_note", "check"}
# Job boards. A link goes to the employer's own posting, or the hiring system the employer uses.
BOARDS = r"linkedin|indeed|glassdoor|ziprecruiter|dice\.com|builtin|wellfound"
DATE = r"\d{4}-\d\d-\d\d"
bad = []
words = lambda t: len(str(t).split())


def need(ok, msg):
    if not ok:
        bad.append(msg)


def text(o, where=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k not in ("url", "profile"):
                text(v, f"{where}/{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            text(v, f"{where}[{i}]")
    elif isinstance(o, str):
        hit = re.search("[\"\u201c\u201d\u2018\u2013\u2014<>]", o)
        need(not hit, f"{where}: remove {hit.group(0) if hit else ''} from: {o[:60]}")
        need(not re.search(r"\S@\S+\.\w|\+?\d[\d ().-]{8,}\d", o) or re.fullmatch(DATE, o), f"{where}: no email or phone number: {o[:60]}")


def role(a, d):
    w = f"{d}, {a.get('title', 'no title')}"
    need(set(a) == KEYS, f"{w}: missing {sorted(KEYS - set(a))}, unknown {sorted(set(a) - KEYS)}")
    for f, n in TEXT.items():
        t = a.get(f)
        need(isinstance(t, str) and (t or f in EMPTY_OK), f"{w}: {f} is empty")
        need(words(t or "") <= n, f"{w}: {f} is {n} words at most")
    need(a.get("status") in ("new", "open") and re.fullmatch(DATE, a.get("since", "")), f"{w}: status or since is wrong, use build_edition.py")
    need(a.get("lane") in LANES, f"{w}: lane must be one of {LANES}")
    need(a.get("city") in CITIES, f"{w}: city must be one of {CITIES}, the town goes in town")
    need(a.get("industry") in INDUSTRIES, f"{w}: industry must be one of {INDUSTRIES}")
    need(1 <= len(a.get("skills", [])) <= 6 and set(a["skills"]) <= set(SKILLS), f"{w}: 1 to 6 skills from {SKILLS}")
    need(len(a.get("gaps", [])) <= 2 and set(a["gaps"]) <= set(GAPS), f"{w}: up to 2 gaps from {GAPS}")
    need(all(set(c) == {"name", "need"} and c["need"] in ("required", "preferred", "listed", "knowledge") for c in a.get("certs", [])), f"{w}: a certificate has name, and need: required, preferred, listed or knowledge")
    need(isinstance(a.get("fit"), int) and CFG["bar"] <= a["fit"] <= 100, f"{w}: fit is a whole number, {CFG['bar']} or above")
    need(isinstance(a.get("chance"), int) and 1 <= a["chance"] <= 80, f"{w}: chance is a whole number, a percent")
    lo, hi = a.get("pay_low"), a.get("pay_high")
    need(lo is None and hi is None or isinstance(lo, int) and isinstance(hi, int) and 20000 < lo <= hi, f"{w}: pay is two whole yearly amounts, or null in both when not posted")
    for f in ("posted", "closes"):
        need(a.get(f) == "" or re.fullmatch(DATE, a.get(f) or ""), f"{w}: {f} is YYYY-MM-DD or empty")
    need(a.get("posted") or a.get("posted_note"), f"{w}: no exact date, so posted_note says what is known, or Not shown")
    need(not a.get("closes") or a["closes"] >= d, f"{w}: closed on {a.get('closes')}")
    need(1 <= len(a.get("highlight", [])) <= 2 and all(3 <= words(h) <= 16 for h in a["highlight"]), f"{w}: 1 or 2 highlights of 16 words at most")
    p = a.get("person")
    if p is not None:
        need(set(p) == {"name", "title", "profile", "sure", "why"} and p["name"] and p["title"] and p["why"], f"{w}: a person has name, title, profile, sure and why")
        need(p.get("sure") in ("named", "likely", "possible"), f"{w}: sure is named, likely or possible")
        need(p.get("profile") == "" or re.fullmatch(r"https://[^\s?#\"'<>]+", p.get("profile") or ""), f"{w}: profile is an https address with no ? or #, or empty")
        need(words(p.get("why", "")) <= 22, f"{w}: person why is 22 words at most")
    k = a.get("knows")
    need(k is None or set(k) == {"name", "title", "note"} and k["note"] and words(k["note"]) <= 18, f"{w}: knows has name, title and a note of 18 words at most")
    # A job number after ? is fine when the employer's page needs it. Nothing else may follow the ?.
    need(re.fullmatch(r"https://[^\s?#\"'<>]+(\?(job|jobId|gh_jid|id|req|pid)=[\w-]+)?", a.get("url") or ""), f"{w}: address must be https, with nothing after ? but one job number")
    need(not re.search(BOARDS, a.get("url") or ""), f"{w}: link to the employer's own posting, not a job board")


def edition(e):
    d = e.get("date", "?")
    need(re.fullmatch(DATE, d), f"{d}: date must be YYYY-MM-DD")
    need(set(e) <= {"date", "roles", "note", "pick", "record"} and {"date", "roles", "note"} <= set(e), f"{d}: an edition has date, roles, note, and maybe pick and record")
    R = e.get("roles", [])
    need(len(R) <= CFG["most"], f"{d}: {CFG['most']} roles at most")
    need([(-r["fit"], -r["chance"]) for r in R] == sorted((-r["fit"], -r["chance"]) for r in R), f"{d}: roles go from the highest fit to the lowest")
    need(len({r["id"] for r in R}) == len(R) and len({r["url"] for r in R}) == len(R), f"{d}: a role appears twice")
    need(R or e.get("note"), f"{d}: no role at the bar, so note must say so plainly")
    need(words(e.get("note", "")) <= 30, f"{d}: note is 30 words at most")
    if R:
        p = e.get("pick") or {}
        need(any(p.get("role") in (r["id"], f"{r['title']} at {r['company']}") for r in R), f"{d}: pick.role must be Title at Company of a role on the list")
        need(5 <= words(p.get("text", "")) <= 45, f"{d}: pick.text is 45 words at most")
    for r in R:
        role(r, d)
    text(e, d)


data = json.load(open(sys.argv[1], encoding="utf-8"))
for e in data["editions"] if "editions" in data else [data]:
    if set(e) != {"date"}:
        edition(e)
print("\n".join(bad) if bad else "All good")
sys.exit(bool(bad))
