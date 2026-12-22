#!/usr/bin/env python3
"""Everyday AI Safety: picks today's action and remembers what is done.

Progress is an append-only log, one JSON object per line. Everything else
(what is due, what is finished, what comes next) is worked out from that log
and the catalog, so there is no second copy that could disagree with it.

The log holds action names, dates and outcomes. No command accepts free text,
so there is nowhere for a password or a private detail to be saved.
Python 3.9+, standard library only, no network access.
"""

import argparse
import contextlib
from datetime import date, datetime, timedelta
import json
import os
from pathlib import Path
import sys
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError, available_timezones

try:
    import fcntl
except ImportError:  # Windows
    import msvcrt

CATALOG = Path(__file__).resolve().parent.parent / "references" / "actions.json"
LANGUAGES = ("en", "zh-CN")
OUTCOMES = ("done", "skip", "later")
OFFERS = ("sent", "shown")  # by the reminder, or because the person asked
# Days until a postponed action comes back: first time, second time, then monthly.
BACKOFF = (3, 7, 30)
WEEK = timedelta(days=7)
REPEATS = 2    # an action sent this often without an answer rests for a week
SLOW_DOWN = 3  # unanswered messages in a row before the reminder goes weekly
GIVE_UP = 6    # ... and before it stops until the person is back
CHECK_UP_GAP = 3  # answers between two check-ups while new actions remain


class CoachError(Exception):
    """A problem to report in one line. Nothing was written."""


# ---- catalog ---------------------------------------------------------------

def load_catalog():
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    actions = []
    for area in catalog["areas"]:
        for action in area["actions"]:
            actions.append(dict(action, number=len(actions) + 1, area=area["key"], area_title=area["title"]))
    return catalog, actions


def find_action(actions, name):
    for action in actions:
        if name in (action["key"], str(action["number"])):
            return action
    raise CoachError("No action called {!r}. Run `list` to see the names.".format(name))


# ---- log -------------------------------------------------------------------

def log_path(option):
    chosen = option or os.environ.get("AI_SAFETY_LOG")
    return Path(chosen).expanduser() if chosen else Path.home() / ".everyday-ai-safety" / "progress.jsonl"


def read_log(path):
    if not path.exists():
        return []
    events = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
            event["day"] = date.fromisoformat(event["day"])
            if event["event"] == "later":
                event["until"] = date.fromisoformat(event["until"])
            if event["event"] == "pause":
                event["until"] = date.fromisoformat(event["until"])
            if event["event"] in OUTCOMES + OFFERS + ("undo",) and not isinstance(event["actions"], list):
                raise TypeError("actions")
            if event["event"] == "start":
                event["language"], event["timezone"], event["every"]
        except (ValueError, KeyError, TypeError) as exc:
            raise CoachError("Line {} of {} can't be read. Fix or remove that line; nothing was changed.".format(number, path)) from exc
        events.append(event)
    return events


def lock(handle, on):
    if os.name == "nt":
        os.lseek(handle, 1 << 30, os.SEEK_SET)  # far past the text: Windows also bars reading what is locked
        msvcrt.locking(handle, msvcrt.LK_LOCK if on else msvcrt.LK_UNLCK, 1)
    else:
        fcntl.flock(handle, fcntl.LOCK_EX if on else fcntl.LOCK_UN)


@contextlib.contextmanager
def one_at_a_time(path, create):
    """Reading the log, deciding and writing is one step: a second run waits for it.

    Some network folders have no locks. There it works as it would without one.
    """
    if create:
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    elif not path.exists():
        yield
        return
    handle = os.open(path, os.O_RDONLY | (os.O_CREAT if create else 0), 0o600)
    try:
        with contextlib.suppress(OSError):
            lock(handle, True)
        yield
        with contextlib.suppress(OSError):
            lock(handle, False)
    finally:
        os.close(handle)


def append(path, day, event, **fields):
    line = json.dumps(dict(day=day.isoformat(), event=event, **fields), ensure_ascii=False) + "\n"
    handle = os.open(path, os.O_WRONLY | os.O_APPEND)
    try:
        os.write(handle, line.encode("utf-8"))
    finally:
        os.close(handle)


