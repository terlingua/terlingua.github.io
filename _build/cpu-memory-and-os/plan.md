# Plan — cpu-memory-and-os

31 sections in 7 chapters, 6 questions each (186 questions). Each section: 2+ compute/trace, 1+ spot-the-bug/why-slow, rest conceptual/scenario; at most one dated question. Concepts never repeat outside Chapter 7.

## 01-latency-scales-and-cpu-pipeline-realities
1. `01-the-latency-hierarchy` — Goal: place operations on an order-of-magnitude latency ladder and reason in ratios.
   Qs: cycle time from clock rate; DRAM/L1 ratio; scaled "1 cycle = 1 s" analogy; NVMe vs DRAM order of magnitude; speed-of-light floor for cross-region RTT; sum of a request's serial costs (which term dominates).
2. `02-pipelining-and-superscalar-execution` — Goal: separate latency from throughput and break dependency chains.
   Qs: pipeline fill arithmetic; IPC from cycles/instructions; dependency-chain bound for a sum loop; multiple accumulators speedup; why-slow (single accumulator); which work can overlap (multiple). Today: P/E cores.
3. `03-out-of-order-execution-and-memory-level-parallelism` — Goal: explain how OoO hides latency and why pointer chasing defeats it.
   Qs: serial vs overlapped miss time; MLP definition; pointer chase can't overlap; ROB as window limit; in-order retirement/precise exceptions; scenario (hash probe batching).
4. `04-branch-prediction-and-mispredictions` — Goal: cost mispredictions and choose predictable or branchless code.
   Qs: expected penalty per element; sorted vs random data (why-slow); branchless trade-off when predictable; pattern predictability; speculative work squashed; Spectre-class mitigation cost (dated).
5. `05-simd-data-level-parallelism` — Goal: compute lane counts and know when SIMD helps.
   Qs: lanes per register; iterations with remainder; memory-bound SIMD ceiling; data layout prerequisite; why-slow (scalar tail / gather); Vector<T> portability.

## 02-cpu-caches-and-memory-layout
6. `01-cache-lines-and-locality` — Goal: count lines touched and exploit spatial/temporal locality.
   Qs: lines for N ints; row vs column traversal (why-slow); spatial vs temporal classification; useful bytes per line; line-straddling access; loop tiling idea.
7. `02-pointer-chasing-versus-contiguous-arrays` — Goal: quantify list vs array traversal costs.
   Qs: per-node miss estimate; array lines; List<class> vs struct[]; allocator scattering; why-slow (LinkedList); B-tree fanout vs binary tree misses.
8. `03-array-of-structs-versus-struct-of-arrays` — Goal: compute bytes fetched per useful byte for AoS and SoA.
   Qs: AoS bytes touched; SoA bytes touched; ratio; when AoS wins (all fields); hot/cold splitting; SIMD friendliness.
9. `04-strides-prefetching-and-set-associativity` — Goal: decompose addresses and predict conflict misses.
   Qs: number of sets; set index of address; power-of-two stride mapping to same set; why-slow (4096-byte stride matrix column); prefetcher handles constant strides; padding the row.
10. `05-working-sets-and-numa` — Goal: relate working-set size to cache cliffs and NUMA placement.
   Qs: working set calc vs cache size; cliff interpretation from benchmark; first-touch placement bug; remote access ratio; thread/memory pinning; chiplet L3 sharing (dated).

## 03-cache-coherence-false-sharing-and-alignment
11. `01-mesi-and-cache-line-ownership` — Goal: trace MESI states and count ownership transfers.
   Qs: state after read by 2 cores; write from S → invalidations; RFO; ping-pong trace count; MOESI Owned state purpose; why-slow (shared atomic counter).
12. `02-false-sharing` — Goal: recognise and fix false sharing.
   Qs: which indices share a line; per-thread counter array bug; fix by padding stride calc; true vs false sharing distinction; local accumulation fix; detection tool (dated: perf c2c).
13. `03-alignment-padding-and-struct-layout` — Goal: compute sizeof/offsets under natural-alignment rules.
   Qs: sizeof of mixed struct; offset of field; reordering saves bytes; array element stride includes tail padding; Pack=1 trade-off; .NET class auto layout vs Sequential.
14. `04-padding-hot-fields-and-ring-buffers` — Goal: separate producer/consumer fields and size padding correctly.
   Qs: head/tail offsets same line; Explicit layout offsets for separation; padding 64 vs 128 (adjacent-line prefetch); ring-buffer index masking arithmetic; cached-index optimization; padding cost (memory blow-up calc).

