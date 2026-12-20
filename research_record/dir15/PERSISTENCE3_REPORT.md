# dir15 round 4 — **RETRACTED**: the R_inf propagation lemma and the claimed closure are FALSE

> **AUDIT / RETRACTION (round 5).** The closure claimed in this file is
> withdrawn.  The preservation lemma in §2 is false.  Explicit
> counterexample: `S=S_32` (D=64,n=31), x=D_33=67, t=1219
> (t mod 1155=64).  `R_inf(S_32)` holds for every strictly admissible t,
> `C(S_32)` holds, x=67 is admissible, yet `R_inf(S_33)` fails at t=1219:
> deleting all `A_{S_33}(1219)` rows leaves rank 30 < 31 = n-1
> (n=32).  This is also visible in the c_max table below:
> c_max(S_32)=infinity but c_max(S_33)=12, so R_inf is not hereditary.
>
> The flaw: for `S'=S∪{x}` and `k in [1,D]` with `x-k in S`, the new row
> is `d^{(S')}_k = (d^{(S)}_k + e_{x-k}, 1)`, NOT the embedded old row
> `(d^{(S)}_k,0)`.  The proof erroneously identified the two.  Therefore
> `R_inf(S)` cannot be applied to the old-coordinate parts of the surviving
> rows of `S'`; the last-coordinate term is exactly what R_inf(S) does
> not control.  §2 and all closure statements in §0/§4 are void.
> The finite numeric c_max table (computed independently of the false
> lemma) and the explicit counterexample remain valid data; the
> "consequence"/"induction closes" claims do not.  See
> `AUDIT_RETRACTION.md`.

Date: 2026-12-19 (fourth round). Supersedes the large-t part of
`PERSISTENCE2_REPORT.md`; uses definitions from that file and
`PERSISTENCE_REPORT.md`.

## 0. (RETRACTED) claimed result

**The following claim is retracted: the proof below is invalid.**

The key correction: `R_inf` only quantifies **strictly admissible** t
(`t mod q != r_q` for q in {3,5,7,11}).  Round 3's large-t obstruction
counts did not filter t by admissibility.  After filtering:

* `R_inf(S_m)` (all special rows may be deleted at once) holds for **all**
  strictly admissible t>D_m for m=32,35,36,37,40 and m=42..70; in particular
  **`R_inf(S_42)` is true** (exhaustive finite check, §3).
* The preservation lemma `R_inf(S) & C(S) => R_inf(S∪{x})` from round 3 is
  valid (proof recalled in §2).
* Because `C` is hereditary and verified for S_9, induction gives
  `R_inf(S_m)` for all m>=42, hence `Q(S_m)` and `P_m` for all m>=42.
  `P_m` for 30<=m<=41 is a finite direct check.  m=9..29 rank was already
  verified (and is not needed for the induction: only the finite base
  m=30..41 + m=42 is).

So the previously conditional induction is now **unconditional modulo the
finite exact computations listed in §3**:
`rank M_m = n-1` and `ker M_m = span{1_{S_m}}` for every m>=9.

Caveat: the finite base checks are exact GF(2) computations, not yet
Lean-formalized; the preservation lemma and the covering lemma are paper
proofs (the earlier `extension_of_P` Lean file is unchanged).

## 1. The admissible-t correction

Round 3's residue scan ran t over all residues.  Re-running only for
strictly admissible t (and computing the exact minimum number of special
rows whose deletion can drop rank at all admissible t, `c_max(S_m)`;
`explore22.py`, `explore22b.py`):

```
m : c_max(S_m)   (infinity = R_inf holds for every admissible t>D_m)
30: 4          31: 10         32: infinity   33: 12
34: 10         35: infinity   36: infinity   37: infinity
38: 13         39: 12         40: infinity   41: 19
42..70: infinity
```

Here `c_max` is computed exactly by: for t>2D, `A_S(t)` depends only on
t mod 1155; for each admissible residue representative let C=[1,D]\A and
compute the nullspace of the rows indexed by C; every nonconstant w in it
gives a candidate deletion set supp_A(w), and the minimum |supp_A(w)| is
the exact deletion margin at t.  (For the tested bad cases the nullspace
has dimension 2 = constants + one nonconstant class, so the minimum is
exact.)  For t<=2D the stronger fact "deleting ALL special rows leaves
rank n-1" was checked directly for m=31..55 (`explore21.py/.out`).

