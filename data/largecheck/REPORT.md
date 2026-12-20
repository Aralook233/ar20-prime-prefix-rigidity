# AR20 actual-prefix exhaustive check to m = 100000

Work directory: `F:\GoldBach\ar20_largecheck` (2026-12-19/20, Asia/Shanghai).
Author: subagent `ar20-largecheck`.

## Verdict

**No counterexample found. The actual-prefix kernel/support-exclusion check is
now exhaustive for every `9 <= m <= 100000` (99992 values).**  This is finite
evidence only.  It does not prove `Pm` (the combinatorial row-spanning
invariant), nor the all-m statement.

For every m in 9..100000 the F2 rank calculation gives `rank = d-1` where
`d = floor(h/2)+1` and `h = deg gcd(A_m, A_m.reverse)`.  Equivalently, the
kernel of the symmetric-multiplier equations is exactly `span{H}`, so the only
`h`-symmetric `G` with `support(A0*G) subset support(A_m)` are `G=0` and
`G=H=H_m`.  In the archive terminology this verifies
`KernelSupportRigid (primePoly m)` for every 9 <= m <= 100000 (and hence the
literal AR20 rigidity at these m by the existing Lean theorem
`ar20_of_kernelSupportRigid`).

Record data: the overall maximum h over 9..100000 is **29 at m=45703**
(discovered in the 40001..50000 range; it disproved the previously observed
maximum 28).  The 60001..100000 range produces no h>29.  New high-h cases in
60001..100000 are h=26 at m=78498 and m=88037 (ties the h=26 occurrences at
24281 and 54358), h=25 at m=81793 (the only h=25 in the range), h=24 at
m=63497, 88094, 99743, and h=23 at m=97411.  All h>=23 pairs over 9..100000:
(29,45703); (28,15398), (28,18866); (26,24281), (26,54358), (26,78498),
(26,88037); (25,81793); (24,6330), (24,7541), (24,18244), (24,59018),
(24,63497), (24,88094), (24,99743); (23,29949), (23,45701), (23,52607),
(23,97411).

## Range summary

| range | #m | max h | candidate equivalents sum 2^d | wall time |
|---|---:|---:|---:|---:|
| 9..17000 (recheck) | 16992 | 28 (at 15398) | 230180 | 112.0 s, 10 threads |
| 17001..30000 | 13000 | 28 (at 18866) | 191580 | 597.3 s, 10 threads |
| 30001..40000 | 10000 | 22 (at 39472) | 105212 | 1062.2 s, 10 threads |
| 40001..50000 | 10000 | 29 (at 45703) | 130320 | 1723.8 s, 10 threads |
| 50001..60000 | 10000 | 26 (at 54358) | 132204 | 2522.0 s, 12 threads |
| 60001..70000 | 10000 | 24 (at 63497) | 90190 | 5182.5 s * |
| 70001..80000 | 10000 | 26 (at 78498) | 126302 | 3550.9 s * |
| 80001..90000 | 10000 | 26 (at 88037) | 144616 | 6525.1 s * |
| 90001..100000 | 10000 | 24 (at 99743) | 104574 | 6870.4 s * |
| **9..100000** | **99992** | **29 (at 45703)** | **1255178** | **~28146 s** |

*60001..100000 was one job (`Ar20Check.exe 60001 100000 12 200 main_out`,
12 threads); its total wall time was 22128.9 s (~6.15 h).  The starred rows are
differences between the cumulative completion times of each range's chunk
set, and sum to 22128.9 s.  Ranges before 60001 were separate jobs.  Total
cumulative wall time is ~28146 s (~7.8 h) under concurrent external load.

All 99992 statuses are `OK`; there are no gaps in m and no `COUNTEREXAMPLE` or
`DIVFAIL` rows.  For every m the recorded `rank` equals `d-1`.  The equivalent
candidate total `sum 2^d` counts all symmetric G, including the two trivial
solutions G=0 and G=H.

