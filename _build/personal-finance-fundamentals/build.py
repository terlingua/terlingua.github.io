#!/usr/bin/env python3
"""Emit content/books/personal-finance-fundamentals section files from src/ (format in common.py).

Options are placed by the answer-position rule: for question k (1-based) in section s (1-based, whole book)
with n options, the first correct option sits at index (k + s) mod n and further correct options at the next
indexes, wrapping modulo n. Wrong options keep their authored order in the remaining slots. Every YAML string
is double-quoted through JSON escaping, and explanations are literal block scalars."""
import json
import sys

from common import OUT, parse, section_sources


def q(s):
    return json.dumps(s, ensure_ascii=False)


def place(correct, distractors, k, s):
    n = len(correct) + len(distractors)
    first = (k + s) % n
    slots = [None] * n
    for j, text in enumerate(correct):
        slots[(first + j) % n] = (text, True)
    rest = iter(distractors)
    return [slot if slot else (next(rest), False) for slot in slots]


def render(sec, s):
    lines = ["---", f"title: {q(sec['title'])}", "questions:"]
    for k, x in enumerate(sec["questions"], start=1):
        lines += [f"  - id: {q(x['id'])}", f"    type: {q(x['type'])}", f"    prompt: {q(x['prompt'])}",
                  "    explanation: |-"]
        lines += [("      " + l) if l.strip() else "" for l in x["explanation"].split("\n")]
        lines.append("    options:")
        for text, correct in place(x["correct"], x["distractors"], k, s):
            lines.append(f"      - text: {q(text)}")
            if correct:
                lines.append("        correct: true")
    return "\n".join(lines + ["---"]) + "\n\n" + sec["body"].strip() + "\n"


def main():
    n = 0
    for s, src in enumerate(section_sources(), start=1):
        out = OUT / src.parent.name / src.name
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(parse(src), s), encoding="utf-8")
        n += 1
    print(f"built {n} section file(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
