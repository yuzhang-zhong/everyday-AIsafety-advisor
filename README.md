# Everyday AI Safety Advisor

**English** | [简体中文](README.zh-CN.md)

A personal-agent skill that turns AI safety into 100 ordered, practical actions. It delivers one action per local calendar day, tracks real progress, and keeps unfinished actions in place instead of silently skipping them. No external dependencies or accounts are required for the tracker.

## Start here

1. Copy `skills/everyday-aisafety-advisor/` to your agent's skills directory (for GitHub Copilot CLI, typically `~/.copilot/skills/everyday-aisafety-advisor/`). The folder includes the skill, catalog, CLI, and references. Python 3.9+ is required only for the tracker.
2. Ask your agent: **“Start my daily AI safety advisor in English.”** For Chinese, ask: **“请用中文开始每天的 AI 安全建议。”** The language can change later without losing progress.
3. When an action is done, send minimal, non-sensitive evidence. If it is not done, say **“blocked”** or **“remind me later.”** The action stays current; only an explicit waiver moves past it and is counted separately.
4. Set up a daily reminder in your agent's scheduler; [the scheduling guide](skills/everyday-aisafety-advisor/references/scheduling.md) explains local and GitHub Actions options. The skill itself cannot wake an idle agent or guarantee a user will act.

```bash
python skills/everyday-aisafety-advisor/scripts/advisor.py start --lang en
python skills/everyday-aisafety-advisor/scripts/advisor.py today
python skills/everyday-aisafety-advisor/scripts/advisor.py status
```

## The 100 actions

- [English: full 100-action catalog](skills/everyday-aisafety-advisor/references/advice.en.md)
- [简体中文：完整 100 项建议](skills/everyday-aisafety-advisor/references/advice.zh-CN.md)
- [English: evidence and reminder protocol](skills/everyday-aisafety-advisor/references/protocol.md)
- [English: incident playbook](skills/everyday-aisafety-advisor/references/incident.md)
- [English: scheduling and integrations](skills/everyday-aisafety-advisor/references/scheduling.md)
- [简体中文：使用与提醒协议](skills/everyday-aisafety-advisor/references/protocol.zh-CN.md)
- [简体中文：事件应对](skills/everyday-aisafety-advisor/references/incident.zh-CN.md)
- [简体中文：每日调度指南](skills/everyday-aisafety-advisor/references/scheduling.zh-CN.md)

The sequence starts with immediate money and account protection, then covers AI scams, identity, devices and recovery, data and agent permissions, and finally incident practice and maintenance. Every action has an observable completion criterion; user-reported evidence is marked separately from tool-verified evidence. Some actions include an explicitly authorized, tracked waiver for unavailable services.

## Safety and privacy

- State is stored outside the repository by default: `~/.copilot/everyday-aisafety-advisor/state.json`. It can be changed with `AI_SAFETY_STATE` or `--state`.
- Never enter passwords, OTPs, passkeys, recovery codes, API tokens, financial identifiers, private messages, or sensitive files. The CLI rejects obvious secret-looking input, but you must also avoid entering sensitive text that it cannot recognize.
- A reminder is not proof of action, the skill cannot force behavior, and no list can guarantee protection. Do not share personal progress in GitHub issues or public places.
- Generic security guidance only: no offensive techniques, guarantees, professional advice, or automatic account actions. For suspected live fraud, contact the institution through a trusted channel immediately.

## Development

```bash
python -m unittest discover -s tests -v
python skills/everyday-aisafety-advisor/scripts/advisor.py render
```

The canonical catalog is `skills/everyday-aisafety-advisor/references/advice.json`. The English and Chinese Markdown catalogs are generated from it. A GitHub Actions workflow runs the tests; it does not send reminders.

## License

[MIT](LICENSE)
