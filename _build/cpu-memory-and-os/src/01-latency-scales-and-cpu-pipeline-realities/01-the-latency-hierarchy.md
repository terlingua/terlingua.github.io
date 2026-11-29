---
title: "The Latency Hierarchy"
body_checks:
  - "assert abs(1 / 3e9 - 0.333e-9) < 1e-12"
  - "assert round(100e-9 / 1e-9) == 100"
  - "assert round(1e-3 / 100e-9) == 10_000"
  - "assert round(1.0 + 1000 * 100e-6 + 2 * 0.1, 6) == 1.3"
  - "assert round(1.0 + 0.1 + 2 * 40, 1) == 81.1"
  - "assert round(1e-3 / (1 / 3e9)) == 3_000_000 and round(100e-9 / (1 / 3e9)) == 300"
  - "assert 2 * 4000 / 200_000 == 0.04"
questions:
  - id: "cycle-time"
    type: "single"
    prompt: "A core runs at a steady 4 GHz. How long is one clock cycle?"
    correct:
      - "0.25 ns"
    distractors:
      - "4 ns"
      - "2.5 ns"
      - "0.4 ns"
    spare: "25 ns"
    spare_why: |-
      "25 ns" is off by a factor of 100; it is closer to an L3-to-DRAM latency than to a cycle.
    explanation: |-
      A clock rate is cycles per second, so the cycle time is its reciprocal: 1 / (4 × 10^9 Hz) = 0.25 × 10^-9 s = 0.25 ns. This is the unit every other latency on the ladder is measured against: at 4 GHz, a 100 ns DRAM access is 400 cycles.

      "4 ns" multiplies instead of inverting: it treats the 4 in "4 GHz" as nanoseconds, which would be a 250 MHz clock.

      "2.5 ns" slips a factor of ten (it is the cycle time of a 400 MHz clock).

      "0.4 ns" inverts the wrong number: 1 / 2.5 GHz = 0.4 ns, the cycle of a 2.5 GHz part.
    checks:
      - "assert 1 / 4e9 == 0.25e-9 and 1 / 250e6 == 4e-9 and 1 / 400e6 == 2.5e-9 and 1 / 2.5e9 == 0.4e-9"
  - id: "dram-over-l1"
    type: "single"
    prompt: "Assume typical figures of about 1 ns for an L1 data-cache hit and about 100 ns for a load that misses every cache and goes to DRAM. Roughly how many L1 hits fit in the time of one DRAM access?"
    correct:
      - "About 100"
    distractors:
      - "About 2 to 3"
      - "About 10"
      - "About 10,000"
    spare: "About 1,000,000"
    spare_why: |-
      "About 1,000,000" is the ratio between a DRAM access and a 100 ms cross-region round trip, not between L1 and DRAM.
    explanation: |-
      Each level of the memory hierarchy trades capacity for distance. L1 sits next to the load units; DRAM sits across the memory controller, the on-chip interconnect and the DIMM, and needs row activation. Using the stated figures: 100 ns / 1 ns = 100.

      "About 2 to 3" is roughly the step from L1 to L2, not from L1 to DRAM.

      "About 10" is roughly the step from L1 to L3; it understates the last and largest step.

      "About 10,000" is the ratio between an L1 hit and an NVMe read of about 10 µs, mixing up memory with storage.
    checks:
      - "assert 100 / 1 == 100 and 10e-6 / 1e-9 == 10_000"
  - id: "scaled-nvme"
    type: "single"
    prompt: "To build intuition, scale time so that a 1 ns L1 hit takes 1 second. On that scale, how long does a 100 µs NVMe read take?"
    correct:
      - "About 28 hours"
    distractors:
      - "About 100 seconds"
      - "About 28 minutes"
      - "About 3 years"
    spare: "About 17 minutes"
    spare_why: |-
      "About 17 minutes" is 1,000 seconds, which scales a 1 µs operation, a hundred times too short.
    explanation: |-
      The scale factor is 1 s per 1 ns, that is 10^9. A 100 µs read is 100 × 10^-6 s = 10^-4 s, which becomes 10^-4 × 10^9 = 100,000 s. Dividing by 3,600 s per hour gives about 27.8 hours, a little more than a day. The point of the exercise is that storage, even fast flash, is five orders of magnitude away from the core.

      "About 100 seconds" treats 100 µs as if it were 100 ns (a DRAM access).

      "About 28 minutes" gets the arithmetic right and the unit wrong: 100,000 / 3,600 ≈ 27.8 is a number of hours, not minutes.

      "About 3 years" is roughly 10^8 s, which would scale a 100 ms operation such as a cross-continent round trip, not a 100 µs read.
    checks:
      - "assert round(100e-6 * 1e9) == 100_000 and round(100_000 / 3600, 1) == 27.8 and round(100e-3 * 1e9 / 3.156e7, 1) == 3.2"
  - id: "light-floor"
    type: "single"
    prompt: "Two data centers are connected by 6,000 km of optical fiber. Light in fiber travels at about 200,000 km/s. A design proposes synchronous replication between them with a 10 ms budget per write. What is the physical lower bound on one round trip?"
    correct:
      - "60 ms, so the 10 ms budget cannot be met"
    distractors:
      - "30 ms, so the budget is tight but feasible with tuning"
      - "6 ms, so the budget is met with room to spare"
      - "20 ms, using the speed of light in vacuum"
    spare: "120 ms, because each direction needs two passes"
    spare_why: |-
      "120 ms" double counts: one round trip is exactly one pass in each direction, 2 × 30 ms.
    explanation: |-
      Signal propagation sets a floor that no protocol, CPU or code change can beat. One way: 6,000 km / 200,000 km/s = 0.030 s = 30 ms. A round trip goes both ways: 2 × 30 ms = 60 ms, before any queuing, switching, or detours from the fiber route. A synchronous write must wait for at least one round trip, so a 10 ms budget is impossible by a factor of six.

      "30 ms" is the one-way time; it forgets that the acknowledgment must come back.

      "6 ms" slips a factor of ten in the division.

      "20 ms" uses c ≈ 300,000 km/s in vacuum and also counts only one way (6,000 / 300,000 = 20 ms); light in glass is about a third slower.
    checks:
      - "assert 6000 / 200_000 == 0.03 and 2 * 6000 / 200_000 == 0.06 and 6000 / 300_000 == 0.02"
  - id: "serial-round-trips"
    type: "single"
    prompt: "A request handler does about 2 ms of in-memory work and then, in a loop, performs 200 sequential lookups against a cache server in the same data center, each costing about 0.25 ms of round-trip time. The p50 latency is about 52 ms. What is the most effective first fix?"
    correct:
      - "Batch or pipeline the 200 lookups into a few round trips"
    distractors:
      - "Optimize the in-memory work with a faster hash function"
      - "Replace the request objects with structs to cut DRAM misses in the handler"
      - "Move the cache server's data to faster NVMe drives"
    spare: "Increase the handler's thread-pool size"
    spare_why: |-
      "Increase the thread-pool size" adds concurrency across requests, but each request still waits for its own 200 serial round trips.
    explanation: |-
      Serial latencies add. The loop costs 200 × 0.25 ms = 50 ms of waiting, and the in-memory work only 2 ms: 50 + 2 = 52 ms, matching the observation. The network round trips are 96% of the time, so removing them is the only change that moves the total by an order of magnitude. Batching (one multi-get) or pipelining (send all requests, then read all replies) pays roughly one round trip instead of 200.

      "Optimize the in-memory work" attacks 2 ms out of 52; even making it free saves under 4%.

      "Replace objects with structs" targets DRAM misses at about 100 ns each; thousands of them would be needed to matter next to 50 ms of round trips.

      "Faster NVMe drives" changes nothing if the cache already serves from memory, and storage latency was never part of the 0.25 ms per lookup.
    checks:
      - "assert 200 * 0.25 == 50 and 50 + 2 == 52 and round(50 / 52, 2) == 0.96"
  - id: "ladder-claims"
    type: "multiple"
    dated: true
    prompt: "Using typical, order-of-magnitude figures for current servers, which statements are correct? Select all that apply."
    correct:
      - "A load that misses all caches and goes to DRAM costs on the order of 100 ns"
      - "A same-data-center network round trip costs on the order of 1,000 DRAM accesses"
    distractors:
      - "An L3 cache hit is slower than a random 4 KB read from a modern NVMe SSD"
      - "A round trip between continents is measured in microseconds"
      - "An L2 hit costs about the same as a DRAM access"
    explanation: |-
      Typical ranges (hardware-dependent): DRAM about 60 to 120 ns; same-data-center round trip about 100 to 500 µs. The ratio is 100 µs / 100 ns = 1,000 at the low end and 500 µs / 100 ns = 5,000 at the high end, so "on the order of 1,000 DRAM accesses" holds.

      "An L3 hit is slower than an NVMe read" reverses the ladder: L3 is about 10 to 20 ns, NVMe reads about 10 to 100 µs, roughly a thousand times slower.

      "Between continents in microseconds" ignores the speed of light: thousands of kilometres of fiber cost tens of milliseconds per round trip.

      "An L2 hit costs about the same as DRAM" is off by more than an order of magnitude: L2 is typically 3 to 5 ns.
    checks:
      - "assert round(100e-6 / 100e-9) == 1000 and round(500e-6 / 100e-9) == 5000 and round(10e-6 / 20e-9) == 500"
