#!/usr/bin/env python3
"""Recompute every number, XOR trace, birthday bound, brute-force time, bit-security figure and test vector
used in the book.

Each source file under src/ may carry `body_checks:` (front matter, for figures in the prose and worked
example) and per-question `checks:`. Both are lists of Python statements, usually `assert` lines, run in a
namespace with math, hashlib, hmac, secrets, base64, json, struct and the helpers below.

Birthday bound used throughout: p(n, N) ~= 1 - exp(-n^2 / (2N)) for n uniform draws from N values."""
import base64
import hashlib
import hmac
import json
import math
import pathlib
import secrets
import struct
import sys
import zlib

import yaml

SRC = pathlib.Path(__file__).resolve().parent / "src"


def xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def hx(s: str) -> bytes:
    return bytes.fromhex(s.replace(" ", ""))


def bday(n: float, N: float) -> float:
    return -math.expm1(-(n * n) / (2 * N))


def draws_for(p: float, N: float) -> float:
    return math.sqrt(2 * N * math.log(1 / (1 - p)))


def bits(x: float) -> float:
    return math.log2(x)


def years(seconds: float) -> float:
    return seconds / (365.25 * 24 * 3600)


def pkcs7(data: bytes, block: int = 16) -> bytes:
    n = block - len(data) % block
    return data + bytes([n]) * n


def sha256_blocks(msg_len: int) -> int:
    return (msg_len + 1 + 8 + 63) // 64


def b64url_decode(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def b64url(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def close(a, b, rel=1e-3):
    return abs(a - b) <= rel * max(1e-300, abs(a), abs(b))


def namespace():
    return dict(math=math, hashlib=hashlib, hmac=hmac, secrets=secrets, base64=base64, json=json,
                struct=struct, zlib=zlib, xor=xor, hx=hx, bday=bday, draws_for=draws_for, bits=bits,
                years=years, pkcs7=pkcs7, sha256_blocks=sha256_blocks, b64url_decode=b64url_decode,
                b64url=b64url, close=close, pow=pow)


def main():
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
            try:
                exec(code, namespace())
            except Exception as ex:  # noqa: BLE001
                failures.append(f"{f.parent.name}/{f.name} [{loc}]: {type(ex).__name__}: {ex}\n    {code.strip()}")
    for x in failures:
        print("FAIL:", x)
    print(f"checks: {total} run, {len(failures)} failed, {len(files)} source files")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
