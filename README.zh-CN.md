[English](./README.md) | **中文**

# women-stack-daily skill

一个 Claude Code 风格的 skill，让 agent 能拉取 WomenStack Daily 日报（每天一期，50 条，6 个栏目）并用在它自己的工作里。不用 API key，不用登录——日报本身就是公开的静态站。

## 内容

- `SKILL.md` — skill 的定义（什么时候用、怎么工作、规则）
- `scripts/fetch_daily.py` — 只用标准库的拉取 + 解析脚本（Python 3.8+）

## 安装

一键安装（复制下面这句发给你的 agent）：

```
create or update a skill from https://womenstack.github.io/women-stack-daily-site/skill-install.json
```

或手动把这个文件夹复制到你的 skills 目录：

```bash
# Claude Code（用户级）
cp -r women-stack-daily-skill ~/.claude/skills/women-stack-daily
# 或项目级
cp -r women-stack-daily-skill .claude/skills/women-stack-daily
```

## 试一下

```bash
python3 ~/.claude/skills/women-stack-daily/scripts/fetch_daily.py --list
python3 ~/.claude/skills/women-stack-daily/scripts/fetch_daily.py
```

## 返回什么

最新一期日报，以 Markdown 返回：6 个栏目（官方更新 / AI建造者 / 科技新闻 / 技术阅读 / 社区信号 / GitHub热榜），每条有中文标题、链接、摘要和来源。`--lang en` 换英文版。站上只保留最近 7 天。

## 来源

日报内容：https://womenstack.github.io/women-stack-daily-site/
项目：WomenStack（https://github.com/WomenStack）