Thus the t=137 failure of m=31 is genuine (t=137 is strictly admissible,
and 2*137+3=277 is prime, so it is some future D_j), but it is localized:
the invariant holds again at m=42 for every admissible t.

## 2. The preservation lemma (recalled)

`M=1155`, `r_q=(q-3)/2`, strictly admissible as above; `A_S(t)={t-y:
y>D strictly admissible, y<t, 1<=t-y<=D}`; `R_inf(S)`: for every strictly
admissible t>D and every J subset A_S(t), rows `B_S(t)\J` span E_S.

`C(S)`: for every integer d>=1 there is a positive q in S such that
d+q is not a prime exponent (indeed has a forbidden residue >r).

**Lemma.**  If S is a set of actual prime exponents, 0 in S, D=max S,
C(S) holds, x>D is an admissible prime exponent, and R_inf(S), then
R_inf(S∪{x}).

Proof: Let S'=S∪{x}, t>x admissible, J'⊆A_{S'}(t).  The old embedded
rows present are `B_S(t)` minus a subset of A_S(t) (the row t-x, if in
[1,D], is itself in A_S(t) because x>D admissible; other deleted rows are
t-y with y>x admissible).  By R_inf(S) they span E_S, so `E_S x {0}` is in
the rowspace of the surviving rows.  By C(S) choose q in S^+ with
y:=t-x+q not a prime exponent, and put k:=x-q.  Then the row d^{(S')}_k
has x-coordinate a_{x-k}=a_q=1; `k in B_{S'}(t)` since t-k=y notin S';
and k notin J' because J' rows are t-y' with y' admissible while y is not.
So a surviving last-coordinate row exists, and
`E_S x{0} + span(that row) = E_{S'}`. ∎

**Covering C(S_9).**  For S_9^+={1,2,4,5,7,8,10}: for every d mod 1155,
d != 0, some q in S_9^+ has d+q ≡ r_{q'} (mod q') and d+q>r_{q'}
(q' in {3,5,7,11}) - finite check.  For d=0 the residue check lacks a
witness, but positive d≡0 mod1155 has d>=1155>4, and q=1 gives d+1≡1=r_5
mod5 and d+1>1; so it is covered too.  Small exact exceptions were checked
separately (d=1 q=2 ->3; d=2 q=1 ->3; d=3 q=8 ->11).
Hence C(S_m) holds for every m>=9 (hereditary).

Consequence: since S_42 satisfies R_inf and all D_m are admissible prime
exponents, induction gives R_inf(S_m) for every m>=42; in particular
Q(S_m) (take J=empty) and P_m (actual next t).  For 30<=m<=41, P_m was
checked directly.

## 3. Finite base verification (`verify_base42.py`, output `verify_base42.out`)

For m=42: n=41, D=89, S_42 listed in the output.

* admissible t in (89,178]: 35 values; after deleting ALL A_S(t) rows the
  rank is n-1=40 for every one (0 bad).
* t>2D: A_S(t) depends only on t mod 1155; representatives t=179..1333,
  480 of them strictly admissible; deleting all A_S(t) rows leaves rank
  40 for every one (0 bad).
* covering C(S_9): exactly the residue d=0 lacks a strict witness for
  d=0; it is covered for d>=1155 as above; small d=1..7 have explicit
  witnesses.
* direct P_m for m=30..41: 0 bad.
* (Earlier rounds: P_m exhaustive for 9..500 and samples to 3000; rank
  M_m verified for 9..17000 in the archive.)

## 4. Answer to the horizon/window question

The right weakening was not a bounded-t horizon but the **exact
admissibility filter** plus shifting the base.  R_inf is not monotone in
m (holds m32, fails m33,34, holds 35-37, fails38,39, holds40, fails41,
holds all admissible t for 42..70), but it is hereditary via the lemma, so
a single good base m=42 suffices for all future m.  The t=137 obstruction
is a genuine admissible value, but it is irrelevant once the base is moved
past m=41.  Finite-window checks (round 3) were only a diagnostic; the
proof uses the all-admissible-t invariant at the base m=42 and propagation.
