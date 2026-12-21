# Scheduling daily reminders

English | [简体中文](scheduling.zh-CN.md)

## Recommended: personal-agent scheduler

Use the scheduler supplied by your personal-agent platform. The reminder is a prompt that invokes this skill, not an external notification service. The tracker itself never sends notifications and must not claim delivery or completion.

For GitHub Copilot's app-local Automations, use a personal automation in the repository workspace, local host, daily at 09:00 local time (change it as desired), enabled only after you explicitly approve activation. A recurring session is preferable if your agent platform supports one; if each run starts a fresh session, configure a fixed shared state path and persistent access to it. The generic local workflow prompt is in [automation-prompt.txt](automation-prompt.txt).

Example for a machine that has `D:\private\ai-safety\state.json` available:

```text
AI_SAFETY_STATE=D:\private\ai-safety\state.json
```

Use your actual absolute path and verify that both the interactive and scheduled agent can access it. Local worktrees can be disposable; never point the state at the checkout or an ephemeral session folder. If the platform cannot provide a persistent path, use an approved personal data folder or a supported storage integration; if none exists, stop and report the blocker. Do not use cloud sync or an unapproved shell workaround for private state.

The scheduled prompt should use `start` only if the user has opted in and the tracker does not exist; use `today` to get the current action, then ask for completion evidence. It must never mark completion just because a run happened. A held action stays current; a completed or explicitly waived action advances, but another action is not delivered until the next local date. If a run is missed, a later run should show the oldest outstanding action, not issue a backlog of actions. The agent needs permission to read the skill and access only the private tracker, not bank accounts, email, or shell credentials.

## Optional: GitHub Actions notifications

If you specifically need reminders when your personal computer is off, a cloud scheduler can generate a GitHub notification; that is not a personal-agent conversation and cannot verify a user's action. The repository's test workflow does not send reminders. GitHub Actions can create an issue or send an authorized integration notification only if you explicitly enable and configure such a workflow. Do not put personal progress or evidence in GitHub issues. The GitHub repository watcher must enable notifications to receive issue alerts; scheduled runs can be delayed and GitHub may disable scheduled workflows on inactive repositories. No third-party service is configured here.

## Limits

No scheduler can ensure a user will act. Notifications can be disabled, the computer can be off, a runtime can lack access, and a user can decline. This project records completions, waivers and holds separately and never claims a reminder or a promise is protection.
