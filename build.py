#!/usr/bin/env python3
"""Generate the site's HTML pages from the published Google Sheet (sheet-url.txt)
or, if that file is empty, from content.csv. Standard library only."""
import csv, html, io, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
NAME = "Andrew Pendleton"
NAV = [("index.html", "Home"), ("research.html", "Research"), ("teaching.html", "Teaching"), ("projects.html", "Projects")]
PAGES = {"index.html": ("Home", "home"), "research.html": ("Research", "research"),
         "teaching.html": ("Teaching", "teaching"), "projects.html": ("Projects", "projects")}
KNOWN = {"settings", "news", "research", "teaching", "projects"}

def load_rows():
    url = (ROOT / "sheet-url.txt").read_text().strip()
    if url:
        req = urllib.request.Request(url, headers={"User-Agent": "site-build"})
        text = urllib.request.urlopen(req, timeout=30).read().decode("utf-8-sig")
        src = "Google Sheet"
    else:
        text = (ROOT / "content.csv").read_text(encoding="utf-8-sig"); src = "content.csv"
    rd = csv.reader(io.StringIO(text))
    head = [h.strip().lower() for h in next(rd, [])]
    if "page" not in head or "text" not in head:
        sys.exit(f"{src} is not a content table (missing 'page'/'text' columns). Is it published as CSV?")
    rows = [{h: (r[i].strip() if i < len(r) else "") for i, h in enumerate(head)} for r in rd]
    rows = [r for r in rows if any(r.values())]
    if not any(r["page"].lower() in KNOWN for r in rows):
        sys.exit(f"{src} has no recognizable rows; refusing to overwrite the site.")
    for r in rows: r["page"] = r["page"].lower()
    print(f"Loaded {len(rows)} rows from {src}")
    return rows

esc = html.escape
def safe(u): return "" if re.match(r"\s*(javascript|data):", u or "", re.I) else (u or "")
def link(label, url): return f'<a href="{esc(safe(url) or "#", quote=True)}">{esc(label)}</a>'

def rich(text):  # *italic*; leading [ means placeholder
    parts = text.split("*"); out = "".join(f"<em>{esc(p)}</em>" if i % 2 else esc(p) for i, p in enumerate(parts) if p)
    return f'<span class="todo">{out}</span>' if text.startswith("[") else f"<span>{out}</span>"

def item(r):
    s = "<li>"
    if r["date"]: s += f'<span class="date">{esc(r["date"])}</span>'
    if r["text"]: s += rich(r["text"])
    if r["url"]: s += (" " if r["text"] else "") + link(r["link_text"] or "link", r["url"])
    return s + "</li>"

def lists(rows):
    groups = {}
    for r in rows: groups.setdefault(r["section"], []).append(r)
    out = ""
    for k, rs in groups.items():
        out += (f"<h2>{esc(k)}</h2>\n" if k else "") + "<ul>\n" + "\n".join(item(r) for r in rs) + "\n</ul>\n"
    return out

def home(S, rows):
    left = ""
    for p in re.split(r"\n\s*\n", S.get("bio", "")):
        if p.strip(): left += f"<p>{rich(p.strip())}</p>\n"
    if S.get("advisor"): left += f'<p>I am advised by {link(S["advisor"], S.get("advisor_url", ""))}.</p>\n'
    links = [(l, S.get(k, "")) for l, k in [("CV", "cv_url"), ("arXiv", "arxiv_url"), ("Google Scholar", "scholar_url"), ("GitHub", "github_url")] if S.get(k)]
    if links: left += "<p>" + " · ".join(link(l, u) for l, u in links) + "</p>\n"
    photo = ""
    if S.get("photo", "") != "none":
        photo = f'<div class="photo"><img src="{esc(safe(S["photo"]), quote=True)}" alt=""></div>' if S.get("photo") else '<div class="photo">photo</div>'
    news = [dict(r, section="") for r in rows if r["page"] == "news"]
    return f'<div class="top"><div>\n{left}</div>{photo}</div>\n' + (("<h2>News</h2>\n" + lists(news)) if news else "")

def footer(S):
    f = esc(NAME) + (" · " + esc(S["affiliation"]) if S.get("affiliation") else "")
    e = S.get("email", "")
    if e:
        f += " · " + (link(e, "mailto:" + e) if "@" in e and not e.startswith("[") else f'<span class="todo">{esc(e)}</span>')
    return f

def main():
    rows = load_rows()
    S = {r["section"]: r["text"] for r in rows if r["page"] == "settings"}
    desc = re.sub(r"\s+", " ", S.get("bio", "")).strip()
    for fn, (title, key) in PAGES.items():
        nav = "".join(f'<a href="{f}"' + (' aria-current="page"' if f == fn else "") + f">{l}</a>" for f, l in NAV)
        body = home(S, rows) if key == "home" else lists([r for r in rows if r["page"] == key])
        meta = f'<meta name="description" content="{esc(desc, quote=True)}">\n' if key == "home" and desc else ""
        (ROOT / fn).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · {esc(NAME)}</title>
{meta}<link rel="stylesheet" href="style.css">
</head><body><div class="wrap">
<header><h1 class="name">{esc(NAME)}</h1>
<nav>{nav}</nav></header>
<main>
{body}</main>
<footer>{footer(S)}</footer>
</div></body></html>
''', encoding="utf-8")
    print("Wrote", ", ".join(PAGES))

main()
