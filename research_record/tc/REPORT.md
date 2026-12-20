# TC (target-order-complete) attack: verification, exhaustive search, obstruction

Date: 2026-12-20. Work dir: `F:\GoldBach\markel-lean\ar20_work\tc`.
Input: `ar20_work/wild/REPORT.md`, archive `ar20_archive/README.md`
(AUDIT VERDICT), `ar20_work/audit/AUDIT_REPORT.md`, Lean `Pcond` in
`Ar20Endpoint.lean`.

## 0. Bottom line

TC was **not proved and not refuted**.  All reported F2 ranks and the
repair behaviour of the wild report reproduce exactly.  The t-complete
search was substantially widened (all optional positions up to t-1,
including the top window that the wild random script leaves out):

* exhaustive search of every t-complete set for every true target
  t <= 295: 2,121,728 sets, 0 failures (the run was then stopped with
  targets 298,299 unfinished; total for t<=300 would be 3,219,073);
  separate exhaustive runs for t=305,307,308 were started but had not
  flushed a result before wrap-up;
* the maximal t-complete set A_t (dense endpoint) passes for every true
  target t <= 5000, and the continuation reached t=8002 with 0 failures
  before wrap-up;
* all one-point additions B_t u {x} pass for every optional x and every
  true target t <= 1000 (12994 tests), and for t=2330 (343 tests);
* randomized t-complete sets including the previously untested top
  optional points pass at t=1000,2000,2330,3002,5002,8002 and across
  sampled target ranges;
* no failure was found.

The exact remaining gap is a genuine global rank/monotonicity statement.
The only reduction I found is the one in the wild report: dense endpoint
plus deletion monotonicity for optional composite-Allowed points implies
TC.  Neither part is proved.  Deletion monotonicity is *not* a formal
consequence of the known one-step lemma; the naive proof is explicitly
invalid because the rows of S u {x} are the modified rows
`(d_k^S + [x-k in S] e_{x-k}, [x-k in S])`, not the embedded old rows
(see the dir15 retraction).  TC also implies `Rigid(S u {t})` for all
t-complete S (Dir15Block.extension_of_P), but the converse fails (the
audit S has non-Rigid Pcond but Rigid(S u {t})), so that route does not
give an equivalence.

## 1. Definitions used (identical to the wild report and Lean)

* true prime exponent: `2x+3` prime.
* `Allowed x`: no q in {3,5,7,11} has `x > (q-3)/2` and `x = (q-3)/2
  (mod q)`; equivalently `gcd(2x+3, 1155)=1` (the small points x=r_q
  equal q and are allowed).
* `B_t={x<t: 2x+3 prime}`, `A_t={x<t: Allowed x}`.
* S is **t-complete** iff `B_t subset S subset A_t`; `D=max S<t`.
* Pcond(S,t,D): every w:S->F2 orthogonal to all distance rows
  `d_k^S(p)=[p-k in S]+[p+k in S]` for `1<=k<=D`, `t-k not in S`, is
  constant.  Equivalently (exact) the B-row matrix has rank |S|-1.

## 2. Reproduction of the wild report

`tcomplete_checks.py` (bundled Python, ar20lib) reproduces:

```
audit S n,D 861 2309 rank/n-1 at t=2330 (859, 860)
true prime exponents in (D,t): 2317,2318,2320,2323,2324,2327 ; target 2330
audit S at 2317: (860,860) P true
audit S+{2317} at 2330: (861,861) P true
audit S+all six at 2330: (866,866) P true
A_2330: n=972, D=2329, rank=971=n-1
```

I additionally checked `audit S + B_t` at every intermediate true target
`t=2317,2318,2320,2323,2324,2327,2330` (adding all true primes below the
target at each step): all pass.  So the repair is not an artifact of
only looking at the final target 2330.

## 3. New exhaustive verification for TC

`tc_exhaustive.cs` enumerates all subsets of the optional positions
`C_t = A_t \ B_t` for each true prime-exponent target t, i.e. every
t-complete S for that t, and computes the exact F2 rank.  This includes
optional points above `max B_t` (for example x=2329 at t=2330), which
the wild randomized script does not sample because it sets
`C=[x for x in range(56,D0+1)]` with `D0=max B_t`, and the dense-endpoint
script tests only the maximal set.

