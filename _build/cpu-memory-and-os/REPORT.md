# REPORT — cpu-memory-and-os

Generated 2026-11-28 by an unattended run. See NOTES.md for rule sources, verified facts and decisions.

## Summary

| Item | Count |
|---|---|
| Chapters | 7 |
| Sections | 31 |
| Questions | 186 (162 single, 24 multiple; 150 with 4 options, 36 with 5) |
| Prose words (excluding code, tables, Sources) | 14,806 |
| Python arithmetic checks (check_math.py) | 177, all pass |
| C struct-layout checks (gcc sizeof/offsetof) | 12, all pass |
| Correct option strictly the longest | 19 of 186 (10%), at most 2 per section |
| Correct-answer positions (book) | 0: 50, 1: 48, 2: 50, 3: 47, 4: 15 |
| Dated questions | 9, at most one per section |

Delivered: `content/books/cpu-memory-and-os/book.yml`, 7 `chapter.yml`, 31 section files.
Tooling in `_build/cpu-memory-and-os/`: `src/` (authoring sources with correct/distractor lists and checks),
`build.py`, `validate.py`, `check_math.py`, `layouts.c`, `audit.py`, `longest.py`, `relen.py`, `bench/`,
`plan.md`, `progress.md`, `NOTES.md`, captured outputs (`*_output.txt`), `section_table.md`.
Regenerate after editing a source: `python3 _build/cpu-memory-and-os/build.py`, then validate.py, check_math.py, audit.py.

## Per-section question counts

| s | File | Questions | Multiple |
|---|---|---|---|
| 1 | 01/01-the-latency-hierarchy.md | 6 | 1 |
| 2 | 01/02-pipelining-and-superscalar-execution.md | 6 | 1 |
| 3 | 01/03-out-of-order-execution-and-memory-level-parallelism.md | 6 | 1 |
| 4 | 01/04-branch-prediction-and-mispredictions.md | 6 | 0 |
| 5 | 01/05-simd-data-level-parallelism.md | 6 | 1 |
| 6 | 02/01-cache-lines-and-locality.md | 6 | 1 |
| 7 | 02/02-pointer-chasing-versus-contiguous-arrays.md | 6 | 1 |
| 8 | 02/03-array-of-structs-versus-struct-of-arrays.md | 6 | 1 |
| 9 | 02/04-strides-prefetching-and-set-associativity.md | 6 | 1 |
| 10 | 02/05-working-sets-and-numa.md | 6 | 0 |
| 11 | 03/01-mesi-and-cache-line-ownership.md | 6 | 1 |
| 12 | 03/02-false-sharing.md | 6 | 0 |
| 13 | 03/03-alignment-padding-and-struct-layout.md | 6 | 1 |
| 14 | 03/04-padding-hot-fields-and-ring-buffers.md | 6 | 1 |
| 15 | 04/01-address-translation-and-page-tables.md | 6 | 1 |
| 16 | 04/02-tlb-reach-and-huge-pages.md | 6 | 0 |
| 17 | 04/03-page-faults-mmap-and-the-page-cache.md | 6 | 1 |
| 18 | 04/04-fork-copy-on-write-and-overcommit.md | 6 | 1 |
| 19 | 04/05-stacks-heaps-and-context-switches.md | 6 | 1 |
| 20 | 05/01-races-data-races-and-atomic-rmw.md | 6 | 1 |
| 21 | 05/02-locks-futexes-spinlocks-and-convoys.md | 6 | 1 |
| 22 | 05/03-compare-and-swap-and-lock-freedom.md | 6 | 1 |
| 23 | 05/04-store-buffers-and-memory-ordering.md | 6 | 1 |
| 24 | 05/05-acquire-release-volatile-and-language-models.md | 6 | 0 |
| 25 | 06/01-system-calls-mode-switches-and-the-vdso.md | 6 | 1 |
| 26 | 06/02-blocking-readiness-and-completion-io.md | 6 | 0 |
| 27 | 06/03-the-page-cache-write-and-fsync.md | 6 | 1 |
| 28 | 06/04-crash-safe-file-replacement.md | 6 | 0 |
| 29 | 07/01-cpu-bound-versus-memory-bound-symptoms.md | 6 | 1 |
| 30 | 07/02-contention-and-system-time-symptoms.md | 6 | 1 |
| 31 | 07/03-durability-and-tail-latency-incidents.md | 6 | 1 |

## Validation output (validate.py)

