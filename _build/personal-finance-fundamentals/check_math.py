#!/usr/bin/env python3
"""Recompute every number in the book and report any number that nothing accounts for.

1. Each literal check in src/ ("$1,628.89 = 1000 * 1.05 ** 10") is evaluated and must round to the literal at
   the precision shown. Other check lines are plain Python (definitions and asserts).
2. Coverage: every number with a $, a %, a decimal point, a thousands separator or a multiplication sign that
   appears in a prompt, an option, an explanation or the body must be either verified by a literal check,
   listed as `given` (an input or a sourced fact) or be an input stated in the same question's prompt.
   Numbers inside code fences are covered by run_snippets.py instead."""
import re
import sys

from common import LITERAL, helpers, matches, parse, section_sources

TOKEN = re.compile(r"(?<![\w.,\d])[−-]?\$?\d[\d,]*(?:\.\d+)?%?×?(?![\w\d])")
SPLIT = re.compile(r"^([−-]?\$?\d[\d,]*(?:\.\d+)?(?:%|×|x)?) = (.+)$")
YEAR = re.compile(r"^(18|19|20)\d\d$")


def norm(t):
    return t.replace("−", "-").lstrip("-").rstrip(",.").replace("×", "")


def tokens(text):
    text = re.sub(r"^```.*?^```", " ", text, flags=re.M | re.S)
    text = re.sub(r"\]\([^)]*\)", "] ", text)
    text = re.sub(r"https?://\S+", " ", text)
    out = set()
    for m in TOKEN.finditer(text):
        t = m.group(0).rstrip(",.")
        if YEAR.match(t.lstrip("−-")):
            continue
        if any(c in t for c in "$%.,×"):
            out.add(norm(t))
    return out


def run(lines, ns, verified, given, where, failures):
    n = 0
    for line in lines:
        line = line.strip()
        if line.startswith("given "):
            for g in line[6:].split():
                if not LITERAL.match(g):
                    failures.append(f"{where}: bad given literal {g!r}")
                given.add(norm(g))
            continue
        m = SPLIT.match(line)
        n += 1
        try:
            if m:
                value = eval(m.group(2), ns)
                if not matches(m.group(1), value):
                    failures.append(f"{where}: {m.group(1)} but computed {value!r}  <- {m.group(2)}")
                verified.add(norm(m.group(1)))
            else:
                exec(line, ns)
        except Exception as ex:
            failures.append(f"{where}: {type(ex).__name__}: {ex}  <- {line}")
    return n


def main():
    only = sys.argv[1:]
    total, literals, givens, failures, uncovered = 0, 0, 0, [], []
    files = section_sources()
    for f in files:
        rel = f"{f.parent.name[:2]}/{f.stem}"
        if only and not any(o in rel for o in only):
            continue
        sec = parse(f)
        ns = helpers()
        bv, bg = set(), set()
        total += run(sec["body_checks"], ns, bv, bg, f"{rel} body", failures)
        sources = sec["body"].split("\n## Sources")[0]
        for t in sorted(tokens(sources) - bv - bg):
            uncovered.append(f"{rel} body: {t}")
        literals += len(bv)
        givens += len(bg)
        for q in sec["questions"]:
            v, g = set(), set()
            total += run(q["checks"], ns, v, g, f"{rel} {q['id']}", failures)
            inputs = tokens(q["prompt"])
            text = "\n".join([q["explanation"]] + q["correct"] + q["distractors"])
            for t in sorted(tokens(text) - inputs - v - g):
                uncovered.append(f"{rel} {q['id']}: {t}")
            literals += len(v)
            givens += len(g)
    for x in failures:
        print("FAIL:", x)
    for x in uncovered:
        print("UNCOVERED:", x)
    print(f"checks: {total} run, {len(failures)} failed; {literals} distinct literals verified, "
          f"{givens} given (inputs and sourced facts), {len(uncovered)} uncovered; {len(files)} source files")
    return 1 if failures or uncovered else 0


if __name__ == "__main__":
    sys.exit(main())
