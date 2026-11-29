# REPORT — applied-cryptography-failure-modes

Generated 2026-11-28 by an unattended run. See NOTES.md for rule sources, verified facts and decisions.

## Summary

| Item | Count |
|---|---|
| Chapters | 7 |
| Sections | 29 (chapter 7: 3 review sections) |
| Questions | 173 (151 single, 22 multiple) |
| Prose words (excluding code, tables, Sources) | 15,016 |
| Arithmetic and test-vector checks (check_math.py) | 131, all pass |
| Code snippets executed with exact output comparison | 33 (Python and Node.js Web Crypto), all match |
| Snippets syntax-checked only | 5; C# snippets not compiled: 9 |
| Correct option strictly the longest | 37 of 173 (21%) |
| Correct-answer positions (book) | 0: 53, 1: 53, 2: 50, 3: 48, 4: 11 |

Delivered: `content/books/applied-cryptography-failure-modes/book.yml`, 7 `chapter.yml`, 29 section files, and a
README.md Library update (five rows). Tools and sources in `_build/applied-cryptography-failure-modes/`:
`src/`, `build.py`, `validate.py`, `check_math.py`, `run_snippets.py`, `audit.py`, `longest.py`, `relen.py`,
`tick.py`, `plan.md`, `progress.md`, `toc.json`, `NOTES.md`, this report and the captured `*_output.txt` files.

Regenerate after editing a source: `python3 _build/applied-cryptography-failure-modes/build.py`, then
`validate.py`, `check_math.py` and `run_snippets.py`.

## Per-section question counts

| s | File | Questions | Multiple |
|---|---|---|---|
| 1 | 01/01-kerckhoffs-and-attacker-models.md | 6 | 1 |
| 2 | 01/02-csprng-versus-general-purpose-prng.md | 6 | 1 |
| 3 | 01/03-entropy-and-brute-force-arithmetic.md | 6 | 0 |
| 4 | 01/04-timing-leaks-and-constant-time-comparison.md | 6 | 1 |
| 5 | 02/01-block-ciphers-padding-and-ecb.md | 6 | 1 |
| 6 | 02/02-cbc-ivs-and-padding-oracles.md | 6 | 1 |
| 7 | 02/03-ctr-keystreams-and-nonce-reuse.md | 6 | 1 |
| 8 | 02/04-malleability-and-encryption-without-integrity.md | 5 | 1 |
| 9 | 03/01-preimage-second-preimage-and-collisions.md | 6 | 0 |
| 10 | 03/02-birthday-bounds-and-random-nonces.md | 6 | 0 |
| 11 | 03/03-length-extension-and-hmac.md | 6 | 1 |
| 12 | 03/04-composing-encryption-and-macs.md | 6 | 1 |
| 13 | 03/05-aead-nonce-reuse-and-misuse-resistance.md | 6 | 1 |
| 14 | 04/01-hybrid-and-envelope-encryption.md | 6 | 0 |
| 15 | 04/02-diffie-hellman-authentication-and-forward-secrecy.md | 6 | 1 |
| 16 | 04/03-textbook-rsa-signatures-and-padding.md | 6 | 1 |
| 17 | 04/04-key-sizes-and-the-quantum-threat.md | 6 | 1 |
| 18 | 05/01-why-fast-hashes-fail-for-passwords.md | 6 | 0 |
| 19 | 05/02-salts-peppers-and-precomputation.md | 6 | 1 |
| 20 | 05/03-work-factors-and-memory-hard-kdfs.md | 6 | 0 |
| 21 | 05/04-hkdf-and-password-hash-migration.md | 6 | 1 |
| 22 | 06/01-origins-and-the-same-origin-policy.md | 6 | 0 |
| 23 | 06/02-cors-what-it-enforces-and-what-it-does-not.md | 6 | 1 |
| 24 | 06/03-csrf-and-samesite-cookies.md | 6 | 0 |
| 25 | 06/04-xss-httponly-and-cookie-prefixes.md | 6 | 1 |
| 26 | 06/05-jwt-validation-pitfalls.md | 6 | 1 |
| 27 | 07/01-triage-symmetric-designs.md | 6 | 1 |
| 28 | 07/02-triage-secrets-randomness-and-passwords.md | 6 | 1 |
| 29 | 07/03-triage-web-trust-boundaries.md | 6 | 2 |

## Validation output (validate.py)

```
stats: {'chapters': 7, 'sections': 29, 'questions': 173, 'type_single': 151, 'type_multiple': 22, 'longest_correct': 37, 'prose_words': 15016}
correct-answer positions (book): {0: 53, 1: 53, 2: 50, 3: 48, 4: 11}
0 error(s), 0 warning(s)
```

