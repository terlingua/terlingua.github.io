# NOTES — cpu-memory-and-os

Running log of decisions, rule sources and conflicts. Unattended run, 2026-11-27.

## Environment

- No local checkout existed. `dump.txt` (project doc, export 2026-11-28T00:03Z) was read first; then the public
  repository was cloned (`git clone --depth 1`, HEAD 9e7cba2, 2026-11-27 19:04 -0500) to read existing books.
- No .NET SDK in the sandbox; the egress proxy refuses dot.net and api.nuget.org (HTTP 403), so the real
  ContentProcessor cannot be built or run (the repo pins SDK 11.0.100-rc.3 and uses C# 15 collection-expression
  arguments). As in the networking-and-protocols, relational-sql-and-transactions and data-representation-traps
  runs, the compiler's rules are ported into `validate.py` and checked with PyYAML 6.0.3.
- gcc 13.3 and clang are available: struct layouts are verified with `sizeof`/`offsetof`, and two small
  pthread benchmarks (false sharing, branch prediction) are run on the sandbox CPU (2 vCPU KVM guest,
  Intel Xeon @ 2.10 GHz, 64-byte lines, 4 KB pages, Linux 6.18).
- The PAT in the user's preferences was not needed (anonymous clone; no GitHub API use).

## Compiler rules (source wins)

Re-read from `tools/ObserverMagazine.ContentProcessor` in the dump; unchanged from previous runs:

- Book slug `^[a-z0-9]+(?:-[a-z0-9]+)*$`; chapter folders and section files `^(\d+)[-_](slug)$`; names starting
  with `.` or `_` are hidden.
- `book.yml`: title (required), author, summary, date, updated, tags, image, draft. Future dates skipped.
- `chapter.yml`: title (required), summary, draft.
- Section front matter starts at byte 0 with `---` and ends at the first `\n---`; YamlDotNet, camelCase,
  IgnoreUnmatchedProperties (unknown keys silently ignored, so validate.py rejects them).
- Question: id optional (slug regex, unique), prompt required, type null/single/multiple (single with more
  than one correct is an error), >= 2 options, >= 1 `correct` (YAML bool), option text required.
- SyntaxHighlighter: csharp, javascript, typescript, python, sql, bash, json, yaml, html (xml), css + aliases.
  Intersection with the prompt's allow-list: csharp, python, javascript, sql, bash, json, yaml, html.
  This book uses `csharp` (layouts, atomics, ordering) and `bash` (perf, strace, lscpu, sysfs).
- Block scalars (`explanation: |-`): standard YAML, accepted by YamlDotNet, used by the three merged books
  built with the same prompt. Decision: use `|-`.

## Style decisions copied from existing books

- Author id `terlingua-team` (exists in content/authors). Date unquoted `2026-11-27`. Bools unquoted.
- Title/summary/tags double-quoted. Sections end with `## Sources` after the six required headings (house
  style of networking-and-protocols and relational-sql-and-transactions). Conflict logged below.

## Authoring pipeline

- Sources in `src/NN-chapter/NN-section.md` with per-question `correct:`, `distractors:`, optional `spare:`
  (an extra distractor) plus `spare_why:` (its rebuttal, appended to the explanation only when used), and
  `checks:` (Python asserts run by check_math.py).
- `build.py` places options by the position rule: first correct at (k + s) mod n, further correct options at
  the next indexes modulo n, distractors in authored order elsewhere. For each section it chooses which spare
  distractors to include (n = 4 or 5 for single questions) so that no position holds more than 40% of the
  section's correct answers, preferring the fewest spares.

## Conflicts and resolutions

1. Prompt "run the repo's real build" vs no SDK/NuGet access -> ported validation (above).
2. Prompt "double-quote every string" vs YAML dates/bools -> dates and bools unquoted (they must be typed).
3. Six required headings vs house `## Sources` -> Sources appended last.
4. "Next valid index(es)" for multiple questions interpreted as wrapping modulo n (as in previous runs).
5. "[Padding]-style techniques in .NET": .NET has no `[Padding]` attribute. The book uses
   `[StructLayout(LayoutKind.Explicit, Size = N)]` with `[FieldOffset]`, and explicit dummy fields, and says so.
