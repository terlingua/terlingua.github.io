---
title: "fork, Copy-on-Write, Overcommit and the OOM Killer"
body_checks:
  - "assert 64 * 2**30 // 4096 == 16_777_216 and 16_777_216 * 8 == 128 * 2**20"
  - "assert 10_000 * 4096 == 40_960_000"
  - "assert max(20 * 2**20, 0.75 * 2 * 2**30) == 1.5 * 2**30"
questions:
  - id: "cow-pages-copied"
    type: "single"
    prompt: "A process with 8 GB of resident memory (4 KB pages) calls `fork()`. Afterwards the child writes to 10,000 distinct pages and the parent writes to 5,000 other distinct pages; neither touches the rest. Roughly how much extra physical memory do the copies use?"
    correct:
      - "About 60 MB"
    distractors:
      - "About 8 GB"
      - "About 40 MB"
      - "About 16 GB"
    spare: "None, because the parent's pages are never copied"
    spare_why: |-
      "None for the parent" forgets that copy-on-write is symmetric: the parent's first write to a shared page also triggers a copy.
    explanation: |-
      `fork()` does not copy memory. It copies the page tables and marks every private writable page read-only in both processes, sharing the frames. The first write by *either* process to a shared page faults, and the kernel gives the writer its own copy. Copies: 10,000 + 5,000 = 15,000 pages × 4,096 bytes = 61,440,000 bytes ≈ 60 MB. Everything never written stays shared.

      "About 8 GB" assumes `fork()` duplicates all resident memory up front.

      "About 40 MB" counts only the child's writes.

      "About 16 GB" doubles the whole process, the worst case if every page were written by both.
    checks:
      - "assert (10_000 + 5_000) * 4096 == 61_440_000 and 10_000 * 4096 == 40_960_000"
  - id: "fork-latency-spike"
    type: "single"
    prompt: "An in-memory cache with 64 GB resident in 4 KB pages forks a child to write a snapshot. During each snapshot, request latency spikes by tens to hundreds of milliseconds at the moment of the fork. What causes the spike?"
    correct:
      - "`fork()` copies about 128 MB of page tables"
    distractors:
      - "`fork()` copies all 64 GB of data before returning"
      - "The child's disk writes block the parent's memory reads"
      - "The kernel flushes the CPU caches when a process forks"
    spare: "The child's startup runs the JIT compiler on all of the parent's code"
    spare_why: |-
      "The child runs the JIT on all the parent's code" is wrong: the child shares the parent's already-compiled code pages.
    explanation: |-
      Although data is shared copy-on-write, the page tables themselves are copied (and every writable entry write-protected) while the parent waits. 64 GB / 4 KB = 16,777,216 entries × 8 bytes = 128 MB of last-level tables to copy and modify, and a TLB flush for the parent afterwards. That takes long enough to show up as a latency spike, and the following copy-on-write faults add more. Huge pages shrink the tables 512×; spawning a separate snapshot process or using a non-forking snapshot design avoids the problem.

      "Copies all 64 GB" is the eager-copy misconception; copy-on-write exists to avoid it.

      "Disk writes block memory reads" confuses I/O with memory access; the parent's reads of shared pages need no locking.

      "Flushes CPU caches" is not something `fork()` does; at most the parent's TLB entries are invalidated.
    checks:
      - "assert 64 * 2**30 // 4096 == 16_777_216 and 16_777_216 * 8 == 128 * 2**20"
  - id: "overcommit-success"
    type: "single"
    prompt: "On a Linux machine with 64 GB of RAM, no swap and the default `vm.overcommit_memory = 0`, a process successfully allocates 40 GB with `malloc`, while other processes already use 50 GB. What happens when it then writes to all 40 GB?"
    correct:
      - "Physical memory runs out partway through, and the OOM killer terminates some process"
    distractors:
      - "Nothing unusual; the successful `malloc` guaranteed the memory"
      - "The writes fail with an `ENOMEM` error code returned to the program by the failing store"
      - "The kernel transparently compresses the pages to make them fit"
    spare: "The `malloc` call would already have failed, so the scenario cannot happen"
    spare_why: |-
      "`malloc` would already have failed" ignores heuristic overcommit, which refuses only allocations larger than total RAM plus swap, not those exceeding currently free memory.
    explanation: |-
      Linux overcommits by default: allocating reserves virtual address space, and physical frames are assigned only on first touch. The heuristic mode refuses only obviously impossible single requests, so 40 GB succeeds even though only about 14 GB is free. As the process touches pages, minor faults need frames; when none can be reclaimed, the kernel invokes the OOM killer, which picks a victim by its `oom_score` (largely memory use) and kills it, possibly this process, possibly another.

      "`malloc` guaranteed the memory" is the misconception; under overcommit it guarantees addresses, not frames.

      "Writes fail with `ENOMEM`" cannot happen: a store instruction has no error return; the failure surfaces as a kill.

      "Transparent compression" exists only if zswap/zram is configured, and the stated machine has no swap.
    checks:
      - "assert 64 - 50 == 14 and 40 > 14"
  - id: "oom-victim"
    type: "single"
    prompt: "When the Linux OOM killer runs, which process does it select by default?"
    correct:
      - "The highest `oom_score`: mostly memory use, plus `oom_score_adj`"
    distractors:
      - "The process that made the allocation that could not be satisfied at that moment"
      - "The most recently started process"
      - "The process with the lowest CPU priority (highest `nice` value)"
    spare: "A random process, to avoid systematically penalizing large applications"
    spare_why: |-
      "A random process" is wrong: selection is deterministic, by score.
    explanation: |-
      The kernel computes a badness score for each eligible process, essentially the proportion of memory (resident pages, swap and page tables) it would free, and adds the administrator-set `oom_score_adj` (from −1000, never kill, to +1000). It kills the highest-scoring process; within a cgroup that hit its limit, only that cgroup's processes are candidates. Services protect critical daemons with negative adjustments and make expendable workers more likely victims.

      "The process whose allocation failed" is not the rule; the faulting process is often a small, innocent one.

      "Most recently started" is not part of the score.

      "Lowest CPU priority" mixes scheduling with memory; `nice` does not feed the score.
  - id: "container-gc-limit"
    type: "single"
    dated: true
    prompt: "A .NET service runs in a container whose cgroup memory limit is 2 GiB, with no GC heap limit configured. According to the .NET GC configuration documentation, what hard limit does the GC apply to its heap by default?"
    correct:
      - "1.5 GiB, the greater of 20 MB or 75% of the container limit"
    distractors:
      - "2 GiB, the full container limit"
      - "No limit; the GC sizes itself from the host's total RAM"
      - "1 GiB, half of the container limit"
    spare: "20 MB, the documented minimum"
    spare_why: |-
      "20 MB" is the floor of the default, which applies only when 75% of the limit would be smaller than 20 MB.
    explanation: |-
      The cgroup limit (`memory.max` in cgroup v2) is enforced by the kernel: if the container's processes exceed it and cannot reclaim, the cgroup's OOM killer kills one of them, even if the host has free memory. The .NET GC detects the limit and, as of November 2026, defaults its heap hard limit to the greater of 20 MB or 75% of the container limit, leaving room for native memory, thread stacks and code. 0.75 × 2 GiB = 1.5 GiB. Beyond that the GC collects aggressively and finally throws `OutOfMemoryException`, which is easier to diagnose than a kill.

      "The full 2 GiB" leaves no headroom for non-GC memory, so the kernel would kill the process before the GC reacted.

      "Sizes itself from host RAM" was the behavior of old runtimes that were not container-aware.

      "Half the limit" is not the documented default.
    checks:
      - "assert max(20 * 2**20, 0.75 * 2 * 2**30) == 1.5 * 2**30"
  - id: "spawn-without-copy"
    type: "multiple"
    prompt: "A 64 GB process needs to launch small helper programs frequently. Which approaches avoid copying its page tables for each launch? Select all that apply."
    correct:
      - "`posix_spawn` as implemented by glibc"
      - "`vfork` followed immediately by `exec`"
    distractors:
      - "`fork` followed immediately by `exec`"
      - "`fork` after marking the heap `MAP_PRIVATE`"
      - "`clone` without `CLONE_VM`"
    explanation: |-
      Plain `fork` copies the page tables even if the child calls `exec` microseconds later. `vfork` lets the child borrow the parent's address space (the parent is suspended) until it calls `exec`, so nothing is copied. glibc's `posix_spawn` uses the same technique on Linux (`clone` with `CLONE_VM | CLONE_VFORK`), and runtimes that launch many processes use these calls to keep launches cheap.

      "`fork` then `exec`" pays the full page-table copy before `exec` throws it away.

      "Marking the heap `MAP_PRIVATE`" changes nothing; private mappings are exactly what `fork` copies as copy-on-write.

      "`clone` without `CLONE_VM`" creates a separate copy of the address space, which is what `fork` does.