# ---- progress, derived from the log ----------------------------------------

def standing(events):
    """The log as if the answers that were taken back had never been given."""
    kept = []
    for event in events:
        for key in event["actions"] if event["event"] == "undo" else ():
            for index in reversed(range(len(kept))):
                if kept[index]["event"] in OUTCOMES and key in kept[index]["actions"]:
                    kept[index] = dict(kept[index], actions=[other for other in kept[index]["actions"] if other != key])
                    break
        kept.append(event)
    return kept


class Progress:
    def __init__(self, events, actions):
        self.actions = actions
        self.started, self.language, self.timezone, self.every = None, "en", None, 1
        self.paused_until = date.min
        self.outcomes, self.last, self.finished, self.times_postponed = [], {}, {}, {}
        # Until it is answered, an action keeps the days the reminder sent it, and its place in the order of offers.
        self.sent, self.offered = {}, {}
        self.newest_offer = self.waiting = self.last_contact = None
        self.unanswered = 0
        for number, event in enumerate(standing(events)):
            kind = event["event"]
            # Only the reminder writes "sent". Every other entry is there because the person said something.
            self.unanswered = self.unanswered + 1 if kind == "sent" else 0
            if kind == "start":
                self.started = self.started or event["day"]
                self.language, self.timezone, self.every = event["language"], event["timezone"], event["every"]
            elif kind == "pause":
                self.paused_until = event["until"]
            elif kind in OFFERS:
                self.offer(number, event)
            elif kind in OUTCOMES and event["actions"]:
                self.answer(event)

    def offer(self, number, event):
        self.newest_offer = self.waiting = event
        self.last_contact = event["day"]
        for key in event["actions"]:
            self.offered[key] = number
            if event["event"] == "sent":
                self.sent.setdefault(key, []).append(event["day"])

    def answer(self, event):
        self.outcomes.append(event)
        if not event.get("already"):
            self.last_contact = event["day"]
        for key in event["actions"]:
            if self.waiting and key in self.waiting["actions"]:
                self.waiting = None
            self.sent.pop(key, None)
            self.offered.pop(key, None)
            self.last[key] = event
            if event["event"] == "later":
                self.times_postponed[key] = self.times_postponed.get(key, 0) + 1
                continue
            self.times_postponed.pop(key, None)
            if event["event"] == "done":
                self.finished[key] = event["day"]
            else:
                self.finished.pop(key, None)

    def outcome(self, action):
        event = self.last.get(action["key"])
        return event["event"] if event else None

    def is_done(self, action):
        """Done once stays done, also while its check-up is postponed."""
        return action["key"] in self.finished

    def due_on(self, action):
        """The day an action is next wanted, or None when it is settled."""
        event = self.last.get(action["key"])
        if event is None:
            due = date.min
        elif event["event"] == "later":
            due = event["until"]
        elif event["event"] == "done" and "review_days" in action:
            due = event["day"] + timedelta(days=action["review_days"])
        else:
            return None
        sent = self.sent.get(action["key"], [])
        return max(due, sent[-1] + WEEK) if len(sent) >= REPEATS else due

    def stay_quiet(self, day):
        """Whether the scheduled run should leave the person alone today."""
        if day < self.paused_until or self.unanswered >= GIVE_UP:
            return True
        rhythm = timedelta(days=self.every)
        gap = max(rhythm, WEEK) if self.unanswered >= SLOW_DOWN else rhythm
        return self.last_contact is not None and day < self.last_contact + gap

    def open_action(self):
        """The action last put before the person, while they haven't answered it."""
        keys = self.waiting["actions"] if self.waiting else []
        return next((a for a in self.actions if a["key"] in keys), None)

    def is_news(self, kind, action, day):
        """Whether offering this action now adds something to the log."""
        offer = self.newest_offer
        return kind == "sent" or offer is None or (offer["event"], offer["actions"], offer["day"]) != (kind, [action["key"]], day)

    def handled(self, day):
        """Whether this day's action is dealt with. What was already in place or doesn't apply leaves the day open."""
        return any(e["day"] == day and e["event"] != "skip" and not e.get("already") for e in self.outcomes)

    def next_action(self, day, area=None, another=False):
        """Postponed actions that are back, then new ones in catalog order, with
        check-ups in between: at most one in every four answers while new actions remain.

        "Another" is never the one they just got. It is one they haven't been
        offered yet or, when there is none left, the one offered longest ago."""
        ready = []
        for action in self.actions:
            due = self.due_on(action)
            if area in (None, action["area"], action.get("topic")) and due is not None and due <= day:
                ready.append((due, action["number"], action))
        if another:
            def turn(item):
                return self.offered.get(item[2]["key"], -1)
            ready = [item for item in ready if item[2] is not self.open_action()]
            first = min(map(turn, ready), default=None)
            ready = [item for item in ready if turn(item) == first]
        postponed, reviews, new = (
            sorted((item for item in ready if self.outcome(item[2]) == kind), key=lambda item: item[:2])
            for kind in ("later", "done", None))
        checked_lately = any(event.get("review") for event in self.outcomes[-CHECK_UP_GAP:])
        for queue in (postponed, [] if new and checked_lately else reviews, new):
            if queue:
                return queue[0][2]
        return None

    def next_date(self, day, area=None):
        dates = [self.due_on(a) for a in self.actions if area in (None, a["area"], a.get("topic"))]
        return min((d for d in dates if d is not None and d > day), default=None)

    def totals(self):
        outcomes = [self.outcome(a) for a in self.actions]
        return {
            "done": sum(self.is_done(a) for a in self.actions),
            "skipped": outcomes.count("skip"),
            "postponed": outcomes.count("later"),
            "not_reached": outcomes.count(None),
            "total": len(self.actions),
        }


