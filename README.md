<div align="center" markdown="1">

# Everyday AI Safety Advisor

**Your personal agent becomes your daily AI safety coach.**<br>
One small action a day, 100 in total. It checks its own permissions, tools and memory when you say yes, helps you with accounts, scams and backups, and remembers where you left off.

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-1f1d1a?style=flat-square)](skills/everyday-aisafety-advisor/SKILL.md)
[![Tests](https://github.com/yuzhang-zhong/everyday-AIsafety-advisor/actions/workflows/ci.yml/badge.svg)](https://github.com/yuzhang-zhong/everyday-AIsafety-advisor/actions/workflows/ci.yml)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B,_no_packages-b4532a?style=flat-square)](#what-does-it-need-and-what-does-it-store)
[![MIT license](https://img.shields.io/badge/License-MIT-6f6a62?style=flat-square)](LICENSE)

[Install](#install) · [All 100 actions](skills/everyday-aisafety-advisor/references/actions.en.md) · [If something is wrong right now](skills/everyday-aisafety-advisor/references/incident.md) · [Questions](#questions)

**English** · [简体中文](README.zh-CN.md)

</div>

<p align="center"><picture><source media="(max-width: 600px)" srcset="docs/hundred-days.phone.svg"><img src="docs/hundred-days.svg" width="100%" alt="The 100 actions as ten rows of ten marks, one row per area. Filled marks are actions the agent can look into itself, half-filled marks are done together, open marks are for the person alone, and a dotted ring means the action comes back for a check-up."></picture></p>

## What a day looks like

> **Agent:** Five minutes today, and this one is about me. I can look at my own settings and list everything I may do without asking you, like sending messages or deleting files. If I misread something, having to ask first keeps the mistake small. Want me to check?
>
> **You:** sure
>
> **Agent:** Here's what I found. I haven't changed anything.
> - Running commands: I ask first
> - Sending messages as you: **I don't ask**
> - Telegram: **anyone can write to me**
>
> I'd change the last two. Should I?

Say "done", "not now", "skip it", "another one" or "weekly is enough". If you go quiet, so does your agent: it drops to one message a week and then stops until you write.

## Install

| Agent | Command |
|---|---|
| OpenClaw | `git clone https://github.com/yuzhang-zhong/everyday-AIsafety-advisor`, then `openclaw skills install ./everyday-AIsafety-advisor/skills/everyday-aisafety-advisor` |
| Hermes Agent | `hermes skills install yuzhang-zhong/everyday-AIsafety-advisor/skills/everyday-aisafety-advisor` |
| Claude Code | `/plugin install everyday-aisafety-advisor --marketplace yuzhang-zhong/everyday-AIsafety-advisor` |
| Any agent that reads `SKILL.md` | copy `skills/everyday-aisafety-advisor/` into its skills folder |

Then say: **"Start my daily AI safety, 9 in the morning."** Your agent sets up its own reminder; the commands for each host are in [hosts.md](skills/everyday-aisafety-advisor/references/hosts.md).

## The first ten days

Many people stop early, so the biggest gains come first.

1. Lock down your main email
2. See what your agent can do without asking
3. Save your bank's real phone number
4. Agree on a code word with someone close
5. Get told about every payment
6. Keep passwords out of your agent
7. Share one rule about urgent requests
8. Put purchases behind your yes
9. Protect your phone against a thief who knows the passcode
10. Learn how to stop your agent

After that come nine areas with ten actions each: what your agent can reach, what it reads and installs, accounts, money, fake voices and messages, devices and backups, what you share with AI, trusting what AI says and does, and what to do when something goes wrong. [Read all 100](skills/everyday-aisafety-advisor/references/actions.en.md), each with what to do, when it counts as done, why it matters and where the advice comes from.

## How it works

Everyday AI Safety Advisor is an open-source agent skill: instructions, 100 actions and one small script that your own agent reads and runs. It works with OpenClaw, Hermes Agent, Claude Code and any agent that reads `SKILL.md`, in English and Simplified Chinese.

- **The agent looks, you decide.** For 13 actions your agent can check its own setup, and it does another 28 together with you. Every change needs its own yes. It never signs in or moves money for you.
- **One a day, and nothing blocks the way.** Each action comes after the ones it builds on. "Not now" brings an action back after 3, then 7, then 30 days, and the rest carries on. 40 actions return for a check-up, because settings change and tools pile up.
- **Advice you can check.** 91 of the 100 actions link to a source, such as NIST, CISA, the FBI, the FTC, OWASP or the maker's own help page. Each source was opened on 22 or 23 December 2026. The other nine are ordinary good practice and say so.
- **A plan for bad days.** Money sent, account stolen, agent acting on its own: the [incident guide](skills/everyday-aisafety-advisor/references/incident.md) gives the steps in order, and where to report in 14 places.

## Questions

### How do I see what my agent can do without asking me?

Ask it: "List everything you can do without my yes: running commands, changing or deleting files, sending messages, buying things." Then compare the answer with the settings, because an agent can be wrong about itself.

- **Claude Code:** `/permissions` lists the rules. Check the permission mode too: in auto mode, where terminal and VS Code sessions start by default, a second model approves actions in your place ([security guide](https://code.claude.com/docs/en/security)).
- **OpenClaw:** `openclaw approvals get` shows the rules in force for commands ([exec approvals](https://docs.openclaw.ai/tools/exec-approvals)).
- **Hermes Agent:** look at `approvals.mode` in `~/.hermes/config.yaml`. The default, `smart`, lets a model approve commands it judges low-risk, and `manual` asks you about every dangerous one ([security guide](https://hermesagent.com/docs/user-guide/security)).

These settings are mainly about commands. Whether it can send mail or buy something depends on the accounts and tools you connected, which is what days 11 to 20 go through.

### Is my personal agent safe to use?

It depends on what it can reach and what it may do without asking. An agent that reads your mail, browses while signed in and can send messages can be steered by text hidden in any page or email it reads, which is called prompt injection. No setting removes that risk, and [Anthropic says the same about browser agents](https://www.anthropic.com/research/prompt-injection-defenses). You can keep the damage small: fewer tools, approval before sending, deleting and paying, and a quick way to stop it. Actions 2 and 11 to 30 cover this.

### What does it need, and what does it store?

Python 3.9 or later, and nothing else: no packages, no account, no API key. (Windows has no list of time zones, so if your agent's machine runs in another zone than you, that setting needs the `tzdata` package.) The script makes no network connections. It keeps one file on your machine, `~/.everyday-ai-safety/progress.jsonl`, with your language, your time zone, your rhythm and which action was sent, shown, done, postponed or skipped on which day. No command accepts free text, so a password can't end up in there. Delete the file and the record is gone. Your chat history is separate and belongs to the app you chat in.

### Which agents does it work with, and was it tested?

It installs and loads on OpenClaw 2026.12.17, Hermes Agent 0.19.0 and Claude Code 2.1.354. Fresh agents that had only the skill folder were then given several days of messages, among them a password pasted into the chat, a note with a hidden instruction and a scam in progress. What went wrong and what changed is in the [field test](docs/field-test.md). Delivery by a live scheduler over several days hasn't been tested.

### I think I'm being scammed. What do I do first?

Hang up. If they had you install an app or share your screen, turn off that device's Wi-Fi and mobile data. Then call your bank on the number printed on your card and ask it to stop the payment and lock the card. The [incident guide](skills/everyday-aisafety-advisor/references/incident.md) has the rest, including a stolen account and an agent that acted on its own.

### Can I use it without an agent?

Yes. Run `python3 skills/everyday-aisafety-advisor/scripts/coach.py start`, then `today` each day and `done NAME` when you finish. Or read the [list](skills/everyday-aisafety-advisor/references/actions.en.md).

### Does this make me safe?

No list can promise that. It makes the common attacks harder and the bad day shorter. It isn't legal, financial or professional security advice, and if your work has a security team, their rules come first.

## Contributing

Found a menu that moved, a dead link or a better source? Open an issue or a pull request. The actions live in [`actions.json`](skills/everyday-aisafety-advisor/references/actions.json). Each one has to be something a person can do today in a few minutes, and `done_when` has to name something they can see, not something they now know. After editing it, run:

```bash
python tools/build.py                        # the readable lists and the pictures
python -m unittest discover -s tests
```

Please keep your own progress and any private detail out of issues. For a security problem in this skill, use [private reporting](.github/SECURITY.md).

## License

[MIT](LICENSE). Machine-readable summary: [llms.txt](llms.txt). [Changelog](docs/CHANGELOG.md).