* `t=56..250`: 66 true targets, 48769 t-complete sets, **0 failures**
  (30.4 s).
* `t=251..295`: continuation in `tc_exhaustive_300.out`; cumulative
  2,121,728 sets reached by t=295 with 0 failures.  (The run was stopped
  at that point; targets 298,299 were still running.)
* separate exhaustive runs for `t=305,307,308` (optional count 20 each,
  1,048,576 sets each) were started but yielded no flushed result before
  the wrap-up; no output file was written.

These are exact Gaussian eliminations over F2 on Python/C# integer
bitmasks, independent of `ar20lib.py` for the C# runs.

## 4. Dense endpoint A_t

`tc_dense.cs` tests `A_t = {x<t: Allowed(x)}` for every true target.
`t=56..2500`: 640 targets, 0 failures, 27 s (`tc_dense_2500.out`).
`t=2501..5000`: 559 targets, 0 failures
(`tc_dense_5000.out`).  A further run to 10000 is
`tc_dense_10000.out`; it had reached t=8002 (1834 true targets in
total for 56..8002, 0 failures) at the time of writing.  This is the
"dense endpoint" of the wild report's route, only at the maximal
t-complete set.

## 5. Sparse perturbations of the actual prefix

For each true target t, `tc_add1.cs` tested every set `B_t u {x}` with x
an optional composite-Allowed position (all x<t, including top-window
points).  `t=56..1000`: 274 targets, 12994 tests, 0 failures
(`tc_add1_1000.out`).  At t=2330: all 343 optional x give rank 629
(`n=630`), 0 failures (independent Python run, 289 s).  So no single
optional addition breaks Pcond at these targets.

## 6. Random t-complete sets including the top optional window

`tc_random.cs` (seeded) picks p in
{0,.01,.03,.07,.15,.3,.5,.7,.85,.95,.99,1} and includes each optional
position independently with probability p, for all optional positions
`x<t` (not only `x<=max B_t`).

| target(s) | trials | failures |
|---|---:|---:|
| t=1000 | 300 | 0 |
| t=2000 | 300 | 0 |
| t=2330 | 300 | 0 |
| t=3002 | 100 | 0 |
| t=5002 | 50 | 0 |
| t=8002 | 12 | 0 |
| all true t in 301..1000 | 776 (4 each) | 0 |
| all true t in 1001..2000 | 496 (2 each) | 0 |
| all true t in 2001..3000 | 231 (1 each) | 0 |

At t=2330 the total optional count is 343 (not 342: 2329 is Allowed
composite and lies above max B_t=2327; the wild random script's
`C=[56..2327]` count is 342).  Its 343 single additions and 300 random
sets cover 2329; no failure.

Targeted tail tests: for the true targets with the largest number of
Allowed-composite positions above D0=max B_t (t=269,452,542,637,679,
827,845,964,985,1250,1498,1580,1648,2429,4249; tail size up to 6),
1804 sets (all tail subsets with dense middle, plus random middle sets,
plus dense-minus-random-deletions) all pass.  (This was Python, slower;
log printed inline.)

## 7. Checks around the old counterexample

* `S1 = (audit S) u B_2330`, n=867, rank 866=n-1 at t=2330.
* All 238 single deletions of optional points from S1 pass (Python,
  174 s).  C# single-deletion search reproduces 238/238 in 26 s.
* A balanced parallel C# search of all C(238,2)=28203 double deletions
  is `tc_delpair2_2330.out`: **28203 tested, 0 fails** (203 s; the
  first single-threaded/contiguous attempt `tc_delpair_2330.out` was
  stopped after 20715 tests, 0 fails).  This is a direct test of one
  nontrivial step of deletion monotonicity around the completed audit
  set: every double deletion from S1 still satisfies Pcond at t=2330.