## 04-virtual-memory-pages-and-processes
15. `01-address-translation-and-page-tables` — Goal: split virtual addresses and cost page walks.
   Qs: VA bit split 9/9/9/9/12; levels for 48-bit with 4 KB; page table memory for mapping; offset preserved; 16 KB/64 KB granules effect; walk cost with misses.
16. `02-tlb-reach-and-huge-pages` — Goal: compute TLB reach and justify huge pages and shootdowns.
   Qs: reach 4K vs 2M; entries needed; random access over 64 GB; shootdown IPI cause; THP mode (dated); huge page internal fragmentation.
17. `03-page-faults-mmap-and-the-page-cache` — Goal: classify faults and reason about mmap.
   Qs: minor vs major; first-touch fault count; mmap file read path; MAP_PRIVATE vs MAP_SHARED; why-slow (latency spike from major faults); msync/durability of mmap writes.
18. `04-fork-copy-on-write-and-overcommit` — Goal: predict COW memory and overcommit behavior.
   Qs: pages copied after writes; fork of large process latency (page table copy); overcommit malloc succeeds; OOM killer; cgroup memory.max kill (dated? mechanism); vfork/posix_spawn alternative.
19. `05-stacks-heaps-and-context-switches` — Goal: compare allocation and context-switch costs.
   Qs: stack alloc cost; stack overflow size calc; direct vs indirect context switch cost; threads vs async scenario; why-slow (thread-per-request oversubscription); voluntary vs involuntary switches.

## 05-synchronization-atomics-and-memory-models
20. `01-races-data-races-and-atomic-rmw` — Goal: distinguish race conditions from data races and fix with atomic RMW.
   Qs: lost-update interleaving min result; data race definition; race condition without data race (check-then-act); Interlocked.Increment; why-slow/bug (non-atomic 64-bit on 32-bit / torn); multiple (which are RMW).
21. `02-locks-futexes-spinlocks-and-convoys` — Goal: choose lock types and recognise convoys and inversion.
   Qs: futex fast path no syscall; spin vs block decision with numbers; convoy; priority inversion; spinlock on oversubscribed cores (why slow); hybrid lock.
22. `03-compare-and-swap-and-lock-freedom` — Goal: write CAS loops and recognise ABA and progress guarantees.
   Qs: CAS loop trace; ABA scenario; tagged pointer/version fix; GC language mitigation; lock-free vs wait-free; contention retries.
23. `04-store-buffers-and-memory-ordering` — Goal: explain store-buffer reordering with litmus tests.
   Qs: SB litmus outcomes under SC; x86 TSO allowed outcome; full fence fixes; Lamport SC definition; message passing on x86 vs Arm; compiler reordering.
24. `05-acquire-release-volatile-and-language-models` — Goal: use acquire/release correctly and avoid volatile myths.
   Qs: publish pattern; C/C++ volatile not sync; C# volatile semantics; relaxed counter OK; double-checked locking bug; Arm64 exposes bugs (dated framing in prompt).

## 06-system-calls-io-models-and-storage-durability
25. `01-system-calls-mode-switches-and-the-vdso` — Goal: estimate syscall overhead and batch.
   Qs: per-byte write cost calc; buffering reduces syscalls; vDSO clock_gettime; strace -c interpretation; mode switch vs context switch; KPTI/mitigation raise cost (dated).
26. `02-blocking-readiness-and-completion-io` — Goal: compare select/poll, epoll/kqueue and io_uring/IOCP.
   Qs: poll O(N) scan cost; epoll readiness; completion model; edge-triggered must drain; thread-per-connection memory calc; io_uring disabled policy (dated).
27. `03-the-page-cache-write-and-fsync` — Goal: state exactly what write/fflush/fsync/fdatasync guarantee.
   Qs: write returns; fflush is user-space only; fsync vs fdatasync; fsync error semantics; device write cache/FUA/PLP; O_DIRECT alignment.
28. `04-crash-safe-file-replacement` — Goal: perform atomic replace correctly.
   Qs: ordering of steps; missing dir fsync; torn write; rename atomicity; checksums/journaling; cloud block storage durability (dated).

## 07-cross-chapter-review-and-performance-diagnosis
29. `01-cpu-bound-versus-memory-bound-symptoms` — combine ch1/ch2/ch4 symptom sets.
30. `02-contention-and-system-time-symptoms` — combine ch3/ch5/ch6 symptom sets.
31. `03-durability-and-tail-latency-incidents` — combine ch4/ch6 and ch1 latency scales.
