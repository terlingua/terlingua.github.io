#!/usr/bin/env python3
"""Rewrite progress.md: a file is ticked once it exists on disk (sections: source and emitted file both exist)."""
import re

from common import BUILD, OUT, SRC

plan = (BUILD / "plan.md").read_text(encoding="utf-8")
rows, chapter, done, total = [], None, 0, 0


def row(ok, text):
    global done, total
    total += 1
    done += bool(ok)
    rows.append(f"- [{'x' if ok else ' '}] {text}")


row((OUT / "book.yml").exists(), "book.yml")
for line in plan.split("\n"):
    m = re.match(r"^## (\d\d-\S+)$", line)
    if m:
        chapter = m.group(1)
        rows.append(f"\n## {chapter}\n")
        row((OUT / chapter / "chapter.yml").exists(), "chapter.yml")
    m = re.match(r"^- s(\d+) `(\S+)`", line)
    if m:
        name = m.group(2) + ".md"
        row((SRC / chapter / name).exists() and (OUT / chapter / name).exists(), f"s{m.group(1)} {name}")
rows.append("\n## Build folder\n")
for name in ["plan.md", "NOTES.md", "common.py", "build.py", "validate.py", "check_math.py", "run_snippets.py",
             "check_html.py", "audit.py", "longest.py", "REPORT.md"]:
    row((BUILD / name).exists(), name)
readme = (BUILD.parents[1] / "README.md").read_text(encoding="utf-8")
row("`personal-finance-fundamentals`" in readme, "README.md Library row")
(BUILD / "progress.md").write_text(f"# PROGRESS — personal-finance-fundamentals\n\n{done} of {total} files done.\n\n" + "\n".join(rows) + "\n", encoding="utf-8")
print(f"{done}/{total}")