* 120 extra biased random t-complete sets around S1 (keep each optional
  in S1 independently with probability 1-q, add each optional outside S1
  with probability r, q,r in {0,.01,.03,.07,.15,.3,.5}) all pass at
  t=2330 (163 s).
* The naive unrestricted "deletion monotonicity" is false: the audit S
  is bad at t=2330 and deleting 83 or 2254 restores full rank.  What is
  missing in TC is exactly the t-completeness (all true primes below t),
  not prime-completeness up to D.

## 8. Structure useful for a proof (and the obstruction)

1. **t-completeness forces t to be the next true prime exponent after
   D=max S.**  If B_t subset S subset [0,D] then no true prime exponent
   lies in (D,t); hence t is the least true prime exponent > D.  So TC
   can be restated: for every D with next true prime exponent t>55, and
   every S subset A_t with max D containing every true prime exponent
   <=D, Pcond(S,t) holds.  In particular the gap g=t-D satisfies
   `1 <= g <= g_t := t - max B_t` (the distance from t to the previous
   true prime exponent).  This is why the audit S (D=2309, t=2330,
   g=21 > g_t=3) cannot refute TC: it skips true prime exponents.
2. **Dense + deletion monotonicity route.**  Let S subset A_t be
   t-complete.  If Pcond holds for A_t and, for all t-complete T and
   x in T\B_t, Pcond(T,t) -> Pcond(T\{x},t), then deleting
   A_t\S proves TC.  I did not prove either premise.  Single deletions
   from A_t pass for every true t<=400 (1276 tests); random deletions
   pass.  But unrestricted deletion monotonicity is false and the
   known one-step row formula is
   `d_k^{S u {x}} = (d_k^S + [x-k in S] e_{x-k}, [x-k in S])`
   when x>max S; the old rows are not embedded unchanged.  The dir15
   report retracts exactly this "propagation" argument
   (`dir15/AUDIT_RETRACTION.md`, counterexample S_32, x=67, t=1219).
3. **extension_of_P.**  `Pcond(S,t,D) -> Rigid(S u {t})`
   (Ar20Dir15Block.lean).  For t-complete S this says TC implies the
   full-row rigidity of every t^+-complete set S u {t} (t^+ next true
   prime exponent).  The converse fails: the audit S has Pcond false
   at t=2330 but Rigid(S u {2330}) holds (rank 861=n-1, n=862), so
   Rigid cannot replace Pcond.
4. **Defect-polynomial form** (fresh_attack report): a Pcond failure
   is a nonzero W supported on S with
   `W A^R + W^R A = x^t C^R + x^{D-t} C`
   where A is the indicator polynomial of S and C is supported on the
   reflected window `t - (S cap [t-D,D])`.  For TC, A varies over all
   B_t subset S subset A_t, so this is an exact inhomogeneous
   reciprocal/Pade equation with a sparse defect whose support is
   constrained to that window.  I found no way to exclude its nonzero
   solutions uniformly.  The known counterexamples are precisely
   solutions where the window is not of t-complete type.

## 8b. Short-gap strengthening: a canonical universal row certificate U

For a true target t and a t-complete S with D=max S, put g=t-D and

```
K(S) = { 1<=k<=D : t-k not in S }        (indices of the kept Pcond rows).
```

Because B_t subset S and S subset [0,D], t is the next true prime exponent
after D, so `1<=g<=g_t = t-max B_t`.  For fixed t,D let

```
T = A_t cap [0,D]      (the maximal t-complete set with max D),
K_T = { 1<=k<=D : t-k not in T }
    = {1,...,g-1} union { t-x : g<=x<=D, x not Allowed } .
```

For every t-complete S with max S=D one has S subset T and K_T subset K(S),
so the following **U-lemma is stronger than TC**:

> For every true t>55, every D with max B_t<=D<t and D Allowed, and every
> t-complete S with max S=D, the rows {r_k(S): k in K_T} span the
> even-weight space on S (rank |S|-1).

Equivalently, the rows kept by the *maximal* set T already suffice on every
S in the interval [B_t,T].  This is a "canonical row-set" strengthening of
the deletion-monotonicity route: no extra rows produced by deleting
optional points are needed.

