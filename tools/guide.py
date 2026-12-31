"""The guide: what each action costs, what it brings and how solid the evidence is.

What to do comes from the skill's actions.json and what it is worth from book/guide.json, joined by
the action's name, so the book and the daily skill can't tell two different stories. Time, repetition,
value and order are worked out here and never typed in by hand. The rules are explained in book/rules.md.
"""

from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "book"
CATALOG = json.loads((ROOT / "skills" / "everyday-aisafety-advisor" / "references" / "actions.json").read_text(encoding="utf-8"))
GUIDE = json.loads((BOOK / "guide.json").read_text(encoding="utf-8"))
SOURCES = {**CATALOG["sources"], **GUIDE["sources"]}
PAGES = "https://yuzhang-zhong.github.io/everyday-AIsafety-advisor/"

WORDS = {
    "en": {
        "colon": ": ", "stop": ". ", "gap": " ", "comma": ", ", "name": "How to Stay Safe",
        "home": "../../README.md", "home_label": "All chapters", "rules": "../rules.md", "rules_label": "How entries are rated",
        "other": "简体中文", "other_dir": "zh-CN", "next": "Next", "previous": "Previous",
        "incident": "**Something is going wrong right now?** Open the [incident guide](../../skills/everyday-aisafety-advisor/references/incident.md).",
        "tiers": {"top": "Exceptional", "high": "High", "fair": "Moderate", "step": "In order"},
        "payoff": {3: "Large benefit", 2: "Medium benefit", 1: "Small benefit"},
        "saves": {"account": "Accounts", "money": "Money", "privacy": "Privacy", "files": "Files", "control": "Control of your agent", "judgement": "Not being misled", "time": "Time"},
        "who": {"agent": "Your agent can look", "together": "With your agent", "you": "You do it"},
        "minutes": "About {} minutes", "no_time": "No time",
        "once": "once", "again": "and another look after {} days", "every_time": "to learn, then each time it comes up",
        "fields": {"do": "What to do", "done": "Done when", "skip": "Skip if", "after": "Do first", "cost": "Cost", "why": "In plain words", "gain": "Benefit", "grade": "Evidence", "sources": "Sources", "note": "Notes"},
        "grades": {"A": "A, measured", "B": "B, recommended or partly measured", "C": "C, good practice"},
        "none": "Ordinary good practice, no source of its own.", "place": "chapter {}, entry {}",
        "picture": "What is worth your time", "legend": {"top": "exceptional value", "high": "high", "fair": "moderate", "step": "prepare in order", "ring": "evidence A"},
    },
    "zh-CN": {
        "colon": "：", "stop": "。", "gap": "", "comma": "，", "name": "高性价比安全指南",
        "home": "../../README.zh-CN.md", "home_label": "全部章节", "rules": "../rules.zh-CN.md", "rules_label": "评级规则",
        "other": "English", "other_dir": "en", "next": "下一章", "previous": "上一章",
        "incident": "**正在出事？** 直接看[应急指南](../../skills/everyday-aisafety-advisor/references/incident.zh-CN.md)。",
        "tiers": {"top": "极高", "high": "高", "fair": "一般", "step": "按先后做"},
        "payoff": {3: "收益大", 2: "收益中", 1: "收益小"},
        "saves": {"account": "账户", "money": "钱", "privacy": "隐私", "files": "文件", "control": "Agent 听你的", "judgement": "不被带偏", "time": "时间"},
        "who": {"agent": "Agent 可以替你查", "together": "和 Agent 一起做", "you": "你自己做"},
        "minutes": "约 {} 分钟", "no_time": "不占时间",
        "once": "做一次就行", "again": "{} 天后再看一眼", "every_time": "学会之后，每次遇到都要做",
        "fields": {"do": "怎么做", "done": "怎样算完成", "skip": "可以跳过", "after": "先做", "cost": "成本", "why": "说人话", "gain": "收益", "grade": "证据等级", "sources": "来源", "note": "备注"},
        "grades": {"A": "A，有实测数字", "B": "B，有权威建议或部分数据", "C": "C，通行做法"},
        "none": "通行的好习惯，没有单独的来源。", "place": "第 {} 章第 {} 条",
        "picture": "哪些最值得花时间", "legend": {"top": "性价比极高", "high": "高", "fair": "一般", "step": "按先后准备", "ring": "证据 A 级"},
    },
}


