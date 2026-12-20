# AR20 dir15: one-step block reduction, strengthened invariant P_m, and obstructions

Date: 2026-12-19. Work dir: `F:\GoldBach\markel-lean\ar20_work\dir15`.
Inputs read: archive `README.md`, `Ar20Mod3.lean`, `Ar20LinearCoverNoGo.lean`,
`dir12/REPORT.md`, `redteam/REDTEAM_NOTES.md`, `dir5/ROUND5_PRIMITIVE_BOUNDARY_NOTES.md`,
`spec/SPECTRAL_REPORT.md` (first part).

## 0. Summary

* The comparison of `M_{m+1}` with `M_m` is explicit and elementary (Lemma 1 below).
  There is a 1-dimensional Schur-complement residual; the induction step is
  equivalent to the vanishing of an explicit defect space `W_m` (Lemma 2), and
  to the non-vanishing of one linear functional per nonconstant vector.
* A clean **sufficient strengthened invariant** is
  `P_m : span{d_k : k in [1,D_m], D_{m+1}-k not in S_m} = E_{S_m}`
  ("the old rows that are unchanged by the insertion of the new largest point
  already span the whole even-weight space").  `P_m` implies the rank grows
  by one, with a **single new row** (`k = D_{m+1}`).
  Equivalently: every `w` on `S_m` orthogonal to those rows is constant.
  `P_m => rank M_{m+1} = n` is machine-checked in Lean
  (`Dir15Block.lean`: `extension_of_P`, exit 0, no sorry).
* Numerics: `P_m` holds for **every** `30 <= m <= 500`, and at all sampled
  `m = 600,700,...,1000,1200,1500,2000,2500,3000`; below 30 it fails at
  20 of the 21 values (only m=25 passes).  So `P_m` is strictly stronger than
  the target and numerically stable on the real prime prefixes.
* **No proof of persistence `P_m => P_{m+1}` was found.**  It is false for
  arbitrary prime-exponent subsets and even for sets containing the full
  initial core `S_12`; explicit small counterexamples are in §4.
  Any induction must use arithmetic specific to "initial segment of the
  ordered prime-exponent list", not just rigidity + subset-of-primes.
  We give several precise obstruction statements.
* For m>=30 one new row suffices once `P_m` holds.  For 9<=m<=29, the
  unmodified old rows have rank deficit 1..3 and 2..4 extra rows repair it
  (all actual ranks are nevertheless n-1, as already known).

---

## 1. Explicit comparison of M_{m+1} and M_m

Notation (F2 = ZMod 2; all vectors are finitely supported):

* `S = S_m = { (p_i-3)/2 : i=2..m }`, `|S| = n = m-1`, `0 in S`, `D = D_m = max S`.
* `a_j = [j in S]` for `j in Z` (extended by 0 outside `[0,D]`).
* `d_k in F2^S`, `k >= 1`: `(d_k)_p = a_{p-k} + a_{p+k}` (mod 2).
  `d_k = 0` for `k > D`.  `M_m` has rows `d_k`, `k=1..D`.
* `t = D_{m+1} > D`, `S' = S ∪ {t}`, `n' = n+1`.
* `d'_k` are the rows for `S'`; `M_{m+1}` has rows `d'_k`, `k=1..t`.
* `e_q` (`q in S`) is the old-coordinate basis vector; `(r, c)` denotes
  old part `r in F2^S` and last coordinate `c in F2`.

### Lemma 1 (explicit row comparison)

For every `k in [1,t]` (with `d_k := 0` for `k>D`):

```
d'_k = (d_k, 0) + [t-k in S] * (e_{t-k}, 1).
```

In particular, writing

```
B = B(S,t) := { k in [1,D] : t-k not in S },
E = E(S,t) := [1,D] \ B = { t-q : q in S, t-q in [1,D] },
T = T(S,t) := S ∩ [0, t-D-1],
```

the rows of `M_{m+1}` are:

* for `k in B`: `(d_k, 0)`  (old rows, **unchanged**);
* for `k = t-q`, `q in U := S ∩ [t-D, D-1]`: `(d_{t-q} + e_q, 1)`;
* for `k in [D+1,t]`: `([t-k in S] e_{t-k}, [t-k in S])`,
  i.e. `e_q + e_t` for `q = t-k in T`, and zero rows otherwise.

Proof: for `k in [1,D]` and `p in S`,
`d'_k(p) = a_{p-k}+a_{p+k}+[p+k=t] = d_k(p) + [p=t-k]`, and
`d'_k(t) = a_{t-k} + a_{t+k} = [t-k in S]`.  For `k>D`, `d_k=0` and the
same formula holds. ∎

### Lemma 2 (exact kernel / Schur-complement criterion)

Let `v in F2^{S'}`, write `c = v(t)` and `w = v|_S + c * 1_S`.
Then for every `k in [1,t]`:

```
<v, d'_k> = <w, d_k> + [t-k in S] * w_{t-k}.            (★)
```

Consequently `v in ker M_{m+1}` iff `w` satisfies

```
(W)   w_q = 0                     for q in T,
      <w, d_{t-q}> = w_q          for q in U,
      <w, d_k> = 0                for k in B.
```

The map `v -> w` is linear with kernel `{(c*1_S, c)} = span{1_{S'}}`
(one-dimensional, the always-present all-ones vector).  Hence

```
dim ker M_{m+1} = 1 + dim W_m,
```

where `W_m` is the solution space of (W).  In particular the desired step
(`rank M_{m+1} = n`, i.e. `ker = span{1_{S'}}`) is **exactly** `W_m = 0`.

Equivalently in row-space language: `E_S x {0}` (all embedded old even vectors)
is contained in `rowspace(M_{m+1})` iff `W_m=0`; this is the Schur-complement
condition for the block `B` to be "full".

Proof: for `p in S`, `d'_k(p)=d_k(p)+[p=t-k]`; `d'_k(t)=[t-k in S]`;
and `<1_S,d_k> = 0` because every `d_k` has even weight.  Summing gives (★).
∎

### Lemma 3 (sufficient invariant `P(S,t)`; machine-checked)

Define

```
P(S,t) :  span{ d_k : k in B(S,t) } = E_S ,
```

where `E_S = {r in F2^S : sum_p r_p = 0}` is the even-weight space.
Equivalently (by duality and `rowspace ⊆ E_S`):

```
every w : S -> F2 with <w,d_k>=0 for all k in B(S,t) is constant on S.
```

**If `P(S,t)` holds then `rank M_{m+1} = n` and `ker M_{m+1} = span{1_{S'}}`.**

Proof: the `B`-rows are embedded unchanged, so `P(S,t)` gives
`E_S x {0} ⊆ rowspace(M_{m+1})`.  Since `0 in S`, the row `k=t` of `M_{m+1}`
is `d'_t = (e_0,1)`.  Hence the row space contains
`E_S x {0} + span{(e_0,1)}`, which is exactly `E_{S'}`, of dimension `n`.
Since every row has even weight, `rowspace ⊆ E_{S'}`, so equality:
`rank M_{m+1}=n`, `dim ker=1`, and the all-ones vector is the kernel. ∎

The Lean file `Dir15Block.lean` (imports `Ar20Bridge`, compiles exit 0)
formalizes the dual form of this statement.  It defines
`drow`, `dpair` (matching `d_k`, `<w,d_k>` above), and proves:

```
theorem extension_of_P
  (S : Finset ℕ) (t D : ℕ) (ht : t ∉ S) (h0 : 0 ∈ S)
  (hD : ∀ p ∈ S, p ≤ D) (hDt : D < t)
  (hP : ∀ w : ℕ → F2, (∀ p, p ∉ S → w p = 0) →
        (∀ k, 0 < k → k ≤ D → t - k ∉ S → dpair S w k = 0) →
        ∃ c : F2, ∀ p ∈ S, w p = c)
  (v : ℕ → F2) (hv : ∀ k, 0 < k → k ≤ t → dpair (insert t S) v k = 0) :
  ∃ c : F2, ∀ p ∈ insert t S, v p = c
```

Auxiliary lemmas: `sum_drow_eq_zero` (even row weights),
`drow_eq_zero_of_lt`, `drow_insert_left`, `drow_insert_t`,
`dpair_insert` (the identity (★)).  No `sorry`, `axiom`, `native_decide`.

### Induction reading

Define `P_m := P(S_m, D_{m+1})`.  Then:

* `P_m` is a **strengthened invariant** on the old S alone (it only mentions
  the old rows and the next point `D_{m+1}`).
* `P_m => rank M_{m+1}=n` (Lemma 3 / Lean).
* If one had `P_m => P_{m+1}` for all `m>=30`, then since `P_m` is verified
  for 30<=m<=500... one would get all `m>=9` from the finite base.
  **This persistence implication is the open point.**

### Schur-complement view

With rows ordered `B, E, (D+1..t)` and columns `S, t`, the matrix is

```
          S                t
B    [   M_B            |  0  ]
E    [   M_E + Shift    |  1  ]
tail [   Z              |  c  ]
```

where `Shift` has the unit rows `e_q` (`q in U`), and the tail has nonzero
rows `e_q` with last coordinate 1 for `q in T`.  Under `P(S,t)`, `M_B` has
full column rank `n-1` (= maximal, since its column space is `E_S`), and the
remaining rows eliminate to residual rank 1.  If `P` fails, the residual is
not scalar; the exact test is `W_m=0` above (or, equivalently, the requirement
that every nonconstant `w` has some `k in B` with `<w,d_k>=1`).

---

## 2. Numerical search for a persistent strengthened invariant

All scripts are in this directory (`gf2.py` = exact GF(2) bitmask linear
algebra; `rows_of_S`, `rank_rows`).  Everything below is exact integer
arithmetic over F2.

### 2.1 `P_m` holds from m=30 on (verified range)

`verifyP.py` / `verifyP.out`:

* exhaustive `9 <= m <= 500`:
  `P_m` holds for all `30 <= m <= 500` (471 values), and additionally m=25.
  It fails exactly at
  `9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29`
  (20 values; rank of the `B_m` rows vs n-1 in parentheses):
  ```
  9:5/7 10:5/8 11:7/9 12:8/10 13:8/11 14:9/12 15:11/13 16:13/14
  17:13/15 18:14/16 19:15/17 20:15/18 21:18/19 22:19/20 23:19/21 24:21/22
  26:23/24 27:24/25 28:24/26 29:26/27       (m=25: 23/23 passes)
  ```
* samples beyond (all pass, rank = n-1):
  `m=600,700,800,900,1000,1200,1500,2000,2500,3000` (n up to 2999, D=13723
  at m=3000).
* `explore1.out` independently gives the same pass/fail pattern 9..300.

So `P_m` is **strictly stronger** than the known target (`m=9..29` failures
with the actual rank still n-1), and it is true throughout the checked range.

### 2.2 One new row suffices under `P_m`

Direct check `explore11` / the proof of Lemma 3:
`rank( { (d_k,0) : k in B_m } ∪ { d'_{D_{m+1}} } ) = n` for all `m=30..129`.
Without `P`, the minimal number of additional rows needed after the unchanged
`B_m` rows is 2..4 for m=9..29 (greedy fill; see `explore11.out`).
The single row is `d'_{t} = e_0 + e_t` (since `0 in S`, `t=D_{m+1}`).

### 2.3 Candidates that were tested and rejected as "persistent invariants"

**(a) Universal one-point extension rigidity `U(S)`:**
`∀ t>D, ker M_{S∪{t}} = span{1}`.  For actual prefixes this holds for all
`t in (D, 2D]` for every `9 <= m <= 80` except `m=11,t=16`
(`explore6.out`; for `t>2D` it is automatic because `T=S` forces `w=0`).
So actual prefixes are "universally rigid".
But `U` is not preserved by arbitrary one-point extensions, not even among
subsets of prime exponents: `S={0,1,5,7}` is U-good, `S∪{8}` is rigid but not
U-good (`explore14.out`).

**(b) All-t robust spanning `V(S)`:** `P(S,t)` for every `t>D`.
`explore7.out`: this holds for every actual `35 <= m <= 80` (for `t>2D` the
condition is trivial).  It fails for some `t` at m=30..34 etc. because `P` is
only sufficient.  Again not hereditary among prime-exponent sets
(`explore14`, `explore18`).

**(c) One-deletion robustness `V_1(S)`:** every `P(S,t)` remains true after
deleting any one row from `B(S,t)`.  It holds for many actual m (33,35,...)
but fails at m=30..32,34,36,37,38,41 (`explore17.out`).  This would be the
natural invariant to propagate `P` (a `t>D_{m+1}` step deletes the row
`k*=t-D_{m+1}`), but (i) it already fails for some actual small m, and
(ii) closing it needs robustness to 2 deletions, i.e. an infinite hierarchy.

**(d) `rows d_k, k=1..n-1` span `E_S`:** fails for many actual m (e.g. 30,32,
35,40,...; see `explore1.out`), no m-threshold.

**(e) simple interval row sets** (`upper`, `lower`, `B∩upper`, ...): never
span stably (`explore10.out`); the greedy minimal `B`-prefix that spans,
`K_Bprefix`, grows roughly like 1.5n (not `n+O(1)`) (`explore12.out`).

Conclusion of the search: the only clean sufficient invariant found is `P_m`;
we found **no** candidate with a proved one-step persistence.

---

## 3. Actual prime data: new rows and differences to old elements

For `m>=30`, `P_m` says the unchanged old rows (`k in [1,D_m]` with
`D_{m+1}-k not in S_m`) already have rank `n-1`; then the single new row
`k=D_{m+1}` (the pair `{0,D_{m+1}}`) raises the rank to n.
So "a small set of new rows" can be chosen to be **one row** for all m>=30.

Data behind the size of the exclusion `E_m = {D_{m+1}-q : q in U_m}`:
`|B_m| = D_m - |U_m|` is much larger than n-1 for large m, so `P_m` is a
strongly redundant spanning statement (e.g. m=100: n-1=98, |B_m|=173 see
`explore3.out` for exact sizes).  The number of unchanged rows that remain
unchanged in *both* matrices is however often smaller:
`explore3.out` computes `rank{d_k : k in B_m ∩ B_{m+1}}` for 30<=m<=499:
411 of 470 already equal n-1, but 59 are deficient; worst:
```
m=44: 25 of 42;  m=40:22/38; m=43:25/41; m=58:40/56; m=59:41/57; m=32:15/30
```
So the naive route "old rows unchanged in M_{m+1} are exactly B_m∩B_{m+1},
and they already satisfy P_{m+1}" does **not** work in general; the modified
rows `(d_k+e_q,1)` are genuinely used.

---

## 4. Precise no-go / obstruction statements

1. **Old rigidity is not enough.**
   `S={0,1}`: `rank M_S=1=n-1` (rigid).  `t=2`: `rank M_{S∪{2}}=1 < 2`.
   In Lemma 2, `T={0}`, `U=empty`, `B=empty`, and
   `W = {w : w_0=0} = span{(0,1)}` is nonzero.  So no argument from
   `ker M_m=span1` plus linear algebra alone can give the step.

2. **Even subsets of the actual prime exponents are not monotone.**
   `S={0,1,4}` corresponds to primes `{3,5,11}` and is rigid
   (`rank M=2=n-1`).  `t=5` corresponds to prime 13.  But
   `S∪{5}={0,1,4,5}` is reflection-symmetric about `5/2`
   (`0↔5, 1↔4`, palindromic A), and `rank M=2 < 3=n'-1`.
   Thus "S is a rigid subset of the prime exponents and t is a later prime
   exponent" is false.  Any induction must use the **initial-segment** order.

3. **`P` (and `V`, `U`) is not inherited by arbitrary prime-exponent
   extensions.**
   `S={0,1,5,7}` is a subset of prime exponents (3,5,13,17) and is
   `V`-good (indeed `P(S,t)` holds for all t; `explore14`).
   `t0=8` (prime 19): `S2={0,1,5,7,8}` has `rank=4=n'-1` (rigid), but for
   `t1=10` (prime 23) the `P(S2,10)` rows have rank 3 < 4; also `t1=9`
   fails.  So `P_m => P_{m+1}` is false as a combinatorial implication on
   prime-exponent subsets, and even `U(S),V(S)` are not preserved.
   (`explore14.out`, `explore18.out`.)

4. **Containing the initial core does not repair closure.**
   `explore18.py`: among subsets of the first 20 prime exponents containing
   the whole `S_12`, 361 of 512 are `V`-good, and 37 of these 361 have a
   prime-exponent extension that is not `V`-good.  Example:
   `S = S_12 ∪ {20,25}` (all prime exponents), `t0=28` prime exponent:
   `V(S)` holds, `V(S∪{28})` fails at `t=30`.
   So no "local + contains a long initial core" invariant of this row-span
   type can be closed without using that the set is the actual initial
   segment.

5. **Unchanged old rows alone do not propagate `P`.**
   As in §3: for 59 of 470 actual m in [30,499], the rows
   `B_m∩B_{m+1}` do not span `E_S` (e.g. m=44: rank 25 < 42).
   Therefore a proof of `P_m => P_{m+1}` cannot simply re-use the old
   spanning certificate; it has to use the modified rows or new arithmetic.

6. **Why the actual prefixes may still be special (positive numerical facts).**
   For the real chain, additionally `U(S_m)` holds for every `9<=m<=80`
   except m=11 (`explore6`), and `V(S_m)` for every `35<=m<=80`
   (`explore7`).  These are very strong "generic" properties, true for the
   actual prefix order but false for skipped subsets (points 2-4).
   A proof of persistence must therefore exploit some arithmetic property of
   the next prime exponent `D_{m+1}` that fails for general prime exponents
   (the counterexamples use skipped prime exponents / non-prefix sets).

---

## 5. Reproduction / files

* `gf2.py`: primes, `S_of_m`, GF(2) rank/nullspace, `rows_of_S`.
* `explore1.py/.out`: basic ranks: full, row prefixes, `rB`, `rW`.
* `explore2/6`: all one-point extensions `t in (D,2D]`, `W_t` dims and `U`.
* `explore3`: rank of `B_m`, of `B_m∩B_{m+1}` (unchanged-in-both rows).
* `explore4`: greedy pivot positions; `explore5`: future-D exclusions.
* `explore7`: all-t robust spanning `V`; `explore8`: one-extended deletion;
  `explore9/13/14/16/18`: small-set / mod3-admissible / prime-exponent
  counterexample searches.
* `explore10/12`: interval subfamilies and minimal `B`-prefix.
* `explore11`: minimal extra new rows after the `B_m` rows.
* `explore15`: all bad subsets of `{0..M}` (max D/n examples, e.g. 3-APs).
* `explore17`: one-deletion robustness `V_1`.
* `verifyP.py/.out`: exhaustive `P_m` for 9..500 and samples to 3000.
* `Dir15Block.lean`, `Dir15Block_compile.out`: Lean 4.36/Mathlib
  formalization (exit 0, no sorry) of Lemma 1-identity (★) + Lemma 3 dual.
  Compile from `F:\GoldBach\markel-lean`:
  `lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false ar20_work/dir15/Dir15Block.lean`.

## 6. One-line conclusion for the lead

The exact induction step is `W_m=0` (Lemma 2), and `W_m=0` follows from the
strengthened invariant `P_m` = "old rows with `D_{m+1}-k not in S_m` already
span `E_{S_m}`" (Lemma 3; Lean-verified).  `P_m` holds numerically for all
`30<=m<=500` and sampled up to 3000, and implies the rank step with one new
row.  But `P_m` is **not** preserved under arbitrary prime-exponent extension
(explicit counterexamples), so its persistence for the actual initial
segments remains open; it is a genuine arithmetic strengthened statement, not
a purely linear-algebra consequence.