Numerical tests (`tc_universal.cs`, `tc_uprefix.cs`, `tc_urandom.cs`):

* **t=59..100** (true targets 62,64,67,68,73,74,77,80,82,85,88,89,94,95,
  97,98): every t-complete S (all 16 targets; optional count 0 or 1)
  satisfies the U-lemma.  The same sets were already checked to satisfy
  full Pcond.  Deleting the short rows `1..g-1` (using V = K_T minus short
  rows) fails at exactly one case here: `t=62, S=B_62`, rank 25 < 28.
  Short rows alone fail at every one of the 16 targets.  (For t>=64, V
  alone passed on all sets through t<=250.)
* **Exhaustive t<=250**: U holds for all 48769 t-complete sets, 0 failures;
  V fails only the single t=62, S=B_62 case (rank 25 vs 28).  V is
  U without the short rows.  Short rows alone always fail.
* **t=251..300**: continuation `tc_universal_300.out` reached t=277
  (286720 sets in this continuation, 0 badV / 0 badU) before being
  stopped; targets 280+ were unfinished.
* **Actual prefix B_t**: U holds for all 1199 true targets t<=5000
  (`tc_uprefix_5000.out`); V fails only t=62 (rank 25 < 28).
* **Random larger t-complete sets** (`tc_urandom.exe`): U passed for 100
  sets at t=1000, 100 at 2000, 100 at 2330, 100 at 3002, 50 at 5002,
  12 at 8002, and for 776/496/231 sets across all true targets 301..1000,
  1001..2000, 2001..3000 (same seeds as the full-Pcond random tests).
  A V-only random variant (`tc_vrandom.exe`, 50 sets each) also passed at
  t=1000,2000,2330,3002,5002.
* **Dense endpoint** is the special case D=max A_t of the U-lemma; for
  T=A_t, K_T is exactly the full kept row set of A_t (the rows k<g
  correspond to allowed points above max A_t, no forbidden point lies
  there), so the dense scan to t=8002 already verifies U at D=max A_t.

If this stronger lemma is true it gives a proof target with fewer moving
parts than TC.  I did not prove it.  The obstruction is local: adding an
optional x to S changes the row of each k in K_T by
`( d_k^S + [x-k in S] e_{x-k}, [x-k in S] )` (the dir15 correction),
and the rank goes up by exactly one in every tested chain step, but I
could not identify a uniform pivot/row whose independence is forced by
the short-gap hypothesis.  Residue-count data cannot decide the step
(finstate report has same-residue pairs with different transitions), so
a proof of U would have to use positional membership in S.  Short rows
alone are far from sufficient (g is 1 or 2 for dense endpoints), so the
short-gap constraint `g<=g_t` is not by itself a rank mechanism; the
content of U is in the forced forbidden rows plus the few short rows.

## 8c. Direct proof attempt for U: the induction step and exact obstruction

The canonical U-lemma suggests induction on `|T\S|`, where
`T=A_t∩[0,D]` and `K_T` is fixed.  The base S=T is the capped dense
endpoint (the special case D=max A_t is the dense scan).  The required
step is:

> **(Step)** For every U-good t-complete S with max D and every optional
> `x∈T\S`, the matrix `{r_k(S∪{x}): k∈K_T}` has rank `|S|`.

I could neither prove Step nor find a counterexample.  The following
candidate arguments were tested explicitly.

1. **Short rows alone.**  False at every true t in 59..100.  E.g.
   t=62,S=B62: rows 1..6 have rank 6 while n−1=28; t=85: rank 2 vs 37;
   t=88 (D=85): rank 2 vs 38.
2. **Forbidden rows V alone.**  At t=62,S=B62, V has 25 rows and rank 25
   < 28; adding the 6 short rows gives rank 28.  (Here |V|=25<28, so V
   cannot span for a pure row-count reason.)  For every other true target
   t<=250 and every t-complete S, V spans (so the t=62 exception is the
   only failure of the stronger V-lemma in the exhaustive range).
   For t=64,67,68,73,74,77,80,82,85,88,89,94,95,97,98 on S=B_t the ranks
   of V are respectively n−1 (n=30,31,32,33,34,35,36,37,38,39,40,41,42,
   43,44); e.g. t=85 D=82 V has 45 rows/rank37; t=88 D=85 V has 46
   rows/rank38.  On the optional sets at t=85..98 (t=85 has the extra
   optional 83; t=88,89,... similarly) V also gives full rank n−1.