---

## Learning objectives

- Explain how `fork()` uses copy-on-write and compute the memory it really copies.
- Explain why forking a large process still causes a latency spike.
- Describe overcommit, the OOM killer and how it chooses a victim.
- Relate container memory limits to runtime heap limits and kills.

## The invariant

`fork()` creates a child that is a copy of the parent's address space, but it does not copy the memory. It copies the **page tables**, marks every private writable page read-only in both processes, and lets them share the frames. The first write to a shared page by either process faults, and the kernel gives the writer a private copy: **copy-on-write (COW)**. Memory cost is proportional to pages written; time cost at fork is proportional to the size of the page tables (Arpaci-Dusseau, OSTEP; Linux `fork(2)`).

Allocation works the same way: `malloc`, `mmap` and `new` reserve virtual address space, and physical frames are assigned on first touch. Linux **overcommits** by default (`vm.overcommit_memory = 0`, heuristic): it refuses only obviously impossible requests, so the total committed can exceed RAM plus swap. When frames run out and nothing can be reclaimed, the **OOM killer** chooses the process with the highest `oom_score` (mostly its memory footprint, shifted by `oom_score_adj`) and kills it. Mode 2 (strict accounting) refuses allocations beyond a commit limit instead, trading crashes for allocation failures.

**cgroups** apply the same logic to groups of processes. In cgroup v2, `memory.max` is a hard limit: a container that exceeds it and cannot reclaim gets a cgroup-local OOM kill, regardless of free host memory. `memory.high` throttles and reclaims earlier. Runtimes read these limits and size their heaps below them.

