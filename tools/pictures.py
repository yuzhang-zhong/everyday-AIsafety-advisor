"""Draws the pictures in docs/. Run build.py to write them.

Words, numbers and marks come from WORDS and from actions.json. Letters are
drawn as outlines from lettering.json, so they look the same on every device.
"""

from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
LETTERING = Path(__file__).resolve().parent / "lettering.json"
CATALOG = json.loads((ROOT / "skills" / "everyday-aisafety-advisor" / "references" / "actions.json").read_text(encoding="utf-8"))

YELLOW, INK, WHITE = "#FFCE2E", "#17162B", "#FFFFFF"
BLUE, RED, GREEN, ORANGE, TEAL, NIGHT = "#2F5BFF", "#DB2B39", "#0A7A4B", "#FF7A2F", "#13B8A6", "#2B2A55"

WORDS = {
    "en": {
        "question": ("What can", "your agent do", "without asking?"),
        "answer": ("Find out on day 2.", "One small safety action a day,", "100 in all."),
        "cards": ("Run commands", "Send messages", "Buy things"),
        "asks": "Asks first", "free": "Doesn't ask", "reply": "Ask me first.",
        "days": "All 100 days",
        "who": {"agent": "your agent can check it", "together": "you do it together", "you": "only you can do it"},
        "again": "comes back for a check-up",
        "days_alt": "The 100 actions as ten rows of ten numbered tiles, one row for each area. Color shows whether your agent can check it, you do it together or only you can do it. A dot marks the ones that come back for a check-up.",
        "hero_alt": "A magpie with your key in its beak stands on three cards: run commands, send messages, buy things. Two of them say \u201cDoesn't ask\u201d until you answer \u201cAsk me first.\u201d",
    },
    "zh-CN": {
        "question": ("你的 Agent", "有哪些事", "不问你就做？"),
        "answer": ("第 2 天就能查清楚。", "每天一件安全小事，", "一共 100 件。"),
        "cards": ("运行命令", "发消息", "买东西"),
        "asks": "先问你", "free": "不会问", "reply": "先问我。",
        "days": "一百天，都在这里",
        "who": {"agent": "Agent 可以替你查", "together": "你和 Agent 一起做", "you": "只有你能做"},
        "again": "过一阵会回来复查",
        "days_alt": "100 条行动排成十行，每行一个主题、十个带数字的方块。颜色表示 Agent 可以替你查、一起做，还是只有你能做；带圆点的过一阵会回来复查。",
        "hero_alt": "一只喜鹊叼着你的钥匙，站在三张卡片上：运行命令、发消息、买东西。其中两张写着「不会问」，等你说「先问我」才改过来。",
    },
}


# Lettering

def texts():
    """Every piece of text the pictures can contain, for lettering.py."""
    found = ["0123456789"]
    for lang, words in WORDS.items():
        for key, value in words.items():
            if not key.endswith("_alt"):
                found += [value] if isinstance(value, str) else value.values() if isinstance(value, dict) else value
        found += [area["title"][lang] for area in CATALOG["areas"]]
    return found


def faces():
    if not hasattr(faces, "loaded"):
        faces.loaded = json.loads(LETTERING.read_text(encoding="utf-8"))
    return faces.loaded["latin"], faces.loaded["chinese"]


def layout(text):
    """Where each character starts and where the text ends, for a font size of 1000."""
    starts, x, before = [], 0, ""
    for char in text:
        face = next((face for face in faces() if char in face["glyphs"]), None)
        if face is None:
            raise SystemExit("lettering.json has no {!r}: see tools/lettering.py".format(char))
        x += face["kerning"].get(before + char, 0)
        starts.append(x)
        x, before = x + face["glyphs"][char][0], char
    return starts, x


def width(text, size):
    return layout(text)[1] * size / 1000


def write(x, y, text, size, fill, anchor="start"):
    starts, total = layout(text)
    x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * total * size / 1000
    letters = "".join('<use href="#u{:x}" x="{}"/>'.format(ord(char), start) for char, start in zip(text, starts) if char != " ")
    return '<g fill="{}" transform="translate({:.1f} {:.1f}) scale({:.4g})">{}</g>'.format(fill, x, y, size / 1000, letters)


