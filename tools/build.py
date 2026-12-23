#!/usr/bin/env python3
"""Writes everything that is generated from references/actions.json.

The two readable catalogs and the overview pictures come from here, so the
numbers and titles in them can't drift from the catalog. Tests compare them.
"""

from html import escape
import json
from pathlib import Path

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
        "svg_title": "One hundred days, on one page",
        "svg_legend": {"agent": "your agent can look for you", "together": "you do it together", "you": "only you can do it"},
        "svg_ring": "comes back for a check-up",
    },
    "zh-CN": {
        "title": "100 条日常 AI 安全行动",
        "switch": "[English](actions.en.md)",
        "intro": "按这个顺序，每天一条。每个来源都打开核对过，最近一次在 {checked}。没有列出来源的，是通用的良好习惯。",
        "columns": ("#", "行动", "怎么做", "怎样算完成", "为什么", "谁来做", "复查", "来源"),
        "who": {"agent": "Agent 来查", "together": "一起做", "you": "你来做"},
        "days": "{} 天", "skip": "可跳过：", "after": "先做过第 {} 条更顺。", "and": "、",
        "svg_title": "一百天，都在这一页",
        "svg_legend": {"agent": "Agent 可以替你查", "together": "你和 Agent 一起做", "you": "只有你能做"},
        "svg_ring": "过一阵会回来复查",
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


def picture(lang, phone=False):
    """Ten rows of ten marks: one row per area, one mark per action.

    On a phone each area's marks go under its name, so both stay readable.
    """
    words = WORDS[lang]
    ink, soft, paper, line, accent = "#1f1d1a", "#6f6a62", "#fbf8f2", "#e2dbcd", "#b4532a"
    fonts = "Georgia, 'Songti SC', 'Noto Serif CJK SC', serif"
    small = "-apple-system, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
    if phone:
        wide, margin, title, top, step, left, gap, drop = 480, 32, 27, 120, 90, 22, 42.5, 34
        legend = {who: (margin + 10 + 206 * (n % 2), 28 * (n // 2)) for n, who in enumerate(("agent", "together", "you", "ring"))}
    else:
        wide, margin, title, top, step, left, gap, drop = 960, 48, 30, 132, 43, 452, 46, 0
        across = {"en": (58, 270, 448, 626), "zh-CN": (58, 248, 438, 588)}[lang]
        legend = {who: (x, 0) for who, x in zip(("agent", "together", "you", "ring"), across)}
    right, first_line = wide - margin, top - (32 if phone else step / 2)
    foot = first_line + step * 10
    height = round(foot + (88 if phone else 95.5))

    def mark(x, y, who, again):
        shape = {
            "agent": '<circle cx="{}" cy="{}" r="9" fill="{}"/>'.format(x, y, accent),
            "together": '<circle cx="{0}" cy="{1}" r="8.25" fill="none" stroke="{2}" stroke-width="1.5"/><path d="M{0} {3}a9 9 0 0 0 0 18z" fill="{2}"/>'.format(x, y, accent, y - 9),
            "you": '<circle cx="{}" cy="{}" r="8.25" fill="none" stroke="{}" stroke-width="1.5"/>'.format(x, y, ink),
        }[who]
        if again:
            shape += '<circle cx="{}" cy="{}" r="13.5" fill="none" stroke="{}" stroke-width="1" stroke-dasharray="2 3"/>'.format(x, y, soft)
        return shape

    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {0} {1}" width="{0}" height="{1}" role="img" aria-labelledby="t">'.format(wide, height),
        '<title id="t">{}</title>'.format(escape(words["svg_title"])),
        '<rect width="{}" height="{}" rx="10" fill="{}"/>'.format(wide, height, paper),
        '<text x="{}" y="{}" font-family="{}" font-size="{}" fill="{}">{}</text>'.format(margin, 60 if phone else 72, fonts, title, ink, escape(words["svg_title"])),
    ]
    number = 0
    for row, area in enumerate(CATALOG["areas"]):
        y = top + row * step
        first = number + 1
        out.append('<path d="M{} {}H{}" stroke="{}"/>'.format(margin, first_line + row * step, right, line))
        out.append('<text x="{}" y="{}" font-family="{}" font-size="13" fill="{}">{}–{}</text>'.format(margin, y + 5, small, soft, first, first + 9))
        out.append('<text x="{}" y="{}" font-family="{}" font-size="17" fill="{}">{}</text>'.format(margin + 58, y + 6, fonts, ink, escape(area["title"][lang])))
        for column, action in enumerate(area["actions"]):
            number += 1
            out.append('<g><title>{}. {}</title>{}</g>'.format(number, escape(action["title"][lang]), mark(left + 24 + column * gap, y + drop, action["who"], "review_days" in action)))
    out.append('<path d="M{} {}H{}" stroke="{}"/>'.format(margin, foot, right, line))
    y = round(foot + (32 if phone else 41.5))
    for who, (x, down) in legend.items():
        text = words["svg_ring"] if who == "ring" else words["svg_legend"][who]
        out.append('<circle cx="{}" cy="{}" r="11" fill="none" stroke="{}" stroke-width="1" stroke-dasharray="2 3"/>'.format(x, y + down, soft) if who == "ring" else mark(x, y + down, who, False))
        out.append('<text x="{}" y="{}" font-family="{}" font-size="13" fill="{}">{}</text>'.format(x + (20 if who == "ring" else 18), y + down + 5, small, soft, escape(text)))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def outputs():
    return {
        REFERENCES / "actions.en.md": table("en"),
        REFERENCES / "actions.zh-CN.md": table("zh-CN"),
        ROOT / "docs" / "hundred-days.svg": picture("en"),
        ROOT / "docs" / "hundred-days.zh-CN.svg": picture("zh-CN"),
        ROOT / "docs" / "hundred-days.phone.svg": picture("en", phone=True),
        ROOT / "docs" / "hundred-days.zh-CN.phone.svg": picture("zh-CN", phone=True),
    }


if __name__ == "__main__":
    for path, text in outputs().items():
        path.write_bytes(text.encode("utf-8"))  # the same line endings on every system
        print("wrote", path.relative_to(ROOT))
