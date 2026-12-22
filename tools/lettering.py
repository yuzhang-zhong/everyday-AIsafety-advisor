#!/usr/bin/env python3
"""Refreshes lettering.json, the letter shapes the pictures are written with.

GitHub shows a picture with whatever fonts the reader's device has, so the
pictures carry their letters as outlines instead. Only needed when a picture
gets a character that lettering.json lacks; build.py says so when that happens.

    python -m pip install fonttools brotli uharfbuzz
    python tools/lettering.py FOLDER

FOLDER holds the files named in FACES, from the npm packages
@fontsource/bricolage-grotesque and @fontsource/noto-sans-sc (both SIL OFL 1.1).
"""

import io
import json
from pathlib import Path
import sys

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

import pictures

FACES = {
    "latin": "bricolage-grotesque-latin-800-normal.woff2",
    "chinese": "noto-sans-sc-chinese-simplified-900-normal.woff2",
}


def outlines(path, texts):
    font = TTFont(path)
    font.flavor = None
    plain = io.BytesIO()
    font.save(plain)
    shaper = hb.Font(hb.Face(plain.getvalue()))
    scale = 1000 / font["head"].unitsPerEm
    names, shapes = font.getBestCmap(), font.getGlyphSet()

    def width(text):
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(shaper, buffer, {"liga": False, "clig": False})
        return sum(p.x_advance for p in buffer.glyph_positions) * scale

    glyphs = {}
    for char in sorted({c for text in texts for c in text}):
        if ord(char) in names:
            pen = SVGPathPen(shapes, ntos=lambda value: str(round(value)))
            shapes[names[ord(char)]].draw(TransformPen(pen, (scale, 0, 0, -scale, 0, 0)))
            glyphs[char] = [round(width(char)), pen.getCommands()]
    pairs = {text[i:i + 2] for text in texts for i in range(len(text) - 1)}
    kerning = {pair: round(width(pair) - width(pair[0]) - width(pair[1]))
               for pair in sorted(pairs) if set(pair) <= set(glyphs)}
    return {"glyphs": glyphs, "kerning": {pair: value for pair, value in kerning.items() if value}}


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    texts = pictures.texts()
    faces = {face: outlines(folder / name, texts) for face, name in FACES.items()}
    lines = ",\n".join("{}: {}".format(json.dumps(face), json.dumps(data, ensure_ascii=False, separators=(",", ":"))) for face, data in faces.items())
    pictures.LETTERING.write_text("{\n" + lines + "\n}\n", encoding="utf-8", newline="\n")
    print("wrote", pictures.LETTERING.name, {face: len(data["glyphs"]) for face, data in faces.items()})
