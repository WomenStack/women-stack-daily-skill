**English** | [中文](./README.zh-CN.md)

# women-stack-daily skill

A Claude Code-style skill that lets an agent fetch the WomenStack Daily
briefing (a daily developer newsletter, 50 items, 6 sections) and use it
in its work. No API key, no login — the daily is a public static site.

## Contents

- `SKILL.md` — the skill definition (when to use it, how it works, rules)
- `scripts/fetch_daily.py` — stdlib-only fetcher + parser (Python 3.8+)

## Install

One-click (paste into your agent):

```
create or update a skill from https://womenstack.github.io/women-stack-daily-site/skill-install.json
```

Or copy this folder manually into your skills directory:

```bash
# Claude Code (user scope)
cp -r women-stack-daily-skill ~/.claude/skills/women-stack-daily
# or project scope
cp -r women-stack-daily-skill .claude/skills/women-stack-daily
```

## Try it

```bash
python3 ~/.claude/skills/women-stack-daily/scripts/fetch_daily.py --list
python3 ~/.claude/skills/women-stack-daily/scripts/fetch_daily.py
```

## What it returns

The latest issue as Markdown: 6 sections（官方更新 / AI建造者 /
科技新闻 / 技术阅读 / 社区信号 / GitHub热榜）, each item with its
Chinese title, link, summary and source. `--lang en` gives the English
version. Only the last 7 days are kept on the site.

## Source

Daily content: https://womenstack.github.io/women-stack-daily-site/
Project: WomenStack (https://github.com/WomenStack)
