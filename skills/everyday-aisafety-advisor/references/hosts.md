# Installing, and a reminder every day

The skill can't wake anyone up by itself. The agent's own scheduler starts a run each day, and the run asks `coach.py today` what to do.

## The prompt for the reminder

> Use the everyday-aisafety-advisor skill. This is the reminder: `python3 scripts/coach.py --log LOG today --scheduled`. Do what the skill says for the kind it returns, in the language it returns. If there is nothing to send, answer with exactly SILENT and nothing else. Don't mark anything as done.

Replace LOG with the full path that `start` printed as `log`. A scheduled run may start with other environment variables than the chat, and with the wrong path it would find no progress. Replace SILENT with the word that keeps your host quiet: `NO_REPLY` on OpenClaw, `[SILENT]` on Hermes Agent.

The run writes down what it sent. An action without an answer rests for a week after two tries. After three unanswered messages in a row the reminder goes weekly, and after six it stops until the person writes. The job can stay daily all the time; the script decides when to be quiet.

Look for an existing job before you add one. If the person's time has already passed today, the first one comes tomorrow.

| Host | Install | Job, every day at 9:00 |
|---|---|---|
| OpenClaw | `openclaw skills install ./skills/everyday-aisafety-advisor` from a clone of this repository | `openclaw cron add --name "AI safety" --cron "0 9 * * *" --tz Europe/Paris --session isolated --message "PROMPT" --announce --channel last` |
| Hermes Agent | `hermes skills install yuzhang-zhong/everyday-AIsafety-advisor/skills/everyday-aisafety-advisor` | `hermes cron create "0 9 * * *" "PROMPT" --name "AI safety" --skill everyday-aisafety-advisor --deliver telegram` (or another chat you use; the time zone is `timezone` in `config.yaml`) |
| Claude Code | `claude plugin marketplace add yuzhang-zhong/everyday-AIsafety-advisor`, then `claude plugin install everyday-aisafety-advisor@everyday-aisafety-advisor` | A scheduled task in the desktop app. `/loop` works only while the session is open and ends after 30 days. |
| Any other agent that reads `SKILL.md` | Copy `skills/everyday-aisafety-advisor/` into its skills folder | Its own scheduler, or a calendar reminder that says "ask my agent for today's safety action" |

To stop: `openclaw cron list`, then `openclaw cron rm ID`; or `hermes cron list`, then `hermes cron remove ID`.

## One log for every run

The scheduled run and the chat must read the same file. By default that is `~/.everyday-ai-safety/progress.jsonl`, whichever agent is running, so two agents on one computer share the progress.

- **In a container or on a cloud machine that is wiped**, choose a path that survives, and use it in both: `--log` in the scheduled prompt, `AI_SAFETY_LOG` or `--log` in the chat. If there is no such place, use the method for agents without Python in `SKILL.md`.
- **If the machine is in another time zone**, run `coach.py start --timezone` with the person's own. Otherwise "today" changes at the wrong hour.
- **If commands need approval on this host**, allow `python3 scripts/coach.py` for this skill, with the person's yes. Otherwise the reminder waits for someone to approve it.
- **To stop using the skill**, remove the job, then delete the progress file. `coach.py start` prints where it is.
