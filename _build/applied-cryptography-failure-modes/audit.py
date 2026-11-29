#!/usr/bin/env python3
"""Structural question audit: every distractor should be rebutted by name in the explanation
(a quoted fragment that matches the start of the distractor, or the whole distractor), and absolute words
in options are listed for manual review."""
import pathlib, re, yaml
SRC = pathlib.Path(__file__).resolve().parent / "src"
ABS = re.compile(r"\b(always|never|all|every|none|guarantees?|impossible|secure)\b", re.I)
flags, absolutes, total = [], [], 0
for f in sorted(SRC.glob("*/*.md")):
    raw = f.read_text()
    meta = yaml.safe_load(raw[3:raw.index("\n---", 3)])
    for q in meta["questions"]:
        total += 1
        quotes = re.findall(r"\"([^\"]+)\"", q["explanation"])
        norm = lambda s: re.sub(r"[`*]", "", s).strip().rstrip(".").lower()
        words = lambda s: set(w for w in re.findall(r"[a-z0-9^'.=_-]+", s) if len(w) > 2 or w.isdigit())
        for d in q["distractors"]:
            nd = norm(d)
            def covers(x):
                nx = norm(x)
                if nx == nd or nd.startswith(nx[:40]) or (len(nx) >= 3 and nx in nd):
                    return True
                wx = words(nx)
                return len(wx) >= 2 and len(wx & words(nd)) / len(wx) >= 0.6
            if not any(covers(x) for x in quotes):
                flags.append(f"{f.parent.name[:2]}/{f.name[:28]} {q['id']}: no quoted rebuttal for: {d}")
        for c in q["correct"]:
            for m in ABS.findall(c):
                absolutes.append(f"{f.parent.name[:2]}/{f.name[:28]} {q['id']}: correct option uses '{m}': {c}")
for x in flags: print("FLAG:", x)
for x in absolutes: print("ABS:", x)
print(f"audited {total} questions; {len(flags)} rebuttal flags; {len(absolutes)} absolute words in correct options")
