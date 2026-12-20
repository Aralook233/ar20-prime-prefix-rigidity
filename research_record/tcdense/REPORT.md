# Dense endpoint A_t: exact tests, a cyclic-quotient obstruction, and no proof

Date: 2026-12-20.  Agent: `ar20-tcdense`.
Work dir: `F:\GoldBach\markel-lean\ar20_work\tcdense`.
Scope: the specific t-dependent dense family of the wild report, not a
generic superset statement.

## 0. Bottom line

I did **not** prove `Pcond(A_t,t,D)` for all true prime exponents `t>55`, and
I did **not** refute it.

* The dense endpoint passed an exact GF(2) rank test for every true prime
  exponent `56 <= t <= 7000`: **1622 targets, rank = |A_t|-1 in all of
  them, 0 failures** (two independent implementations: Python big-int
  elimination up to 4500, C# bitmask elimination to 7000; the C# scan for
  4501..7000 is log `csharp_dense_4501_7000.out`).
* Stronger numerically: for all integer targets `5 <= t <= 999`, the only
  failures are inside `5..58`; **every t >= 59, true prime exponent or not,
  passed** in that range.  **Correction (see the addendum):** this all-t
  statement fails beyond 999; at `t=1146,1148,1151` (all non-admissible
  targets) it fails.  All admissible targets still pass.
* There is a real **obstruction to the natural residue-class proof**: the
  cyclic quotient modulo `M=3*5*7*11=1155` (variables on the 480 allowed
  residues, rows for all forbidden residue shifts, for any target residue
  `T in R`) has rank only **240 = |R|/2** for every one of the 480
  admissible T.  Its kernel is exactly the 240-dimensional space of
  functions invariant under `r -> 1152-r (mod 1155) = -3-r`, a fixed-point
  free involution preserving R.  Thus pure residue/Fourier/finite-state
  information loses at least `(|A_t|-1)-240` dimensions; the truncation
  window `[0,t)` is essential.  This is the residue-level shadow of the
  `p -> 2307-p` reflection obstruction of `finstate/REPORT.md`.
* A clean period-1155 rank-increment identity holds on the tested range:
  for all `59 <= t <= 300`, `rank B(A_{t+1155},t+1155)=rank B(A_t,t)+480`
  and `|A_{t+1155}|=|A_t|+480`.  If one could prove this identity together
  with a finite base of `t` in one period, it would prove the dense
  endpoint.  I did not prove the identity.

So the dense endpoint is supported by very strong finite evidence but
remains an unproved lemma; it cannot be inserted into TC as a theorem yet.

## 1. Definitions and the rank form used

`Allowed(x)` is the archive/Lean predicate with
`Q={3,5,7,11}`, `r_q=(q-3)/2`:
`x` is Allowed iff for no q in Q is `r_q < x` and `x mod q = r_q`.
With `r_3=0,r_5=1,r_7=2,r_11=4`, the small values `0,1,2,4` are allowed
(the exceptions requested in the task), and for `x>=5` Allowed(x) iff
`x mod q != r_q` for all q.  Indeed `x mod q != r_q` for all q defines
`R subset Z/1155`, `|R|=2*4*6*10=480`, and the forbidden residue set
`F=Z/1155 \ R` has size 675.  Then

```
A_t = {0,1,2,4} union { x in [5,t) : x mod 1155 in R }.
```

For `t>55` with `2t+3` prime, `t` itself is Allowed/Admissible: if
`t == r_q (mod q)` then `q | (2t+3)`, impossible since `2t+3>q` is prime.

With `S=A_t`, `n=|S|`, `D=max S` (observed `t-D in {1,...,7}` in the
scanned range), and

```
B(S,t) = { 1 <= k <= D : t-k not in S },
```

the row associated with k is the vector `r_k` on coordinates `p in S`

```
(r_k)_p = [p+k in S] + [p-k in S]      (over F2).
```

Then `dpair(S,w,k) = <w,r_k>`, and `Pcond(S,t,D)` says that a vector
supported on S orthogonal to all `r_k`, `k in B(S,t)`, is constant.
Equivalently (the standard kernel/rank duality; cf. wild report and
`Ar20Endpoint.lean: Pcond_iff_rank_B`)

```
Pcond(A_t,t,D)  <=>  rank_F2 { r_k : k in B(A_t,t) } = n-1.
```