def outlines(drawing):
    """The shapes of the letters a drawing uses, each one once."""
    used = sorted({int(code, 16) for code in re.findall(r'href="#u([0-9a-f]+)"', drawing)})
    shapes = {ord(char): shape for face in reversed(faces()) for char, (_, shape) in face["glyphs"].items()}
    return "<defs>{}</defs>".format("".join('<path id="u{:x}" d="{}"/>'.format(code, shapes[code]) for code in used))


# Drawing

MAGPIE = """
<path d="M70-64C112-120 186-196 238-214 258-220 268-198 254-182 214-136 160-74 116-34Z" fill="{teal}"/>
<path d="M56-70C92-134 152-222 200-248 220-258 236-238 226-218 200-162 150-84 108-38Z" fill="{blue}"/>
<path d="M44-80C68-140 112-226 150-258 168-272 188-256 182-234 166-172 132-92 98-44Z" fill="{ink}"/>
<path d="M-24-22v20M-24-2l-24 2M-24-2l10 3M26-22v20M26-2l-24 2M26-2l10 3" stroke="{orange}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-104-128C-104-52-60-14 6-14 80-14 122-62 122-128 122-206 70-236 0-236-70-236-104-200-104-128Z" fill="{night}"/>
<path d="M-97-92C-86-40-48-14 6-14 34-14 57-21 76-33 66-86 20-122-36-122-60-122-82-111-97-92Z" fill="{white}"/>
<path d="M30-158C70-176 128-150 126-92 124-56 92-38 62-46 18-56-8-138 30-158Z" fill="{blue}"/>
<path d="M30-158C58-171 98-161 115-130 84-112 38-112 19-128 17-142 20-153 30-158Z" fill="{white}"/>
<path d="M52-96C60-80 72-70 88-64M84-104C90-92 100-84 113-80" stroke="{ink}" stroke-width="7" stroke-linecap="round" fill="none"/>
"""


def magpie():
    parts = MAGPIE.format(ink=INK, white=WHITE, blue=BLUE, orange=ORANGE, teal=TEAL, night=NIGHT)
    head = (
        '<circle cx="-40" cy="-232" r="94" fill="{ink}"/>'
        '<path d="M-26-324c4-22 18-32 34-32-6 8-8 14-6 22 8-6 18-8 28-4-12 6-20 16-24 28Z" fill="{ink}"/>'
        '<g class="key"><circle cx="-128" cy="-150" r="21" fill="none" stroke="{ink}" stroke-width="8"/>'
        '<g transform="translate(-128 -130) rotate(8)"><circle cy="26" r="25" fill="{white}" stroke="{ink}" stroke-width="8"/><circle cy="20" r="6" fill="{ink}"/>'
        '<path d="M-8 50V112H22V98H8V88H18V74H8V50Z" fill="{white}" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/></g></g>'
        '<path d="M-92-204C-84-226-52-230-34-212-52-176-100-150-140-152-128-166-104-180-92-204Z" fill="{orange}"/>'
        '<path d="M-140-152C-108-160-74-178-52-198" stroke="{ink}" stroke-width="6" stroke-linecap="round" fill="none"/>'
        '<g class="eyes"><circle cx="-92" cy="-250" r="31" fill="{white}"/><circle cx="-16" cy="-250" r="37" fill="{white}"/>'
        '<circle cx="-99" cy="-241" r="16" fill="{ink}"/><circle cx="-26" cy="-240" r="19" fill="{ink}"/>'
        '<circle cx="-93" cy="-248" r="5" fill="{white}"/><circle cx="-19" cy="-248" r="6" fill="{white}"/></g>'
    ).format(ink=INK, white=WHITE, orange=ORANGE)
    return '<g class="bird">{}<g class="head">{}</g></g>'.format(parts, head)


ICONS = {
    "commands": '<path d="M-17-13-4 0-17 13M4 14H18" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
    "messages": '<path d="M-20-16H20V11H-2L-12 21V11H-20Z" fill="#fff" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>',
    "buying": '<path d="M-19-6H19L15 20H-15Z" fill="#fff" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><path d="M-9-4V-10A9 9 0 0 1 9-10V-4" fill="none" stroke="#fff" stroke-width="5"/>',
}


