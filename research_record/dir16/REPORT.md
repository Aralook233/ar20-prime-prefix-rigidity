# AR20 dir16 — uniform rank certificates from finite rank data

Date: 2026-12-19. Work directory:
`F:\GoldBach\markel-lean\ar20_work\dir16` (all new files; nothing else changed).

Inputs read: `ar20_archive/README.md`; `dir1/ROUND2_BOUNDFREE_NOTES.md`,
`dir1/ROUND3_NOTES.md`, `dir1/SMOOTH_HYPOTHESIS_REPORT.md`;
`redteam/REDTEAM_NOTES.md`; `dir5/ROUND5_PRIMITIVE_BOUNDARY_NOTES.md`;
`dir12/REPORT.md`; plus `AR20_GENERAL_NOTES.md` and `dir11/DIR11_FOLDED_REPORT.md`
for the folded formulation.

## Short verdict

**No uniform row/column certificate exists in the tested range, and no
simple factorised symbolic minor was found.**  The finite data says the
witness basis is genuinely H-dependent:

* no fixed set of `m = h/2` row indices is a basis for all `H` for any
  `h = 8..30` at the relevant window (exhaustive for h=20,22,24 after a
  forced/forbidden reduction; a one-line loop/coloop contradiction for
  h>=26; exhaustive for h<=18 at N=56);
* even a fixed *spanning* set of rows has to contain almost all zero rows:
  the exhaustive minimum is 17 of 19 rows at h=20 (N=40) and 18 of 22 at
  h=22 (N=44); greedy irredundant spanning sets at N=56 have size
  17,19,21,22,25,27 for h=20,22,24,26,28,30 (from z=28,28,28,28,28,32);
* conditioning on **any single coefficient** of H does not help: all
  one-coefficient cells at h=20,22,24 were exhaustively checked and every
  cell has no common row basis;
* the determining minors look like generic Boolean functions: for all 97
  greedy bases at h=20 the ANF degree is 9 or 10 (m=10) and none has an
  affine-linear factor (no zero hyperplane); the same holds on sampled
  bases for h=16,18 and random bases;
* the most frequent basis covers only 358/1024 H at h=20 and 9348/32768
  at h=30; there are 97..495 distinct greedy bases and 483..12046 distinct
  greedy pivot-column sequences for h=20..30.

So the finite rank lemma cannot be certified by a single fixed
`m x m` minor, by a fixed small row set, or by a one-coefficient case
split.  A proof has to use H-dependent row selection/reduction (or a
global argument not of the fixed-minor form).

All these are computational no-go statements for certificates.  No proof
of the uniform all-h rank lemma is claimed; the all-h statement remains
open.

---

## 1. Setup and sanity checks

`h=2m` even, `H` palindromic monic of degree h (`H_0=H_h=1`, middle free
bits `H_1..H_m`; `2^m` choices).  Let

```
a_n = [2n+3 prime],   Z = Z(h,N) = { n <= N : a_n = 0 },
A0 = A/H mod X^{N+1}.
```

Basis of the symmetric `G` space: `e_j = X^j + X^{h-j}` (j<m), `e_m=X^m`;
variables `g_0..g_m`.  The row for the equation at n is
`r_n = ([X^n] A0 e_j)_j` (bits 0..m).  For every H the vector
`(H_0,...,H_m)` lies in the kernel, so rank <= m, and `W(H) <= N` iff
`rank{r_n : n in Z, n<=N} = m`.

Sanity checks performed by `core16.py` / `stats1.py`:

* `W` maxima over even h: h=20:37, 22:44, 24:44, 26:48, 28:56, 30:58.
  These reproduce dir5's table exactly.  Equality cases: h=22 at
  `H=0x405d01`, h=28 at `H=0x1169b2d1` (the known boundary orbits).
* h=20..30 at N=2h: 1024, 2048, 4096, 8192, 16384, 32768 H, all full
  rank (0 failures).  At N=2h, h=12,14,16,18 leave 4,4,9,9 H with rank
  < m (the known 58 total boundary exceptions through h=28).
* For h=20..28 the greedy-basis diversity numbers at N=2h and at N=56
  coincide (the extra rows are never reached before rank m).

