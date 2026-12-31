from concurrent.futures import ThreadPoolExecutor
import contextlib
from datetime import date, timedelta
import importlib.util
import io
import json
from pathlib import Path
import re
import tempfile
import time
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "everyday-aisafety-advisor"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


coach = load("coach", SKILL / "scripts" / "coach.py")
build = load("build", ROOT / "tools" / "build.py")
guide = build.guide
CATALOG, ACTIONS = coach.load_catalog()
KEYS = [action["key"] for action in ACTIONS]
DAY = date(2027, 1, 1)


class Person(unittest.TestCase):
    """Runs the commands as an agent would, on days we choose."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.log = Path(folder.name) / "private" / "progress.jsonl"
        self.day = DAY

    def run_coach(self, *args, code=0):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            result = coach.main(["--log", str(self.log), *args], day=self.day)
        self.assertEqual(result, code, err.getvalue())
        return json.loads(out.getvalue()) if code == 0 else err.getvalue()

    def sleep(self, days=1):
        self.day += timedelta(days=days)

    def today(self, *args):
        return self.run_coach("today", *args)

    def current(self):
        return self.today()["action"]["key"]


class DailyFlow(Person):
    def test_nothing_starts_without_a_yes(self):
        self.assertEqual(self.today()["kind"], "not_started")
        self.assertIn("Nothing was saved", self.run_coach("done", KEYS[0], code=1))
        shown = self.run_coach("show", KEYS[1], "11", "--lang", "zh-CN")["actions"]
        self.assertEqual(shown[0]["title"], ACTIONS[1]["title"]["zh-CN"])
        self.assertFalse(self.log.exists())

    def test_looking_changes_nothing(self):
        self.run_coach("start")
        for command in (["status"], ["list"], ["show", "1"], ["start"], ["today"]):
            before = self.log.read_bytes()
            self.run_coach(*command)
        self.assertNotEqual(self.log.read_bytes(), before, "what the person was shown is written down")
        before = self.log.read_bytes()
        self.today()
        self.assertEqual(self.log.read_bytes(), before, "once is enough")

    def test_one_action_a_day_and_more_on_request(self):
        self.run_coach("start")
        self.assertEqual(self.current(), KEYS[0])
        self.assertEqual(self.current(), KEYS[0])
        self.run_coach("done", KEYS[0])
        self.assertEqual(self.today()["kind"], "handled_today")
        self.assertEqual(self.today()["next"], {"key": KEYS[1], "title": ACTIONS[1]["title"]["en"]})
        self.assertEqual(self.today("--more")["action"]["key"], KEYS[1])
        self.sleep()
        self.assertEqual(self.current(), KEYS[1])

    def test_missed_days_do_not_pile_up(self):
        self.run_coach("start")
        self.sleep(40)
        result = self.today()
        self.assertEqual((result["day"], result["action"]["key"]), (41, KEYS[0]))

    def test_already_in_place_leaves_today_open(self):
        self.run_coach("start")
        self.run_coach("done", KEYS[0], KEYS[2], "3", "--already")
        self.assertEqual(self.run_coach("status")["totals"]["done"], 2)
        self.assertEqual(self.current(), KEYS[1])

    def test_postponing_backs_off_and_never_blocks(self):
        self.run_coach("start")
        for expected in (3, 7, 30, 30):
            back = self.run_coach("later", KEYS[0])["back_on"]
            self.assertEqual(back, (self.day + timedelta(days=expected)).isoformat())
            self.sleep()
            self.assertNotEqual(self.today("--scheduled")["action"]["key"], KEYS[0])
            self.sleep(expected - 1)
            self.assertEqual(self.today("--scheduled")["action"]["key"], KEYS[0])
        self.assertEqual(self.today()["action"]["times_postponed"], 4)
        self.run_coach("later", KEYS[0], "--days", "2")
        self.sleep(2)
        self.assertEqual(self.current(), KEYS[0])

    def test_skipping_is_not_counted_as_done(self):
        self.run_coach("start")
        self.run_coach("skip", KEYS[0])
        totals = self.run_coach("status")["totals"]
        self.assertEqual((totals["done"], totals["skipped"]), (0, 1))
        self.sleep(400)
        self.assertEqual(self.current(), KEYS[1])

    def test_skipping_does_not_use_up_the_day(self):
        self.run_coach("start")
        self.assertEqual(self.today("--scheduled")["action"]["key"], KEYS[0])
        self.run_coach("skip", KEYS[0])
        self.assertEqual(self.current(), KEYS[1], "the next one comes in the same message")
        self.assertEqual(self.today("--scheduled"), {"kind": "quiet"}, "but no second reminder")
        self.run_coach("done", KEYS[1])
        self.assertEqual(self.today()["kind"], "handled_today")

    def test_undo_takes_back_a_whole_command(self):
        self.run_coach("start")
        self.run_coach("done", KEYS[0])
        self.run_coach("done", *KEYS[1:4], "--already")
        self.assertEqual(self.run_coach("undo")["actions"], KEYS[1:4])
        self.assertEqual(self.run_coach("status")["totals"]["done"], 1)
        self.run_coach("done", *KEYS[1:4], "--already")
        self.run_coach("undo", KEYS[2])
        self.run_coach("undo", KEYS[0])
        self.assertEqual([a["key"] for a in self.run_coach("list")["actions"] if "outcome" in a], [KEYS[1], KEYS[3]])
        self.assertIn("nothing to take back", self.run_coach("undo", KEYS[0], code=1))
        self.run_coach("undo")
        self.assertEqual(self.current(), KEYS[0])
        self.assertIn("nothing to take back", self.run_coach("undo", code=1))

    def test_check_ups_return_and_leave_room_for_new_actions(self):
        self.run_coach("start")
        reviewed = [a for a in ACTIONS if a.get("review_days") == 90][:2]
        self.run_coach("done", *[a["key"] for a in reviewed], "--already")
        self.sleep(90)
        first = self.today()["action"]
        self.assertTrue(first["check_up"])
        self.assertEqual(first["last_done"], DAY.isoformat())
        self.run_coach("done", first["key"])
        self.sleep()
        self.assertEqual(self.current(), KEYS[0])
        new = [key for key in KEYS if key not in [a["key"] for a in reviewed]]
        for key in new[:coach.CHECK_UP_GAP]:
            self.assertEqual(self.current(), key)
            self.run_coach("done", key)
            self.sleep()
        self.assertEqual(self.current(), reviewed[1]["key"])

    def test_once_a_week_still_reaches_every_action(self):
        self.run_coach("start", "--every", "7")
        seen, weeks = set(), 0
        while len(seen) < 100:
            key = self.today("--scheduled")["action"]["key"]
            self.run_coach("done", key)
            seen.add(key)
            weeks += 1
            self.sleep(7)
        self.assertLess(weeks, 140, "check-ups may not crowd out new actions")

    def test_postponing_a_check_up_keeps_it_done(self):
        self.run_coach("start")
        action = next(a for a in ACTIONS if "review_days" in a)
        self.run_coach("done", action["key"], "--already")
        self.sleep(action["review_days"])
        self.run_coach("later", action["key"])
        self.assertEqual(self.run_coach("status")["totals"]["done"], 1)
        self.sleep(3)
        self.assertTrue(self.today()["action"]["check_up"])

    def test_an_action_names_what_it_builds_on_until_that_is_done(self):
        self.run_coach("start")

        def missing(key):
            return [a["key"] for a in self.run_coach("show", key)["actions"][0].get("builds_on", [])]
        self.assertEqual(missing("money-drill"), ["incident-card", "report-route"])
        self.run_coach("done", "report-route", "--already")
        self.run_coach("later", "incident-card")
        self.assertEqual(missing("money-drill"), ["incident-card"], "postponed is not there yet")
        self.run_coach("skip", "incident-card")
        self.assertEqual(missing("money-drill"), [], "what doesn't apply can't be missing")

    def test_one_area(self):
        self.run_coach("start")
        self.assertEqual(self.today("--area", "money")["action"]["key"], "bank-number")
        for key in ("bank-number", "money-alerts", "agent-money"):
            self.run_coach("done", key, "--already")
        self.assertEqual(self.today("--area", "money")["action"]["area"], "Money")

    def test_daily_run_does_not_nag(self):
        self.run_coach("start")
        sent = []
        for _ in range(40):
            result = self.today("--scheduled")
            self.assertEqual(self.today("--scheduled")["kind"], "quiet", "one message a day at most")
            sent.append(result["action"]["key"] if result["kind"] == "action" else None)
            self.sleep()
        # Twice the same, then another, then one a week, then silence.
        self.assertEqual(sent[:3], [KEYS[0], KEYS[0], KEYS[1]])
        self.assertEqual([day for day, key in enumerate(sent) if key], [0, 1, 2, 9, 16, 23])
        waiting = self.run_coach("status")["waiting_for_answer"]
        self.assertEqual(self.today()["action"]["key"], waiting["key"], "an answer is about the last one sent")
        self.run_coach("later", waiting["key"], "--days", "30")
        fresh = self.today("--more")["action"]
        self.assertNotIn("sent_before", fresh, "something else means something new")
        self.sleep()
        reminder = self.today("--scheduled")
        self.assertEqual(reminder["kind"], "action")
        self.assertNotIn("unanswered", reminder)

    def test_another_one_is_always_another(self):
        self.run_coach("start")
        seen = [self.current()]
        for _ in range(4):
            seen.append(self.today("--more")["action"]["key"])
            self.assertEqual(self.current(), seen[-1], "an answer is about the last one shown")
        self.assertEqual(seen, KEYS[:5])
        self.run_coach("done", seen[-1])
        self.assertEqual(self.today()["kind"], "handled_today")
        about_money = {a["key"] for a in ACTIONS if "money" in (a["area"], a.get("topic"))} - {seen[-1]}
        money = [self.today("--area", "money", "--more")["action"]["key"] for _ in range(len(about_money) + 1)]
        self.assertEqual(set(money), about_money, "every open one about money")
        self.assertEqual(money[-2:], [KEYS[2], money[0]], "the one seen before comes last, then it starts over")

    def test_a_postponed_action_does_not_return_as_another(self):
        self.run_coach("start")
        self.run_coach("later", KEYS[0])
        self.sleep(3)
        self.assertEqual([self.current()] + [self.today("--more")["action"]["key"] for _ in range(2)], KEYS[:3])

    def test_an_answer_about_something_else_leaves_the_question_open(self):
        self.run_coach("start")
        self.today("--scheduled")
        self.sleep()
        last = self.today("--scheduled")["action"]["key"]  # sent twice, so the reminder moves on after this
        self.run_coach("done", "money-alerts", "--already")
        self.assertEqual(self.current(), last)

    def test_undo_brings_back_what_was_waiting(self):
        self.run_coach("start")
        key = self.today("--scheduled")["action"]["key"]
        self.run_coach("done", key)
        self.run_coach("undo")
        self.assertEqual(self.run_coach("status")["waiting_for_answer"]["key"], key)
        self.assertEqual(self.today("--scheduled")["kind"], "quiet", "today's was already sent")
        self.sleep()
        self.assertEqual(self.today("--scheduled")["action"]["sent_before"], [DAY.isoformat()])

    def test_reminders_resume_when_the_person_is_back(self):
        for back in (["today"], ["start"], ["start", "--every", "2"], ["pause", "0"], ["done", KEYS[50], "--already"]):
            with self.subTest(back):
                self.log.unlink(missing_ok=True)
                self.run_coach("start")
                for _ in range(40):
                    self.today("--scheduled")
                    self.sleep()
                self.assertEqual(self.today("--scheduled")["kind"], "quiet")
                self.run_coach(*back)
                self.sleep(2)
                self.assertEqual(self.today("--scheduled")["kind"], "action")

    def test_silence_never_makes_a_slow_rhythm_faster(self):
        self.run_coach("start", "--every", "14")
        days = []
        for number in range(60):
            if self.today("--scheduled")["kind"] == "action":
                days.append(number)
            self.sleep()
        self.assertEqual(days, [0, 14, 28, 42, 56])

    def test_two_reminders_at_once_send_one_message(self):
        self.run_coach("start")
        read_log = coach.read_log

        def slowly(path):
            events = read_log(path)
            time.sleep(0.2)
            return events

        arguments = coach.build_parser([]).parse_args(["--log", str(self.log), "today", "--scheduled"])
        with mock.patch.object(coach, "read_log", slowly), ThreadPoolExecutor(4) as pool:
            kinds = [result["kind"] for result in pool.map(lambda _: coach.run(arguments, self.day), range(4))]
        self.assertEqual(sorted(kinds), ["action", "quiet", "quiet", "quiet"])

    def test_weekly_and_pause(self):
        self.run_coach("start", "--every", "7")
        days = []
        for number in range(22):
            result = self.today("--scheduled")
            if result["kind"] == "action":
                days.append(number)
                self.run_coach("done", result["action"]["key"])
            self.sleep()
        self.assertEqual(days, [0, 7, 14, 21])
        self.run_coach("start", "--every", "1")
        self.run_coach("pause", "5")
        self.sleep(4)
        self.assertEqual(self.today("--scheduled")["kind"], "quiet")
        self.assertEqual(self.today()["kind"], "action", "asking still works")
        self.run_coach("pause", "0")
        self.assertEqual(self.today("--scheduled")["kind"], "quiet", "they have today's already")
        self.sleep()
        self.assertEqual(self.today("--scheduled")["kind"], "action")

    def test_daily_run_is_quiet_after_an_answer(self):
        self.assertEqual(self.today("--scheduled")["kind"], "not_started")
        self.run_coach("start")
        self.run_coach("skip", KEYS[0])
        self.assertEqual(self.today("--scheduled"), {"kind": "quiet"})

    def test_what_was_checked_by_whom_and_when(self):
        self.run_coach("start")
        self.run_coach("done", KEYS[1], "--checked-by", "agent")
        entry = {"outcome": "done", "day": DAY.isoformat(), "checked_by": "agent"}
        self.assertEqual(self.run_coach("status")["last_entry"], dict(entry, actions=[KEYS[1]]))
        row, = self.run_coach("list", "--answered")["actions"]
        self.assertEqual({k: row[k] for k in entry}, entry)

    def test_all_hundred_then_only_check_ups(self):
        self.run_coach("start")
        seen, days = set(), 0
        while len(seen) < 100:
            result = self.today()
            self.assertEqual(result["kind"], "action")
            seen.add(result["action"]["key"])
            self.run_coach("done", result["action"]["key"])
            self.sleep()
            days += 1
            self.assertLess(days, 200)
        self.assertEqual(seen, set(KEYS))
        self.assertEqual(self.run_coach("status")["totals"]["done"], 100)
        kinds = set()
        for _ in range(400):
            result = self.today()
            kinds.add(result["kind"])
            if result["kind"] == "action":
                self.assertTrue(result["action"]["check_up"])
                self.run_coach("done", result["action"]["key"])
            self.sleep()
        self.assertEqual(kinds, {"action", "nothing_due"})


class SettingsAndLog(Person):
    def test_language_and_time_zone_change_without_losing_progress(self):
        self.assertEqual(self.run_coach("start")["language"], "en")
        self.run_coach("done", KEYS[0], "--already")
        self.assertEqual(self.run_coach("start", "--lang", "zh-CN", "--timezone", "Asia/Tokyo")["kind"], "settings")
        self.assertEqual(self.run_coach("start", "--lang", "zh-CN")["timezone"], "Asia/Tokyo")
        self.assertEqual(self.today()["action"]["title"], ACTIONS[1]["title"]["zh-CN"])

    def test_a_wrong_time_zone_changes_nothing(self):
        self.assertIn("Unknown time zone", self.run_coach("start", "--timezone", "Mars/Base", code=1))
        self.assertFalse(self.log.exists())

    def test_a_computer_without_time_zones(self):
        with mock.patch.object(coach, "ZoneInfo", side_effect=coach.ZoneInfoNotFoundError), \
                mock.patch.object(coach, "available_timezones", return_value=set()):
            self.assertIn("tzdata", self.run_coach("start", "--timezone", "Europe/Paris", code=1))
            self.assertEqual(self.run_coach("start")["kind"], "started")
            self.day = None
            self.assertEqual(self.today()["kind"], "action", "the machine's own clock needs no list")

    def test_day_follows_the_persons_time_zone(self):
        days = {coach.local_day(zone) for zone in ("Pacific/Kiritimati", "Pacific/Pago_Pago")}
        self.assertEqual(len(days), 2)

    def test_day_one_is_the_persons_day(self):
        self.day = None
        with mock.patch.object(coach, "local_day", lambda zone: DAY if zone == "Asia/Tokyo" else DAY - timedelta(days=1)):
            self.run_coach("start", "--timezone", "Asia/Tokyo")
            self.assertEqual(self.today()["day"], 1)

    def test_log_holds_only_known_words(self):
        """No command takes free text, so nothing private can end up on disk."""
        self.run_coach("start", "--lang", "zh-CN")
        self.run_coach("done", KEYS[0], "--checked-by", "agent")
        self.run_coach("later", KEYS[1])
        self.run_coach("skip", KEYS[2])
        self.run_coach("undo", KEYS[2])
        self.assertIn("No action called", self.run_coach("done", "my password is hunter2", code=1))
        fields = set()
        for line in self.log.read_text(encoding="utf-8").splitlines():
            fields |= set(json.loads(line))
        self.assertEqual(fields, {"day", "event", "language", "timezone", "every", "actions", "checked_by", "until"})
        self.assertNotIn("hunter2", self.log.read_text(encoding="utf-8"))

    def test_damaged_log_is_reported_and_left_alone(self):
        self.run_coach("start")
        for broken in ("{oops", '{"day": "2027-01-01", "event": "done"}', '{"day": "soon", "event": "undo"}', "[]"):
            text = self.log.read_text(encoding="utf-8")
            damaged = text + broken + "\n"
            self.log.write_text(damaged, encoding="utf-8")
            self.assertIn("Line 2", self.run_coach("today", code=1))
            self.assertIn("Line 2", self.run_coach("done", KEYS[0], code=1))
            self.assertEqual(self.log.read_text(encoding="utf-8"), damaged)
            self.log.write_text(text, encoding="utf-8")

    def test_an_action_dropped_from_a_later_catalog_is_ignored(self):
        self.run_coach("start")
        coach.append(self.log, DAY, "done", actions=["retired-action"], checked_by="person", already=True)
        self.assertEqual(self.run_coach("status")["totals"]["done"], 0)
        self.assertEqual(self.current(), KEYS[0])

    def test_log_location(self):
        with mock.patch.dict("os.environ", {"AI_SAFETY_LOG": "/x/y.jsonl"}):
            self.assertEqual(coach.log_path(None), Path("/x/y.jsonl"))
            self.assertEqual(coach.log_path("/z.jsonl"), Path("/z.jsonl"))


class Catalog(unittest.TestCase):
    def test_shape(self):
        self.assertEqual(len(KEYS), 100)
        self.assertEqual(len(set(KEYS)), 100)
        self.assertEqual([len(area["actions"]) for area in CATALOG["areas"]], [10] * 10)
        for action in ACTIONS:
            with self.subTest(action["key"]):
                self.assertRegex(action["key"], r"^[a-z0-9-]+$")
                self.assertIn(action["who"], ("agent", "together", "you"))
                self.assertIn(action["minutes"], range(1, 31))
                self.assertIn(action.get("topic", action["area"]), [area["key"] for area in CATALOG["areas"]])
                for field in ("title", "do", "done_when", "why", "skip_if"):
                    if field in action:
                        self.assertEqual(set(action[field]), set(coach.LANGUAGES))
                        self.assertRegex(action[field]["zh-CN"], r"[\u4e00-\u9fff]")
                        self.assertNotRegex(action[field]["en"], r"[\u4e00-\u9fff\u2014]")

    def test_texts_are_short_and_distinct(self):
        for field in ("title", "do", "done_when", "why"):
            texts = [a[field]["en"] for a in ACTIONS]
            self.assertEqual(len(set(texts)), 100, field)
        for action in ACTIONS:
            self.assertLessEqual(len(action["do"]["en"].split()), 50, action["key"])

    def test_actions_are_something_to_do_and_to_see(self):
        """Knowing, deciding or remembering is not an action, and nobody can see that it is done."""
        for action in ACTIONS:
            with self.subTest(action["key"]):
                self.assertNotRegex(action["do"]["en"], r"^(Remember|Know|Decide|Think|Imagine|Don't|Never|Next time|When|If|Before)\b")
                self.assertNotRegex(action["do"]["zh-CN"], r"^(记住|想好|想一想|下次|不要|别)")
                self.assertNotRegex(action["done_when"]["en"], r"^You (chose|decided)\b|\b[Yy]ou (know|remember|understand|could|can (say|name|explain|point|reach)|have (decided|chosen))\b")
                self.assertNotRegex(action["done_when"]["zh-CN"], r"你(们)?(都|也|已经|能)*(知道|记住|清楚|明白|想好|决定|说得出)")

    def test_nothing_comes_before_what_it_builds_on(self):
        for action in ACTIONS:
            for key in action.get("after", ()):
                self.assertIn(key, KEYS, action["key"])
                self.assertLess(KEYS.index(key), KEYS.index(action["key"]), "{} needs {}".format(action["key"], key))

    def test_sources_exist_and_are_used(self):
        used = {s for a in ACTIONS for s in a["sources"]}
        self.assertEqual(used, set(CATALOG["sources"]))
        for source in CATALOG["sources"].values():
            self.assertTrue(source["url"].startswith("https://"))

    def test_generated_files_are_current(self):
        for path, text in build.outputs().items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, "run: python tools/build.py")


class Guide(unittest.TestCase):
    def test_every_action_is_in_the_book_once(self):
        placed = [entry["key"] for chapter in guide.CHAPTERS for entry in chapter["entries"]]
        self.assertEqual(sorted(placed), sorted(KEYS + [myth["key"] for myth in guide.GUIDE["myths"]]))
        self.assertEqual(set(guide.GUIDE["entries"]), set(KEYS))

    def test_ratings_have_their_reasons(self):
        for entry in guide.ENTRIES.values():
            with self.subTest(entry["key"]):
                self.assertIn(entry["payoff"], (1, 2, 3))
                self.assertEqual(bool(entry["hassle"]), "hassle_text" in entry)  # bother needs a reason
                self.assertEqual(entry["grade"] == "C", not entry["sources"])
                if entry["grade"] == "A":
                    self.assertRegex(entry["gain"]["en"], r"\d")
                self.assertEqual(len(set(entry["sources"])), len(entry["sources"]))
                for field in ("gain", "note", "hassle_text"):
                    if field in entry:
                        self.assertRegex(entry[field]["zh-CN"], r"[\u4e00-\u9fff]")
                        self.assertNotRegex(entry[field]["en"], r"[\u4e00-\u9fff\u2014]")
                        digits = [sorted(re.findall(r"\d+\.\d+", entry[field][lang])) for lang in ("en", "zh-CN")]
                        if "亿" not in entry[field]["zh-CN"] and "万" not in entry[field]["zh-CN"]:
                            self.assertEqual(*digits)

    def test_added_sources_are_used(self):
        used = {s for e in guide.ENTRIES.values() for s in e["evidence"]}
        self.assertLessEqual(set(guide.GUIDE["sources"]), used)
        self.assertFalse(set(guide.GUIDE["sources"]) & set(CATALOG["sources"]))

    def test_value(self):
        for facts, tier in (((3, 5, False, False, 0), "top"), ((3, 10, False, False, 0), "top"), ((3, 10, False, True, 0), "high"),
                            ((3, 20, True, True, 0), "fair"), ((2, 5, False, True, 0), "high"), ((2, 10, False, True, 0), "fair"), ((1, 0, False, False, 0), "fair")):
            self.assertEqual(guide.value(*facts)[0], tier, facts)

    def test_chapters_run_from_best_to_least(self):
        """Only something that has to be done first may stand before an entry of better value."""
        rank = {"top": 0, "high": 1, "fair": 2, "step": 0}
        for chapter in guide.CHAPTERS:
            keys = [entry["key"] for entry in chapter["entries"]]
            needed = {key for entry in chapter["entries"] for key in entry.get("after", ())}
            ranks = [rank[entry["tier"]] for entry in chapter["entries"] if entry["key"] not in needed]
            self.assertEqual(ranks, sorted(ranks), chapter["key"])
            for entry in chapter["entries"]:
                for key in set(entry.get("after", ())) & set(keys):
                    self.assertLess(keys.index(key), keys.index(entry["key"]))

    def test_links_between_entries_resolve(self):
        for path, text in guide.outputs().items():
            if path.suffix == ".md":
                self.assertNotRegex(text, r"\{[a-z-]+\}")
                for name, key in re.findall(r"\]\(([\w.-]*)#([a-z-]+)\)", text):
                    target = guide.outputs()[path.parent / name] if name else text
                    self.assertIn('<a id="{}">'.format(key), target)

    def test_what_to_do_first(self):
        """The picture, its description and the search page open with the same best-value actions."""
        first = [guide.ENTRIES[item["key"]] for item in guide.GUIDE["front"]]
        self.assertEqual({entry["tier"] for entry in first}, {"top"})
        keys = [entry["key"] for entry in first]
        for entry in first:
            for key in entry.get("after", ()):
                self.assertIn(key, keys[:keys.index(entry["key"])], entry["key"])
        data = json.loads(re.search(r'id="guide">(.*?)</script>', guide.search_page(), re.S).group(1))
        self.assertEqual([entry["key"] for entry in data["entries"][:len(first)]], keys)
        for page, lang in (("README.md", "en"), ("README.zh-CN.md", "zh-CN")):
            alt = re.search(r'alt="([^"]+)"', (ROOT / page).read_text(encoding="utf-8")).group(1)
            for entry in first:
                self.assertIn(entry["title"][lang], alt)

    def test_front_pages_link_the_search_page(self):
        for page, lang in (("README.md", "en"), ("README.zh-CN.md", "zh")):
            links = set(re.findall(r"\]\((https://yuzhang-zhong\.github\.io/[^)]*)\)", (ROOT / page).read_text(encoding="utf-8")))
            self.assertIn("{}?lang={}".format(guide.PAGES, lang), links)

    def test_front_pages_state_the_numbers(self):
        grades = [sum(e["grade"] == g for e in guide.ENTRIES.values()) for g in "ABC"]
        top = sum(e["tier"] == "top" and "do" in e for e in guide.ENTRIES.values())
        for page, lang, phrases in (
            ("README.md", "en", ("{} are A, {} are B and {} are C".format(*grades), "{} actions are rated exceptional".format(top))),
            ("README.zh-CN.md", "zh-CN", ("A 级 {} 条，B 级 {} 条，C 级 {} 条".format(*grades), "有 {} 件事评为".format(top))),
        ):
            text = (ROOT / page).read_text(encoding="utf-8")
            shown = guide.ENTRIES["screen-lock"]
            for phrase in phrases + (shown["gain"][lang], shown["note"][lang], "{}. {}]".format(10, guide.CHAPTERS[9]["title"][lang])):
                self.assertIn(phrase, text, page)
            for chapter in guide.CHAPTERS:
                row = next(line for line in text.splitlines() if line.startswith("| [{}. ".format(chapter["number"])))
                self.assertIn(chapter["title"][lang], row)
                self.assertTrue(row.endswith("| {} |".format(len(chapter["entries"]))), row)


class Documents(unittest.TestCase):
    def test_local_links_resolve(self):
        for page in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)\s]+)\)|(?:src|href|srcset)=\"([^\"]+)\"", page.read_text(encoding="utf-8")):
                target = (link[0] or link[1]).split("#")[0]
                if target and "://" not in target:
                    self.assertTrue((page.parent / target).exists(), "{} -> {}".format(page.name, target))

    def test_pages_show_every_picture(self):
        shown = {name for page in ("README.md", "README.zh-CN.md")
                 for name in re.findall(r'(?:src|srcset)="docs/([^"]+)"', (ROOT / page).read_text(encoding="utf-8"))}
        self.assertEqual(shown, {path.name for path in build.outputs() if path.suffix == ".svg"})
        self.assertEqual(shown, {path.name for path in (ROOT / "docs").glob("*.svg")})

    def test_pages_agree_with_the_catalog(self):
        def count(test):
            return sum(map(bool, map(test, ACTIONS)))
        agent, together = (count(lambda a: a["who"] == who) for who in ("agent", "together"))
        again, sourced = count(lambda a: "review_days" in a), count(lambda a: a["sources"])
        claims = {
            "README.md": ("en", ["For {} actions".format(agent), "another {} together".format(together),
                                 "{} actions return".format(again), "{} of the 100 actions link".format(sourced)]),
            "README.zh-CN.md": ("zh-CN", ["有 {} 条 Agent".format(agent), "另有 {} 条和你一起做".format(together),
                                          "有 {} 条会定期回来".format(again), "有 {} 条附了来源".format(sourced)]),
            "llms.txt": (None, ["{} of them link to a source".format(sourced)]),
        }
        for page, (lang, phrases) in claims.items():
            text = (ROOT / page).read_text(encoding="utf-8")
            if lang:
                phrases.append("\n".join("{}. {}".format(a["number"], a["title"][lang]) for a in ACTIONS[:10]))
            for phrase in phrases:
                self.assertIn(phrase, text, page)

    def test_english_page_is_in_english(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8").replace("[简体中文](README.zh-CN.md)", "")
        self.assertNotRegex(text, r"[\u4e00-\u9fff]")

    def test_skill_names_every_file_it_ships(self):
        # Hermes Agent installs from GitHub by copying SKILL.md and the files it names, nothing else.
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        named = set(re.findall(r"(?:\]\(|[`\s])((?:references|scripts)/[^\s)`]+)", text))
        shipped = {path.relative_to(SKILL).as_posix() for path in SKILL.rglob("*")
                   if path.is_file() and "__pycache__" not in path.parts and path.name != "SKILL.md"}
        self.assertEqual(shipped, named)

    def test_versions_agree(self):
        version = CATALOG["version"]
        self.assertIn("version: {}\n".format(version), (SKILL / "SKILL.md").read_text(encoding="utf-8"))
        self.assertEqual(json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"], version)
        self.assertIn("## {} ".format(version), (ROOT / "docs" / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_commands_in_the_skill_parse(self):
        parser = coach.build_parser([a["key"] for a in CATALOG["areas"]])
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        text = text.replace(" KEY", " bank-number").replace("--days N", "--days 5")
        commands = re.findall(r"`(?:python3 scripts/)?coach\.py ([a-z][^`\n]*)`", text)
        self.assertGreater(len(commands), 15)
        for command in commands:
            with self.subTest(command):
                parser.parse_args(command.split())


if __name__ == "__main__":
    unittest.main()
