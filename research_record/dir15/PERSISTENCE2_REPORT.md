# dir15 round 3 — **RETRACTED**: the claimed R_inf preservation lemma is FALSE

> **AUDIT (round 5).** The "preservation lemma" in §2 is false; see
> `AUDIT_RETRACTION.md`.  Counterexample: S=S_32, x=D_33=67, t=1219:
> R_inf(S_32) holds for every strictly admissible t, C(S_32) holds, but
> R_inf(S_33) fails at t=1219 (rank after deleting all special rows is
> 30 < 31).  The error: for k<=D the row in the extended set is
> d'_k = (d_k + [x-k in S] e_{x-k}, [x-k in S]), not the embedded old
> row.  The old-coordinate parts are modified by unit vectors, so
> R_inf(S) does not apply to them.  The Q(S)&R_1(S)=>Q(S∪x) implication
> of round 2 has the same flaw and is also retracted.  Only the numerical
> statements and definitions remain valid.

Date: 2026-12-19 (third round). Complements `REPORT.md` and
`PERSISTENCE_REPORT.md`. All numerical checks exact over F2.

**CORRECTION (round 4).**  The large-t bad-residue counts in §3 below were
computed over *all* t, not only over strictly admissible t.  `R_inf` only
quantifies strictly admissible t, so those counts are too large.  With the
admissibility filter the true picture is in `PERSISTENCE3_REPORT.md`:
e.g. m=32,35,36,37,40 have no admissible large-t failure at all, and with
base m=42 the invariant does hold for all admissible t.  The t=137 failure
for m=31 is genuine and admissible (see PERSISTENCE3).  Everything else
in this file (the preservation lemma, definitions, covering C) stands.

## 0. Summary

* We settled the **propagation direction** of the strongest deletion
  robustness `R_inf(S)`: *all special rows may be deleted at once*.  If
  `R_inf(S)` holds and the (hereditary, finitely checkable) 4-prime residue
  covering property `C(S)` holds, then `R_inf(S ∪ {x})` holds for every
  admissible extension `x>D`.  The proof uses a new finite residue covering
  to guarantee the last-coordinate row survives any deletion of special
  rows.  See §1-§2.
* We verified `R_inf(S_m)` (all special rows deleted leaves rank n-1) for
  actual `m=31..55` and all admissible `t in (D_m,2D_m]`, and for
  `m=31..60` all admissible `t in (2D_m, 2 D_{m+1}]`
  (`explore21.py/.out`; new window script).
  Thus the *propagation step is not the problem*.
* **Obstruction:** `R_inf(S_m)` is **false** for some large t>2D_m, already
  for m=31: residues t mod 1155 with t=2D+1..2D+1155 give 32 bad residue
  classes (e.g. t=137, D=62, rank after deleting all special rows 28 < 29).
  m=32: 7 bad, m=33: 5, m=34: 18, m=37: 2, m=38: 6; m=35,36,40: 0.
  So `R_inf` cannot be an all-t invariant, and the induction cannot be
  closed by `R_inf` alone.  Since to pass from `S_m` to `S_{m+1}` one needs
  `R_inf(S_m)` at `t` up to `2 D_{m+2}` etc, the bound grows without limit
  and eventually meets a bad t (e.g. t=137 is itself an actual prime
  exponent: 2*137+3=277 is prime, so it is some D_j).
* We also prove the condition for `R_inf(S) => Q(S∪x)`; Q denotes P for all
  admissible t.  Consequence: **if** `R_inf(S_m)` held for all admissible t,
  we would get all P_m for m>=31 from the finite base m=31.  It does not.

## 1. Definitions

Fix the 4-prime sieve modulus `M = 3*5*7*11 = 1155`, and
`r_q=(q-3)/2` for q in {3,5,7,11} (`r_3=0, r_5=1, r_7=2, r_11=4`).
`n` is *strictly admissible* if `n mod q != r_q (mod q)` for all four q.
Actual prime exponents are either 0, one of the four exceptions
`r_q` (which are themselves prime exponents: 2r_q+3=q), or strictly
admissible; for `n>4` "not a prime exponent" is implied by
`n ≡ r_q mod q` for some q (then `2n+3` is divisible by q and >q).

