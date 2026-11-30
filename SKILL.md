# WomenStack Daily

Fetch the latest WomenStack Daily briefing — a daily Chinese/English
newsletter for developers (official updates, AI builders' X posts,
tech news, technical reads, community signals, GitHub trending) —
and use it in the agent's work.

## When to use this skill

- The user asks what's new today / what's in today's WomenStack Daily.
- The user asks about a topic covered by the daily (e.g. "did the daily
  mention Anthropic's IPO?", "what did Karpathy post?").
- The user wants the daily's links or a summary for a specific date or
  section.

## How it works

The daily is a public static site, no login or API key needed:

- Index: `https://womenstack.github.io/women-stack-daily-site/data/recent.json`
  (the latest 7 issues)
- One issue: `https://womenstack.github.io/women-stack-daily-site/daily/YYYY-MM-DD.html`
  (50 items in 6 sections, Chinese + English)

Use the bundled script — it fetches the index, picks the issue, parses
the HTML and prints Markdown. Do not scrape the site by hand.

```bash
python3 scripts/fetch_daily.py               # latest issue, all sections (Chinese)
python3 scripts/fetch_daily.py --list         # list the 7 recent issues
python3 scripts/fetch_daily.py --date 2026-11-30
python3 scripts/fetch_daily.py --sections 官方更新,AI建造者
python3 scripts/fetch_daily.py --lang en      # English titles + summaries
python3 scripts/fetch_daily.py --no-summary   # titles + links only
```

## Rules

- The script needs network access to `womenstack.github.io` only.
- Only the last 7 days are on the site index. If the user asks for an
  older date, say so and offer the newest available instead of guessing.
- Quote titles, links and sources exactly as returned. Never invent an
  item, a link or a date.
- The daily's own "Top 3" picks are not in the site data; if the user
  asks for them, say they are on the poster, not in this feed.
- The site updates once a day (morning Beijing time). If today's issue
  is not listed yet, say the latest available date and offer to check
  again later.