Because `S=A_t` is exactly all Allowed points below t, for `k<=D` we have
`t-k not in S` iff `t-k` is not Allowed.  Thus
`B(A_t,t) = { t-x : x in F_t, g <= x <= t-1 }`, where `F_t` are the
forbidden integers below t and `g=t-D`.  This is the exact dense,
t-dependent family; no superset statement is asserted.

## 2. Exact computations

Code:

* `dense_scan.py` — builds `A_t` from the Lean `Allowed` predicate (with
  the four small exceptions), builds the B rows as Python integers and
  computes rank by exact GF(2) elimination.  It also returns a nullspace
  witness on failure.
* C# `..\tc\tc_dense.cs` (`tc_dense.exe`) — the TC agent's independent
  bitmask implementation; I ran it for `t=4501..7000` into
  `csharp_dense_4501_7000.out` (534 true targets, 0 failures).
* `cyclic_model.py`, `cyclic_model.out` — the mod-1155 quotient analysis
  of Section 3.

Results (all exact, no floating point):

| t range | true prime exponents tested | failures |
|---|---:|---:|
| 56..1000 (`dense_scan_1000.out`) | 274 | 0 |
| 1001..3000 (`dense_scan_3000.out`) | 479 | 0 |
| 3001..4500 (`dense_scan_4500.out`) | 335 | 0 |
| 4501..7000 (`csharp_dense_4501_7000.out`) | 534 | 0 |
| **total 56..7000** | **1622** | **0** |

Here `t` is counted as a true prime exponent iff `2t+3` is prime.  In
every tested case `rank = n-1`; the nullspace is the constants only.

Spot checks / anchors:

```
t=62:   n=29,  D=55,  |B|=31,  rank=28 = n-1
t=68:   n=32,  D=67,  |B|=36,  rank=31 = n-1
t=77:   n=35,  D=74,  |B|=42,  rank=34 = n-1
t=1000: n=419, D=998, |B|=581, rank=418 = n-1
t=2330: n=972, D=2329,|B|=1358,rank=971 = n-1
```

At `t=62`, `A_62` happens to equal the prime-exponent prefix `S_30`
(because `2x+3<=125` has no composite avoiding 3,5,7,11); so the base
case is also the known `Pm(30)` case.  At `t=68` etc. the dense set
strictly contains composite Allowed points.

The stronger all-integer observation (`dense_scan.py`, not part of the
final target count): scanning every `t=5,...,999` gave failures only at
`5 <= t <= 58` (53 of the 54 values; `t=49` passed), and **all t>=59
passed**.  This includes many t for which `2t+3` is composite.  **This
does not extend to all t; see the continuation addendum**, which records
non-admissible failures at 1146,1148,1151.

Also checked, as a structure probe: for all `t=59,...,300` (242 values,
true or not), `rank(t+1155) = rank(t) + 480` and
`|A_{t+1155}| = |A_t| + 480`.  Since all `t` there have rank `|A_t|-1`,
this says the nullity stays 1 under adding one full period.  **The
unrestricted all-t increment identity is false; the continuation
addendum gives counterexamples and the corrected admissible/admissible
version.**  The small block check at `t=62,68,77,1000` is also misleading
for the induction regime: those old t are `<1155`, so some `p-k` are
negative and the low block can reach rank 480.  For admissible old
`t` above 1155 the low block has rank 479, not 480; see the addendum.
The corrected Schur-complement formulation and further block-rank data
are in the addendum.

## 3. The cyclic-quotient obstruction (why a residue-class proof fails)

Let `M=1155`, `R` the 480 allowed residues, `F` the 675 forbidden
residues.  The natural residue-class/cyclic quotient of the dense
endpoint is:

```
variables w: R -> F2;
for every k in Z/M with T-k in F:
    sum_{p in R} w_p ( [p+k in R] + [p-k in R] ) = 0,      (C_T)
```

where `T = t mod M`.  For a true prime exponent `t>55`, `T in R`; rows
count `|F|=675`, columns `|R|=480`.

Computing this 675 x 480 matrix over F2 for *all* 480 choices of `T in R`
(`cyclic_model.py`) gives:

```
for every T in R:  rank(C_T) = 240,  nullity = 240.
```

The kernel has a clean description.  Put

```
rho(r) = 1152 - r  (mod 1155)  =  -3 - r.
```

`rho` preserves R, has no fixed point, and has 240 orbits of size 2.  Every
function on R invariant under `rho` is in the kernel, and the `rho`-
invariant subspace has dimension 240.  The invariant vectors are
linearly independent and the rank stays 240 after adjoining them to the
rows; hence the kernel is *exactly* this 240-dimensional subspace.  The
full cyclic row set (all k=1..M-1) has the same rank 240 and the same
kernel.

