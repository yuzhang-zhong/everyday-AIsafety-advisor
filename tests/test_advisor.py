import contextlib
from datetime import date, timedelta
import importlib.util
import io
import json
from pathlib import Path
import re
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "everyday-aisafety-advisor"
SPEC = importlib.util.spec_from_file_location("advisor", SKILL / "scripts" / "advisor.py")
advisor = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(advisor)


class AdvisorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.state = Path(self.temp.name) / "private" / "state.json"
        self.day = date(2026, 1, 1)

    def tearDown(self):
        self.temp.cleanup()

    def invoke(self, *arguments, day=None, code=0):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            result = advisor.main(["--state", str(self.state), *arguments], today_override=day or self.day)
        self.assertEqual(result, code, stderr.getvalue())
        return json.loads(stdout.getvalue()) if result == 0 else stderr.getvalue()

    def start(self, *args):
        return self.invoke("start", *args)

    def complete(self, action, day=None):
        return self.invoke("complete", "--id", str(action), "--evidence", "Security settings showed the requested control enabled.", day=day)

    def test_catalog_has_100_bilingual_actions_in_dependency_order(self):
        catalog = advisor.read_catalog()
        self.assertEqual([item["id"] for item in catalog["actions"]], list(range(1, 101)))
        for action in catalog["actions"]:
            self.assertEqual(action["phase"], (action["id"] - 1) // 10 + 1)
            for field in ("title", "action", "verify", "why"):
                self.assertNotEqual(action[field]["en"], action[field]["zh-CN"])
            self.assertTrue(all(prerequisite < action["id"] for prerequisite in action["prerequisites"]))
        for language in advisor.LANGUAGES:
            text = (SKILL / "references" / ("advice.{}.md".format(language))).read_text(encoding="utf-8")
            self.assertEqual(len(re.findall(r"^\| \d+ \|", text, re.MULTILINE)), 100)

    def test_default_is_english_and_can_switch_in_either_position(self):
        self.assertEqual(self.start()["status"]["language"], "en")
        self.assertEqual(self.invoke("today")["action"]["title"], "Find your primary money accounts")
        self.assertEqual(self.invoke("--lang", "zh-CN", "today")["action"]["title"], "找出主要资金账户")
        self.assertEqual(self.invoke("list", "--id", "1")["actions"][0]["title"], "找出主要资金账户")
        self.assertEqual(self.invoke("today", "--lang", "en")["action"]["title"], "Find your primary money accounts")
        self.assertEqual(self.start()["status"]["language"], "en")

    def test_missing_and_corrupt_state_are_explicit(self):
        self.assertIn("not initialized", self.invoke("today", code=1))
        self.start()
        self.state.write_text("{invalid", encoding="utf-8")
        self.assertIn("not changed", self.invoke("today", code=1))
        self.assertEqual(self.state.read_text(encoding="utf-8"), "{invalid")

    def test_no_auto_completion_or_second_action_same_day(self):
        self.start()
        self.assertEqual(self.invoke("today")["action"]["id"], 1)
        self.assertEqual(self.invoke("today")["status"]["counts"]["completed"], 0)
        self.complete(1)
        result = self.invoke("today")
        self.assertEqual(result["kind"], "resolved_today")
        self.assertNotIn("action", result)
        self.assertEqual(result["next_action_id"], 2)
        self.assertIn("same local date", self.invoke("complete", "--id", "2", "--evidence", "Security settings showed two-step enabled.", code=1))
        next_day = self.invoke("today", day=self.day + timedelta(days=1))
        self.assertEqual(next_day["action"]["id"], 2)

    def test_hold_and_resume_never_skip(self):
        self.start()
        self.invoke("hold", "--id", "1", "--reason", "Need access to official support.")
        self.assertEqual(self.invoke("today", day=self.day + timedelta(days=1))["action"]["id"], 1)
        self.assertEqual(self.invoke("status")["status"]["counts"]["held"], 1)
        self.invoke("resume")
        self.assertEqual(self.invoke("status")["status"]["counts"]["held"], 0)
        self.assertEqual(self.invoke("today")["action"]["id"], 1)

    def test_waiver_is_separate_explicit_and_counts_for_daily_cap(self):
        self.start()
        self.invoke("waive", "--id", "1", "--reason", "No financial accounts in this situation.")
        self.assertEqual(self.invoke("status")["status"]["counts"], {"completed": 0, "waived": 1, "held": 0})
        self.assertEqual(self.invoke("today")["kind"], "resolved_today")
        self.assertEqual(self.invoke("today", day=self.day + timedelta(days=1))["action"]["id"], 2)

    def test_rejects_wrong_id_and_generic_or_sensitive_evidence(self):
        self.start()
        for evidence in ("done", "I did it", "完成", "password: realvalue", "ghp_12345678901234567890", "1234 5678 9012 3456"):
            self.assertTrue(self.invoke("complete", "--id", "1", "--evidence", evidence, code=1))
        self.assertIn("current action 1", self.invoke("complete", "--id", "2", "--evidence", "Account providers listed privately.", code=1))
        self.assertEqual(self.invoke("status")["status"]["counts"]["completed"], 0)

    def test_tool_proof_requires_a_safe_label(self):
        self.start()
        self.assertIn("--tool", self.invoke("complete", "--id", "1", "--evidence", "Official settings showed the control enabled.", "--proof", "tool-verified", code=1))
        self.assertIn("only allowed", self.invoke("complete", "--id", "1", "--evidence", "Official settings showed the control enabled.", "--tool", "browser", code=1))
        self.complete(1)
        self.assertEqual(json.loads(self.state.read_text(encoding="utf-8"))["actions"]["1"]["proof"], "user-reported")

    def test_tool_verified_is_explicit(self):
        self.start()
        self.invoke("complete", "--id", "1", "--evidence", "Official settings showed the control enabled.", "--proof", "tool-verified", "--tool", "browser-settings")
        self.assertEqual(json.loads(self.state.read_text(encoding="utf-8"))["actions"]["1"]["proof"], "tool-verified")

    def test_full_sequence_and_review_preserve_history(self):
        self.start()
        for number in range(1, 101):
            current_day = self.day + timedelta(days=number - 1)
            if number == 100:
                self.invoke("waive", "--id", "100", "--reason", "No further review is needed at present.", day=current_day)
            else:
                self.complete(number, current_day)
        state = self.invoke("status")["status"]
        self.assertTrue(state["finished"])
        self.assertEqual(state["counts"], {"completed": 99, "waived": 1, "held": 0})
        self.invoke("restart-review", day=self.day + timedelta(days=99))
        self.assertEqual(self.invoke("today", day=self.day + timedelta(days=99))["kind"], "resolved_today")
        next_cycle = self.invoke("today", day=self.day + timedelta(days=100))
        self.assertEqual(next_cycle["action"]["id"], 1)
        self.assertEqual(next_cycle["status"]["cycle"], 2)
        self.assertEqual(len(json.loads(self.state.read_text(encoding="utf-8"))["history"]), 100)

    def test_state_path_override(self):
        self.assertEqual(advisor.state_path(str(self.state)), self.state)
        self.assertEqual(advisor.state_path(None), Path.home() / ".copilot" / "everyday-aisafety-advisor" / "state.json")

    def test_local_links_exist(self):
        documents = [ROOT / "README.md", ROOT / "README.zh-CN.md"]
        documents.extend((SKILL / "references").glob("*.md"))
        for document in documents:
            for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", document.read_text(encoding="utf-8")):
                if "://" not in link and not link.startswith("#"):
                    with self.subTest(document=document, link=link):
                        self.assertTrue((document.parent / link.split("#")[0]).exists(), link)


if __name__ == "__main__":
    unittest.main()
