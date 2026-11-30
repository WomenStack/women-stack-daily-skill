#!/usr/bin/env python3
"""Fetch WomenStack Daily and print it as Markdown. No API keys needed.

Data source: the public WomenStack Daily site (GitHub Pages).
- https://womenstack.github.io/women-stack-daily-site/data/recent.json
  lists the latest 7 issues (date, title, path).
- https://womenstack.github.io/women-stack-daily-site/daily/YYYY-MM-DD.html
  is one full issue: 50 items in 6 sections, bilingual (zh/en).

Usage:
    fetch_daily.py [--date YYYY-MM-DD] [--latest] [--list]
                   [--sections 官方更新,AI建造者] [--lang zh|en] [--no-summary]

- No arguments: the latest issue, all sections, Chinese titles + summaries.
- --date: a specific issue (must be listed in recent.json, i.e. within
  the last 7 days; older issues are not on the site index).
- --list: just list the 7 recent issues and exit.
- --sections: only the named sections (Chinese section names, comma
  separated, e.g. 官方更新,AI建造者,GitHub热榜).
- --lang en: English titles + summaries instead of Chinese.
- --no-summary: titles + links only, no summary paragraphs.

Exit codes: 0 ok, 1 fetch/parse failure, 2 requested date not available.
"""
import argparse
import html as html_mod
import json
import re
import sys
import urllib.request
from urllib.error import HTTPError, URLError

BASE = "https://womenstack.github.io/women-stack-daily-site"
RECENT_URL = BASE + "/data/recent.json"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "women-stack-daily-skill/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


def clean(text):
    return html_mod.unescape(re.sub(r"\s+", " ", text or "")).strip()


def parse_issue(page_html, lang):
    """Return (sections, total) where sections is a list of
    (section_name, [ {title, url, summary, source} ... ])."""
    # Section headings: <h2 data-lang="zh">NAME (N)</h2> (each has an English
    # twin with data-lang="en" right after it; only the requested language
    # is a section boundary).
    heads = [(m.start(), clean(m.group(1))) for m in
             re.finditer(r'<h2[^>]*data-lang="%s"[^>]*>([^<]+?)\s*\(\d+\)</h2>' % lang,
                         page_html)]
    articles = []
    for m in re.finditer(r"<article[^>]*>(.*?)</article>", page_html, re.S):
        block = m.group(1)
        # Title link; a NEW badge <span> may sit between <h3> and <a>.
        title_m = re.search(
            r'<h3[^>]*data-lang="%s"[^>]*>(?:\s*<span[^>]*>[^<]*</span>)*\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>' % lang,
            block, re.S)
        new_m = re.search(r'<span class="badge-new">', block)
        summ_m = re.search(
            r'<p class="summary[^>]*data-lang="%s"[^>]*>(.*?)</p>' % lang,
            block, re.S)
        src_m = re.search(
            r'<div class="source-date">.*?<div[^>]*data-lang="%s"[^>]*>(.*?)</div>' % lang,
            block, re.S)
        if not title_m:
            continue
        title = clean(re.sub(r"<[^>]+>", "", title_m.group(2)))
        if new_m:
            title = "NEW " + title
        articles.append({
            "pos": m.start(),
            "title": title,
            "url": title_m.group(1).strip(),
            "summary": clean(re.sub(r"<[^>]+>", "", summ_m.group(1))) if summ_m else "",
            "source": clean(re.sub(r"<[^>]+>", "", src_m.group(1))) if src_m else "",
        })
    sections = []
    for i, (pos, name) in enumerate(heads):
        end = heads[i + 1][0] if i + 1 < len(heads) else len(page_html)
        items = [a for a in articles if pos <= a["pos"] < end]
        if items:
            sections.append((name, items))
    return sections, len(articles)


def render(date, sections, total, lang, no_summary):
    lines = [f"# WomenStack Daily · {date}", "",
             f"共 {total} 条 · 来源：{BASE}/daily/{date}.html", ""]
    for name, items in sections:
        lines.append(f"## {name}（{len(items)}）")
        lines.append("")
        for it in items:
            lines.append(f"- [{it['title']}]({it['url']})")
            if not no_summary and it["summary"]:
                lines.append(f"  {it['summary']}")
            if it["source"]:
                lines.append(f"  {it['source']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--date", help="Issue date YYYY-MM-DD")
    ap.add_argument("--latest", action="store_true", help="Latest issue (default)")
    ap.add_argument("--list", action="store_true", help="List recent issues and exit")
    ap.add_argument("--sections", help="Comma-separated Chinese section names to keep")
    ap.add_argument("--lang", choices=["zh", "en"], default="zh")
    ap.add_argument("--no-summary", action="store_true")
    a = ap.parse_args()

    try:
        recent = json.loads(get(RECENT_URL))
    except (URLError, HTTPError, json.JSONDecodeError) as e:
        print(f"fetch failed: {RECENT_URL}: {e}", file=sys.stderr)
        return 1
    issues = recent if isinstance(recent, list) else recent.get("issues", [])
    if a.list:
        for it in issues:
            print(f"{it.get('date')}  {it.get('title', '')}  {BASE}/daily/{it.get('date')}.html")
        return 0

    if a.date:
        match = [it for it in issues if it.get("date") == a.date]
        if not match:
            print(f"no issue for {a.date} in the last {len(issues)} days "
                  f"(available: {', '.join(it.get('date', '?') for it in issues)})",
                  file=sys.stderr)
            return 2
        date = a.date
    else:
        date = issues[0].get("date")
    try:
        page = get(f"{BASE}/daily/{date}.html")
    except (URLError, HTTPError) as e:
        print(f"fetch failed: daily/{date}.html: {e}", file=sys.stderr)
        return 1
    sections, total = parse_issue(page, a.lang)
    if a.sections:
        keep = {re.sub(r"\s+", "", s) for s in a.sections.split(",") if s.strip()}
        sections = [(n, items) for n, items in sections
                    if re.sub(r"\s+", "", n) in keep]
    if not sections:
        print(f"no sections parsed from {date} (page format may have changed)",
              file=sys.stderr)
        return 1
    print(render(date, sections, total, a.lang, a.no_summary), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