def zone(name):
    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError, OSError) as exc:
        if available_timezones():
            raise CoachError("Unknown time zone {!r}. Use a name like Europe/Paris.".format(name)) from exc
        raise CoachError(
            "This computer has no list of time zones; Windows comes without one. If its own clock shows the person's time, "
            "leave out --timezone. Otherwise install the tzdata package, with their yes: python3 -m pip install tzdata") from exc


def local_day(timezone):
    return datetime.now(zone(timezone) if timezone else None).date()


# ---- output ----------------------------------------------------------------

def describe(action, catalog, progress):
    lang = progress.language
    text = {
        "number": action["number"],
        "key": action["key"],
        "area": action["area_title"][lang],
        "title": action["title"][lang],
        "do": action["do"][lang],
        "done_when": action["done_when"][lang],
        "why": action["why"][lang],
        "who": action["who"],
        "minutes": action["minutes"],
        "sources": ["{publisher}: {title} {url}".format(**catalog["sources"][s]) for s in action["sources"]],
    }
    if "skip_if" in action:
        text["skip_if"] = action["skip_if"][lang]
    missing = [a for a in progress.actions if a["key"] in action.get("after", ())
               and not progress.is_done(a) and progress.outcome(a) != "skip"]
    if missing:
        text["builds_on"] = [named(a, lang) for a in missing]
    if progress.is_done(action):
        text["check_up"] = True
        text["last_done"] = progress.finished[action["key"]].isoformat()
    if action["key"] in progress.sent:
        text["sent_before"] = [day.isoformat() for day in progress.sent[action["key"]]]
    if action["key"] in progress.times_postponed:
        text["times_postponed"] = progress.times_postponed[action["key"]]
    return text


def named(action, language):
    return {"key": action["key"], "title": action["title"][language]}


def record(event):
    """One outcome, as the person should hear it: what, when, and who saw it."""
    shown = {"actions": event["actions"], "outcome": event["event"], "day": event["day"].isoformat()}
    if "checked_by" in event:
        shown["checked_by"] = event["checked_by"]
    return shown