3. **New-coordinate parity lemma.**  For every optional `x∉S` in the
   exhaustive range t<=150 (162 (S,x) instances) there is at least one
   `k∈K_T` with `d_k=[x−k∈S]+[x+k∈S]=1`.  This is necessary for Step
   (otherwise the new column is identically zero and rank cannot grow),
   but I have no proof of it and it is far from sufficient.
4. **"Rows with d_k=1 alone give the new rank."**  False.  With
   `A={k∈K_T: d_k=1}`, the rows `{r_k(S∪{x}):k∈A}` do not span: at
   t=88, S=B88 (n=39,D=85), x=83, |A|=23 and rank A=23<39; likewise at
   t=89,94,95,97,... (30/30 (S,x) cases for t<120 failed).  Thus the
   new rank cannot be read off only from rows touched by x.
5. **Dual restriction.**  If `w'` is a nonconstant U-witness on
   `S'=S∪{x}`, its restriction w to S satisfies, for every k∈K_T,
   `⟨w,r_k(S)⟩ = w_{x−k}[x−k∈S]+w_{x+k}[x+k∈S]+c d_k` (c=w'(x)).
   For c=0 or 1 this is an *inhomogeneous* equation for the U-operator
   on S; good-S only says its homogeneous kernel is constants.  No
   direct mod-2 cancellation or translate argument was found.
6. **Residue-only step is impossible.**  The finstate report gives
   reflection-related allowed pairs S,T with identical unlabelled row
   data and identical 480 residue ranks whose transitions after adding
   the same x differ.  The local row correction
   `(d_k(S)+[x−k∈S]e_{x−k}, [x−k∈S])` is exactly the labelled-position
   information lost by residue-count/rank data.  Hence any proof of Step
   must use the actual positions of S, not only residue counts or the
   span of old rows.

So the exact remaining obstruction is the local Step above.  The
short-gap constraint gives only `t = next true exponent after D` and the
forced short/forbidden rows; it does not by itself produce a pivot.
No proof of U, TC, or Step was obtained.

## 9. Files

All in `F:\GoldBach\markel-lean\ar20_work\tc\`:

* `tc_exhaustive.cs`, `tc_exhaustive.exe`, `tc_exhaustive_300.out`,
  `tc_exhaustive_305.out`, `tc_exhaustive_307.out`,
  `tc_exhaustive_308.out` -- exhaustive TC search.
* `tc_dense.cs`, `tc_dense.exe`, `tc_dense_2500.out`,
  `tc_dense_5000.out`, `tc_dense_10000.out` -- dense endpoint.
* `tc_add1.cs`, `tc_add1.exe`, `tc_add1_1000.out` -- all single optional
  additions to B_t.
* `tc_random.cs`, `tc_random.exe` -- randomized t-complete sets
  (including top window).
* `tc_delsearch.cs`, `tc_delsearch.exe`, `base_2330.txt`,
  `opt_2330.txt` -- deletion search from the completed audit set.
* `tc_delpair.cs`, `tc_delpair.exe`, `tc_delpair_2330.out` -- parallel
  pair-deletion search.
* `tc_universal.cs`, `tc_universal.exe`, `tc_universal_250.out`,
  `tc_universal_300.out` -- exhaustive test of the stronger U/V row
  certificates.
* `tc_uprefix.cs`, `tc_uprefix.exe`, `tc_uprefix_5000.out` -- U/V on the
  actual prefix B_t up to t=5000.
* `tc_urandom.cs`, `tc_urandom.exe`, `tc_vrandom.cs`, `tc_vrandom.exe` --
  U-only and V-only random tests at larger targets.
* `tc_exhaustive.rs` -- Rust version (not compiled: no msvc linker);
  kept for reference only.
