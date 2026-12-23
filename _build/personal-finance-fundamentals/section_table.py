#!/usr/bin/env python3
"""Print the per-section table used in REPORT.md."""
from common import parse, section_sources

print("| s | File | Questions | Multiple | Dated | Correct strictly longest (single) |\n|---|---|---|---|---|---|")
for s, f in enumerate(section_sources(), start=1):
    qs = parse(f)["questions"]
    singles = [q for q in qs if q["type"] == "single"]
    longest = sum(len(q["correct"][0]) > max(map(len, q["distractors"])) for q in singles)
    print(f"| {s} | {f.parent.name[:2]}/{f.name} | {len(qs)} | {len(qs) - len(singles)} | {sum(q['dated'] for q in qs)} | {longest} of {len(singles)} |")