def value(payoff, minutes, every_time, again, hassle):
    """The value tier: a large benefit for almost nothing is exceptional. Returns (tier, cost points)."""
    cost = (0 if minutes <= 5 else 1 if minutes <= 10 else 2) + (2 if every_time else 1 if again else 0) + hassle
    if payoff == 3 and cost <= 1:
        return "top", cost
    if (payoff == 3 and cost <= 3) or (payoff == 2 and cost <= 1):
        return "high", cost
    return "fair", cost


def in_order(entries):
    """Best value first, except that what an entry builds on comes before it."""
    waiting, done = {entry["key"]: entry for entry in entries}, []

    def add(key):
        if key in waiting:
            entry = waiting.pop(key)
            for earlier in entry.get("after", ()):
                add(earlier)
            done.append(entry)

    for entry in entries:
        add(entry["key"])
    return done


def chapters():
    """Every chapter with its entries in reading order, each entry complete."""
    actions = [dict(action, chapter=action.get("topic", area["key"])) for area in CATALOG["areas"] for action in area["actions"]]
    entries = [dict(action, day=day, **GUIDE["entries"][action["key"]]) for day, action in enumerate(actions, 1)]
    entries += [dict(myth, day=len(entries) + n, chapter="myths", minutes=0, hassle=0, every_time=False, sources=[]) for n, myth in enumerate(GUIDE["myths"], 1)]
    result = []
    for number, chapter in enumerate(GUIDE["chapters"], 1):
        inside = [entry for entry in entries if entry["chapter"] == chapter["key"]]
        for entry in inside:
            entry["tier"], entry["points"] = value(entry["payoff"], entry["minutes"], entry["every_time"], "review_days" in entry, entry["hassle"])
            entry["sources"] = entry["evidence"] + entry["sources"]
        if chapter.get("by_order"):
            for entry in inside:
                entry["tier"] = "step"
        else:
            inside = in_order(sorted(inside, key=lambda e: (("top", "high", "fair").index(e["tier"]), -e["payoff"], e["points"], e["grade"], e["day"])))
        for place, entry in enumerate(inside, 1):
            entry["place"] = (number, place)
        result.append(dict(chapter, number=number, entries=inside))
    return result


CHAPTERS = chapters()
ENTRIES = {entry["key"]: entry for chapter in CHAPTERS for entry in chapter["entries"]}
FILES = {chapter["number"]: chapter["file"] for chapter in CHAPTERS}


def cost(entry, lang):
    words = WORDS[lang]
    if "cost" in entry:
        return entry["cost"][lang]
    text = words["minutes"].format(entry["minutes"])
    if entry["every_time"]:
        text += (" " + words["every_time"]) if lang == "en" else "。" + words["every_time"]
    else:
        text += words["comma"] + (words["again"].format(entry["review_days"]) if "review_days" in entry else words["once"])
    text += words["stop"].strip()
    return text + words["gap"] + entry["hassle_text"][lang] if entry["hassle"] else text


def place(key, lang):
    return WORDS[lang]["place"].format(*ENTRIES[key]["place"])


def fields(entry, lang, link):
    """The entry's fields in reading order. `link(key, label)` points to another entry."""
    words = WORDS[lang]
    refer = lambda text: re.sub(r"\{([a-z-]+)\}", lambda m: link(m[1], place(m[1], lang)), text)
    rows = []
    if "do" in entry:
        rows += [("do", entry["do"][lang]), ("done", entry["done_when"][lang])]
    if "skip_if" in entry:
        rows.append(("skip", entry["skip_if"][lang]))
    if "after" in entry:
        rows.append(("after", ("；" if lang == "zh-CN" else "; ").join(link(key, ENTRIES[key]["title"][lang]) for key in entry["after"])))
    rows += [("cost", cost(entry, lang)), ("why", entry["why"][lang]), ("gain", entry["gain"][lang]), ("grade", words["grades"][entry["grade"]])]
    rows += [("sources", entry["sources"]), ("note", entry["note"][lang])]
    return [(name, refer(text) if isinstance(text, str) else text) for name, text in rows]


