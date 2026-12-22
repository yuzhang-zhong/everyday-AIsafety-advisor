# Installing, and a reminder every day

The skill can't wake anyone up by itself. The agent's own scheduler starts a run each day, and the run asks `coach.py today` what to do.

## The prompt for the reminder

> Use the everyday-aisafety-advisor skill. This is the reminder: `python3 scripts/coach.py --log LOG today --scheduled`. Do what the skill says for the kind it returns, in the language it returns. If there is nothing to send, QUIET. Don't mark anything as done.

Replace LOG with the full path that `start` printed as `log`. A scheduled run may start with other environment variables than the chat, and with the wrong path it would find no progress. Replace QUIET with what your host understands:

- **OpenClaw:** "answer with exactly NO_REPLY and nothing else". The host drops that message.
- **Hermes Agent:** "answer with exactly [SILENT] and nothing else". The host drops that message.
- **Claude Code:** "end with one line: Nothing today". Each run is a session of its own in the app and writes to no chat, so there is nothing to hold back.
- **Any other agent:** look in its scheduler's documentation for a word like the first two. If there is none, every run ends in a message: use "answer with one line: Nothing today", tell the person they will see that line on quiet days, and if they want one a week, run the job once a week.

The run writes down what it is about to send. An action without an answer rests for a week after two tries. After three unanswered messages in a row the reminder goes weekly, and after six it stops until the person answers one or asks for another. The job can stay daily all the time; the script decides when to be quiet.

The message goes out after the run has ended, so the script can't know whether it arrived. A message lost on the way counts as one without an answer, and the same action comes again. If the person says that nothing arrives, look at the job's run history on the host and repair the delivery. Then run `coach.py today` in the chat, which also starts a reminder that had stopped.

Look for an existing job before you add one. If the person's time has already passed today, the first one comes tomorrow.

| Host | Install | Job, every day at 9:00 |
|---|---|---|
| OpenClaw | `openclaw skills install ./skills/everyday-aisafety-advisor` from a clone of this repository | `openclaw cron add --name "AI safety" --cron "0 9 * * *" --tz Europe/Paris --session isolated --message "PROMPT" --announce --channel last` |
| Hermes Agent | `hermes skills install yuzhang-zhong/everyday-AIsafety-advisor/skills/everyday-aisafety-advisor` | `hermes cron create "0 9 * * *" "PROMPT" --name "AI safety" --skill everyday-aisafety-advisor --deliver telegram` (or another chat you use; the time zone is `timezone` in `config.yaml`) |
| Claude Code | `claude plugin marketplace add yuzhang-zhong/everyday-AIsafety-advisor`, then `claude plugin install everyday-aisafety-advisor@everyday-aisafety-advisor` | A local scheduled task in the desktop app. It runs only while the app is open and the computer is awake. Click **Run now** once and choose "always allow" for the command, or the next run waits for you. `/loop` works only while the session is open and ends after 30 days. |
| Any other agent that reads `SKILL.md` | Copy `skills/everyday-aisafety-advisor/` into its skills folder | Its own scheduler, or a calendar reminder that says "ask my agent for today's safety action" |

To stop: `openclaw cron list`, then `openclaw cron rm ID`; or `hermes cron list`, then `hermes cron remove ID`.

## One log for every run

The scheduled run and the chat must read the same file. By default that is `~/.everyday-ai-safety/progress.jsonl`, whichever agent is running, so two agents on one computer share the progress.

- **In a container or on a cloud machine that is wiped**, choose a path that survives, and use it in both: `--log` in the scheduled prompt, `AI_SAFETY_LOG` or `--log` in the chat. If there is no such place, use the method for agents without Python in `SKILL.md`.
- **If the machine is in another time zone**, run `coach.py start --timezone` with the person's own. Otherwise "today" changes at the wrong hour. Windows, and some small containers, have no list of time zones. There this option needs one package, with the person's yes: `python3 -m pip install tzdata`.
- **If commands need approval on this host**, allow `python3 scripts/coach.py` for this skill, with the person's yes. Otherwise the reminder waits for someone to approve it. In Claude Code an "ask" rule wins over an "allow" rule, so a rule that asks before every command stops the reminder too.
- **To stop using the skill**, remove the job, then delete the progress file. `coach.py start` prints where it is.
