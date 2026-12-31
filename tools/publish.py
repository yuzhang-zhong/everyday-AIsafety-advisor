#!/usr/bin/env python3
"""The search page online. index.html is the only original; the website holds a copy of it.

    python tools/publish.py ../yuzhang-zhong.github.io   put the current page into a clone of the website
    python tools/publish.py                              compare the page online with this one

After a change to the guide, put the page into the website first and merge there, then merge here.
"""

from pathlib import Path
import sys
import time
import urllib.parse
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guide  # noqa: E402

PAGE = (guide.ROOT / "index.html").read_bytes()


def put(clone):
    if not (Path(clone) / "_config.yml").is_file():
        sys.exit("{} is not a clone of the website".format(clone))
    target = Path(clone) / urllib.parse.urlsplit(guide.PAGES).path.strip("/") / "index.html"
    target.parent.mkdir(exist_ok=True)
    target.write_bytes(PAGE)
    print("wrote", target)


def compare():
    # The time in the address asks for the page itself and not for a stored copy.
    with urllib.request.urlopen("{}?at={}".format(guide.PAGES, int(time.time())), timeout=30) as response:
        if response.read() != PAGE:
            sys.exit("{} differs from index.html. Run tools/publish.py with a clone of the website and merge there.".format(guide.PAGES))
    print(guide.PAGES, "is up to date")


if __name__ == "__main__":
    put(sys.argv[1]) if len(sys.argv) > 1 else compare()