def tags(entry, lang):
    words = WORDS[lang]
    row = [words["tiers"][entry["tier"]], words["payoff"][entry["payoff"]], words["saves"][entry["saves"]]]
    if entry.get("who", "you") != "you":
        row.append(words["who"][entry["who"]])
    return row


def page(chapter, lang):
    words = WORDS[lang]
    lines = ["# {}. {}".format(chapter["number"], chapter["title"][lang]), "",
             "[{}]({}) · [{}]({}) · [{}](../{}/{})".format(words["home_label"], words["home"], words["rules_label"], words["rules"], words["other"], words["other_dir"], chapter["file"]), "",
             chapter["intro"][lang], ""]
    if chapter.get("by_order"):
        lines += [words["incident"], ""]

    def link(key, label):
        target = ENTRIES[key]["place"][0]
        return "[{}]({}#{})".format(label, "" if target == chapter["number"] else FILES[target], key)

    for entry in chapter["entries"]:
        lines += ['<a id="{}"></a>'.format(entry["key"]), "", "### {}. {}".format(entry["place"][1], entry["title"][lang]), "",
                  " · ".join("**{}**".format(tag) if not n else tag for n, tag in enumerate(tags(entry, lang))), ""]
        for name, text in fields(entry, lang, link):
            if name == "sources":
                text = ("；" if lang == "zh-CN" else "; ").join("[{publisher}{colon}{title}]({url})".format(colon=words["colon"], **SOURCES[s]) for s in text) or words["none"]
            lines.append("- **{}**{}{}".format(words["fields"][name], words["colon"], text))
        lines.append("")
    near = [(words["previous"], chapter["number"] - 1), (words["next"], chapter["number"] + 1)]
    lines.append(" · ".join("{}{}[{}]({})".format(label, words["colon"], CHAPTERS[n - 1]["title"][lang], FILES[n]) for label, n in near if n in FILES))
    return "\n".join(lines) + "\n"


def search_page():
    """One file with the whole guide in both languages: it works from a double click and on GitHub Pages."""
    def record(entry, lang):
        link = lambda key, label: '<a href="#{}">{}</a>'.format(key, label)
        rows = []
        for name, text in fields({**entry, **{f: {lang: escape(entry[f][lang])} for f in ("do", "done_when", "skip_if", "cost", "why", "gain", "note", "hassle_text") if f in entry}}, lang, link):
            if name == "sources":
                text = "<br>".join('<a href="{}" rel="noopener">{}</a>'.format(escape(SOURCES[s]["url"]), escape(SOURCES[s]["publisher"] + WORDS[lang]["colon"] + SOURCES[s]["title"])) for s in text) or WORDS[lang]["none"]
            rows.append([name, re.sub(r"`([^`]+)`", r"<code>\1</code>", text)])
        return {"title": entry["title"][lang], "tags": tags(entry, lang), "rows": rows}

    data = {
        "chapters": [{"title": c["title"], "intro": c["intro"], "order": bool(c.get("by_order"))} for c in CHAPTERS],
        "entries": [{"key": e["key"], "at": e["place"], "tier": e["tier"], "grade": e["grade"], "saves": e["saves"], "who": e.get("who", "you"),
                     "minutes": e["minutes"], **{lang: record(e, lang) for lang in WORDS}} for e in ENTRIES.values()],
        "words": {lang: {k: WORDS[lang][k] for k in ("name", "tiers", "saves", "fields")} for lang in WORDS},
    }
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (ROOT / "tools" / "search.html").read_text(encoding="utf-8").replace("__GUIDE__", text).replace("__PAGES__", PAGES)