This is a concrete obstruction to any proof that only uses residue classes
modulo 1155, Fourier data on Z/1155, per-residue ranks, or an unweighted
finite-state summary: such a state cannot even separate the actual dense
system (rank `n-1`) from its cyclic quotient (rank 240).  The truncated
window is doing essential work.  Note also that
`2307 == -3 (mod 1155)`, so this `rho` is precisely the residue-level
action of the `p -> 2307-p` reflection used in the finstate audit
(`finstate/REPORT.md`, the allowed reflection pair with differing rank
vectors after adding x=1217).  Thus the cyclic kernel is not an artifact
of this computation; it is the same reflection that already showed the
per-residue rank vector is not a Markov transition state.  Adding the
actual window boundary raises the rank from 240 to `|A_t|-1` (e.g. 418
at t=1000, 971 at t=2330), so the gain is linear in t and boundary-driven.

## 4. Status and recommendation to the lead

* Dense endpoint: **unproved, not refuted**; exact evidence is very strong
  (`1622` true targets through 7000, plus all `t>=59` through 999).
* The naive residue-class/cyclic proof route is genuinely dead, with the
  explicit rank-240 kernel above.  Any continuation must use the actual
  cutoff `[0,t)` (positional/truncation data); comparing only residue counts
  or cyclic Fourier coefficients cannot work.
* The period-1155 rank-increment identity is the natural remaining lemma.
  If proved (with a finite base of one period), it proves the dense
  endpoint for all t and hence gives the first obligation of wild's TC;
  the second (deletion monotonicity) is being investigated separately by
  `tcmono`.  I have no proof of the increment identity at present.
* No archive Lean file was modified; no Lean formalization of these
  computations was made.

## 5. Files in this directory

* `dense_scan.py` — exact dense endpoint checker (Python).
* `dense_scan_1000.out`, `dense_scan_3000.out`, `dense_scan_4500.out` —
  Python scan logs, ranges 56..4500.
* `dense_scan_all_integers_5_999.out` — all-integer check 5..999; the
  failures are exactly in 5..58, every t>=59 passes.
* `csharp_dense_4501_7000.out` — C# scan log 4501..7000 (0 failures,
  534 true targets).
* `cyclic_model.py`, `cyclic_model.out` — mod-1155 quotient: all 480
  admissible targets have rank 240, kernel = rho-invariants (rho(r)=1152-r).
* `dense_scan_6000.out` — partial overlap run (not used for the totals).

---

## 6. Addendum (continuation): period-1155 increment, admissibility, and
##    the corrected Schur-complement obstruction

### 6.1 The unrestricted all-`t` increment identity is false

The earlier check `rank(t+1155)=rank(t)+480` covered only the tiny range
`t=59..300`.  Continuing the **all-integer** scan over `1000<=t<=1400`
(log `rank_identity_1000_1400.out`) gives:

```
t=1146: n=481, rank=478 (n-1=480);  t+M=2301: n=961, rank=957;  difference 479
t=1151: n=482, rank=478 (n-1=481);  t+M=2306: n=962, rank=956;  difference 478
t=1148: n=482, rank=480 (n-1=481);  t+M=2303: n=962, rank=960;  difference 480 (both fail)
```

All three `t=1146,1148,1151` are **not admissible** targets (for example
`1146 mod 3=0`, `1148 mod 11=4`, `1151 mod 5=1`), and none is a true
prime exponent.  On the whole range `1000<=t<=1400` these are the only
three dense-rank failures (`all_t_1000_1400_dense.out`): every admissible
target passed.  Thus:

* the unqualified "all `t>=59`" statement from the first part is correct
  only for `t<=999`; it is **false** from 1146 on (at non-admissible t),
* **the unrestricted all-t rank-increment identity is false**; its
  formulation must be restricted to admissible targets (or at least to
  the true prime exponents of the original question).

No counterexample among admissible targets was found.

### 6.2 Admissible targets: exhaustive positive scan through 8200

Using `admissible_dense.cs` / `admissible_dense.exe` (the C# exact bitmask
elimination, with the target-selection condition changed from `2t+3`
prime to `t` admissible), I scanned **every admissible integer target**,
not only true prime exponents:

| range | admissible targets tested | failures |
|---|---:|---:|
| 59..3000 (`admissible_dense_59_3000.out`) | 1222 | 0 |
| 3001..8000 (`admissible_dense_3001_8000.out`) | 2078 | 0 |
| 8001..8200 (`admissible_dense_8001_8200.out`) | 83 | 0 |
| **total 59..8200** | **3383** | **0** |