The scripts are pure Python (py -3) and use the core from dir12 only as
an independent convention check.

---

## 2. No fixed row basis — the main no-go

### 2.1 Forced/forbidden rows (loops and coloops)

Fix h,N and the matroid on ground set Z given by the `r_n` for a given H.
For a single H:

* `n` is a **loop** if `r_n = 0` (belongs to no basis);
* `n` is a **coloop** if `rank(Z\{n}) = m-1` (belongs to *every* basis).

Let `L = union_H loop(H)` and `F = union_H coloop(H)`.  A common basis
`R` (size m, basis for every H) must satisfy `F subset R` and
`R cap L = empty`.  Therefore:

* if `F ∩ L != empty`, **no common basis exists** (one H forces the row,
  another kills it);
* otherwise test all `R = F ∪ S`, `S subset Z\(F∪L)`, `|S|=m-|F|`.

`commonbasis.py` implements exactly this; the candidate counts below are
the exact number of remaining `S` tested.

| h | N | \|Z\| | \|L\| | \|F\| | F∩L | remaining candidates | result |
|---:|---:|---:|---:|---:|---:|---:|---|
| 8  | 56 | 28 | 14 | 0 | 0 | 1001 | no |
| 10 | 56 | 28 | 12 | 0 | 0 | 4368 | no |
| 12 | 56 | 28 | 11 | 0 | 0 | 12376 | no |
| 14 | 56 | 28 | 15 | 0 | 0 | 1716 | no |
| 16 | 56 | 28 | 14 | 0 | 0 | 3003 | no |
| 18 | 56 | 28 | 12 | 1 | 0 | 6435 | no |
| 20 | 40 | 19 | 7 | 9 | 4 | — | no (F∩L={15,21,26,30}) |
| 20 | 56 | 28 | 11 | 1 | 0 | 11440 | no |
| 22 | 44 | 22 | 8 | 11 | 5 | — | no (F∩L={12,15,30,33,44}) |
| 22 | 56 | 28 | 10 | 1 | 0 | 19448 | no |
| 24 | 48 | 25 | 6 | 6 | 1 | — | no (F∩L={30}) |
| 24 | 56 | 28 | 7 | 2 | 0 | 92378 | no |
| 26 | 52 | 26 | 8 | 16 | 6 | — | no (F∩L nonempty) |
| 26 | 56 | 28 | 10 | 7 | 3 | — | no (F∩L={31,33,44}) |
| 28 | 56 | 28 | 14 | 15 | 10 | — | no |
| 30 | 60 | 32 | 13 | 6 | 3 | — | no (F∩L={21,57,58}) |

Remarks.

* For h=26,28,30 the contradiction is already one line: e.g. at h=26,
  row 31 is identically zero for `H=0x5ceab9d` (loop) and is in every
  basis for `H=0x4de03d9` (coloop: rank(all except 31)=12 < 13), so no
  common basis.  Analogous verified witnesses: h=28 row 15
  (loop H=0x1b6f1edb, coloop H=0x13100119); h=30 row 21 (loop
  H=0x69d2a5cb, coloop H=0x58ebeb8d).
* At h=20,22,24 at N=56 the exhaustive candidate lists (11440, 19448,
  92378) all fail.  So even *after* removing forced/forbidden rows there
  is no common basis.
* At h=20,22 at N=2h the forced/forbidden contradiction is immediate.
* h=8..18 at N=56 were also checked exhaustively (no common basis), so
  this is not just a large-h phenomenon.

Verdict: **there is no function R(h) (a fixed m-subset of row indices
depending only on h) that is a basis for every palindromic H for any
tested h <= 30.**  This covers both the N=2h window (h>=19) and the
actual lemma window N=max(56,2h).

### 2.2 Column minors: why a fixed minor cannot be the certificate

Let R be any m-row set and let `D_j(H)` be the determinant of the
m x m submatrix using rows R and all columns except j (columns are
variables `g_0..g_m`).  If R is a basis for H then the m x (m+1) matrix
has right kernel `span(h)` where `h=(H_0,...,H_m)`; the vector of
maximal minors is proportional to h:

```
(D_0(H),...,D_m(H)) = c_R(H) * (H_0,...,H_m),      H_0 = 1.
```

So `D_0(H)=c_R(H) != 0` exactly when R is a basis, and
`D_j(H)=D_0(H) H_j` for j>0.  Consequently:

* a fixed R gives a nowhere-zero minor D_j for all H only if R is a
  common basis — ruled out above;
* for j>0 there is an additional uniform obstruction: `H_j=0` is
  possible (H=1+X^h has all middle folded coefficients 0), so D_j
  vanishes for that H for *every* R.

Thus no single fixed row+column minor works uniformly.  This is not a
contingent computation: the common-basis no-go is the only issue for
j=0; j>0 fails even if one had a common basis.  One can always take
j=0 *if* a basis R for the given H is known — the whole content is the
H-dependent choice of R.

### 2.3 Uniform spanning sets must be nearly everything

A weaker certificate is a fixed set R (size >= m) whose rows have rank m
for every H (pivots may depend on H).  It is not a single minor but a
"fixed linear-system submatrix" certificate.  Exact results:

* h=20, N=40 (z=19,m=10): scanning all k-subsets: no spanning set for
  k<=16; at k=17 there are 8, e.g. `[3,6,9,11,12,15,16,18,21,24,26,
  27,30,31,33,36,37]`.  So min size = 17/19 (only two rows may be
  dropped).
* h=22, N=44 (z=22,m=11): none for k<=17; at k=18 there is exactly one,
  `[6,11,12,15,18,21,23,24,26,27,30,31,33,36,37,39,41,44]`
  (z-4 rows).
* At N=56 (h=20,22,24,26,28) and N=60 (h=30), greedy deletion from Z in
  six different row orders gives irredundant spanning sets of sizes:

  | h | 20 | 22 | 24 | 26 | 28 | 30 |
  |---:|---:|---:|---:|---:|---:|---:|
  | z | 28 | 28 | 28 | 28 | 28 | 32 |
  | sizes found | 17-18 | 19-20 | 21-22 | 22-24 | 25-26 | 27 |

  i.e. even at the larger lemma window a uniform spanning set must keep
  60-85% of the zero rows.  (These are upper bounds on the minimum from
  greedy deletion, not claimed optimal; the exact optimality for h=20,22
  is at the smaller windows above.)