def picture(lang, phone=False):
    """One row per chapter, one mark per entry, the best value on the left.

    On a phone each chapter's marks go under its name, so both stay readable.
    """
    words = WORDS[lang]
    ink, soft, paper, line, accent = "#1f1d1a", "#6f6a62", "#fbf8f2", "#e2dbcd", "#b4532a"
    fonts = "Georgia, 'Songti SC', 'Noto Serif CJK SC', serif"
    small = "-apple-system, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
    kinds = ("top", "high", "fair", "step", "ring")
    if phone:
        wide, margin, size, top, step, left, gap, drop = 480, 32, 27, 120, 90, 22, 32, 34
        legend = {kind: (margin + 10 + 206 * (n % 2), 28 * (n // 2)) for n, kind in enumerate(kinds)}
    else:
        wide, margin, size, top, step, left, gap, drop = 960, 48, 30, 132, 43, 432, 36, 0
        legend = {kind: (x, 0) for kind, x in zip(kinds, {"en": (58, 226, 306, 420, 582), "zh-CN": (58, 188, 256, 334, 464)}[lang])}
    right, first_line = wide - margin, top - (32 if phone else step / 2)
    foot = first_line + step * len(CHAPTERS)
    height = round(foot + (116 if phone else 95.5))

    def mark(x, y, kind, ring=False):
        shape = {
            "top": '<circle cx="{}" cy="{}" r="9" fill="{}"/>'.format(x, y, accent),
            "high": '<circle cx="{0}" cy="{1}" r="8.25" fill="none" stroke="{2}" stroke-width="1.5"/><path d="M{0} {3}a9 9 0 0 0 0 18z" fill="{2}"/>'.format(x, y, accent, y - 9),
            "fair": '<circle cx="{}" cy="{}" r="8.25" fill="none" stroke="{}" stroke-width="1.5"/>'.format(x, y, ink),
            "step": '<circle cx="{}" cy="{}" r="4" fill="{}"/>'.format(x, y, ink),
            "ring": "",
        }[kind]
        if ring or kind == "ring":
            shape += '<circle cx="{}" cy="{}" r="13.5" fill="none" stroke="{}" stroke-width="1" stroke-dasharray="2 3"/>'.format(x, y, soft)
        return shape

    def text(x, y, font, points, colour, words):
        return '<text x="{}" y="{}" font-family="{}" font-size="{}" fill="{}">{}</text>'.format(x, y, font, points, colour, escape(words))

    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {0} {1}" width="{0}" height="{1}" role="img" aria-labelledby="t">'.format(wide, height),
        '<title id="t">{}</title>'.format(escape(words["picture"])),
        '<rect width="{}" height="{}" rx="10" fill="{}"/>'.format(wide, height, paper),
        text(margin, 60 if phone else 72, fonts, size, ink, words["picture"]),
    ]
    for row, chapter in enumerate(CHAPTERS):
        y = top + row * step
        out.append('<path d="M{} {}H{}" stroke="{}"/>'.format(margin, first_line + row * step, right, line))
        out.append(text(margin, y + 5, small, 13, soft, str(chapter["number"])))
        out.append(text(margin + 32, y + 6, fonts, 17, ink, chapter["title"][lang]))
        for column, entry in enumerate(chapter["entries"]):
            out.append("<g><title>{}. {}</title>{}</g>".format(entry["place"][1], escape(entry["title"][lang]), mark(left + 24 + column * gap, y + drop, entry["tier"], entry["grade"] == "A")))
    out.append('<path d="M{} {}H{}" stroke="{}"/>'.format(margin, foot, right, line))
    y = round(foot + (32 if phone else 41.5))
    for kind, (x, down) in legend.items():
        out.append(mark(x, y + down, kind))
        out.append(text(x + 20, y + down + 5, small, 13, soft, words["legend"][kind]))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def outputs():
    result = {ROOT / "index.html": search_page()}
    for lang, suffix in (("en", ""), ("zh-CN", ".zh-CN")):
        result[ROOT / "docs" / "guide{}.svg".format(suffix)] = picture(lang)
        result[ROOT / "docs" / "guide{}.phone.svg".format(suffix)] = picture(lang, phone=True)
        for chapter in CHAPTERS:
            result[BOOK / lang / chapter["file"]] = page(chapter, lang)
    return result
