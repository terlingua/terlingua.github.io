---
title: "Strides, Prefetching and Set Associativity"
body_checks:
  - "assert 48 * 1024 // (64 * 12) == 64 and 32 * 1024 // (64 * 8) == 64"
  - "assert int(math.log2(64)) == 6 and 64 * 64 == 4096"
  - "assert len({set_index(i * 4096) for i in range(1024)}) == 1"
  - "assert len({set_index(i * 4160) for i in range(64)}) == 64"
  - "assert 1024 * 4 == 4096 and 1040 * 4 == 4160 and 4160 // 64 == 65"
questions:
  - id: "count-sets"
    type: "single"
    prompt: "An L1 data cache has 32 KB of capacity, 8 ways and 64-byte lines. How many sets does it have?"
    correct:
      - "64"
    distractors:
      - "512"
      - "8"
      - "4,096"
    spare: "128"
    spare_why: |-
      "128" divides by 4 ways instead of 8 (or by 256-byte groups instead of 512).
    explanation: |-
      A set-associative cache is a table of sets, each holding `ways` lines. Number of lines = 32,768 / 64 = 512. Number of sets = lines / ways = 512 / 8 = 64. Equivalently, sets = capacity / (line size × ways) = 32,768 / 512 = 64. The 6 address bits above the 6 line-offset bits select the set.

      "512" is the number of lines, which equals the number of sets only for a direct-mapped (1-way) cache.

      "8" is the number of ways, not sets.

      "4,096" divides the capacity by 8 alone (32,768 / 8), ignoring the line size.
    checks:
      - "assert 32768 // 64 == 512 and 512 // 8 == 64 and 32768 // 8 == 4096 and 32768 // (64 * 4) == 128"
  - id: "set-of-address"
    type: "single"
    prompt: "With 64-byte lines and 64 sets, which set does the address `0x12345` map to? (Set = line number mod 64, line number = address / 64.)"
    correct:
      - "Set 13"
    distractors:
      - "Set 5"
      - "Set 141"
      - "Set 1,165"
    spare: "Set 18"
    spare_why: |-
      "Set 18" is the quotient 1,165 / 64 = 18 (the start of the tag), not the remainder.
    explanation: |-
      `0x12345` = 74,565. Line number = floor(74,565 / 64) = 1,165 (the low 6 bits, offset 5, are the byte within the line). Set index = 1,165 mod 64 = 1,165 − 18 × 64 = 13. In bit terms: drop the 6 offset bits, keep the next 6 bits.

      "Set 5" is the byte offset within the line (74,565 mod 64), not the set.

      "Set 141" reduces the line number modulo 256 (1,165 mod 256), as if the cache had 8 index bits instead of 6.

      "Set 1,165" is the line number; there are only 64 sets, so it must be reduced modulo 64.
    checks:
      - "assert 0x12345 == 74565 and 74565 // 64 == 1165 and 1165 % 64 == 13 and 74565 % 64 == 5 and 1165 // 64 == 18 and 1165 % 256 == 141 and set_index(0x12345) == 13"
  - id: "power-of-two-conflict"
    type: "single"
    prompt: "A loop touches 16 addresses `base + i * 4096` for `i` from 0 to 15, over and over. The L1 cache has 64 sets, 8 ways and 64-byte lines. What happens?"
    correct:
      - "All 16 map to one 8-way set, so they keep evicting each other"
    distractors:
      - "The 16 lines spread over 16 sets and all stay cached"
      - "The 16 lines fill the cache, because 16 × 4,096 bytes exceeds the 32 KB capacity"
      - "Only the first access misses, because the stride is constant"
    spare: "They map to 2 sets of 8 ways each, so they just fit"
    spare_why: |-
      "Two sets of 8 ways" assumes the index changes every 8 rows; with a 4,096-byte stride it never changes.
    explanation: |-
      Set index = (address / 64) mod 64. A stride of 4,096 bytes is 64 lines, and 64 mod 64 = 0, so every address in the sequence has the same set index as `base`. One set holds 8 lines, so 16 lines competing for it produce a miss on every access in steady state, even though the cache as a whole has 512 lines and only 16 are wanted. These are **conflict misses**, caused by power-of-two strides that are multiples of (sets × line size).

      "16 sets" would require the index to change with each step; a 4,096-byte step leaves the index bits untouched.

      "16 × 4,096 exceeds 32 KB" confuses the address span with the data actually cached: only 16 lines (1 KB) are needed.

      "Only the first access misses" confuses prefetching with capacity; even a perfectly predicted line must have room to stay.
    checks:
      - "assert len({set_index(0x10000 + i * 4096) for i in range(16)}) == 1 and 16 * 64 == 1024 and 16 > 8"
  - id: "matrix-1024-slow"
    type: "single"
    prompt: "Walking down the columns of a `float[1024, 1024]` matrix takes noticeably longer per element than walking down the columns of a `float[1000, 1000]` matrix. Why?"
    correct:
      - "Rows are 4,096 bytes apart, so a column maps to the same few sets"
    distractors:
      - "The 1,024-column matrix exceeds the 2 GB limit on single .NET arrays"
      - "Power-of-two sizes disable the JIT's bounds-check elimination"
      - "The larger matrix holds about 5% more elements, which fully explains the difference"
    spare: "A 1,024-float row does not fit in one cache line, but a 1,000-float row does"
    spare_why: |-
      "A 1,000-float row fits in one line" is false: a row is about 4,000 bytes, around 63 lines, in either matrix.
    explanation: |-
      Each row holds 1,024 × 4 = 4,096 bytes, so `m[r, c]` and `m[r + 1, c]` are 4,096 bytes apart: the same L1 set index, and in larger caches a small group of sets. Walking a column piles all its lines into those sets, and the ways run out long before the cache does, so lines that would have been reused for the next column are evicted. With 1,000 floats per row (4,000 bytes, 62.5 lines), consecutive rows land in different sets and the column's lines spread across the cache. The usual fix is to pad each row, for example to 1,040 floats.

      "Exceeds the 2 GB array limit" is wrong: the matrix is 4 MB.

      "Disables bounds-check elimination" is not a real effect of the size.

      "5% more elements" explains 5% more time per matrix, not more time per element.
    checks:
      - "assert 1024 * 4 == 4096 and 1000 * 4 == 4000 and 4000 / 64 == 62.5 and round(1024 * 1024 / (1000 * 1000), 3) == 1.049"
  - id: "prefetchable-patterns"
    type: "multiple"
    prompt: "Which access patterns can a typical hardware prefetcher detect and fetch ahead of? Select all that apply."
    correct:
      - "Reading a large array sequentially from start to end"
      - "Reading every 8th element of an array of 8-byte values"
    distractors:
      - "Following `next` pointers through a scattered linked list"
      - "Looking up keys at hash-randomized positions in a table"
      - "Bisecting a sorted array in a binary search"
    explanation: |-
      Hardware prefetchers watch the stream of miss addresses (often per instruction) and look for regular patterns: next line, sequential streams, and constant strides. Sequential reading is the base case. Every 8th 8-byte element is a constant 64-byte stride, one line per access, which stride prefetchers recognize. Both are predictable from addresses alone. (Many prefetchers stop at a 4 KB page boundary and must re-detect the stream on the next page.)

      "Following `next` pointers" produces addresses that depend on loaded data, with no arithmetic pattern.

      "Hash-randomized lookups" are random by design.

      "Binary search" halves the distance each step; the addresses depend on comparison results and have no constant stride.
    checks:
      - "assert 8 * 8 == 64"
  - id: "padded-rows-sets"
    type: "single"
    prompt: "To fix conflict misses, each row of a 1,024-column `float` matrix is padded to 1,040 floats (4,160 bytes). With 64 sets and 64-byte lines, how many distinct sets do the first elements of 64 consecutive rows use?"
    correct:
      - "64"
    distractors:
      - "1"
      - "16"
      - "65"
    spare: "8"
    spare_why: |-
      "8" equals the number of ways, which is how many lines one set can hold, not the number of sets used.
    explanation: |-
      The row stride is now 4,160 / 64 = 65 lines. Moving down one row adds 65 to the line number, and 65 mod 64 = 1, so the set index advances by exactly one per row. Sixty-four consecutive rows therefore cover all 64 sets, one each, and a column walk uses the whole cache instead of a single set.

      "1" is the unpadded result, with a stride of 64 lines (4,096 bytes).

      "16" would follow from a stride that advanced the index by 4 sets per row (64 / 4).

      "65" exceeds the number of sets; indices wrap modulo 64.
    checks:
      - "assert 4160 // 64 == 65 and 65 % 64 == 1 and len({set_index(r * 4160) for r in range(64)}) == 64"