Simple h-only candidates also fail (counts = #H spanned):

| candidate R | h=20 (N=56) | h=30 (N=60) |
|---|---:|---:|
| first m zero rows | 358/1024 | 9348/32768 |
| last m zero rows | 279/1024 | 9494/32768 |
| rows n≡0 mod 3 | 1015/1024 | 32008/32768 |
| rows n≠0 mod 3 | 351/1024 | 0/32768 |
| even n / odd n | 971,968 /1024 | 18856,19118 /32768 |
| n>h | 1024/1024 | 28458/32768 |
| n<=h | 0/1024 | 0/32768 |

`n>h` happens to be uniform only at h=20; it fails at h=22 (2042/2048)
and later.  The mod-3 row set alone fails for a handful of H at h=20
(1015/1024) and later (e.g. h=28: 15599/16384).  Full tables:
`pattern_tests_a.log`, `pattern_tests_b.log`.

---

## 3. Specificity statistics — how varied the witnesses are

For h=20..30, all H, N=2h (for h=20..28 the pivot-statistics at N=56
are identical because W<=2h).  "greedy basis" = lexicographically first
basis by row index (elimination over n in increasing order); "pivot
columns" = its pivot-column sequence.

| h | #H | W range | #distinct W | most frequent basis (count) | distinct greedy bases | distinct pivot-col seqs | #H with a coloop |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1024 | 23–37 | 9 | 358 | 97 | 483 | 24 |
| 22 | 2048 | 24–44 | 12 | 623 | 143 | 735 | 19 |
| 24 | 4096 | 26–44 | 11 | 1268 | 186 | 1028 | 17 |
| 26 | 8192 | 27–48 | 13 | 2346 | 267 | 2899 | 42 |
| 28 | 16384 | 30–56 | 13 | 4657 | 384 | 6653 | 55 |
| 30 | 32768 | 31–58 | 16 | 9348 | 495 | 12046 | 7 |

The most frequent basis is the first-m-rows basis; its count equals the
number of H attaining the minimal possible W.  It covers only ~30% of H.
Distinct greedy bases grow roughly linearly in #H/log; distinct pivot
column sequences grow much faster (12046 at h=30).  Coloop rows occur
for a nonzero fraction of H at every h (24,19,17,42,55,... H);
the union of loop rows also grows (|L| = 11,10,7,10,14 at N=56 for
h=20,22,24,26,28).

We also checked how many bases are needed to cover h=20 H-space by
"good-basis sets":

* using only the 97 greedy bases: coverage max 363, greedy set cover
  needs 29; ILP optimum over this family is 26 (so no short list from
  the greedy family; pysat Cadical, `cover.py`);
* h=22, 143 greedy bases: coverage max 670, greedy cover 37, ILP
  optimum 33;
* but random m-row sets are bases too: 3000 random bases at h=20,N=40
  have mean coverage 299.6/1024 (~29%), max 369, and a greedy cover
  from that sample has size **11** covering all 1024 H.  300 sampled
  bases suffice for a cover of size 12.  So the minimum size of a
  covering list of bases is at most 11 (probably around 10) — far from
  1, and the list is unstructured.

So even the "finite list of t fixed minors whose nonzero sets cover
H-space" route needs t ~ 10 at h=20; no small structured list emerged.

---

## 4. Conditioning on coefficients of H

A "certificate depending on a few coefficients" would partition H-space
by those coefficients and use a fixed basis in each cell.  We tested:

* **single coefficients** `H_j` (j=1..m), i.e. every 2-cell partition:
  * h=20, N=56: 10 coefficients, 20/20 cells exhaustively NO
    (`conditioned.py`; limit 500000, no unknown).
  * h=22, N=56: 11 coefficients.  With limit 500000, 18/22 cells NO and
    4 cells UNKNOWN (totals 646646, 646646, 1144066, 646646).  Re-run
    with limit 1.5M: all four exhausted and eliminated (after 10-12 H
    each) → **22/22 cells NO** (`resolve_cell22.log`).
  * h=24, N=56: all 24 cells of all 12 coefficients exhausted (limit
    3M) → **all NO** (`cond24_singles_big.log`).
  So for h=20,22,24 no rule of the form "look at one coefficient of H,
  pick a fixed row basis" can work.
* **pairs** at h=20, N=56: 45 pairs, 180 cells.  With limit 500000:
  39 cells NO, 141 UNKNOWN, 0 YES (`cond_h20_N56_pairs.json`).  The
  unknown cells have C(pool,need) up to 5.3M; not resolved here.  No
  YES was found in any resolved cell, but the pair case is inconclusive.

We did not find any coefficient-conditioned pattern; the single-coefficient
case is a clean exhaustive no-go for h<=24.

---

## 5. Algebraic structure of the minors

For a fixed basis candidate R define the Boolean function
`D_R(H) = 1` iff R is a basis for H (equivalently the minor dropping
column 0 is nonzero).  We computed its truth table over all H (H=mask
0..2^m-1) and its algebraic normal form (ANF), and tested whether its
zero set contains an affine hyperplane (which is necessary for a
factorisation into affine-linear factors).

* h=20, all 97 distinct greedy bases: ANF degree 9 for 45 and degree 10
  for 52 (m=10); **0/97** have an affine hyperplane factor.  Coverage
  ranges 257..363.
* h=16 top bases: ANF degrees 7,8,8; h=18 top bases: 9,8,9; h=20 top
  and random bases: 9,9,10,10; h=12 top bases: 5 or 6; h=14: 6 or 7.
  In none of these does the zero set contain an affine hyperplane
  (`minor_anf*.log`, `anf_all_greedy20.log`).
* Coverage of the top basis: 23/64 (h=12), 39/128 (h=14), 92/256
  (h=16), 179/512 (h=18), 358/1024 (h=20); all far from 1.

So sampled minors behave like generic high-degree Boolean functions;
there is no sign of a simple product-of-linear-forms or low-degree
criterion.  This kills the "symbolic minor with a simple factor"
heuristic in the tested range (at least for the natural/greedy bases;
not a proof about all conceivable minors).

---

## 5b. Row-operation note (h-parametrized convolution identity)

A natural "h-parametrized row operation" is the convolution by H.  Since
`H * (A0 e_j) = A e_j` one has, for every n, column j and H,

```
sum_{i=0}^h H_i * r_{n-i}(j) = [X^n] A e_j
      = a_{n-j} + a_{n-h+j}   (j<m),      a_{n-m}   (j=m),
```

with `r_k=0` for k<0.  This was verified numerically for h=20
(`check_recurrence.py`).  For n with `a_n=0` this is **not** a homogeneous
relation among Z-rows: the right side is a known nonzero forcing term
(e.g. for j=0 it is `a_{n-h}`).  So the convolution identity gives a
known-forcing recurrence `r_n = w_n + sum_{i>=1} H_i r_{n-i}` but no
certificate that reduces the rank question to a fixed subset of rows.
We did not find an h-parametrized row-operation identity that proves
independence of m observed rows for all H.

## 6. Files (all in dir16)

| file | content |
|---|---|
| `core16.py` | F2 utilities: rows, ranks, W |
| `stats1.py`, `stats1_h*.json`, `stats1_all.log` | W histograms, greedy pivot sets/cols, coloop counts |
| `candidates.py`, `candidates2.py` | first (wrong-direction) loop/coloop exploration |
| `commonbasis.py`, `commonbasis_*.json`, `commonbasis_a.log`, `commonbasis_small.log` | correct forced/forbidden common-basis search |
| `span_min.py`, `spanmin_*.json`, `spanmin_a.log` | exact minimum uniform spanning set at N=2h for h=20,22 |
| `greedy_span.py`, `greedyspan_*.json` | greedy deletion spanning sets at the lemma windows |
| `conditioned.py`, `cond_*.json`, `cond_*_singles.log`, `resolve_cell22.*`, `cond24_singles_big.*` | coefficient conditioning tests |
| `pattern_tests.py`, `pattern_tests_*.log` | structured row-set candidates (first/last m, mod3, parity, n>h, Q11) |
| `minor_anf.py`, `minor_anf_big.py`, `minor_anf_*.log`, `anf_all_greedy20.py/.log` | ANF degree and affine-factor tests |
| `cover.py`, `cover_*.json`, `cover_a.log` | set covers of H-space by greedy bases (greedy+ILP) |
| `random_cover.py`, `random_cover_h20_N40.json` | sampled bases; 11-base cover of all 1024 H at h=20 |
| `stats_N56.*` | confirmation that pivot diversity at N=56 equals N=2h for h=20..28 |

Reproduce representative commands (from dir16, `py -3`):

```
py -3 commonbasis.py 20:56 22:56 24:56 26:56 28:56 30:60
py -3 span_min.py 20:40 22:44
py -3 greedy_span.py 20:56 22:56 24:56 26:56 28:56 30:60
py -3 conditioned.py 20 56 singles
py -3 minor_anf_big.py
py -3 anf_all_greedy20.py
```

## 7. Conclusion / what remains open

The finite data does not support a uniform certificate of the simple
forms asked about:

* fixed row set (m-subset): no, at every h=8..30 tested;
* fixed m x m column minor: no by the Plücker identity + common-basis
  no-go (and j>0 fails identically because H_j can be 0);
* fixed small spanning row set: no; minimum universal spanning sets are
  17/19, 18/22 at h=20,22 and greedy sets are 60-85% of Z at h<=30;
* conditioning on a few coefficients: exhaustive no for all single
  coefficients at h=20,22,24; pairs inconclusive (no YES);
* simple symbolic factor: no affine hyperplane factor in any sampled
  minor; ANF degrees are near m;
* a short finite list of bases covering H-space: at least 11 at h=20 (a
  random 3000-sample gives 11), far from 1.

Hence the remaining proof cannot be a fixed-small-minor argument; it must
exploit H-dependent row selection / reduction (or a genuinely global
argument).  Any all-h proof still has to be found; the exhaustive
verification of the rank lemma itself (h<=56) is unchanged from the
archive.
