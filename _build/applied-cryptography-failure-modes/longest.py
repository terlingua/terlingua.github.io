#!/usr/bin/env python3
"""List questions whose correct option is strictly the longest, per source file."""
import pathlib, sys, yaml
SRC = pathlib.Path(__file__).resolve().parent / "src"
for f in sorted(SRC.glob("*/*.md")):
    if len(sys.argv) > 1 and not any(a in str(f) for a in sys.argv[1:]):
        continue
    raw = f.read_text()
    meta = yaml.safe_load(raw[3:raw.index("\n---", 3)])
    for q in meta["questions"]:
        c = max(len(x) for x in q["correct"]); d = max(len(x) for x in q["distractors"])
        if c > d:
            print(f"{f.parent.name[:2]}/{f.name[:30]} {q['id']}: correct {c} > distractors {d}")
            for x in q["correct"]: print("   C", len(x), x)
            for x in q["distractors"]: print("   D", len(x), x)
