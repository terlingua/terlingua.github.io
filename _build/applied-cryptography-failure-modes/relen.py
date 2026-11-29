#!/usr/bin/env python3
"""Apply option-text replacements (old -> new) to a source file; every old string must exist exactly once."""
import pathlib, sys, json
SRC = pathlib.Path(__file__).resolve().parent / "src"
def apply(pattern, pairs):
    files = [f for f in SRC.glob("*/*.md") if pattern in str(f)]
    assert len(files) == 1, (pattern, files)
    f = files[0]; t = f.read_text()
    for a, b in pairs:
        qa = json.dumps(a, ensure_ascii=False)
        n = t.count(qa)
        assert n == 1, (f.name, a, n)
        t = t.replace(qa, json.dumps(b, ensure_ascii=False))
    f.write_text(t)
if __name__ == "__main__":
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text())
    for pattern, pairs in spec.items():
        apply(pattern, pairs)
    print("ok")
