#!/usr/bin/env python3
"""Writes everything that is generated: the skill's two lists here, the guide in guide.py.

All of it comes from references/actions.json and book/guide.json, so numbers and
titles can't drift apart. Tests compare the files with what this would write.
"""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guide  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "skills" / "everyday-aisafety-advisor" / "references"
CATALOG = json.loads((REFERENCES / "actions.json").read_text(encoding="utf-8"))

WORDS = {
    "en": {
        "title": "100 everyday AI safety actions",
        "switch": "[简体中文](actions.zh-CN.md)",
        "intro": "One a day, in this order. Every source was opened and checked, the latest on {checked}. Where none is listed, the action is ordinary good practice.",
        "columns": ("#", "Action", "What to do", "Done when", "Why", "Who", "Again", "Sources"),
        "who": {"agent": "Agent looks", "together": "Together", "you": "You"},
        "days": "{} days", "skip": "Skip if: ", "after": "Builds on {}.", "and": " and ",
    },
    "zh-CN": {
        "title": "100 条日常 AI 安全行动",
        "switch": "[English](actions.en.md)",
        "intro": "按这个顺序，每天一条。每个来源都打开核对过，最近一次在 {checked}。没有列出来源的，是通用的良好习惯。",
        "columns": ("#", "行动", "怎么做", "怎样算完成", "为什么", "谁来做", "复查", "来源"),
        "who": {"agent": "Agent 来查", "together": "一起做", "you": "你来做"},
        "days": "{} 天", "skip": "可跳过：", "after": "先做过第 {} 条更顺。", "and": "、",
    },
}


def table(lang):
    words = WORDS[lang]
    lines = ["# " + words["title"], "", words["switch"], "", words["intro"].format(checked=CATALOG["checked"]), ""]
    numbers = {action["key"]: n for n, action in enumerate((a for area in CATALOG["areas"] for a in area["actions"]), 1)}
    for area in CATALOG["areas"]:
        lines += ["## " + area["title"][lang], "", "| " + " | ".join(words["columns"]) + " |", "|" + "---|" * len(words["columns"])]
        for action in area["actions"]:
            do = action["do"][lang]
            if "after" in action:
                do += " *" + words["after"].format(words["and"].join(str(numbers[key]) for key in action["after"])) + "*"
            if "skip_if" in action:
                do += " *" + words["skip"] + action["skip_if"][lang] + "*"
            again = words["days"].format(action["review_days"]) if "review_days" in action else ""
            sources = ", ".join("[{publisher}]({url})".format(**CATALOG["sources"][s]) for s in action["sources"])
            cells = (numbers[action["key"]], "**{}** `{}`".format(action["title"][lang], action["key"]), do, action["done_when"][lang], action["why"][lang], words["who"][action["who"]], again, sources)
            lines.append("| " + " | ".join(str(cell).replace("|", "&#124;") for cell in cells) + " |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def outputs():
    return {
        REFERENCES / "actions.en.md": table("en"),
        REFERENCES / "actions.zh-CN.md": table("zh-CN"),
        **guide.outputs(),
    }


if __name__ == "__main__":
    for path, text in outputs().items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))  # the same line endings on every system
        print("wrote", path.relative_to(ROOT))
