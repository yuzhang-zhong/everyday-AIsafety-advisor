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
        "tiers": {"top": "Exceptional value", "high": "High value", "fair": "Moderate value", "step": "Do these in order"},
        "payoff": {3: "large benefit", 2: "medium benefit", 1: "small benefit"},
        "who": {"agent": "your agent can look for you", "together": "done with your agent"},
        "minutes": "About {} minutes", "no_time": "No time",
        "once": "once", "again": "and another look after {} days", "every_time": "to learn, then each time it comes up",
        "fields": {"do": "What to do", "done": "Done when", "skip": "Skip if", "after": "Do first", "cost": "Cost", "why": "In plain words", "gain": "Benefit", "grade": "Evidence", "sources": "Sources", "note": "Notes"},
        "grades": {"A": "A, measured", "B": "B, recommended or partly measured", "C": "C, good practice"},
        "none": "Ordinary good practice, no source of its own.", "place": "chapter {}, entry {}",
        "picture": "Start with these {}", "total": "{} minutes in all", "unit": "min",
    },
    "zh-CN": {
        "colon": "：", "stop": "。", "gap": "", "comma": "，", "name": "高性价比安全指南",
        "home": "../../README.zh-CN.md", "home_label": "全部章节", "rules": "../rules.zh-CN.md", "rules_label": "评级规则",
        "other": "English", "other_dir": "en", "next": "下一章", "previous": "上一章",
        "incident": "**正在出事？** 直接看[应急指南](../../skills/everyday-aisafety-advisor/references/incident.zh-CN.md)。",
        "tiers": {"top": "性价比极高", "high": "性价比高", "fair": "性价比一般", "step": "按先后做"},
        "payoff": {3: "收益大", 2: "收益中", 1: "收益小"},
        "who": {"agent": "Agent 可以替你查", "together": "和 Agent 一起做"},
        "minutes": "约 {} 分钟", "no_time": "不占时间",
        "once": "做一次就行", "again": "{} 天后再看一眼", "every_time": "学会之后，每次遇到都要做",
        "fields": {"do": "怎么做", "done": "怎样算完成", "skip": "可以跳过", "after": "先做", "cost": "成本", "why": "说人话", "gain": "收益", "grade": "证据等级", "sources": "来源", "note": "备注"},
        "grades": {"A": "A，有实测数字", "B": "B，有权威建议或部分数据", "C": "C，通行做法"},
        "none": "通行的好习惯，没有单独的来源。", "place": "第 {} 章第 {} 条",
        "picture": "先做这 {} 件", "total": "一共 {} 分钟", "unit": "分钟",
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


def rating(entry, lang):
    words = WORDS[lang]
    row = [words["tiers"][entry["tier"]], words["payoff"][entry["payoff"]]]
    if entry.get("who") in words["who"]:
        row.append(words["who"][entry["who"]])
    return words["comma"].join(row) + words["stop"].strip()


def page(chapter, lang):
    words = WORDS[lang]
    lines = ["# {}. {}".format(chapter["number"], chapter["title"][lang]), "",
             "[{}]({})&emsp;[{}]({})&emsp;[{}](../{}/{})".format(words["home_label"], words["home"], words["rules_label"], words["rules"], words["other"], words["other_dir"], chapter["file"]), "",
             chapter["intro"][lang], ""]
    if chapter.get("by_order"):
        lines += [words["incident"], ""]

    def link(key, label):
        target = ENTRIES[key]["place"][0]
        return "[{}]({}#{})".format(label, "" if target == chapter["number"] else FILES[target], key)

    for entry in chapter["entries"]:
        lines += ['<a id="{}"></a>'.format(entry["key"]), "", "### {}. {}".format(entry["place"][1], entry["title"][lang]), "",
                  rating(entry, lang), ""]
        for name, text in fields(entry, lang, link):
            if name == "sources":
                text = ("；" if lang == "zh-CN" else "; ").join("[{publisher}{colon}{title}]({url})".format(colon=words["colon"], **SOURCES[s]) for s in text) or words["none"]
            lines.append("- **{}**{}{}".format(words["fields"][name], words["colon"], text))
        lines.append("")
    near = [(words["previous"], chapter["number"] - 1), (words["next"], chapter["number"] + 1)]
    lines.append("&emsp;".join("{}{}[{}]({})".format(label, words["colon"], CHAPTERS[n - 1]["title"][lang], FILES[n]) for label, n in near if n in FILES))
    return "\n".join(lines) + "\n"


def search_page():
    """One file with the whole guide in both languages: it works from a double click and on GitHub Pages."""
    link = lambda key, label: '<a href="#{}">{}</a>'.format(key, label)
    code = lambda text: re.sub(r"`([^`]+)`", r"<code>\1</code>", text)

    def record(entry, lang):
        safe = {field: {lang: escape(entry[field][lang])} for field in ("do", "done_when", "skip_if", "cost", "why", "gain", "note", "hassle_text") if field in entry}
        rows, lead, brief = [], "", ""
        for name, text in fields({**entry, **safe}, lang, link):
            if name == "sources":
                text = "<br>".join('<a href="{}" rel="noopener">{}</a>'.format(escape(SOURCES[s]["url"]), escape(SOURCES[s]["publisher"] + WORDS[lang]["colon"] + SOURCES[s]["title"])) for s in text) or WORDS[lang]["none"]
            if name == "why":
                lead = code(text)
                continue
            rows.append([WORDS[lang]["fields"][name], code(text)])
        front = next((item["gain"][lang] for item in GUIDE["front"] if item["key"] == entry["key"]), None)
        brief = front or first_sentence(re.sub(r"\{[a-z-]+\}", "", entry["gain"][lang] if "do" in entry else entry["why"][lang]), lang)
        return {"title": escape(entry["title"][lang]), "lead": lead, "brief": escape(brief), "rows": rows}

    first = [item["key"] for item in GUIDE["front"]]
    order = in_order(sorted(ENTRIES.values(), key=lambda e: (first.index(e["key"]) if e["key"] in first else len(first), e["points"], e["grade"], e["day"])))
    data = {
        "name": {lang: WORDS[lang]["name"] for lang in WORDS},
        "chapters": [chapter["title"] for chapter in CHAPTERS],
        "entries": [{"key": e["key"], "at": e["place"], "group": e["tier"] if "do" in e else "myth", "grade": e["grade"], "minutes": e["minutes"],
                     **{lang: record(e, lang) for lang in WORDS}} for e in order],
    }
    # The chapter on the bad day keeps its own order.
    steps = iter(sorted((e for e in data["entries"] if e["group"] == "step"), key=lambda e: e["at"]))
    data["entries"] = [next(steps) if e["group"] == "step" else e for e in data["entries"]]
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (ROOT / "tools" / "search.html").read_text(encoding="utf-8").replace("__GUIDE__", text).replace("__PAGES__", PAGES)


def first_sentence(text, lang):
    """The first sentence, without its full stop: a list has none."""
    end = re.search(r"。" if lang == "zh-CN" else r"[.!?](?= [A-Z0-9]|$)", text)
    return text[:end.start()] if end else text


def picture(lang, phone=False, dark=False):
    """What to do first: the minutes, the action and what it brings. On a phone the last goes under the action."""
    words = WORDS[lang]
    ink, soft, paper, accent = ("#eceff0", "#a7aeb3", "#14181a", "#6fd0c4") if dark else ("#15181a", "#585e63", "#f4f6f6", "#0b655f")
    font = "-apple-system, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
    entries = [(ENTRIES[item["key"]], item["gain"][lang]) for item in GUIDE["front"]]
    total = words["total"].format(sum(entry["minutes"] for entry, _ in entries))
    wide, margin, step, top = (480, 28, 74, 158) if phone else (960, 44, 54, 142)
    numbers, titles, gains = (margin + 42, margin + 96, None) if phone else (margin + 46, margin + 112, 540 if lang == "en" else 560)
    height = top + step * len(entries) - (8 if phone else 0)

    def text(x, y, size, colour, words, bold=False, end=False):
        return '<text x="{}" y="{}" font-size="{}" fill="{}"{}{}>{}</text>'.format(x, y, size, colour, ' font-weight="700"' if bold else "", ' text-anchor="end"' if end else "", escape(words))

    title = words["picture"].format(len(entries))
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {0} {1}" width="{0}" height="{1}" role="img" aria-labelledby="t" font-family="{2}">'.format(wide, height, font),
        '<title id="t">{}</title>'.format(escape(title + words["comma"] + total)),
        '<rect width="{}" height="{}" rx="10" fill="{}"/>'.format(wide, height, paper),
        text(margin, 62 if phone else 72, 32 if phone else 38, ink, title, bold=True),
        text(margin, 96, 20, soft, total) if phone else text(wide - margin, 72, 22, soft, total, end=True),
    ]
    for row, (entry, gain) in enumerate(entries):
        y = top + row * step
        out.append(text(numbers, y, 30, accent, str(entry["minutes"]), bold=True, end=True))
        out.append(text(numbers + 6, y, 14, soft, words["unit"]))
        out.append(text(titles, y - 2, 18 if phone else 19, ink, entry["title"][lang], bold=True))
        out.append(text(titles, y + 22, 15, soft, gain) if phone else text(gains, y - 2, 17, soft, gain))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def outputs():
    result = {ROOT / "index.html": search_page()}
    for lang, suffix in (("en", ""), ("zh-CN", ".zh-CN")):
        for phone in (False, True):
            for dark in (False, True):
                name = "start{}{}{}.svg".format(suffix, ".phone" * phone, ".dark" * dark)
                result[ROOT / "docs" / name] = picture(lang, phone, dark)
        for chapter in CHAPTERS:
            result[BOOK / lang / chapter["file"]] = page(chapter, lang)
    return result