In every case `rank B(A_t,t)=|A_t|-1`.  A true prime exponent `t>55` is
admissible (if `t == r_q mod q` then `q | 2t+3`, impossible for the prime
`2t+3>q`).  Consequently, for every admissible `t<=7045` (hence every
true prime exponent `t<=7045`, and in particular all `t<=7000`) both `t`
and `t+1155` are in the scanned range, so

```
rank B(A_{t+1155},t+1155) = |A_{t+1155}|-1
                            = |A_t|+480-1
                            = rank B(A_t,t)+480.
```

So the period-1155 increment is confirmed for all true prime exponents
through 7045 (and for all admissible t through 7045); no admissible
counterexample was found.  This remains finite evidence, not a proof.

### 6.3 Correction: the low block has rank 479, not 480

The first part's block check at `t=62,68,77,1000` used old targets
`t<1155`; there `p-k` can be negative and the truncation happens to make
the low block rank 480.  In the actual induction regime `t>=M` (and
`t>=M+4`, to avoid the four small-value exceptions), the low block is
independent of the period index `a` and only depends on `b=t mod M in R`.

Write `t=aM+b`, `M=1155`, `R_b = {u in [0,M): b+u in R}` (`|R_b|=480`),
`F_b = {v in [1,M): b+v not in R}` (`|F_b|=675`).  The low rows are
`k=M-v`, `v in F_b`.  On the new block `p=t+u`, `u in R_b`, their entries
are

```
M_L(v,u) = [b+u+v in R] + [u<v and b+u-v in R].           (L)
```

Let

```
u*(b) = (1152-2b) mod M,      so that b+u* = rho(b) = 1152-b mod M.
```

For every `b in R`, `rho` preserves `R` and has no fixed point on `R`, so
`u*(b) in (0,M)`.  Every row (L) has equal entries in columns `u=0` and
`u=u*(b)` (the difference is the forbidden-shift term, which vanishes by
`rho`-invariance of `R`).  Hence the predicted vector
`z_b=e_0+e_{u*(b)}` is in the right kernel.

Exact computation over **all 480** `b in R` (`low_block_all_b.py`,
`low_block_all_b.out`) gives:

```
rank M_L(b) = 479 for all 480 admissible b;  nullity = 1;
the right kernel is exactly span{e_0+e_{u*(b)}}.
```

So the row space is the 479-dimensional "equal on the rho-pair" hyperplane
`z_b^perp`.  This is a finite (480-case) exact verification of the
low-block rank/kernel statement.  It also shows the earlier hope that the
low block alone eliminates all 480 new columns is impossible: it always
leaves the single reflection-pair direction `e_0+e_{u*}`.

More block data at admissible `t>=M` (all exact):

```
t=1217: n-1=508; low|H=479, low all=675 (independent), low|C0=508;
        shift|H=480, shift|C0=507, shift all=706; full B2 rank=988=columns.
t=2155: n-1=898; low|H=479, low all=675, low|C0=675;
        shift|H=480, shift|C0=897, shift all=1256; full B2 rank=1378=columns.
t=2330: n-1=971; low|H=479, low all=675, low|C0=675;
        shift|H=480, shift|C0=970, shift all=1358; full B2 rank=1451=columns.
```

(`full B2 rank = columns = |S'|-1`; the shifted rows are indexed by
`l+M`, `l in B(A_t,t)`, and the low rows by `k<=M`.  The low rows are
always independent; `shift|H` is always full 480.)

### 6.4 Corrected Schur-complement target

Eliminate the new block H using the shifted rows (`shift|H` is full rank
480).  The remaining rows are projections to the old columns C0:

```
t=1217: reduced low rank 508 (=full C0), reduced leftover shift rank 226,
        union rank 508 (=n-1);
t=2155: reduced low rank 675, reduced leftover shift rank 776,
        union rank 898 (=n-1).
```

Thus the Schur-complement lemma that is actually consistent with the data
is:

> After using the shifted rows to eliminate the new H block, the
> projected residuals of the low rows together with the leftover shifted
> rows span the full old column space `F2^{C0}` (rank `n-1`).

This is exactly equivalent to `rank B(t+M)=480+rank B(t)` for admissible
t.  It is **not proved** here.  The naive version "the low block has rank
480, so eliminate it" is false for `t>=M`; the kernel direction
`e_0+e_{u*(b)}` must be supplied by a shifted row (indeed `shift|H` has
full rank 480), and the hard part is the projected residual space on the
old columns.  Raw reduced rows are not permutations of old B rows and no
simple row-for-row identification was found.

