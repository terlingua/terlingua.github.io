#!/usr/bin/env python3
"""Emit content/books/cpu-memory-and-os section files from _build sources.

Per question: id, type, prompt, explanation, correct (list), distractors (list), optional spare (str) and
spare_why (str), checks (list, used by check_math.py). Options are placed by the answer-position rule:
first correct option at index (k + s) mod n, further correct options at the next indexes (mod n).
For each section, the subset of spares to include is chosen so that no position holds more than 40% of
the section's correct answers (fewest spares first)."""
import itertools
import json
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
BUILD = ROOT / "_build" / "cpu-memory-and-os"
SRC = BUILD / "src"
OUT = ROOT / "content" / "books" / "cpu-memory-and-os"


def split_front_matter(raw):
    end = raw.index("\n---", 3)
    return raw[3:end].strip(), raw[end + 4:].lstrip("\r\n")


def q(s):
    return json.dumps(s, ensure_ascii=False)


def section_sources():
    return [f for ch in sorted(p for p in SRC.iterdir() if p.is_dir()) for f in sorted(ch.glob("*.md"))]


def place(correct, distractors, k, s):
    n = len(correct) + len(distractors)
    first = (k + s) % n
    slots = [None] * n
    for j, text in enumerate(correct):
        slots[(first + j) % n] = (text, True)
    it = iter(distractors)
    for i in range(n):
        if slots[i] is None:
            slots[i] = (next(it), False)
    return slots


def positions(questions, use, s):
    counts = {}
    for k, (qq, u) in enumerate(zip(questions, use), start=1):
        n = len(qq["correct"]) + len(qq["distractors"]) + (1 if u else 0)
        first = (k + s) % n
        for j in range(len(qq["correct"])):
            p = (first + j) % n
            counts[p] = counts.get(p, 0) + 1
    return counts


def choose_spares(questions, s):
    idx = [i for i, qq in enumerate(questions) if qq.get("spare")]
    forced = [i for i, qq in enumerate(questions) if qq["type"] == "single" and len(qq["distractors"]) < 3]
    best = None
    for r in range(len(idx) + 1):
        for combo in itertools.combinations(idx, r):
            use = [i in combo for i in range(len(questions))]
            if any(i in forced and not use[i] for i in forced):
                continue
            c = positions(questions, use, s)
            total = sum(c.values())
            share = max(c.values()) / total
            if share <= 0.40:
                return use
            if best is None or share < best[0]:
                best = (share, use)
    return best[1]


def render(meta, body, s):
    qs = meta["questions"]
    use = choose_spares(qs, s)
    lines = ["---", f"title: {q(meta['title'])}", "questions:"]
    for k, (question, u) in enumerate(zip(qs, use), start=1):
        distractors = list(question["distractors"]) + ([question["spare"]] if u else [])
        explanation = question["explanation"].strip("\n")
        if u:
            explanation += "\n\n" + question["spare_why"].strip("\n")
        lines.append(f"  - id: {q(question['id'])}")
        lines.append(f"    type: {q(question['type'])}")
        lines.append(f"    prompt: {q(question['prompt'].strip())}")
        lines.append("    explanation: |-")
        for line in explanation.split("\n"):
            lines.append(("      " + line) if line.strip() else "")
        lines.append("    options:")
        for text, correct in place(question["correct"], distractors, k, s):
            lines.append(f"      - text: {q(text)}")
            if correct:
                lines.append("        correct: true")
    lines.append("---")
    return "\n".join(lines) + "\n" + body.rstrip() + "\n"


def main():
    only = set(sys.argv[1:])
    written = 0
    for s, src in enumerate(section_sources(), start=1):
        if only and src.stem not in only and str(s) not in only:
            continue
        fm, body = split_front_matter(src.read_text(encoding="utf-8"))
        meta = yaml.safe_load(fm)
        out = OUT / src.parent.name / src.name
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(meta, body, s), encoding="utf-8")
        written += 1
    print(f"built {written} section file(s)")


if __name__ == "__main__":
    main()