---

## Learning objectives

- Split an address into line offset, set index and tag, and count the sets of a cache.
- Explain conflict misses and why power-of-two strides cause them.
- Predict which access patterns hardware prefetchers can follow.
- Fix pathological strides by padding.

## The invariant

A cache cannot afford to search every line on each access. A **set-associative** cache divides its lines into **sets**; a given memory line may live only in one set, in any of that set's **ways**. The address is split into three fields (Hennessy and Patterson):

| Field | Bits for 64 B lines, 64 sets | Purpose |
|---|---|---|
| Offset | low 6 bits | byte within the line |
| Set index | next 6 bits | which set |
| Tag | remaining high bits | which line within the set |

**sets = capacity / (line size × ways)**, so a 32 KB, 8-way cache with 64-byte lines has 64 sets, and a 48 KB, 12-way cache also has 64. With 64 sets and 64-byte lines, the set index repeats every 64 × 64 = 4,096 bytes.

Misses come in three kinds: **compulsory** (first touch), **capacity** (working set larger than the cache) and **conflict** (too many hot lines mapping to one set while others sit idle). Strides that are multiples of sets × line size, typically large powers of two such as 4,096 bytes, send every access to the same set. Only `ways` lines can coexist there, so a small working set misses as if the cache were tiny. Padding the stride by one line spreads the accesses over all sets.

