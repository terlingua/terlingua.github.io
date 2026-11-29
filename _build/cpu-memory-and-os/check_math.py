#!/usr/bin/env python3
"""Recompute every number used in the book.

1. Each source file under src/ carries `body_checks:` (prose and worked example) and per-question `checks:`,
   Python statements (usually asserts) run with math and the helpers below.
2. Struct-layout claims are compiled with gcc and checked with sizeof/offsetof (see layouts.c, generated).
Failing checks are reported with their location."""
import math
import pathlib
import subprocess
import sys
import tempfile

import yaml

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "src"


def align_up(x, a):
    return (x + a - 1) // a * a


def layout(fields, pack=None):
    """fields: list of (name, size, align). Returns (offsets dict, size) under natural alignment."""
    off, offsets, max_a = 0, {}, 1
    for name, size, al in fields:
        a = min(al, pack) if pack else al
        off = align_up(off, a)
        offsets[name] = off
        off += size
        max_a = max(max_a, a)
    return offsets, align_up(off, max_a)


def lines_touched(start, length, line=64):
    return (start + length - 1) // line - start // line + 1


def set_index(addr, line=64, sets=64):
    return (addr // line) % sets


def close(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def run_checks():
    files = [f for ch in sorted(p for p in SRC.iterdir() if p.is_dir()) for f in sorted(ch.glob("*.md"))]
    total, failures = 0, []
    for f in files:
        raw = f.read_text(encoding="utf-8")
        meta = yaml.safe_load(raw[3:raw.index("\n---", 3)])
        blocks = [("body", c) for c in meta.get("body_checks") or []]
        for q in meta.get("questions") or []:
            blocks += [(q["id"], c) for c in q.get("checks") or []]
        for loc, code in blocks:
            total += 1
            ns = dict(math=math, align_up=align_up, layout=layout, lines_touched=lines_touched,
                      set_index=set_index, close=close)
            try:
                exec(code, ns)
            except Exception as ex:  # noqa: BLE001
                failures.append(f"{f.parent.name}/{f.name} [{loc}]: {type(ex).__name__}: {ex} :: {code}")
    return total, failures, len(files)


C_LAYOUTS = HERE / "layouts.c"


def run_c_layouts():
    if not C_LAYOUTS.exists():
        return 0, []
    with tempfile.TemporaryDirectory() as d:
        exe = pathlib.Path(d) / "layouts"
        r = subprocess.run(["gcc", "-std=c11", "-O0", "-Wall", "-o", str(exe), str(C_LAYOUTS)], capture_output=True, text=True)
        if r.returncode != 0:
            return 1, [f"layouts.c failed to compile: {r.stderr}"]
        r = subprocess.run([str(exe)], capture_output=True, text=True)
        out = r.stdout.strip().splitlines()
        fails = [l for l in out if l.startswith("FAIL")]
        oks = [l for l in out if l.startswith("OK")]
        return len(oks) + len(fails), fails


def main():
    total, failures, nfiles = run_checks()
    ctotal, cfails = run_c_layouts()
    for f in failures + cfails:
        print("FAIL:", f)
    print(f"python checks: {total} run, {len(failures)} failed, {nfiles} source files")
    print(f"C layout checks (gcc, x86-64 SysV ABI): {ctotal} run, {len(cfails)} failed")
    return 1 if failures or cfails else 0


if __name__ == "__main__":
    sys.exit(main())