## Worked example

| Event | Arithmetic | Cost |
|---|---|---|
| Fork a process with 64 GB resident in 4 KB pages | 16,777,216 PTEs × 8 bytes | 128 MB of page tables copied while the parent waits |
| Same process with 2 MB pages | 32,768 entries × 8 bytes | 256 KB |
| Child writes 10,000 pages after fork | 10,000 × 4 KB | about 40 MB of copies |
| .NET GC default heap limit in a 2 GiB container | max(20 MB, 0.75 × 2 GiB) | 1.5 GiB |

```bash
cat /proc/sys/vm/overcommit_memory          # 0 = heuristic (default), 1 = always, 2 = strict
cat /proc/$PID/oom_score /proc/$PID/oom_score_adj
cat /sys/fs/cgroup/memory.max /sys/fs/cgroup/memory.events   # oom_kill counter
dmesg | grep -i 'killed process'
```

## Where this shows up today

As of November 2026, cgroup v2 is the default on current Linux distributions and container runtimes, so `memory.max` is the limit containers actually hit. The .NET GC documentation states that, in a container with a memory limit, the default GC heap hard limit is the greater of 20 MB or 75% of that limit; the JVM similarly sizes its default heap from the container limit.

## Pitfalls checklist

- Treating a successful allocation as proof that memory is available.
- Forking a very large process for snapshots or subprocesses on a latency-critical path.
- Setting a container's memory limit equal to the runtime's heap size, leaving no headroom.
- Leaving critical daemons at the default `oom_score_adj` next to memory-hungry workloads.

## Key takeaways

- `fork()` shares frames copy-on-write but copies page tables up front.
- Under overcommit, memory is promised at allocation and delivered at first touch, or not at all.
- The OOM killer picks the highest `oom_score`, mostly the largest memory user.
- Container limits are enforced by cgroup OOM kills; runtimes leave headroom below them.

## Sources

- Arpaci-Dusseau, R. H., and Arpaci-Dusseau, A. C., *Operating Systems: Three Easy Pieces* (process API, `fork`, COW).
- Linux man-pages: `fork(2)`, `vfork(2)`, `posix_spawn(3)`, `proc(5)` (`oom_score`, `oom_score_adj`).
- Linux kernel documentation, *Overcommit Accounting* (mm/overcommit-accounting) and *Control Group v2* (memory controller).
- Microsoft, .NET documentation, "Runtime configuration options for garbage collection" (heap hard limit).