```
stats: {'chapters': 7, 'sections': 31, 'questions': 186, 'type_single': 162, 'type_multiple': 24, 'longest_correct': 19, 'prose_words': 14806}
correct-answer positions (book): {0: 50, 1: 48, 2: 50, 3: 47, 4: 15}
0 error(s), 0 warning(s)
```

validate.py ports the ContentProcessor rules (naming regexes, front-matter split on `\n---`, YAML keys, question
and option rules, `single` with one correct) and the prompt's hard rules: every string double-quoted, `type` always
present, 4–5 options (5 for multiple, 2–3 correct, "Select all that apply."), reserved ids, no letter/position
references, no all/none of the above, code-fence languages, the six headings in order (plus a final Sources),
bullet counts, 400–1200 prose words, size of the "today" block and its "As of November 2026" claim, the
(k + s) mod n position rule and the 40% per-position cap. All files also parse with ruamel.yaml (second parser).

## Math and experiment audit

```
python checks: 177 run, 0 failed, 31 source files
C layout checks (gcc, x86-64 SysV ABI): 12 run, 0 failed
```

Every latency ratio, cycle count, cache-line count, set index, struct size/offset, page-table and TLB-reach figure,
fault count, COW and fork estimate, syscall budget, Amdahl bound, throttling window and replication floor used in
a prompt, option, explanation or worked example has a `checks:`/`body_checks:` entry. Struct layouts are compiled
with gcc 13.3 (x86-64 SysV ABI) in layouts.c; C# blittable sequential structs follow the same rule, but the C#
itself could not be compiled.

Benchmarks (sandbox: 2-vCPU KVM guest, Intel Xeon @ 2.10 GHz, Linux 6.18, gcc 13.3):

- bench/false_sharing.c (two pinned threads, 50 M relaxed atomic increments each):
  run 0: same line 1.397 s, 128 bytes apart 0.388 s, ratio 3.60x; run 2: same line 1.449 s, 128 bytes apart 0.289 s, ratio 5.02x. Reported in s12 with its environment.
- bench/branch.c (16 M random bytes, 10 passes, -O1 without if-conversion or vectorization):
  random branchy 0.689 s, random branchless 0.103 s, sorted branchy 0.066 s (checksums 16061096170 16061096170 16061096170). Consistent with s4's model; s4's question premise ("about four times faster")
  is a stated scenario, and the prose labels the gap hardware- and compiler-dependent.

## Question audit

audit.py checks that every distractor has its own quoted rebuttal paragraph in the explanation (0 errors) and that no
section has more than one dated question (0). Its informational list (59 items) marks rebuttals that paraphrase the
distractor (for example "SIMD comparisons" for "Vectorize the key comparison with SIMD"); all were reviewed by hand.
All 186 questions were re-read for single correctness and wrong distractors. Fixes during the audit: a meaningless
distractor rebuttal (s9 "Set 45" replaced by the 256-set misconception "Set 141"), a wrong-unit rebuttal (s4
"50 ms"), a duplicate-value distractor (s1 "1.7 minutes"), tiling arithmetic (s6), the ring-buffer distractor
"976" (s14), two in-section concept overlaps (s8 hot/cold, s28 EXDEV), the .NET double-checked-locking question
moved to Java after reading the .NET memory-model spec, and the option-length rebalancing described in NOTES.md.

## Unresolved items and uncertainties

1. **Real compiler not run.** No .NET SDK; dot.net and nuget.org are blocked by the egress proxy, and the repo needs
   SDK 11.0.100-rc.3. Please run the content processor (or `dotnet test`) once before merging. Risk is low: the
   format matches the three merged books built the same way, and two YAML parsers accept every file.
2. **C# snippets not compiled** (struct layouts, SPSC ring, Treiber stack, P/Invoke for madvise/fsync of a
   directory, MemoryMappedFile warm-up). They use documented BCL APIs; layout claims were verified in C.
3. **Typical figures** (latencies, penalties, flush times, minor-fault cost) are labeled typical or illustrative with
   ranges; questions use them only as ratios or state them in the prompt.
4. **Section numbers** are cited only where known with confidence; most citations are document-level. No quotes
   except Lamport's 1979 definition of sequential consistency (s23), which is the standard wording.
5. **Claims not re-verified this run** are listed at the end of NOTES.md; none is the sole basis of an answer.
6. **House style addition:** each section ends with `## Sources` after the six required headings; remove it if the
   exact six-heading structure is required.
7. The sandbox's 2 vCPUs may be SMT siblings or separate cores (the hypervisor does not say); the false-sharing
   factor is therefore reported only as this machine's measurement.
