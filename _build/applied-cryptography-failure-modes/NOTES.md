# NOTES — applied-cryptography-failure-modes

Running log of decisions, rule sources and conflicts. Unattended run, 2026-11-28.

## Environment

- No local checkout existed. `dump.txt` (project doc, export 2026-11-29T00:11Z) was read first, then the public
  repository was cloned (`git clone --depth 1`, HEAD d1f667a, 2026-11-28 19:03 -0500) to read existing books and
  the earlier `_build/` runs (cpu-memory-and-os, data-representation-traps, networking-and-protocols,
  relational-sql-and-transactions).
- No .NET SDK in the sandbox; the egress proxy refuses builds.dotnet.microsoft.com and api.nuget.org (HTTP 403),
  so the real ContentProcessor cannot be built or run. As in the four previous runs, the compiler's rules are
  ported into `validate.py` (adapted from networking-and-protocols) and checked with PyYAML; ruamel.yaml was
  installed as a second parser.
- Python 3 with pyca/cryptography and Node.js 22 (Web Crypto) are available, so Python and JavaScript snippets
  are executed by `run_snippets.py`. C# snippets cannot be compiled (no SDK).
- WebSearch/WebFetch reach NIST, RFC Editor, W3C, OWASP and vendor sites; used for every dated claim (below).
- The GitHub PAT in the user's preferences was not needed (anonymous clone; no GitHub API use).

## Compiler rules (source wins)

Re-read from `tools/ObserverMagazine.ContentProcessor` in the dump; unchanged from the previous runs:

- Book slug `^[a-z0-9]+(?:-[a-z0-9]+)*$`; chapter folders and section files `^(\d+)[-_](slug)$`; names starting
  with `.` or `_` are hidden (so `_build/` is never compiled).
- `book.yml`: title (required), author, summary, date, updated, tags, image, draft. Future dates are skipped.
- `chapter.yml`: title (required), summary, draft.
- Section front matter starts at byte 0 with `---` and ends at the first `\n---`; YamlDotNet, camelCase,
  IgnoreUnmatchedProperties (unknown keys silently ignored, so validate.py rejects them).
- Question: id optional (slug regex, unique), prompt required, type null/single/multiple (single with more than
  one correct is an error), options >= 2, at least one `correct` (YAML bool), option text required.
- SyntaxHighlighter languages: csharp, javascript, typescript, python, sql, bash, json, yaml, html (xml), css.
  Intersection with the prompt's list: csharp, python, javascript, sql, bash, json, yaml, html. This book uses
  csharp, python, javascript and bash (program output, HTTP headers).
- Block scalars (`explanation: |-`): accepted by YamlDotNet and used by the four merged `_build` books. Used here.

## Style decisions copied from existing books

- Author id `terlingua-team` (exists in content/authors; most common author in book.yml files).
- Date unquoted `2026-11-27`; `draft: false` and `correct: true` unquoted (YAML bools). Tags double-quoted.
- Sections end with `## Sources` after the six required headings (house style of the recent books).

## Authoring pipeline

- Sources: `_build/applied-cryptography-failure-modes/src/NN-chapter/NN-section.md` with per-question `correct:` and
  `distractors:` lists and `checks:` (Python asserts run by check_math.py), plus `body_checks:` for prose figures.
- `build.py` (from the networking run) emits content files: every string double-quoted (JSON escaping),
  explanations as `|-`, options placed by the position rule: first correct at (k + s) mod n, further correct
  options at the next indexes modulo n, distractors in authored order in the remaining slots.
- `run_snippets.py`: a python/javascript block followed by `Output:` and a bash block is executed and its stdout
  must match exactly; other python/javascript blocks are syntax-checked.
- `relen.py` + `longest.py`: rebalancing so the correct option is not systematically the longest.

## Conflicts and resolutions

1. Prompt "run the repo's real build" vs no SDK/NuGet access -> ported validation (see above). Logged in REPORT.
2. Prompt "double-quote every string" vs YAML dates/bools -> dates and bools unquoted (compiler needs DateTime/bool).
3. Six required headings vs house `## Sources` -> Sources appended last.
4. "Next valid index(es)" for multiple questions interpreted as wrapping modulo n (same as previous runs).
5. Section 8 (malleability) has 5 questions (allowed range 5–7); all others have 6.
6. The validator's body check flags "all of the above" anywhere in the body; a table cell in section 1 was
   reworded ("Every property above").
7. Birthday bound: computed as -expm1(-n²/2N), the same approximation p ≈ 1 − exp(−n²/2N) evaluated without
   floating-point cancellation; stated in check_math.py.

## Dated claims verified (2026-11-28)

