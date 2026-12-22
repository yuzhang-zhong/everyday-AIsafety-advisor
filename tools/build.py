#!/usr/bin/env python3
"""Writes everything that is generated from references/actions.json.

The two readable catalogs and the pictures come from here, so the numbers and
titles in them can't drift from the catalog. Tests compare them.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pictures

ROOT, CATALOG = pictures.ROOT, pictures.CATALOG
REFERENCES = ROOT / "skills" / "everyday-aisafety-advisor" / "references"

WORDS = {
    "en": {
        "title": "100 everyday AI safety actions",
        "switch": "[简体中文](actions.zh-CN.md)",
        "intro": "One a day, in this order. Sources were opened and checked on {checked}. Where none is listed, the action is ordinary good practice.",
        "columns": ("#", "Action", "What to do", "Done when", "Why", "Who", "Again", "Sources"),
        "who": {"agent": "Agent looks", "together": "Together", "you": "You"},
        "days": "{} days", "skip": "Skip if: ",
    },
    "zh-CN": {
        "title": "100 条日常 AI 安全行动",
        "switch": "[English](actions.en.md)",
        "intro": "按这个顺序，每天一条。来源于 {checked} 逐一打开核对。没有列出来源的，是通用的良好习惯。",
        "columns": ("#", "行动", "怎么做", "怎样算完成", "为什么", "谁来做", "复查", "来源"),
        "who": {"agent": "Agent 来查", "together": "一起做", "you": "你来做"},
        "days": "{} 天", "skip": "可跳过：",
    },
}


def table(lang):
    words = WORDS[lang]
    lines = ["# " + words["title"], "", words["switch"], "", words["intro"].format(checked=CATALOG["checked"]), ""]
    number = 0
    for area in CATALOG["areas"]:
        lines += ["## " + area["title"][lang], "", "| " + " | ".join(words["columns"]) + " |", "|" + "---|" * len(words["columns"])]
        for action in area["actions"]:
            number += 1
            do = action["do"][lang]
            if "skip_if" in action:
                do += " *" + words["skip"] + action["skip_if"][lang] + "*"
            again = words["days"].format(action["review_days"]) if "review_days" in action else ""
            sources = ", ".join("[{publisher}]({url})".format(**CATALOG["sources"][s]) for s in action["sources"])
            cells = (number, "**{}** `{}`".format(action["title"][lang], action["key"]), do, action["done_when"][lang], action["why"][lang], words["who"][action["who"]], again, sources)
            lines.append("| " + " | ".join(str(cell).replace("|", "&#124;") for cell in cells) + " |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def outputs():
    files = {ROOT / "docs" / name: text for name, text in pictures.outputs().items()}
    files[REFERENCES / "actions.en.md"] = table("en")
    files[REFERENCES / "actions.zh-CN.md"] = table("zh-CN")
    return files


if __name__ == "__main__":
    for path, text in outputs().items():
        path.write_text(text, encoding="utf-8", newline="\n")
        print("wrote", path.relative_to(ROOT))
