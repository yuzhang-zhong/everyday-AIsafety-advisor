# Changelog

## The guide, first edition (2026-12-31)

The repository is now also a handbook, How to Stay Safe (高性价比安全指南). The skill, its 100 actions, the install commands and your progress stay as they were, at version 1.2.1.

- Ten chapters in English and Chinese. Each entry states its cost, its benefit, an evidence grade from A to C and what the evidence doesn't show.
- 27 added sources, most of them studies and measurements, opened on 31 December 2026.
- A new chapter of ten common pieces of safety advice that the evidence doesn't support.
- A [search page](https://yuzhang-zhong.github.io/how-to-stay-safe/) with filters for chapter, time and evidence. It is one file, `index.html`, so it also works offline. `tools/publish.py` puts it on the website, and a check compares the two.
- The guide takes what to do from the skill's own `actions.json`, so there is one text to maintain. Value tiers and order are computed.

## 1.2.1 (2026-12-23)

- "Look before you install a skill" now says why with a real case: the fake skills that JFrog found on skills.sh in December 2026. The action itself, its place in the order and your progress stay the same.

## 1.2.0 (2026-12-22)

The 100 actions now come in the order in which they depend on each other. Your progress stays valid, because it is kept by name and not by number.

- Prepare first, use later: move keys out of the agent's files before copying its setup, back that up before changing it, sign out strangers before setting new passwords, turn on backups before resetting an old device, and fill in the emergency card before rehearsing with it.
- The emergency card starts on day 10, with the stop switch, and grows from there.
- An action names the ones it builds on, as long as they are open. Your agent helps with the part you need on the way. Nothing is held back.
- Skipping something that doesn't apply no longer uses up the day. You get the next one straight away.
- With one action a week, check-ups used to push new actions out: after three years, 12 of the 100 had still not come up. Now at most one answer in four is a check-up until you have seen them all.
- 43 actions have clearer steps after two trial runs from day 1 to day 100 and one more reading. For example: two-step verification comes before the passkey, a new account has to work before the old one is disconnected, and there is a way through for phones, mailboxes and AI apps that lack a setting.
- After a change to what the agent may do, it runs the reminder's own command once, so the reminder doesn't stop without anyone noticing.
- Tests check that nothing comes before what it builds on, and that a weekly rhythm reaches all 100.

## 1.1.1 (2026-12-22)

Corrections after a code review of the first version. Your progress file stays valid.

- The tracker now keeps three things apart that used to share one list: which action is waiting for an answer, how many reminders in a row got none, and when you were last in touch. So "another one" is never the one you just got, an answer about something else leaves today's question open, taking an answer back doesn't bring a second message the same day, and a reminder that had stopped starts again as soon as you ask for an action.
- What you are shown in a chat is written down too, as `shown`. A reminder doesn't repeat it the same day.
- Two agents that share one progress file can't both send the day's action.
- Day one follows your time zone, not the machine's. Where a computer has no list of time zones, the message says what to do.
- Someone who chose a rhythm slower than weekly no longer gets reminders more often after not answering.
- The code word action no longer says that a word is enough. Always hang up and call back.
- The scam guide covers a card payment without any call, and accounts that have no card.
- Setup notes: how to stay quiet on Claude Code and on hosts without a silent word, and what to do when a message doesn't arrive.

## 1.1.0 (2026-12-22)

All 100 actions were read again with one question: can a person do this today, and see that it is done?

- Seven actions became different ones, under a new name: `payment-switches`, `payment-scam-check`, `message-filter`, `check-one-message`, `help-one-person`, `others-in-chats` and `money-drill`. Most of the old ones only asked people to know or decide something. If you had finished the old one, the new one comes up as open.
- 81 more have clearer steps or a clearer "done when". Your progress on them stays.
- A few steps were made safer: move authenticator codes and chats before you reset an old phone, add a new recovery phone before you remove the old one, test a new key before you cancel the old one, and leave the reminder its files when you limit your agent.
- A test now refuses an action that is "done" once you merely know something, and compares the numbers in the README with the catalog.
- The picture of the 100 days has a second version for narrow screens.
- Two new answers in the README: how to see what your agent can do without asking, on each host, and what to do first during a scam.

## 1.0.0 (2026-12-22)

First public version.

- 100 actions in ten areas, in English and Simplified Chinese. The first ten carry the biggest gains, and 38 involve the agent itself: its permissions, tools, memory, skills, scheduled jobs and exposure to prompt injection.
- Official sources for 90 of the 100 actions, opened and checked on 22 December 2026.
- A tracker that never gets stuck: postponed actions come back after 3, 7 and then 30 days while new ones continue, someone who stops answering hears less and then nothing, things already in place are recorded in one go, and 40 actions return for a check-up.
- Progress is an append-only log of action names, dates and outcomes. No command accepts free text.
- An incident guide for lost money, a stolen account and an agent acting on its own, with reporting services in 14 places.
- Setup notes for OpenClaw, Hermes Agent, Claude Code and other agents that read `SKILL.md`.
