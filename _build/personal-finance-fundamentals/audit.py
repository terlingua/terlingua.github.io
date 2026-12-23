#!/usr/bin/env python3
"""Structural question audit on src/: every wrong option must be named (quoted) in the explanation, correct options of
single-answer questions must not be quoted as if they were distractors, multiple-answer explanations need
Correct:/Wrong: parts, and absolute words in options are listed for reading by hand."""
import re

from common import parse, section_sources

ABS = re.compile(r"\b(always|never|all|every|none|guaranteed?|guarantees|impossible|risk-free|no risk|only|cannot)\b", re.I)


def norm(s):
    s = re.sub(r"\s+", " ", re.sub(r"[`*\\]", "", s)).strip().rstrip(".").lower()
    return s.removeprefix("about ")


def main():
    flags, absolutes, total, ids = [], [], 0, {}
    for f in section_sources():
        rel = f"{f.parent.name[:2]}/{f.stem}"
        for q in parse(f)["questions"]:
            total += 1
            ids.setdefault(q["id"], []).append(rel)
            quotes = [norm(x) for x in re.findall(r'"([^"]+)"', q["explanation"])]

            def named(o):
                n = norm(o)
                return any(x == n or (len(x) >= 12 and n.startswith(x)) for x in quotes)
            for d in q["distractors"]:
                if not named(d):
                    flags.append(f"{rel} {q['id']}: wrong option not named: {d}")
            if q["type"] == "multiple":
                if "Correct:" not in q["explanation"] or "Wrong:" not in q["explanation"]:
                    flags.append(f"{rel} {q['id']}: needs Correct: and Wrong: parts")
                else:
                    head = q["explanation"].split("Wrong:")[0]
                    for d in q["distractors"]:
                        if f'"{d}' in head:
                            flags.append(f"{rel} {q['id']}: wrong option listed as correct: {d}")
                    for c in q["correct"]:
                        if not any(norm(c).startswith(x) or x == norm(c) for x in [norm(y) for y in re.findall(r'"([^"]+)"', head)]):
                            flags.append(f"{rel} {q['id']}: correct option not explained: {c}")
            for mark, opts in (("+", q["correct"]), ("-", q["distractors"])):
                for o in opts:
                    w = ABS.findall(o)
                    if w:
                        absolutes.append(f"{mark} {rel} {q['id']} [{', '.join(w)}]: {o}")
    for k, v in ids.items():
        if len(v) > 1:
            flags.append(f"question id {k} reused in {v}")
    for x in flags:
        print("FLAG:", x)
    for x in absolutes:
        print("ABS:", x)
    print(f"audited {total} questions; {len(flags)} flag(s); {len(absolutes)} options with absolute words")
    return 1 if flags else 0


if __name__ == "__main__":
    raise SystemExit(main())
