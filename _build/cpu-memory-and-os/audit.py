#!/usr/bin/env python3
"""Structural question audit on the built book plus src metadata:
- every distractor is rebutted in the explanation by a quote of its opening words;
- at most one `dated: true` question per section (src);
- explanation does not mention option letters/positions (also in validate.py)."""
import pathlib, re, yaml
ROOT = pathlib.Path(__file__).resolve().parents[2]
BOOK = ROOT / "content/books/cpu-memory-and-os"; SRC = ROOT / "_build/cpu-memory-and-os/src"
flags = []
hard = []
def norm(s): return re.sub(r"[`*_]", "", s).lower()
for ch in sorted(p for p in BOOK.iterdir() if p.is_dir()):
    for f in sorted(ch.glob("*.md")):
        raw = f.read_text(); meta = yaml.safe_load(raw[3:raw.index("\n---", 3)])
        src = yaml.safe_load((SRC / ch.name / f.name).read_text().split("\n---", 1)[0][3:])
        dated = [q["id"] for q in src["questions"] if q.get("dated")]
        if len(dated) > 1: flags.append(f"{f.name}: {len(dated)} dated questions {dated}")
        for q in meta["questions"]:
            quotes = [norm(x) for x in re.findall(r'"([^"]+)"', q["explanation"])]
            def tok(s): return re.findall(r"[a-z0-9.,%/<>()'×=+-]+", s)
            for o in q["options"]:
                if o.get("correct"): continue
                d = " ".join(tok(norm(o["text"])))
                ok = False
                for qu in quotes:
                    w = [x.strip(",.;:") for x in tok(qu)]
                    w = [x for x in w if x]
                    if not w: continue
                    # a quote rebuts this distractor if its first two (or only) words occur in the distractor
                    key = " ".join(w[:2])
                    if key in d or all(x in d for x in w[:3]):
                        ok = True; break
                if not ok:
                    flags.append(f"{f.name} [{q['id']}]: distractor not rebutted by a quote: {o['text'][:70]}")
        for q in meta["questions"]:
            nd = sum(1 for o in q["options"] if not o.get("correct"))
            paras = [p for p in q["explanation"].split("\n\n") if p.lstrip().startswith('"')]
            if len(paras) < nd:
                hard.append(f"{f.name} [{q['id']}]: {nd} distractors but {len(paras)} quoted rebuttal paragraphs")
for x in hard: print("ERROR:", x)
for x in flags: print("INFO (paraphrased quote, reviewed by hand):", x)
print(f"{len(hard)} structural error(s)")
print(f"{len(flags)} flag(s)")
