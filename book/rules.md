# How entries are rated

[All chapters](../README.md)&emsp;[简体中文](rules.zh-CN.md)

Each entry says what it costs, what it brings and how solid the evidence is. The sums are done in [`tools/guide.py`](../tools/guide.py); this page describes the same rules.

## Cost

Three things, added up:

| | 0 points | 1 point | 2 points |
| --- | --- | --- | --- |
| Time | up to 5 minutes | up to 10 minutes | longer |
| Repetition | once | another look after a while | each time it comes up |
| Bother | none | a little | noticeable |

Time and repetition come from the data the daily skill uses. Bother is an editor's call, and wherever it isn't 0, the entry's cost says what the bother is.

## Benefit

- **Large:** directly stops the loss of money, a main account or files you can't get back.
- **Medium:** closes one way in out of several, or makes the loss smaller.
- **Small:** a rare case, or mostly preparation for another entry.

The size is an editor's call by these three lines. It hasn't been measured.

## Value

| Tier | Condition |
| --- | --- |
| Exceptional | large benefit, cost of 1 point at most |
| High | large benefit at 2 or 3 points, or medium benefit at 1 point at most |
| Moderate | everything else. Worth doing after the first two |

Chapters are sorted this way. With equal points, the better evidence comes first, and an entry that builds on another comes after it. Chapter 9 follows the order of preparation and has no tiers.

## Evidence

| Grade | Meaning |
| --- | --- |
| A | A figure from large-scale data, a controlled experiment, a meta-analysis or official statistics that measures how often the thing happens, or how well the action works |
| B | A standards body, a public agency or the maker recommends it; or there is a figure, but it only gives overall losses or reports, has a small sample or comes from a similar case |
| C | Ordinary good practice. We found no source of its own |

Entries that protect different things are never converted into each other. No single scale fits both a stolen payment and a private photo.

## Advice you can drop

In chapter 10 the grade says how solid the rebuttal is. A claim only gets in if there is a source to point to.

## Making changes

- What to do, when it counts as done, and the original sources: [`actions.json`](../skills/everyday-aisafety-advisor/references/actions.json), which the daily skill uses too.
- Benefit, notes, bother, grade, added sources and chapter 10: [`guide.json`](guide.json).
- Copy figures from the source and say who measured what, and when. If you extend a result to another case, say so in the notes.
- Then run `python tools/build.py` and `python -m unittest discover -s tests`.

The added sources were last opened on 31 December 2026. Nobody has yet read every paper in full by hand, so open the original before you cite it.