---

## Learning objectives

- Place common operations on an order-of-magnitude latency ladder, from a clock cycle to a cross-region round trip.
- Convert clock rates to cycle times and latencies to cycle counts.
- Find the term that dominates a sum of serial latencies before optimizing anything.
- Use the speed of light in fiber as a hard floor on distributed designs.

## The invariant

Every computer is a hierarchy of storage: small and fast close to the core, large and slow far away. Capacity, cost per byte and physical distance all push in the same direction, so each step down the ladder is roughly ten times larger and several times to a thousand times slower than the one above. This shape is described in every computer-architecture text (Hennessy and Patterson; Drepper's "What Every Programmer Should Know About Memory") and has held for decades even as the individual numbers moved.

The figures below are **typical ranges, not specifications**. They vary by product, clock, load and generation. Reason with ratios and orders of magnitude, never with the second digit.

| Operation | Typical latency | Order of magnitude |
|---|---|---|
| One clock cycle (2–5 GHz) | 0.2–0.5 ns | 10^-10 s |
| L1 data-cache hit | ~1 ns (4–5 cycles) | 10^-9 s |
| L2 hit | 3–5 ns | 10^-9 s |
| L3 (last-level) hit | 10–20 ns | 10^-8 s |
| DRAM access (all caches miss) | 60–120 ns | 10^-7 s |
| NVMe SSD random 4 KB read | 10–100 µs | 10^-5 s |
| Same-data-center round trip | 100–500 µs | 10^-4 s |
| Spinning-disk seek | 5–10 ms | 10^-2 s |
| Cross-continent round trip | 50–150 ms | 10^-1 s |

Two rules follow. First, **serial latencies add**, so the slowest step that sits on the critical path dominates the total. Second, **distance has a floor**: light in optical fiber travels at about 200,000 km/s, two thirds of its speed in vacuum, so every 100 km of fiber costs at least 1 ms of round trip. No faster CPU fixes a design that needs too many sequential trips.

## Worked example

A 3 GHz core has a cycle of 1 / (3 × 10^9) ≈ 0.33 ns. A DRAM miss of 100 ns therefore costs about 300 cycles, and a 1 ms same-region call about 3,000,000 cycles.

Now count a request that does 1 ms of CPU work and 1,000 serial DRAM misses, then makes two sequential 100 µs calls to another service:

| Term | Arithmetic | Time |
|---|---|---|
| CPU work | given | 1.0 ms |
| DRAM misses | 1,000 × 100 ns | 0.1 ms |
| Service calls | 2 × 100 µs | 0.2 ms |
| Total | | 1.3 ms |

The CPU work dominates here, so this request is worth profiling. Change one parameter, the second service sits in a region 4,000 km away, and each call becomes at least 2 × 4,000 / 200,000 s = 40 ms. The total jumps to about 81 ms and nothing on the CPU matters any more.

## Where this shows up today

As of November 2026, the ladder's shape holds on both x86-64 and Arm64 servers: cores clock in the low gigahertz, a DRAM access still costs on the order of 100 ns, and NVMe flash has moved storage latency from the milliseconds of spinning disks to tens of microseconds. Cloud regions are still separated by tens of milliseconds, which is why multi-region databases offer per-region leaders and asynchronous replicas.

## Pitfalls checklist

- Optimizing the CPU part of a request whose time is dominated by serial network round trips.
- Quoting a vendor's single latency figure as a law rather than a typical value.
- Designing synchronous cross-region writes without computing the speed-of-light floor.
- Forgetting the round trip: a request and its reply each cross the distance.
- Mixing units (ns, µs, ms) in one sum without converting.

## Key takeaways

- Each step down the hierarchy is roughly an order of magnitude slower; memorize the shape, not the digits.
- Cycle time is the reciprocal of the clock rate; express latencies in cycles to compare them with work.
- Serial latencies add; find the dominating term before optimizing.
- Fiber costs at least 1 ms of round trip per 100 km; physics bounds distributed designs.

## Sources

- Hennessy, J. L., and Patterson, D. A., *Computer Architecture: A Quantitative Approach* (memory hierarchy design).
- Drepper, U., "What Every Programmer Should Know About Memory" (2007).
- Dean, J., "Numbers Everyone Should Know" (talk slides; widely reproduced latency table).