def pill(right, y, text, fill, size):
    wide = width(text, size) + size * 1.3
    tall = size * 1.85
    return '<rect x="{:.1f}" y="{:.1f}" width="{:.1f}" height="{:.1f}" rx="{:.1f}" fill="{}"/>'.format(right - wide, y - tall / 2, wide, tall, tall / 2, fill) \
        + write(right - wide / 2, y + size * 0.35, text, size, WHITE, "middle")


def cards(words, x, y, wide):
    """Three things an agent can do. The first asks; the other two start asking once you say so."""
    out, tall, gap = [], 92, 12
    for row, (icon, color) in enumerate(zip(ICONS, (INK, BLUE, ORANGE))):
        top = y + row * (tall + gap)
        middle = top + tall / 2
        out.append('<rect x="{}" y="{}" width="{}" height="{}" rx="20" fill="{}"/>'.format(x, top, wide, tall, WHITE))
        out.append('<rect x="{}" y="{}" width="60" height="60" rx="15" fill="{}"/><g transform="translate({} {})">{}</g>'.format(x + 16, top + 16, color, x + 46, middle, ICONS[icon]))
        out.append(write(x + 94, middle + 10, words["cards"][row], 28, INK))
        asks = pill(x + wide - 18, middle, words["asks"], GREEN, 24)
        if row:
            out.append('<g class="free f{0}">{1}</g><g class="asks a{0}">{2}</g>'.format(row, pill(x + wide - 18, middle, words["free"], RED, 24), asks))
        else:
            out.append(asks)
    return "".join(out)


def bubble(x, y, text, size, points):
    """Your answer. x and y are where the speech bubble's tail ends."""
    wide, tall = width(text, size) + size * 1.7, size * 2.3
    if points == "right":
        left, top, tail = x - 22 - wide, y - tall / 2 + 8, "M{} {}l-40-22v34Z".format(x, y)
    else:
        left, top, tail = x - 60, y - 22 - tall, "M{} {}l-22-40h36Z".format(x, y)
    return '<g class="reply"><path d="{0}" fill="{1}"/><rect x="{2:.1f}" y="{3:.1f}" width="{4:.1f}" height="{5:.1f}" rx="{6}" fill="{1}"/>{7}</g>'.format(
        tail, INK, left, top, wide, tall, size * 0.8, write(left + wide / 2, top + tall / 2 + size * 0.35, text, size, WHITE, "middle"))


# One loop of eleven seconds. Without animation the picture shows the two cards that don't ask.
MOTION = """
@media (prefers-reduced-motion:no-preference){
.reply{animation:reply 11s infinite both}
.free{animation:free 11s infinite both}.asks{animation:asks 11s infinite both}
.f2,.a2{animation-delay:.35s}
.eyes{animation:blink 5.5s infinite;transform-origin:-54px -250px}
.key{animation:swing 2.75s ease-in-out infinite alternate;transform-origin:-128px -168px}
.head{animation:nod 11s infinite;transform-origin:0 -150px}
}
.asks{opacity:0}
@keyframes reply{0%,22%{opacity:0;transform:translateY(14px)}25%,90%{opacity:1;transform:none}94%,100%{opacity:0;transform:none}}
@keyframes free{0%,34%{opacity:1}35%,96%{opacity:0}97%,100%{opacity:1}}
@keyframes asks{0%,34%{opacity:0}35%,96%{opacity:1}97%,100%{opacity:0}}
@keyframes blink{0%,95%,100%{transform:none}97%{transform:scaleY(.08)}}
@keyframes swing{from{transform:rotate(-7deg)}to{transform:rotate(9deg)}}
@keyframes nod{0%,33%,44%,100%{transform:none}37%{transform:rotate(-7deg)}40%{transform:rotate(3deg)}}
"""


def svg(wide, tall, label, body, style=""):
    drawing = "\n".join(body)
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {0} {1}" width="{0}" height="{1}" role="img" aria-label="{2}">{3}{4}\n{5}\n</svg>\n'.format(
        wide, tall, escape(label), "<style>{}</style>".format(style) if style else "", outlines(drawing), drawing)


def days(x, y, wide):
    """A hundred ticks, one for each day, with day 2 marked."""
    out = []
    for day in range(1, 101):
        tall = 28 if day == 2 else 15 if day % 10 == 0 or day == 1 else 8
        out.append('<rect x="{:.1f}" y="{}" width="4" height="{}" rx="2" fill="{}"/>'.format(x + (day - 1) * (wide - 4) / 99, y - tall, tall, RED if day == 2 else INK))
    return "".join(out) + write(x + 18, y - 17, "2", 19, RED) + write(x + wide, y - 21, "100", 19, INK, "end")


