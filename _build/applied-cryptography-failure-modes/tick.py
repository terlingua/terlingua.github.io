#!/usr/bin/env python3
import pathlib, sys
p = pathlib.Path(__file__).resolve().parent / "progress.md"
t = p.read_text()
for key in sys.argv[1:]:
    t = "\n".join(l.replace("- [ ]", "- [x]", 1) if key in l else l for l in t.split("\n"))
p.write_text(t)
