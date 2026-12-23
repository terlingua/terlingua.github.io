#!/usr/bin/env python3
"""Scan the JSON that the real ContentProcessor wrote for this book for unintended Markdown effects.

Usage: python3 check_html.py <output-dir>/book-data/personal-finance-fundamentals"""
import json
import pathlib
import re
import sys

BAD = {"math": r'class="math"', "sub": r"<sub>", "sup": r"<sup>", "mark": r"<mark>", "ins": r"<ins>", "del": r"<del>",
       "cite": r"<cite>", "figure": r"<figure>", "footnote": r'class="footnote', "abbr": r"<abbr", "input": r"<input",
       "stray pipe": r"<p>\|", "stray fence": r"```", "stray emphasis": r"\*\*"}
OPTION_BAD = r"<(?:ol|ul|p|h\d|blockquote|pre|table)\b"


def main():
    root = pathlib.Path(sys.argv[1])
    problems = docs = questions = tables = 0
    for f in sorted(root.rglob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if "questions" not in d or "html" not in d:
            continue
        docs += 1
        tables += d["html"].count("<table")
        parts = [("body", d["html"])]
        for q in d["questions"]:
            questions += 1
            parts += [(q["id"] + " prompt", q["promptHtml"]), (q["id"] + " explanation", q["explanationHtml"])]
            for o in q["options"]:
                parts.append((q["id"] + " option", o["textHtml"]))
                if re.search(OPTION_BAD, o["textHtml"]):
                    problems += 1
                    print(f"{f.name} {q['id']}: block markup in option: {o['textHtml'][:80]}")
        for where, html in parts:
            clean = re.sub(r"<pre>.*?</pre>|<code[^>]*>.*?</code>", "", html, flags=re.S)
            for name, rx in BAD.items():
                m = re.search(rx, clean)
                if m:
                    problems += 1
                    print(f"{f.name} {where}: {name}: ...{clean[max(0, m.start() - 40):m.end() + 60]!r}")
    print(f"compiled HTML: {docs} sections, {questions} questions, {tables} tables, {problems} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