Histogram of h for 9..100000 (h: count):
0:20647, 1:24566, 2:27670, 3:6130, 4:9811, 5:1541, 6:4459, 7:402, 8:1764,
9:505, 10:1079, 11:247, 12:469, 13:107, 14:239, 15:49, 16:132, 17:26,
18:64, 19:12, 20:29, 21:5, 22:20, 23:4, 24:7, 25:1, 26:4, 28:2, 29:1.

New range 60001..100000 only: 40000 m, all OK, sum 2^d = 465682.  Its per-range
max h values are in the table; the only h>=25 cases there are h=26 at 78498,
88037 (plus h=25 at 81793).  In 90001..100000 the highest cases are h=24 at
99743, h=23 at 97411, h=22 at 99561.

## Exact method

`A_m = primePoly m = sum_{j=0}^{D} a_j X^j` over F2, where `a_j = 1` iff
`2j+3` is a prime in the first m primes (p_1=2 is ignored), `D=(p_m-3)/2`.
Let `H = gcd(A_m, reverse(A_m))`, `h=deg H`, `A0 = A_m/H`.

The `h`-symmetric polynomials (`reflect_h G = G`, `deg G <= h`) form a
`d`-dimensional F2 space (`d = floor(h/2)+1`) with basis

  `S_i = X^i + X^{h-i}` for `i < h-i`, and `S_{h/2} = X^{h/2}` if h is even.

Writing `G = sum_{i<d} g_i S_i`, the condition
`support(A0*G) subset support(A_m)` is equivalent to the homogeneous linear
system over F2:

  `sum_i g_i * ( a0_{e-i} + a0_{e-(h-i)} ) = 0`   for every `e in [0,D]` with `a_e=0`,

where a middle index `i=h-i` is used once, and out-of-range `a0_j` are zero.
The vector g corresponding to H itself is a nonzero solution (because
`A0*H=A_m`), so the rank is always <= d-1.  If the rank reaches d-1, the kernel
is one-dimensional and therefore exactly span(H): no nontrivial G exists.  If
all zero rows are used and the rank stays <= d-2, the kernel contains a
nonzero g different from the H vector, giving a genuine counterexample
(`E = A0*G` is nonzero, has support in A, and differs from A).

The implementation processes zero positions `e=0,1,2,...` and stops as soon as
rank reaches d-1 (the remaining rows cannot enlarge the rank further).  Across
the whole 9..100000 run the maximum number of rows processed for any single m
was 18 (sum over all chunks: 225251 rows for 99992 m).  The number of
candidate-equivalents covered, `sum 2^d`, is 1255178.

Implementation: single C# file `Ar20Check.cs`, compiled with the .NET
Framework 4.x `csc.exe /unsafe /optimize+ /platform:x64`.  Word-parallel GF(2)
polynomial Euclid (incremental A_m, reversed A, gcd, exact division, rank), no
external libraries.  It works in chunks of 200 m: each chunk is written
atomically to `main_out/chunk_<lo>_<hi>.txt`, completed chunks are skipped on
restart, and per-chunk progress is appended to `main_out/progress.log`.
Rows in each chunk file are `m h d rank status`; the merged sorted table is
`ar20_check_9_100000.tsv` (99992 rows).

Reproduce (same output directory; existing complete chunks are skipped):

```
cd F:\GoldBach\ar20_largecheck
C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe /nologo /unsafe /optimize+ /platform:x64 /out:Ar20Check.exe Ar20Check.cs
.\Ar20Check.exe 9 17000 10 200 main_out
.\Ar20Check.exe 17001 30000 10 200 main_out
.\Ar20Check.exe 30001 40000 10 200 main_out
.\Ar20Check.exe 40001 50000 10 200 main_out
.\Ar20Check.exe 50001 60000 12 200 main_out
.\Ar20Check.exe 60001 100000 12 200 main_out
```