- NIST PQC project page (updated Oct 27, 2026): FIPS 203/204/205 final, August 2024; HQC selected 2025,
  standardization underway; FIPS 206 (FN-DSA) not listed as final. Secondary trackers disagree on whether an
  initial public draft exists, so the book says only that FN-DSA is not yet a final standard.
- NIST IR 8547 final published October 27, 2026 (csrc.nist.gov/pubs/ir/8547/final, document history).
  Tables 2 and 4 of the PDF (nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf, fetched 2026-11-28): RSA and ECDSA
  (>=112 bits), EdDSA (>=128 bits), finite-field and elliptic-curve DH/MQV (>=112 bits): deprecated after 2030,
  disallowed after 2035; the text extends this to all quantum-vulnerable key establishment.
- NIST SHA-1: transition away for all applications by Dec 31, 2030 (NIST news, Dec 15, 2022).
- NIST SP 800-38D: random-IV limit 2^32 invocations (§8.3); revision decided March 5, 2024 (remove tags < 96 bits);
  pre-draft call Jan 2025; second pre-draft call June 1 – July 31, 2026, no draft text.
- .NET: AesGcm constructors without tag size obsolete since .NET 8 (SYSLIB0053, Microsoft Learn); AesGcm tag
  sizes 12–16 bytes.
- OWASP Password Storage Cheat Sheet (fetched 2026-11-28): Argon2id m=19456 KiB t=2 p=1 (and the 46/12/9/7 MiB
  equivalents); scrypt N=2^17 r=8 p=1; bcrypt cost >= 10, 72-byte limit; PBKDF2-HMAC-SHA256 600,000,
  -SHA512 220,000, -SHA1 1,400,000 (legacy).
- RFC 9106 §4: first recommended Argon2id t=1 p=4 m=2 GiB; second t=3 p=4 m=64 MiB; Argon2id MUST be supported.
- RFC 10024 (August 2026, Proposed Standard): X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024.
- Cookies: RFC 6265 is still the published RFC; draft-ietf-httpbis-rfc6265bis latest revision published
  17 Nov 2026 (httpwg.org); a separate "layered cookies" draft exists.
- Chrome third-party cookies: Google said on April 22, 2025 it will keep its current approach (no deprecation,
  no new prompt) and on Oct 17, 2025 retired several Privacy Sandbox APIs.
- SameSite Lax-by-default: Chrome since 80 (Feb 2020); caniuse/MDN data show Firefox disabled by default and
  Safari not supported.
- `document.domain` setter: Chrome 115 made it a no-op by default (origin-keyed agent clusters).
- WebAuthn Level 3: W3C Recommendation, 25 August 2026.
- JWT: RFC 8725 is the published BCP; draft-ietf-oauth-rfc8725bis (revision -10) would obsolete it, not an RFC.
- Bitcoin hash rate ~10^21/s: Hashrate Index roundup, Nov 16, 2026 (30-day SMA ~1,030 EH/s).
- RFC 9846 (TLS 1.3, obsoletes RFC 8446, July 2026): taken from the networking-and-protocols run's RFC audit
  (2026-11-27).

## Later decisions (same run)

8. README.md is outside the two allowed folders, but the user's closing request explicitly asked to add this
   book and every other book missing from the README Library table. Done: rows added after `dapper` for
   cpu-memory-and-os, data-representation-traps, networking-and-protocols, relational-sql-and-transactions and
   applied-cryptography-failure-modes (the dump's inventory and the cloned repo agree that only these were missing).
9. Option-length rebalancing (relen.py with JSON specs, longest.py to list): correct option strictly longest in
   37 of 173 questions (21%), at most 2 per section except where the second-longest differs by a few characters.
10. audit.py's structural check (quoted rebuttal per distractor) leaves 16 flags; each was read by hand and is a
    rebuttal written with backticks, bullets or a paraphrase ("Base64-encode first") rather than a quoted prefix.
11. Absolute words in correct options (21, e.g. "every", "never", "none") were each re-read and are literally
    true in context; one ambiguous option ("login never needs one") was reworded.
12. pyca/bcrypt 5.0 raises ValueError for inputs over 72 bytes (observed in the sandbox); the text says other
    implementations silently truncate, which is the classic behaviour.
13. Claims removed because they could not be verified: Chromium "Private Network Access preflights" status (s23),
    the exact title of Google's April 2025 Privacy Sandbox post (cited by date instead).
14. Check caught errors during writing: a wrong byte-equality count (13, not 14) in s5, a bad birthday
    approximation for tiny probabilities (switched to expm1), a wrong distractor derivation in s18 ("89 years"
    corresponds to 10^3 guesses/s), and a mistyped constant in s20 (1,324,517). All fixed.
15. Plan deviations: s21 tests HKDF-on-password instead of a passkey question (passkeys moved to the "today"
    block); s28 adds unauthenticated service DH and textbook-RSA licences for cross-chapter coverage.