For S with max D and `t>D`:

```
B_S(t) = { k in [1,D] : t-k not in S },
A_S(t) = { t-y : y>D strictly admissible, y<t, 1<=t-y<=D }   (special rows)
```

`A_S(t) subset B_S(t)` since `y=t-k>D` implies `y notin S`.
For an extension `x>D` (admissible actual prime exponent) and `S'=S∪{x}`:

```
B_{S'}(t) ∩ [1,D] = B_S(t) \ ({t-x} ∩ [1,D]),
A_{S'}(t) ⊂ A_S(t) ∪ {t-x}.
```

`R_inf(S)`: for every strictly admissible `t>D` and every subset
`J ⊆ A_S(t)`, the rows `{d_k : k in B_S(t)\J}` span `E_S` (the even-weight
space).  Clearly `R_inf => Q`: take J=∅.

Numerically `R_inf(S_m)` holds for all admissible `t ∈ (D_m,2D_m]` for
m=31..55 (greedy deletion of every special row keeps rank n-1), and for all
admissible `t ∈ (2D_m,2D_{m+1}]` for m=31..60.

## 2. Preservation of R_inf: the last-coordinate row is protected by a finite covering

### Covering property C(S)

`C(S)`: for every integer d≥1 there is a positive q in S such that
`d+q` is **not** a prime exponent (equivalently `d+q` has a forbidden
residue and is > the corresponding r, or is not in S and not strictly
admissible; in the proof we need `d+q notin S'`).

It is enough that `d+q ≡ r_{q'} (mod q')` and `d+q>r_{q'}` for some small
prime q'.  Since adding admissible elements only increases the set of q's,
`C` is hereditary.

**Finite verification for S_9.**  `S_9^+ = {1,2,4,5,7,8,10}`.  Modulo
M=1155, for every residue d there is q in S_9^+ with
`d+q ≡ r_{q'} (mod q')` for some q' in {3,5,7,11}; this is a finite
`1155 x 7` check (0 uncovered residues).  For the four small exceptions
`d+q <= 4` (`d=1,2,3`) one checks directly: e.g. d=1,q=2 -> 3=0 mod 3 and
3>r_3=0; d=2,q=1 -> 3; d=3,q=8 -> 11=1 mod5 and 11>1.
So `C(S_9)` holds, hence `C(S_m)` for every m>=9 by monotonicity.  This is
independent of prime gaps and uses only the first 7 positive prime
exponents.

### Lemma (R_inf propagation)

Assume `S` is a set of prime exponents (all its elements are actual prime
exponents), contains 0 and a positive element, max D, and `C(S)` holds.
Let `x>D` be an admissible actual prime exponent, `S'=S∪{x}`.  If
`R_inf(S)` holds, then `R_inf(S')` holds.

**Proof.**  Let `t>x` be strictly admissible and `J' ⊆ A_{S'}(t)`.
Consider the rows of `M_{S'}` indexed by `B_{S'}(t)\J'`.

*Old embedded part.*  For `k in [1,D]`,
`k in B_{S'}(t)` iff `t-k notin S` and `t-k != x`, i.e.
`k in B_S(t)` and `k != t-x` (when `t-x in [1,D]`).  Also rows in `J'`
which lie in `[1,D]` are some `t-y` with `y>x` admissible, hence are in
`A_S(t)`.  The row `t-x`, if in `[1,D]`, is in `A_S(t)` too (as `x>D` is
admissible).  Therefore the set of removed old rows is a subset of
`A_S(t)`.  By `R_inf(S)` the remaining old rows still span `E_S`; embedded
with 0 in the new coordinate, `E_S x {0} ⊆ rowspace` of the rows
`B_{S'}(t)\J'`.