def today(progress, catalog, day, more=False, area=None, scheduled=False):
    base = {"language": progress.language, "day": (day - progress.started).days + 1, "totals": progress.totals()}
    waiting = None if more or area or scheduled else progress.open_action()
    if progress.handled(day) and not (waiting or more or area):
        upcoming = progress.next_action(day + timedelta(days=1))
        base.update(kind="handled_today", next=named(upcoming, progress.language) if upcoming else None)
        return base
    action = waiting or progress.next_action(day, area, another=more)
    if action:
        base.update(kind="action", action=describe(action, catalog, progress))
        if scheduled and progress.unanswered:
            base["unanswered"] = progress.unanswered
    else:
        following = progress.next_date(day, area)
        base.update(kind="nothing_due", next_date=following.isoformat() if following else None)
    return base


def status(progress, day):
    lang = progress.language
    waiting = progress.open_action()

    def having(outcome):
        return [a for a in progress.actions if progress.outcome(a) == outcome]

    return {
        "kind": "status",
        "language": lang,
        "started": progress.started.isoformat(),
        "day": (day - progress.started).days + 1,
        "totals": progress.totals(),
        "last_7_days": [record(e) for e in progress.outcomes if e["day"] > day - timedelta(days=7)],
        "last_entry": record(progress.outcomes[-1]) if progress.outcomes else None,
        "waiting_for_answer": dict(named(waiting, lang), sent=progress.waiting["day"].isoformat()) if waiting else None,
        "postponed": [dict(named(a, lang), back_on=progress.due_on(a).isoformat()) for a in having("later")],
        "skipped": [named(a, lang) for a in having("skip")],
    }


def listing(progress, area, answered):
    rows = []
    for action in progress.actions:
        if area in (None, action["area"], action.get("topic")):
            event = progress.last.get(action["key"])
            if answered and not event:
                continue
            row = dict(number=action["number"], **named(action, progress.language))
            if event:
                row.update({k: v for k, v in record(event).items() if k != "actions"})
            rows.append(row)
    return {"kind": "list", "actions": rows}


# ---- commands --------------------------------------------------------------

def build_parser(areas):
    parser = argparse.ArgumentParser(description="Everyday AI Safety: one small action a day.")
    parser.add_argument("--log", help="progress file (default ~/.everyday-ai-safety/progress.jsonl, or $AI_SAFETY_LOG)")
    sub = parser.add_subparsers(dest="command", required=True)

    start = sub.add_parser("start", help="begin, or change language, time zone or rhythm")
    start.add_argument("--lang", choices=LANGUAGES)
    start.add_argument("--every", type=int, choices=range(1, 31), metavar="DAYS", help="days between reminders: 1 is daily, 7 weekly")
    start.add_argument("--timezone", help="the person's time zone, e.g. America/New_York, when this machine is elsewhere")

    now = sub.add_parser("today", help="show today's action")
    now.add_argument("--scheduled", action="store_true", help="for the reminder: notes that it was sent, and says when to stay quiet")
    now.add_argument("--more", action="store_true", help="another one than the last")
    now.add_argument("--area", choices=areas, help="pick from one area")

    done = sub.add_parser("done", help="mark an action done")
    done.add_argument("action", nargs="+", help="action name or number")
    done.add_argument("--checked-by", choices=("person", "agent"), default="person", help="agent: only if the agent saw the result itself")
    done.add_argument("--already", action="store_true", help="it was in place before; doesn't use up today")

    later = sub.add_parser("later", help="postpone an action")
    later.add_argument("action", help="action name or number")
    later.add_argument("--days", type=int, help="days until it comes back (default 3, then 7, then 30)")

    skip = sub.add_parser("skip", help="leave out an action that doesn't apply")
    skip.add_argument("action", help="action name or number")

    undo = sub.add_parser("undo", help="take back the newest answer")
    undo.add_argument("action", nargs="?", help="take back the newest answer about this action instead")
    sub.add_parser("status", help="totals, last 7 days, last entry, postponed and skipped")
    names = sub.add_parser("list", help="every action, with its outcome, date and who checked it")
    names.add_argument("--area", choices=areas)
    names.add_argument("--answered", action="store_true", help="only actions with an outcome")

    show = sub.add_parser("show", help="the full text of an action, also before start")
    show.add_argument("action", nargs="+", help="action name or number")
    show.add_argument("--lang", choices=LANGUAGES)

    pause = sub.add_parser("pause", help="no reminders for some days")
    pause.add_argument("days", type=int, help="1 to 365; 0 ends a pause")
    return parser


