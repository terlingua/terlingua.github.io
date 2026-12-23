"""Shared parser for the compact section sources under src/, plus the financial helpers used by the audits.

Source layout (one file per section):

    title: Section title
    === q <id> <single|multiple> <compute|mistake|concept|scenario> [dated]
    prompt (Markdown, may span lines)
    --- explain
    explanation (Markdown)
    --- options
    + correct option
    - wrong option
    --- checks
    $1,628.89 = 1000 * 1.05 ** 10      literal check: the expression must round to the literal
    given $250,000 0.9%                input or sourced fact, no computation behind it
    x = pmt(300000, 0.06/12, 360)      any other line is Python, run in the section's namespace
    === body-checks
    (same syntax as --- checks)
    === body
    Markdown body
"""
import math
import pathlib
import re

BUILD = pathlib.Path(__file__).resolve().parent
ROOT = BUILD.parents[1]
SRC = BUILD / "src"
SLUG = "personal-finance-fundamentals"
OUT = ROOT / "content" / "books" / SLUG

KINDS = {"compute", "mistake", "concept", "scenario"}


def section_sources():
    return [f for ch in sorted(p for p in SRC.iterdir() if p.is_dir()) for f in sorted(ch.glob("*.md"))]


def parse(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    if not lines[0].startswith("title: "):
        raise ValueError(f"{path}: first line must be 'title: ...'")
    sec = {"title": lines[0][7:].strip(), "questions": [], "body_checks": [], "body": ""}
    q = part = None
    buf = []

    def flush():
        nonlocal buf
        text = "\n".join(buf).strip("\n")
        if part == "body":
            sec["body"] = text
        elif part == "body-checks":
            sec["body_checks"] = [l for l in buf if l.strip()]
        elif part == "prompt":
            q["prompt"] = text.strip()
        elif part == "explain":
            q["explanation"] = text
        elif part == "options":
            for l in buf:
                if not l.strip():
                    continue
                if l[:2] not in ("+ ", "- "):
                    raise ValueError(f"{path} {q['id']}: bad option line {l!r}")
                (q["correct"] if l[0] == "+" else q["distractors"]).append(l[2:].strip())
                q["authored"].append(l[2:].strip())
        elif part == "checks":
            q["checks"] = [l for l in buf if l.strip()]
        buf = []

    for line in lines[1:]:
        if part != "body" and line.startswith("=== "):
            flush()
            words = line[4:].split()
            if words[0] == "q":
                q = {"id": words[1], "type": words[2], "kind": words[3], "dated": "dated" in words[4:],
                     "correct": [], "distractors": [], "authored": [], "checks": []}
                if q["kind"] not in KINDS:
                    raise ValueError(f"{path} {q['id']}: unknown kind {q['kind']}")
                sec["questions"].append(q)
                part = "prompt"
            elif words[0] in ("body", "body-checks"):
                part = words[0]
            else:
                raise ValueError(f"{path}: unknown marker {line!r}")
        elif part not in ("body", None) and line in ("--- explain", "--- options", "--- checks"):
            flush()
            part = line[4:]
        else:
            buf.append(line)
    flush()
    return sec


# ---------- finance helpers (rates are per period, as fractions) ----------

def fv(p, i, n):
    return p * (1 + i) ** n


def pv(f, i, n):
    return f / (1 + i) ** n


def fva(c, i, n):
    """Future value of n end-of-period payments."""
    return c * n if i == 0 else c * ((1 + i) ** n - 1) / i


def pva(c, i, n):
    """Present value of n end-of-period payments."""
    return c * n if i == 0 else c * (1 - (1 + i) ** -n) / i


def pmt(p, i, n):
    """Level payment that amortizes p over n periods."""
    return p / n if i == 0 else p * i / (1 - (1 + i) ** -n)


def sink(f, i, n):
    """Level end-of-period deposit that accumulates to f."""
    return f / n if i == 0 else f * i / ((1 + i) ** n - 1)


def amortize(p, i, pay, extra=0.0, cents=False):
    """Rows of (interest, principal, balance). With cents=True every line is rounded to the cent."""
    rows, bal = [], p
    while bal > 0.005:
        it = bal * i
        if cents:
            it = round(it + 1e-9, 2)
        pr = min(bal, pay + extra - it)
        if pr <= 0:
            raise ValueError("payment never amortizes the loan")
        bal = bal - pr
        rows.append((it, pr, bal))
        if len(rows) > 5000:
            raise ValueError("too many periods")
    return rows


def interest(rows):
    return sum(r[0] for r in rows)


def payoff(debts, budget, order):
    """Simulate paying several debts with one fixed monthly budget.

    debts: {name: (balance, apr, minimum)}; order: list of names, first is attacked first.
    Interest accrues monthly on the opening balance. Returns (months, total interest, {name: month cleared})."""
    bal = {k: v[0] for k, v in debts.items()}
    total, m, done = 0.0, 0, {}
    while any(b > 0.005 for b in bal.values()):
        m += 1
        for k in bal:
            it = bal[k] * debts[k][1] / 12
            bal[k] += it
            total += it
        left = budget
        for k in bal:
            x = min(debts[k][2], bal[k])
            bal[k] -= x
            left -= x
        for k in order:
            x = min(left, bal[k])
            bal[k] -= x
            left -= x
        for k in bal:
            if bal[k] <= 0.005 and k not in done:
                done[k] = m
                bal[k] = 0.0
        if m > 2000:
            raise ValueError("never paid off")
    return m, total, done


def minimum_payments(bal, apr, pct=0.01, floor=35.0):
    """Pay only the minimum: pct of the balance plus the month's interest, at least `floor`. (months, interest)."""
    months, total = 0, 0.0
    while bal > 0.005:
        it = bal * apr / 12
        bal -= min(max(floor, pct * bal + it), bal + it) - it
        total += it
        months += 1
    return months, total


def months_to_pay(bal, i, pay):
    return -math.log(1 - i * bal / pay) / math.log(1 + i)


def fisher(n, i):
    return (1 + n) / (1 + i) - 1


def apy(r, m):
    return (1 + r / m) ** m - 1


def cagr(a, b, n):
    return (b / a) ** (1 / n) - 1


def geo(*rs):
    return math.prod(1 + r for r in rs) ** (1 / len(rs)) - 1


def grow(start, returns, flow=0.0, when="end"):
    """Balances after each period. flow > 0 contributes, flow < 0 withdraws; when = 'start' or 'end'."""
    out, b = [], start
    for r in returns:
        if when == "start":
            b = (b + flow) * (1 + r)
        else:
            b = b * (1 + r) + flow
        out.append(b)
    return out


def helpers():
    return dict(math=math, fv=fv, pv=pv, fva=fva, pva=pva, pmt=pmt, sink=sink, amortize=amortize, interest=interest,
                payoff=payoff, minimum_payments=minimum_payments, months_to_pay=months_to_pay, fisher=fisher, apy=apy, cagr=cagr, geo=geo, grow=grow, ln=math.log, sqrt=math.sqrt)


# ---------- literals ----------

LITERAL = re.compile(r"^[−-]?\$?\d[\d,]*(?:\.\d+)?(?:%|×|x)?$")


def lit_value(lit):
    """(value, decimals) of a displayed number; percentages are returned as fractions."""
    s = lit.replace("−", "-").replace("$", "").replace(",", "").replace("×", "").rstrip("x")
    pct = s.endswith("%")
    s = s.rstrip("%")
    dec = len(s.split(".")[1]) if "." in s else 0
    v = float(s)
    return (v / 100, dec + 2) if pct else (v, dec)


def matches(lit, value):
    v, dec = lit_value(lit)
    return abs(v - value) <= 0.5 * 10 ** -dec * (1 + 1e-7) + 1e-9