*One last-coordinate row.*  Since `C(S)` holds, choose a positive `q in S`
such that `y := t-x+q` is not a prime exponent.  Put `k := x-q`
(`1 <= k < x`).  Then:
  - the `x`-coordinate of row `d^{(S')}_k` is `a_{x-k}=a_q=1`
    (since `x-k=q in S`), so this row has last coordinate 1;
  - `k in B_{S'}(t)`, because `t-k = y notin S'` (`y` is not a prime
    exponent, while all elements of `S` and `x` are);
  - `k notin J'`, because `k in A_{S'}(t)` would require
    `y=t-k` admissible >x, but y is not a prime exponent (and admissible
    actual-prime-exponent numbers here are strictly admissible or
    exceptions; in any case y notin S' and not admissible).
Hence the surviving row set contains a vector with last coordinate 1.
Together with `E_S x {0}` this gives (by the usual dimension count:
`E_S x {0} + span((r,1))` has dimension n and lies in `E_{S'}`) the whole
`E_{S'}`.  So `R_inf(S')` holds.  ∎

### Consequence (conditional induction)

The base statement needed is `R_inf(S_31)` for all strictly admissible t>62.
Note for t>2D the special set is determined by t mod M and one must check
all 1155 residue classes; this base statement is **false** (failure at
t=137, see §3).
If the base held and C(S_9) holds, Lemma would give `R_inf(S_m)` for all m>=31,
hence `Q(S_m)` for all m>=31 (`J=∅`), hence `P_m` for all actual
`m>=31` (the actual `D_{m+1}` is admissible); m=30 is a finite check.
**So the whole induction would close from the single finite base
`R_inf(S_31)` plus C(S_9) — but that base is false.**

## 3. The obstruction: R_inf fails for large t

For `t>2D` we have `B_S(t)=[1,D]` (all rows), and
`A_S(t) = { k in [1,D] : t-k strictly admissible }` depends only on
`t mod 1155`.  Checking representative `t = 2D+1, ..., 2D+1155`:

```
m=30: 139 bad residues out of 1155   (D=55; R_inf fails)
m=31:  32 bad                         (D=62; e.g. t=137 -> rank 28 < 29)
m=32:   7 bad                         (D=64)
m=33:   5 bad                         (D=67)
m=34:  18 bad                         (D=68)
m=35:   0 bad
m=36:   0 bad
m=37:   2 bad
m=38:   6 bad
m=40: 0 bad     (m=39 not run)
```

The bad t at m=31 include t=137, and 137 is itself a prime exponent
(2*137+3=277 is prime), so it equals some actual `D_j`.  R_inf is therefore
not an all-t invariant.  The propagation lemma is fine whenever R_inf holds
at the particular t, but to iterate it one needs R_inf(S_m) at arguments
up to `2 D_N` for arbitrarily large future N.  Those bounds eventually hit
a bad residue class.  This is a concrete obstruction to closing the
R_inf-based induction; an additional argument must prevent the accumulation
of deletions at the bad t's, or use a weaker invariant.

Small window (not enough for induction): R_inf(S_m) holds for every
admissible t in `(D_m, 2D_{m+1}]` for m=31..60, and in `(D_m, 2D_m]` for
m=31..55.  The first failure for m=31 is at t=137 > 2D_{32}=128, so the
one-step windows all pass; only the increasing bounds see the failure.

## 4. Status of Q(S_m)

`Q(S_m)` (P for every admissible t>D_m) still holds numerically on the
checked range.  The conditional proof above would give it if R_inf were
all-t true, and R_inf preservation is now proved (with the finite covering
C).  The only missing piece is an all-t version of R_inf, which is false;
the obstruction is explicit.  No Lean formalization of the new propagation
lemma was attempted (the earlier Dir15Block.lean remains valid, exit 0).

## 5. Files

* `explore19.py/.out`: R_1 checks m=30..50.
* `explore20.py/.out`: R_2/R_3 checks m=30..44.
* `explore21.py/.out`: greedy deletion of all special rows, admissible
  `t in (D,2D]`, m=30..55.
* round-3 inline scripts (logs in transcript): all-t residue checks of
  `R_inf` beyond 2D; sliding-window checks up to `2D_{m+1}` m=31..60;
  finite residue covering C(S_9) for d mod 1155.