6. C# struct layout claims: for blittable structs with `LayoutKind.Sequential` and default packing, field
   offsets follow the same natural-alignment rule as the C ABI on x86-64/Arm64. Verified via gcc as a proxy;
   the C# code itself could not be compiled (no SDK).
7. "Use `bash` for perf/strace" vs edge-triggered pseudocode: pseudocode is written in C# syntax (`csharp`
   fence), not bash, so every `bash` block contains real commands.
8. Prompt rule "dated facts never the only reason an answer is correct": each `dated: true` question (at most
   one per section, checked by audit.py) states the needed figures in its prompt or rests on a mechanism.
9. .NET memory model: the runtime's Memory-model.md documents object-reference stores as releases with respect
   to the new object's fields, so double-checked locking with a plain field is documented as safe in .NET.
   The DCL question therefore uses Java (JSR-133), where it is broken without `volatile`.
10. False-sharing factor: no precise factor is stated as fact. The prose reports a measurement from this sandbox
    (bench/false_sharing.c) with its environment. A first version using `volatile` increments gave
    inconsistent ratios (0.6×–2×, unpinned threads); the reported version pins threads with
    `pthread_attr_setaffinity_np` and uses relaxed atomic increments: 3.6×–5.0×.
11. Option-length balancing (relen.py): correct option strictly longest went from 118/186 (63%) to 19/186 (10%),
    at most 2 per section; correct option strictly shortest is 46/186 (25%), near the random baseline.

## Dated claims verified (2026-11-27/28)

- Docker default seccomp profile blocks io_uring_setup/enter/register (docs.docker.com, moby#46762); containerd
  default profile test `TestIOUringIsNotAllowed`; `kernel.io_uring_disabled` 0/1/2 and `io_uring_group`
  (kernel admin-guide sysctl patch v4, merged); Google Security Blog June 2023 (60% of kCTF submissions used
  io_uring; disabled on ChromeOS and production servers, restricted on Android).
- perf-c2c(1) man page (HITM analysis; Intel load-latency/precise store events; Arm SPE in SEE ALSO); Linux
  kernel doc kernel-hacking/false-sharing.
- .NET GC heap hard limit default in containers: max(20 MB, 75% of limit) (learn.microsoft.com GC config,
  dotnet/docs PR #50280).
- THP modes always/madvise/never, per-size mTHP controls, MADV_COLLAPSE note (kernel admin-guide/mm/transhuge,
  docs for 7.x).
- Android 16 KB pages supported since Android 15; Google Play requirement (dates on two Google pages differ:
  Nov 2025 for new apps/updates targeting 15+, Feb 2027 on the current developer page) -> book says only that
  Play "has begun requiring" 16 KB support.
- Apple silicon `hw.cachelinesize: 128` (Go issue 53075); libc++ uses 128 for interference size on Apple Arm64;
  crossbeam CachePadded 128 on x86-64/aarch64/powerpc64.
- AMD 3D V-Cache: 64 MB stacked per CCD, 96 MB total L3 on that CCD (AMD, Tom's Hardware, ServeTheHome).
- vdso(7): x86-64 functions clock_gettime, gettimeofday, time, getcpu.
- StructLayout docs: Sequential controls managed layout only for blittable types; C# applies Sequential to structs.
- AWS EBS: replicated within an AZ; AFR 0.1–0.2% (most types), 0.001% io2 Block Express.
- Intel Thread Director hints to the OS scheduler (Intel, AnandTech, Linux HFI support).
- Not re-verified, stated without dates as long-standing facts: `System.Threading.Lock` (.NET 9), Java virtual
  threads final in JDK 21, Linux errseq writeback error reporting (4.13), PostgreSQL fsync-failure PANIC
  (early-2019 minor releases), x86-64 5-level paging (57-bit), MADV_HUGEPAGE = 14.
