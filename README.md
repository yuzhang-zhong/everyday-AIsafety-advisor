<div align="center" markdown="1">

# How to Stay Safe

**What to do first to protect your accounts, money, privacy and AI agent.**<br>
110 entries. Each one gives the time it takes, what you get and how good the evidence is.

[Search it in your browser](https://yuzhang-zhong.github.io/how-to-stay-safe/?lang=en)&emsp;[Find your chapter](#find-your-chapter)&emsp;[Something is wrong right now](skills/everyday-aisafety-advisor/references/incident.md)&emsp;[One a day with your agent](#one-a-day-with-your-agent)

**English**&emsp;[简体中文](README.zh-CN.md)

</div>

<p align="center"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/start.phone.dark.svg"><source media="(max-width: 600px)" srcset="docs/start.phone.svg"><source media="(prefers-color-scheme: dark)" srcset="docs/start.dark.svg"><img src="docs/start.svg" width="100%" alt="Start with these 7, 43 minutes in all: Lock down your main email 10 minutes; Test your recovery phone and email 5 minutes; Print your backup codes 5 minutes; Save your bank's real phone number 3 minutes; Lower your transfer limit 5 minutes; Make your screens lock themselves 5 minutes; Make sure you can undo its edits 10 minutes."></picture></p>

Safety advice is everywhere. The hard part is knowing which piece to do first, so this handbook puts cost and benefit side by side. Locking down your main email takes ten minutes, and in Microsoft's data on business accounts that kind of sign-in cut the risk of a break-in by 99.22%. Public chargers that steal your data have been in the news for over ten years, and nobody can show a real case, so you can let that one go.

21 actions are rated exceptional: a large benefit for almost no effort. Starting with those is enough.

## Start here

| Your situation | Read first |
| --- | --- |
| You're being scammed, an account is gone, or your agent is acting up | The [incident guide](skills/everyday-aisafety-advisor/references/incident.md), step by step |
| You have half an hour | The first four entries of [chapter 1](book/en/01-accounts.md), then [save your bank's real number](book/en/02-money.md#bank-number) |
| You've just started using an AI agent | [Chapter 4](book/en/04-agent-reach.md), then [chapter 5](book/en/05-agent-input.md) |
| You want to set things up for your parents | [Set up one person you care about](book/en/03-fakes.md#help-one-person), then agree on [the rule about urgent requests](book/en/03-fakes.md#call-back-rule) |
| You want to know what you can skip | [Chapter 10: advice you can drop](book/en/10-myths.md) |

## Find your chapter

| Chapter | What it covers | Entries |
| --- | --- | --- |
| [1. Keep people out of your accounts](book/en/01-accounts.md) | Mail, two-step sign-in, passwords, signed-in devices, phone number | 11 |
| [2. Keep your money where it is](book/en/02-money.md) | Payment alerts, transfer limits, freezes, subscriptions, new bank details | 13 |
| [3. Don't fall for fake voices and messages](book/en/03-fakes.md) | Cloned voices, suspicious messages, QR codes, remote control, a code word | 12 |
| [4. Limit what your agent can touch](book/en/04-agent-reach.md) | Permissions, folders, keys, spending limits, who may talk to it | 11 |
| [5. Keep your agent from being led astray](book/en/05-agent-input.md) | Prompt injection, skills, tool servers, memory, scheduled jobs | 10 |
| [6. Don't take AI's word for everything](book/en/06-trust.md) | Checking answers, undoing edits, approving commands, support numbers | 10 |
| [7. Choose what you give to AI](book/en/07-sharing.md) | Passwords, work material, old chats, photo locations, recordings | 11 |
| [8. Be ready to lose a phone or a laptop](book/en/08-devices.md) | Updates, screen locks, backups, theft protection, old devices | 11 |
| [9. Get ready for the bad day](book/en/09-incident.md) | An emergency card, getting back into your mail, locking a lost phone, drills | 11 |
| [10. Advice you can drop](book/en/10-myths.md) | Regular password changes, the padlock icon, public Wi-Fi, public chargers | 10 |

## What an entry looks like

From [chapter 8, entry 4](book/en/08-devices.md#screen-lock):

> **Make your screens lock themselves**<br>
> Exceptional value, large benefit.
>
> - **What to do**: Set your phone to lock within a minute and your computer within five, with a passcode of at least six digits.
> - **Cost**: About 5 minutes, once. You unlock more often.
> - **Benefit**: Whoever finds your phone can't open it. Use digits and not a pattern: after one look, bystanders got the pattern 64.2% of the time and a six-digit code 10.8%.
> - **Evidence**: B, recommended or partly measured
> - **Notes**: That was an online experiment with 1,173 people watching videos. Use your fingerprint or face, so you type the code less in public.

The full entry also says when it counts as done, explains it in plain words and links its sources.

## How to read it

- **Here on GitHub:** open a chapter above. Each one runs from the best value to the least, except where one entry has to come before another; chapter 9 follows the order of preparation.
- **Search and filter:** use the [search page](https://yuzhang-zhong.github.io/how-to-stay-safe/?lang=en), in English and Chinese, with filters for chapter, time and evidence. To keep it offline, download [`index.html`](index.html) and double-click it.

## How value and evidence are rated

**Value** is worked out from time, repetition, bother and the size of the benefit. A large benefit for almost no effort is exceptional.

**Evidence** has three grades. Of the 110 entries, 11 are A, 90 are B and 9 are C:

| Grade | Meaning |
| --- | --- |
| A | A figure from measurements, an experiment, a meta-analysis or official statistics on how often the thing happens, or how well the action works |
| B | Recommended by a standards body, a public agency or the maker, or only partly measured |
| C | Ordinary good practice without a source of its own |

Hard public figures are rare in this field, which is why there are few As. The sums and the writing rules are in [how entries are rated](book/rules.md). Every source was opened, but nobody has yet read every paper in full by hand, so check the original before you cite it.

## One a day with your agent

If you'd rather not read a handbook, let your agent do it. This repository holds a skill, Everyday AI Safety Advisor, that takes the same 100 actions, gives you one a day and remembers where you left off. It works with OpenClaw, Hermes Agent, Claude Code and any agent that reads `SKILL.md`.

| Agent | Command |
|---|---|
| OpenClaw | `git clone https://github.com/yuzhang-zhong/everyday-AIsafety-advisor`, then `openclaw skills install ./everyday-AIsafety-advisor/skills/everyday-aisafety-advisor` |
| Hermes Agent | `hermes skills install yuzhang-zhong/everyday-AIsafety-advisor/skills/everyday-aisafety-advisor` |
| Claude Code | `/plugin install everyday-aisafety-advisor --marketplace yuzhang-zhong/everyday-AIsafety-advisor` |
| Any agent that reads `SKILL.md` | copy `skills/everyday-aisafety-advisor/` into its skills folder |

Then say: **"Start my daily AI safety, 9 in the morning."** Your agent sets up its own reminder; the commands for each host are in [hosts.md](skills/everyday-aisafety-advisor/references/hosts.md).

A day looks like this:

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

The first ten days carry the biggest gains:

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

- **The agent looks, you decide.** For 13 actions your agent can check its own setup, and it does another 28 together with you. Every change needs its own yes. It never signs in or moves money for you.
- **One a day, and nothing blocks the way.** Each action comes after the ones it builds on. "Not now" brings an action back after 3, then 7, then 30 days, and the rest carries on. 40 actions return for a check-up, because settings change and tools pile up.
- **Advice you can check.** 91 of the 100 actions link to a source, such as NIST, CISA, the FBI, the FTC, OWASP or the maker's own help page. Each source was opened on 22 or 23 December 2026. The other nine are ordinary good practice and say so.
- **A plan for bad days.** Money sent, account stolen, agent acting on its own: the [incident guide](skills/everyday-aisafety-advisor/references/incident.md) gives the steps in order, and where to report in 14 places.

All 100 in daily order are in [this list](skills/everyday-aisafety-advisor/references/actions.en.md).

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

Found a menu that moved, a dead link or a better source? Open an issue or a pull request. What to do is in [`actions.json`](skills/everyday-aisafety-advisor/references/actions.json) and what it's worth is in [`guide.json`](book/guide.json); the guide and the skill are both made from them. Each action has to be something a person can do today in a few minutes, and `done_when` has to name something they can see, not something they now know. After editing, run:

```bash
python tools/build.py                        # chapters, search page, lists and pictures
python -m unittest discover -s tests
```

Please keep your own progress and any private detail out of issues. For a security problem in this skill, use [private reporting](.github/SECURITY.md).

## Related

[How to Get Along](https://yuzhang-zhong.github.io/HowToGetAlong/?lang=en) ([repo](https://github.com/yuzhang-zhong/HowToGetAlong)) does the same for relationships, and [How to Live Better](https://github.com/eternity4719/HowToLiveBetter) for health, money and time (both in Chinese). The way entries are written and the A/B/C grades come from those two.

## License

[MIT](LICENSE). Machine-readable summary: [llms.txt](llms.txt). [Changelog](docs/CHANGELOG.md).