**Hardware prefetchers** watch miss addresses and fetch ahead when they recognize a pattern: next-line, ascending or descending streams, and constant strides. They cannot predict data-dependent addresses, and many stop at 4 KB page boundaries. Regular access lets the prefetcher hide latency; irregular access exposes every miss.

## Worked example

A `float[1024, 1024]` stores rows 1,024 × 4 = 4,096 bytes apart. Walking down column `c` visits addresses `base + r × 4096 + 4c`, so every element maps to the same L1 set:

```csharp
const int N = 1024, Padded = 1040;     // 1040 × 4 = 4160 bytes = 65 lines per row
var m = new float[N, Padded];          // logical width N, physical width Padded
for (int c = 0; c < N; c++)
    for (int r = 0; r < N; r++)
        Process(m[r, c]);
```

| Row stride | Lines per row | Set advance per row | Sets used by 64 rows |
|---|---|---|---|
| 4,096 bytes | 64 | 64 mod 64 = 0 | 1 |
| 4,160 bytes | 65 | 65 mod 64 = 1 | 64 |

Sixteen extra floats per row (1.6% more memory) turn a one-set bottleneck into an even spread. On Linux the geometry is visible in sysfs:

```bash
cd /sys/devices/system/cpu/cpu0/cache/index0
cat size ways_of_associativity number_of_sets coherency_line_size
```

## Where this shows up today

As of November 2026, typical L1 data caches on x86-64 and Arm64 cores are 32 to 64 KB with 8 to 12 ways, so the 4,096-byte aliasing stride of this section is common; larger L2 and L3 caches have more sets and different strides, and some use hashed set indexing to blunt pathological patterns. Libraries for matrices, images and hash tables still pad or skew power-of-two dimensions for this reason.

## Pitfalls checklist

- Allocating matrices, image planes or per-thread buffers with power-of-two row sizes and walking them by column.
- Blaming capacity when a small set of hot lines collides in one set.
- Expecting the prefetcher to follow pointers or random indices.
- Benchmarking only one array size and missing the power-of-two cliff.

## Key takeaways

- sets = capacity / (line × ways); the set index is the bits just above the line offset.
- Strides that are multiples of sets × line size cause conflict misses.
- Padding a row by one line spreads accesses over every set.
- Prefetchers follow streams and constant strides, not data-dependent addresses.

## Sources

- Hennessy, J. L., and Patterson, D. A., *Computer Architecture: A Quantitative Approach* (cache organization, the three Cs).
- Drepper, U., "What Every Programmer Should Know About Memory" (2007) (associativity and prefetching).
- Intel, *Intel 64 and IA-32 Architectures Optimization Reference Manual* (hardware prefetchers).