def lines(x, y, texts, size, step, fill):
    return "".join(write(x, y + n * step, text, size, fill) for n, text in enumerate(texts))


def hero(lang, phone=False):
    words = WORDS[lang]
    if phone:
        wide, tall, left, column, top = 640, 1104, 48, 544, 50
        x, y, card, stand, bird = 48, 724, 544, 0.67, 0.8
    else:
        wide, tall, left, column, top = 1200, 640, 60, 556, 62
        x, y, card, stand, bird = 640, 262, 508, 0.5, 0.71
    size = min(88, 1000 * column / max(width(text, 1000) for text in words["question"]))
    step = size * {"en": 1.03, "zh-CN": 1.2}[lang]
    first = top + size * 0.8
    answer = first + 2 * step + 74
    return svg(wide, tall, words["hero_alt"], [
        '<rect width="{}" height="{}" rx="28" fill="{}"/>'.format(wide, tall, YELLOW),
        lines(left, first, words["question"], size, step, INK),
        lines(left, answer, words["answer"], 30, 43, INK),
        cards(words, x, y, card),
        '<g transform="translate({:.0f} {}) scale({})">{}</g>'.format(x + card * stand, y - 1, bird, magpie()),
        bubble(x + 60, y - 4, words["reply"], 28, "down") if phone else bubble(x - 6, y + 204, words["reply"], 30, "right"),
        days(left, tall - 28, wide - 2 * left),
    ], MOTION)


def tile(x, y, number, action, size):
    """Shape and color say who does it; the white dot says it comes back."""
    fill, ink, corner = {"agent": (BLUE, WHITE, 0.5), "together": (TEAL, INK, 0.3), "you": (YELLOW, INK, 0.12)}[action["who"]]
    out = '<rect x="{}" y="{}" width="{}" height="{}" rx="{:.1f}" fill="{}"/>'.format(x, y, size, size, size * corner, fill)
    if number:
        out += write(x + size / 2, y + size * 0.62, str(number), size * 0.38, ink, "middle")
    if "review_days" in action:
        out += '<circle cx="{0}" cy="{1}" r="7" fill="{2}" stroke="{3}" stroke-width="3"/>'.format(x + size - 4, y + 4, WHITE, INK)
    return out


def hundred_days(lang, phone=False):
    """One row for each area, one tile for each action."""
    words = WORDS[lang]
    if phone:
        wide, left, top, row, size, gap, across, drop = 640, 48, 150, 114, 47, 8, 48, 16
    else:
        wide, left, top, row, size, gap, across, drop = 1200, 60, 148, 62, 48, 10, 570, -31
    out, number = [], 0
    for n, area in enumerate(CATALOG["areas"]):
        y = top + n * row
        out.append(write(left, y, area["title"][lang], 27, WHITE))
        for column, action in enumerate(area["actions"]):
            number += 1
            out.append(tile(across + column * (size + gap), y + drop, number, action, size))
    x, y, small = left, top + 10 * row + 2, 22 if phone else 20
    for who, again in (("agent", False), ("together", False), ("you", False), ("you", True)):
        text = words["again"] if again else words["who"][who]
        across = 40 + width(text, small)
        if x + across > wide - left:
            x, y = left, y + 44
        if again:
            out.append('<circle cx="{}" cy="{}" r="7" fill="{}"/>'.format(round(x) + 14, y, WHITE))
        else:
            out.append(tile(round(x), y - 14, None, {"who": who}, 28))
        out.append(write(x + 40, y + 7, text, small, WHITE))
        x += across + 22
    tall = y + 50
    return svg(wide, tall, words["days_alt"], [
        '<rect width="{}" height="{}" rx="28" fill="{}"/>'.format(wide, tall, INK),
        write(left, 84, words["days"], 44, YELLOW)] + out)


def outputs():
    """File name and content of every picture. The phone versions are for narrow screens."""
    return {
        name + ending + shape + ".svg": draw(lang, bool(shape))
        for name, draw in (("hero", hero), ("hundred-days", hundred_days))
        for lang, ending in (("en", ""), ("zh-CN", ".zh-CN"))
        for shape in ("", ".phone")
    }
