#!/usr/bin/env python3
"""List questions whose correct option is strictly the longest (by characters), using the built output."""
import pathlib, sys, yaml
BOOK = pathlib.Path(__file__).resolve().parents[2] / "content/books/cpu-memory-and-os"
tot = flagged = 0
for ch in sorted(p for p in BOOK.iterdir() if p.is_dir()):
    for f in sorted(ch.glob("*.md")):
        raw = f.read_text(); meta = yaml.safe_load(raw[3:raw.index("\n---", 3)])
        n = 0
        for q in meta["questions"]:
            tot += 1
            L = [len(o["text"]) for o in q["options"]]
            c = max(len(o["text"]) for o in q["options"] if o.get("correct"))
            d = max(len(o["text"]) for o in q["options"] if not o.get("correct"))
            if c > d:
                flagged += 1; n += 1
                if "-v" in sys.argv:
                    print(f"{ch.name[:2]}/{f.name[:2]} {q['id']}: correct {c} vs best distractor {d}")
        if "-s" in sys.argv: print(f"{ch.name[:2]}/{f.name}: {n}")
print(f"correct strictly longest: {flagged}/{tot} = {flagged/tot:.0%}")