validate.py ports the compiler's rules (naming regexes, front-matter split on `\n---`, YAML keys, question and
option rules) and checks the prompt's hard rules: every string double-quoted, `type` always present, 4–5 options
(5 for multiple, 2–3 correct), "Select all that apply." placement, reserved ids, no option references by letter or
position, no all/none of the above, code-fence languages, heading order and bullet counts, 400–1200 prose words,
the size of the "today" block and its "As of November 2026" claim, the (k + s) mod n position rule and the 40%
per-position cap per section. All front matter also parses with ruamel.yaml (YAML 1.2) as a second parser.

## Math, code and test-vector audit

```
checks: 131 run, 0 failed, 29 source files
snippets: {'executed': 33, 'syntax_checked': 5, 'csharp_not_compiled': 9} 0 failure(s)
```

Recomputed: every XOR/keystream trace (two-time pad `meet`/`noon`, CTR payment messages, CBC and CTR bit flips,
CRC32 fix-up), birthday bounds with p ≈ 1 − exp(−n²/2N) (GCM 2^32/2^48, 64-bit IDs, Sweet32, XChaCha20, salts,
fleet nonce budget), brute-force times (2^80, passwords, PBKDF2 1,000 iterations, Bitcoin-scale rates), bit-security
figures (Diceware, PINs, multi-target, Grover with parallel machines), padding and block counts (PKCS#7, SHA-256
Merkle–Damgård, GCM and EtM sizes, OAEP limit, AES-KW), toy DH (p = 23) and toy RSA (n = 3233), HKDF limits, and test
vectors: SHA-256("abc") (FIPS 180), HMAC-SHA256 RFC 4231 test case 2 (via Python `hmac` and Node Web Crypto).
Vulnerable snippets were run to show the flaw on toy data (seed search, ECB equality, CBC/CTR malleability, CRC
fix-up, GCM nonce reuse vs GCM-SIV, textbook RSA, alg-none JWT); each is paired with a corrected snippet. No
attack tooling against real systems is included; the padding-oracle, length-extension and GHASH key-recovery
attacks are explained conceptually only.

## Question audit

All 173 questions were re-read against their explanations during writing and after rebalancing. audit.py adds a
structural check; its 16 remaining flags are rebuttals written with backticks or paraphrases, each confirmed by
hand. Fixes made during the audit: an inaccurate correct option in s27 (a fixed IV cannot be edited by the
attacker; reworded to "flipping ciphertext bits edits the next block's plaintext"), a wrong distractor derivation in
s18, an explanation quote that no longer matched its option in s16, a misleading claim about X25519 inputs in s15
(now notes all-zero output rejection), an ambiguous correct option in s18, and option-length rebalancing across all
chapters. Every explanation names distractors by text, never by letter or position.

## Unresolved items and uncertainties

1. **Real compiler not run.** No .NET SDK in the sandbox, and builds.dotnet.microsoft.com and api.nuget.org are
   blocked by the egress proxy. Please run `dotnet run --project tools/ObserverMagazine.ContentProcessor` (or
   `dotnet test`) before merging. Residual risk is low: the format is byte-for-byte the same generator as the merged
   networking-and-protocols book, and two YAML parsers accept every file.
2. **C# snippets not compiled** (9 blocks: s2, s4, s13, s14, s16, s20, s24, s26, s29). They use BCL APIs
   (`RandomNumberGenerator`, `CryptographicOperations.FixedTimeEquals`, `HMACSHA256.HashData`, `AesGcm(key, 16)`,
   `RSAEncryptionPadding.OaepSHA256`, `RSASignaturePadding.Pss`, `Rfc2898DeriveBytes.Pbkdf2`) and ASP.NET Core
   configuration (`AddAntiforgery`, `AddJwtBearer`, `AddCors`).
3. **Dated claims** (one "As of November 2026" block per section, at most one dated question per section) were checked
   on 2026-11-28 against NIST CSRC/nvlpubs, RFC Editor, W3C, OWASP, Microsoft Learn, Chrome developer docs, the Privacy
   Sandbox blog, httpwg/IETF datatracker and Hashrate Index (list in NOTES.md). Weakest sources: browser SameSite
   defaults (caniuse/MDN compatibility data rather than vendor release notes) and the Bitcoin hash rate (an industry
   index). FN-DSA (FIPS 206) is described only as "not yet final" because secondary sources disagree on whether an
   initial public draft exists. RFC 9846's status was taken from the networking-and-protocols run (2026-11-27).
4. **Approximate rates.** GPU hash rates (~10^10 SHA-256/s) are stated as orders of magnitude and used as explicit
   assumptions in prompts, not as benchmark claims.
5. **Section 8** has 5 questions (within the 5–7 rule); all others have 6.
6. **House style addition:** each section ends with `## Sources` after the six required headings, as in the
   existing books.
7. **Out-of-scope edit by request:** README.md Library rows (see NOTES.md item 8). `_build/` is left in place.
