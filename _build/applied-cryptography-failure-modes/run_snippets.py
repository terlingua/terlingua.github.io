#!/usr/bin/env python3
"""Run or syntax-check every code block in the section sources.

Convention in src/*.md bodies: a ```python or ```javascript block that is followed by a line `Output:` and
then a ```bash block is executed, and its stdout must equal that bash block exactly. Other python blocks
are compiled, other javascript blocks are checked with `node --check` (as ES modules). csharp blocks are
counted but cannot be compiled here (no .NET SDK in the sandbox)."""
import pathlib
import re
import subprocess
import sys
import tempfile

SRC = pathlib.Path(__file__).resolve().parent / "src"
FENCE = re.compile(r"^```(\w*)\n(.*?)^```\n", re.MULTILINE | re.DOTALL)


def blocks(body):
    out = []
    for m in FENCE.finditer(body):
        out.append((m.group(1), m.group(2), m.start(), m.end()))
    return out


def run(lang, code, tmp):
    if lang == "python":
        p = tmp / "snippet.py"
        p.write_text(code)
        return subprocess.run([sys.executable, "-I", str(p)], capture_output=True, text=True, timeout=120)
    p = tmp / "snippet.mjs"
    p.write_text(code)
    return subprocess.run(["node", str(p)], capture_output=True, text=True, timeout=120)


def check(lang, code, tmp):
    if lang == "python":
        try:
            compile(code, "<snippet>", "exec")
            return None
        except SyntaxError as ex:
            return str(ex)
    p = tmp / "check.mjs"
    p.write_text(code)
    r = subprocess.run(["node", "--check", str(p)], capture_output=True, text=True)
    return None if r.returncode == 0 else r.stderr.strip()


def main():
    files = [f for ch in sorted(p for p in SRC.iterdir() if p.is_dir()) for f in sorted(ch.glob("*.md"))]
    counts = {"executed": 0, "syntax_checked": 0, "csharp_not_compiled": 0}
    failures = []
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d)
        for f in files:
            raw = f.read_text(encoding="utf-8")
            body = raw[raw.index("\n---", 3) + 4:]
            bl = blocks(body)
            used = set()
            for i, (lang, code, start, end) in enumerate(bl):
                if i in used:
                    continue
                loc = f"{f.parent.name}/{f.name} block {i + 1} ({lang})"
                if lang in ("python", "javascript"):
                    nxt = bl[i + 1] if i + 1 < len(bl) else None
                    between = body[end:nxt[2]] if nxt else ""
                    if nxt and nxt[0] == "bash" and between.strip() == "Output:":
                        used.add(i + 1)
                        r = run(lang, code, tmp)
                        counts["executed"] += 1
                        if r.returncode != 0:
                            failures.append(f"{loc}: exit {r.returncode}: {r.stderr.strip()[-400:]}")
                        elif r.stdout.rstrip() != nxt[1].rstrip():
                            failures.append(f"{loc}: output mismatch\n--- expected\n{nxt[1].rstrip()}\n--- got\n{r.stdout.rstrip()}")
                    else:
                        e = check(lang, code, tmp)
                        counts["syntax_checked"] += 1
                        if e:
                            failures.append(f"{loc}: syntax: {e}")
                elif lang == "csharp":
                    counts["csharp_not_compiled"] += 1
    for x in failures:
        print("FAIL:", x)
    print("snippets:", counts, f"{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
