# Evidence and reminder protocol

English | [简体中文](protocol.zh-CN.md)

## State and order

- English is the default; switch with `--lang zh-CN` or ask the agent to use Chinese. The last selected language is retained. The catalog supports English and Simplified Chinese.
- There are 100 actions in order. A day is the host's local calendar date, not a rolling 24-hour interval. The tracker allows at most one completion or explicit waiver per local date. It never marks a reminder as completion.
- `start` is idempotent. `today` shows the current action; it shows a waiting message rather than a second action if a resolution was recorded that local date. `status` reports completed, waived and held counts separately.
- `hold` keeps the current action and records a minimal reason. `resume` clears a hold without changing the ID. `waive` requires an explicit user decision and a reason; it never converts an item to completed. `restart-review` is available only after all 100 items are resolved and preserves previous history.
- A user can say “later,” “blocked,” “not applicable,” or “I need help.” The agent should give a safe fallback or ask for the missing detail, and continue reminding on subsequent days. No automatic skip, escalation to another person, or fabricated evidence.

## Evidence

Each action has a completion criterion in the catalog. The agent must obtain specific, non-sensitive evidence. For example, “The email provider's security page shows MFA enabled” is useful; “done” is not. The tracker rejects generic completion words and obvious secret-like strings, but cannot identify all sensitive data. Never send passwords, OTPs, passkeys, recovery codes, account numbers, tokens, private messages or sensitive screenshots.

The CLI accepts `--proof user-reported` (default) and `--proof tool-verified --tool <safe-tool-name>`. The agent must not use `tool-verified` unless it actually used an explicitly authorized read-only tool to verify the exact criterion. The CLI records the supplied proof type; it cannot independently validate a provider setting or a user's claim. A tool label must not contain sensitive values.

## Progress storage

The default is `~/.copilot/everyday-aisafety-advisor/state.json`, independent of a Git checkout. Override it with `AI_SAFETY_STATE` or `--state /absolute/path/to/private/state.json`. All interactive and recurring sessions must point to the exact same absolute path. The tracker uses an adjacent lock file and atomic file replacement. It never resets a corrupt or incompatible file automatically. Set your own filesystem permissions and backup policy; Windows does not apply POSIX file modes.

Do not commit, upload or put this state in GitHub issues, chat attachments or public places. The catalog, code and docs are generic; user evidence is personal. The skill itself cannot send notifications: use a scheduler or invoke `today` manually. Offline computers, missing runtime access and disabled notifications can prevent reminders; no delivery guarantee is possible.

## Handling an incident

If the user reports possible active fraud, an account takeover, a payment already sent or an agent taking unexpected actions, stop normal coaching and use the [incident playbook](incident.md). Do not wait for the next action. No action can guarantee recovery or reverse a payment.
