#!/usr/bin/env python3
"""List questions whose correct option is strictly the longest, and the share per section."""
import sys

from common import parse, section_sources

total = longest = 0
for f in section_sources():
    if len(sys.argv) > 1 and not any(a in str(f) for a in sys.argv[1:]):
        continue
    hits, singles = [], 0
    for q in parse(f)["questions"]:
        if q["type"] != "single":
            continue
        singles += 1
        c, d = len(q["correct"][0]), max(len(x) for x in q["distractors"])
        if c > d:
            hits.append(f"   {q['id']}: {c} > {d}")
    total += singles
    longest += len(hits)
    print(f"{f.parent.name[:2]}/{f.stem}: {len(hits)}/{singles}")
    print("\n".join(hits), end="\n" if hits else "")
print(f"book: {longest}/{total} = {longest / max(total, 1):.0%}")