def run(args, day=None):
    path = log_path(args.log)
    starting = args.command == "start"
    if starting and args.timezone:
        zone(args.timezone)
    with one_at_a_time(path, create=starting):
        return carry_out(args, path, day)


def carry_out(args, path, day):
    catalog, actions = load_catalog()
    progress = Progress(read_log(path), actions)
    day = day or local_day(getattr(args, "timezone", None) or progress.timezone)

    if args.command == "list":
        return listing(progress, args.area, args.answered)

    if args.command == "show":
        progress.language = args.lang or progress.language
        return {"kind": "actions", "actions": [describe(find_action(actions, name), catalog, progress) for name in args.action]}

    if args.command == "start":
        first = progress.started is None
        before = {"language": progress.language, "timezone": progress.timezone, "every": progress.every}
        settings = {"language": args.lang or progress.language, "timezone": args.timezone or progress.timezone, "every": args.every or progress.every}
        if first or settings != before or progress.unanswered:
            append(path, day, "start", **settings)
        return {"kind": "started" if first else "settings", "log": str(path), **settings}

    if progress.started is None:
        if args.command in ("today", "status"):
            return {"kind": "not_started", "log": str(path)}
        raise CoachError("Nothing was saved, because there is no progress file at {}. Run `start` first.".format(path))

    if args.command == "today":
        if args.scheduled and progress.stay_quiet(day):
            return {"kind": "quiet"}
        result = today(progress, catalog, day, args.more, args.area, args.scheduled)
        if result["kind"] == "action":
            kind = "sent" if args.scheduled else "shown"
            if progress.is_news(kind, result["action"], day):
                append(path, day, kind, actions=[result["action"]["key"]])
        return result
    if args.command == "status":
        return status(progress, day)

    if args.command == "pause":
        if not 0 <= args.days <= 365:
            raise CoachError("Pause for 0 to 365 days.")
        until = day + timedelta(days=args.days)
        append(path, day, "pause", until=until.isoformat())
        return {"kind": "paused" if args.days else "resumed", "until": until.isoformat()}

    if args.command == "undo":
        wanted = find_action(actions, args.action)["key"] if args.action else None
        matching = [e for e in progress.outcomes if wanted in [None, *e["actions"]]]
        if not matching:
            raise CoachError("There is nothing to take back.")
        newest = dict(matching[-1], actions=[wanted] if wanted else matching[-1]["actions"])
        append(path, day, "undo", actions=newest["actions"])
        return {"kind": "undone", **record(newest)}

    names = args.action if isinstance(args.action, list) else [args.action]
    chosen = {action["key"]: action for action in (find_action(actions, name) for name in names)}
    extra = {}
    if args.command == "later":
        if args.days is not None and not 1 <= args.days <= 365:
            raise CoachError("--days must be between 1 and 365.")
        times = progress.times_postponed.get(next(iter(chosen)), 0)
        extra["until"] = (day + timedelta(days=args.days or BACKOFF[min(times, len(BACKOFF) - 1)])).isoformat()
    if args.command == "done":
        extra["checked_by"] = args.checked_by
        if args.already:
            extra["already"] = True
    if any(progress.is_done(action) for action in chosen.values()):
        extra["review"] = True
    append(path, day, args.command, actions=list(chosen), **extra)
    after = Progress(read_log(path), actions)
    reply = {"kind": args.command, "actions": list(chosen), "totals": after.totals()}
    if "until" in extra:
        reply["back_on"] = extra["until"]
    return reply


def main(argv=None, day=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        areas = [area["key"] for area in json.loads(CATALOG.read_text(encoding="utf-8"))["areas"]]
        result = run(build_parser(areas).parse_args(argv), day)
    except (CoachError, OSError) as exc:
        print("error: {}".format(exc), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