The ranges through 50000 used 10 worker threads; 50001..100000 used 12.
Hardware: Intel i5-10400F (6 physical cores, 12 logical), with other load on
the machine.  Memory use is tiny (a few arrays of about `D/64` u64 words per
worker; < a few MB per thread).  The dominant cost is the classical O(D^2/64)
GF(2) Euclid; the rank step is negligible.

## Validation evidence

* h values agree with the previously stored `dir1\hvals_30000.txt` for all
  29992 m in 9..30000: 0 mismatches (includes the whole old 17000 range).
* Many h values were recomputed independently in Python (ordinary base-2
  big-integer polynomial gcd), including `h(45703)=29`, `h(54358)=26`,
  `h(78498)=26`, `h(88037)=26`, `h(81793)=25`, `h(99743)=24`, `h(97411)=23`.
* Independent Python direct enumeration (Gray code over all symmetric G) for
  high-h cases, all passing with no nontrivial solution:
  - m=45703 (h=29, d=15, all 32768 G),
  - m=18866 (h=28, d=15, all 32768 G),
  - m=24281 (h=26, d=14, all 16384 G),
  - m=54358 (h=26, d=14, all 16384 G),
  - m=78498 (h=26, d=14, all 16384 G),
  - m=88037 (h=26, d=14, all 16384 G),
  - m=81793 (h=25, d=13, all 8192 G),
  - m=59018 (h=24, d=13, all 8192 G),
  - m=99743 (h=24, d=13, all 8192 G),
  - m=45701, 52607, 97411 (h=23, d=12, all 4096 G),
  - m=39472 (h=22, d=12, all 4096 G),
  - every m=17001..17100 (all G), and every m=9..100 (all G).
* Independent Python full-row-rank checks (all zero rows, no early stopping):
  m=39472 gives full rank 11 = d-1 (197115 zero rows); m=54358 gives full rank
  13 = d-1 (280952 zero rows); m=88037 gives full rank 13 = d-1 (477997 zero
  rows); m=9..30 full rank equals d-1 for every m.
* Positive control for the counterexample detector: the same code flags the
  known non-rigid small cases m=4 and m=8 as `COUNTEREXAMPLE` (rank < d-1).
* Independent Python candidate enumeration agrees on all tested ranges and
  cases.

Validation scripts in the work directory: `validate_brute.py` (m=9..100),
`validate_brute_big.py` (m=17001..17100), `brute_gray.py` (generic single-m
Gray-code enumeration; used for the high-h cases), `validate_rank.py` (full
rank small m), `validate_fullrank.py` (full rank larger m), `summarize_all.py`,
`merge_and_stats.py`, `range_times.py`.

**Caveat:** This is a finite numerical verification, not a proof.  The
statement actually checked is `KernelSupportRigid (primePoly m)` (support
exclusion for the symmetric kernel), which is the actual-prefix residual used
in the archive's finite scans; it is not a computation of the combinatorial
`Pm` row-spanning invariant.  Nothing here proves h is bounded or that the
pattern extends beyond m=100000.  In particular the observed record h=29 at
m=45703 shows h beyond 30000 is not bounded by the previously observed maximum
28.  No range beyond 100000 was attempted.

## Files

* `Ar20Check.cs`, `Ar20Check.exe` - checker source/binary.
* `main_out/chunk_*.txt` - per-chunk raw certificates (500 files); `main_out/progress.log`.
* `ar20_check_9_100000.tsv` - merged sorted certificate (m, h, d, rank, status); SHA256 `fdaa173e3e28e8d2501adce661c86c224956e64d22b2228b0d629ceba2d9d5c5`.
* `main_out/summary.json` - aggregate statistics.
* `summary_print.txt`, `range_times.py` - summary printout and per-range timing extraction.
* `to100k_out.console.log` - console log of the 60001..100000 job.
* Validation scripts listed above and their outputs in this directory.
