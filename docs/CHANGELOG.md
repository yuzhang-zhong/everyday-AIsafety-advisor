# Changelog

## Unreleased

- New pictures: a front page that shows what the skill is for, and a map of all 100 days with their numbers. Both have a version for phones, and `tools/pictures.py` draws them.
- Two new answers in the README: how to see what your agent can do without asking, on each host, and what to do first during a scam.
- The skill itself is unchanged.

## 1.0.0 (2026-12-22)

First public version.

- 100 actions in ten areas, in English and Simplified Chinese. The first ten carry the biggest gains, and 38 involve the agent itself: its permissions, tools, memory, skills, scheduled jobs and exposure to prompt injection.
- Official sources for 90 of the 100 actions, opened and checked on 22 December 2026.
- A tracker that never gets stuck: postponed actions come back after 3, 7 and then 30 days while new ones continue, someone who stops answering hears less and then nothing, things already in place are recorded in one go, and 40 actions return for a check-up.
- Progress is an append-only log of action names, dates and outcomes. No command accepts free text.
- An incident guide for lost money, a stolen account and an agent acting on its own, with reporting services in 14 places.
- Setup notes for OpenClaw, Hermes Agent, Claude Code and other agents that read `SKILL.md`.