### 6.5 Status of the requested lemma

* For **true prime exponents** (indeed all admissible targets), the
  increment identity is verified through true `t<=7045` / admissible
  `t<=7045`, with 0 counterexamples; no proof of it was obtained.
* For **arbitrary t**, the identity is false: `t=1146` has difference 479
  and `t=1151` has difference 478.  These are non-admissible composite-
  exponent targets, so they do not refute the true-prime-exponent lemma
  asked for, but they show that admissibility (or at least excluding
  those targets) is essential in any statement of the period-1155
  isomorphism.
* New finite proof input: the low-block rank-479/kernel statement is
  verified for all 480 admissible residue classes; the remaining
  difficulty is entirely the projected Schur-complement lemma of 6.4.

New files in this directory: `admissible_dense.cs/.exe` and
`admissible_dense_*.out`, `rank_identity_1000_1400.out`,
`all_t_1000_1400_dense.out`, `low_block_all_b.py/.out`,
`schur_explore.py`, `shift_elim_explore.py`, `membership_explore.py`.

---

## 7. Third continuation: search beyond 8200 and further structure observations

### 7.1 No admissible counterexample through 12000

Using an early-exit version of the admissible C# scanner
(`admissible_dense_fast.cs/.exe`; it returns as soon as rank reaches
`n-1`, which is the maximum possible because every distance row has even
weight), I extended the exhaustive admissible scan:

```
8201..12000: tested 1579 admissible targets, 0 failures
             (log admissible_dense_fast_8201_12000.out, 1233.6 s)
```

Together with Section 6.2, **every admissible integer target
`59 <= t <= 12000` passes**: 4962 targets, rank `|A_t|-1` in all cases.
Consequently the increment identity
`rank(t+1155)=rank(t)+480` holds for every admissible `t<=10845`, and
therefore for every true prime exponent `t<=10845`.  No admissible
counterexample was found, so the restricted lemma is not refuted.

Spot tests much farther out (single-target runs of the same exact code,
all passing):

```
t=9302, 9308, 9317, 10240 (a=8, b=62,68,77,1000)
t=11612,11618,11627,12550 (a=10, ...)
t=23162,23168,23177        (a=20, b=62,68,77)
t=57812,57818,57827        (a=50, b=62,68,77)
```

all have `rank=|A_t|-1` (the runs printed `DONE tested=1 fails=0`; no
failures).  These are not a systematic scan, only assurance that no
simple periodic-in-a failure appears.

### 7.2 A sharper combinatorial observation (unproved)

For admissible `t` at or above the modulus, order `B(A_t,t)` by increasing
`k`.  Exact tests at `t=1217,1223,2155,2330` give:

| t | n-1 | rank of first n-1 B rows | first rank reaches n-1 at B-index |
|---|---:|---:|---:|
| 1217 | 508 | 507 = n-2 | 512 |
| 1223 | 511 | 509 = n-2 | 514 |
| 2155 | 898 | 897 = n-2 | 898 |
| 2330 | 971 | 970 = n-2 | 971 |

So the first `n-1` rows by increasing `k` appear to have rank exactly
`n-2` (one dependency), and a few more rows (sometimes the very next
one) complete the rank.  In contrast, the contiguous prefix/suffix of
length `n-1` in the *old* smaller targets was not always full (and the
first dependency support is a dense, unstructured set of ~250 of the
`n-1` rows at t=1217).  This is a sharper finite-combinatorial target
than the block Schur statement, but I found no proof of the
"first n-1 rows have rank n-2" assertion either.

### 7.3 What remains

No structural proof of the projected-full-rank Schur lemma or of the
admissible period-1155 increment was obtained.  The strongest concrete
obstructions/results are now:

1. the unrestricted all-t increment is false (1146,1151);
2. the low block is rank 479 for every one of the 480 admissible residue
   classes, with kernel the reflection pair `e_0+e_{u*(b)}`;
3. exhaustive admissible verification through 12000 (and true-exponent
   increment through 10845), plus spot checks at a=20,50;
4. the corrected Schur target of Section 6.4 remains open.

New files: `admissible_dense_fast.cs`, `admissible_dense_fast.exe`,
`admissible_dense_fast_8201_12000.out`, `pivot_patterns.py`,
`prefix_dependency.py`.
