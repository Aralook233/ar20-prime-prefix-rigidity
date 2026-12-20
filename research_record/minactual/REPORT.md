# minactual: minimal-m attack on the actual-prefix `Pm` / `Rigid` invariants

Date: 2026-12-19. Agent: `ar20-minactual`.
Work dir: `F:\GoldBach\markel-lean\ar20_work\minactual`.

Inputs: `ar20_archive/README.md` (AUDIT VERDICT), `AUDIT_REPORT.md`,
`Ar20Endpoint.lean` (definitions of `Pm`, `Rigid`, `Pcond`, `Bset`),
`Ar20Dir15Block.lean` (`drow`, `dpair`, `dpair_insert`, `extension_of_P`),
`ar20_work/dir15/{REPORT,DIR15A_REPORT,MINIMAL_N_REPORT}.md`,
`dir22_minimal/REPORT.md`, and the D=2309 certificate in the audit.

## 0. Bottom line

1. **Exact normal form for a minimal `Rigid` failure.** If `m` is minimal
   with `¬Rigid m`, then there is a nonconstant `w` on `S_{m-1}`, with
   `w(0)=0`, such that
   ```
   T_w := { k in [1,D_{m-1}] : <w,d_k^{S_{m-1}}> = 1 } = D_m - supp(w)
   ```
   (a "tight" witness), and conversely any such tight witness gives
   `¬Rigid m`. Equivalently `w` (extended by 0 at `D_m`) is a nonconstant
   vector in the full row kernel of `S_m`. So a minimal `Rigid` failure is
   **exactly** a `P_{m-1}`-failure having an extendible witness.
2. **Exact structure of a minimal `Pm` failure.** If `m>=31` is minimal
   among `m>=30` with `¬P_m`, then `P_{m-1}` is true and `Rigid m` holds.
   Every normalized (i.e. `w(0)=0`) nonconstant `P_m`-failure witness `w`
   satisfies:
   * `w` restricted to `S_{m-1}` is **nonconstant** (for every actual prefix
     `m>=5`; the degenerate witness `w=e_{D_m}` is impossible);
   * with `w1 = w|S_{m-1}`, the defect set
     `T_{w1} ∩ B(S_{m-1},D_m)` is **nonempty** (this is `P_{m-1}` truth);
   * `T_{w1} ∩ B(S_{m-1},D_m) = T_w ∩ B(S_{m-1},D_m) ⊆ E(S_m,D_{m+1})`,
     where `B(S,t)={k<=max S : t-k notin S}` and
     `E(S,t)={k<=max S : t-k in S}`.
   * A tight witness exists iff `¬Rigid(m+1)`; for actual prefixes it occurs
     at `m=3,7` exactly (the predecessors of the actual `Rigid` failures
     `m=4,8`), and not at `m=9..29`.
3. **New arithmetic obstruction (not a superset statement).** For an actual
   prefix `S_m` with `m>=32`, no normalized `P_m`-failure witness can be
   supported in the top two points `{D_{m-1},D_m}`. The three cases
   `{D_m}`, `{D_{m-1}}`, `{D_{m-1},D_m}` are excluded respectively by
   (i) the elements `1,4 in S_m, 3 notin S`, (ii) the fact that three
   consecutive shifted prime exponents cannot all be allowed, and (iii) a
   finite residue check over `g mod 1155` using `S_30`. Numerically no such
   witness exists for `8<=m<=3000`.
4. **No contradiction.** The conditions above are all realized by smaller
   actual failed objects. Most importantly, `m=26` has `P_25` true and
   `P_26` false (an actual prefix!), and its unique normalized witness
   satisfies every structural condition in (2) except tightness. The tight
   conditions are realized by `m=3,7` and by the actual `Rigid` failures
   `m=4,8`. The D=2309 C_PC counterexample witness satisfies the support
   localization and `T⊆E` conditions as well. Therefore these local
   structural candidates cannot by themselves refute `Pm`/`Rigid`; a proof
   must use either the long run of consecutive `P`-truths before a minimal
   `>=30` failure, the finite verified range, or new arithmetic.

No new Lean formalization was made. All numerics are exact integer/F2
computations in the scripts listed in section 7.

---

## 1. Notation and two exact identities

For a finite set `S` of nonnegative integers with `D=max S`, and a vector
`w: S -> F2`, put
```
d_k^S(p) = [p-k in S] + [p+k in S]        (in F2),
<w,d_k^S> = sum_{p in S} w(p) d_k^S(p),
T_w^S = { k in [1,D] : <w,d_k^S> = 1 }.
```
For `t>D` let `S' = S union {t}`, and extend `w` by `w(t)=0` (keep the
notation `w` for the extension).

### Lemma 1 (lifting / insertion identity)
For every `k>=1`,
```
<w,d_k^{S'}> = <w,d_k^S> + [t-k in S] w(t-k)        if k <= D,
<w,d_k^{S'}> = [t-k in S] w(t-k)                    if D < k <= t,
```
where `<w,d_k^S>=0` for `k>D`.  Equivalently, as subsets of `[1,t]`,
```
T_w^{S'} = T_w^S  Delta  (t - supp(w)),        t - W := { t-p : p in W }.
```
The same identity with a general `c=w(t)` is the `dpair_insert` formula of
`Ar20Dir15Block.lean`:
```
< w, d_k^{S'} > = < w|_S + c*1_S, d_k^S > + [t-k in S] (w(t-k)+c).
```
Special cases: `k=t` gives `<w,d_t^{S'}> = w(0)+w(t)` (since `0 in S`);
`k>t` gives 0.

### Lemma 2 (normalization)
Adding a constant to `w` does not change any `<w,d_k>` (`k>0`) because
`sum_{p in S} d_k^S(p)=0`. Hence a `Pcond`-failure witness can always be
chosen with `w(0)=0`; it is then nonconstant. With this normalization
`t notin t-supp(w)`, so `t-W ⊆ [1,t-1]`.

### Lemma 3 (P-failure witness criterion)
`Pcond(S,t,D)` fails  iff  there is a nonconstant `w` on `S` (normalized
`w(0)=0`) with `T_w^S ∩ B(S,t) = empty`, i.e. `T_w^S ⊆ E(S,t)`, where
```
B(S,t) = { k in [1,D] : t-k notin S },   E(S,t) = { k in [1,D] : t-k in S }.
```
If in addition `KerConst(S)` (`Rigid` of `S`) holds, then `T_w^S` is
nonempty (otherwise `w` is in the full kernel).  By Lemma 1,
`T_w^{S'} = T_w^S Delta (t-W)`; hence
```
w~ (extended by 0 at t) is in the full kernel of S'  <=>  T_w^S = t-W.
```
In that case necessarily `W ⊆ [t-D,D]` (`t-W ⊆ [1,D]`), `w` vanishes on
`S ∩ [0,t-D-1]`, and for `q in S ∩ [t-D,D]` one has
`<w,d_{t-q}^S> = w(q)`.  This is precisely the system `(W)` of
`DIR15A_REPORT.md`'s Lemma 2.

---

## 2. Minimal `Rigid` failure: tight witnesses

Let `m` be minimal `>=30` with `¬Rigid m`, i.e. the full row kernel of
`S_m` is strictly bigger than the constants.  Let `v` be a nonconstant
full-kernel vector on `S_m`.  Put `t=D_m`, `w = v + v(t) * 1_{S_m}`.
Then `w` is again nonconstant and full-kernel, `w(t)=0`, and the row
`k=t` (which is `e_0+e_t` on `S_m`) gives `w(0)=0`.  So `w` is supported
on `S_{m-1}`.  Lemma 1 with `S=S_{m-1}` now gives
```
T_w^{S_{m-1}} = t - supp(w)             (since T_w^{S_m} = empty).
```
Conversely, any normalized nonconstant `w` on `S_{m-1}` with
`T_w^{S_{m-1}} = D_m - supp(w)` extends by 0 at `D_m` to a nonconstant
full-kernel vector on `S_m`, so `¬Rigid m`.

**Corollary.** `¬Rigid m` is equivalent to the existence of a "tight"
`P_{m-1}`-failure witness on `S_{m-1}` with target `t=D_m`.  The tight
conditions form the explicit linear system
```
w(0)=0, w nonconstant, W⊆[D_m-D_{m-1}, D_{m-1}],
<w,d_k^{S_{m-1}}> = w(D_m-k)  for all 1<=k<=D_{m-1}
   (w extended by 0 outside S_{m-1}).
```
In particular a minimal `Rigid` failure always implies that `P_{m-1}`
fails (already known from `extension_of_P`), with an **extendible** witness.

### The actual small `Rigid` failures realize this normal form
Exact F2 ranks (scripts `explore*.py`, `candidates_rigid.py`):

* `m=4`: `S_4={0,1,2}`, rank 1 < 2, kernel dim 2.  Normalized
  nonconstant full-kernel vector on `S_4`: `v=e_1` (unique).  On the base
  `S_3={0,1}`: `W={1}`, `T_w={1}={2}-W`, tight.
* `m=8`: `S_8={0,1,2,4,5,7,8}`, rank 5 < 6, kernel dim 2.  Normalized
  nonconstant full-kernel vector: `v=1_{ {1,5,7} }` (unique).  On
  `S_7={0,1,2,4,5,7}`: `W={1,5,7}`, `T_w={1,3,7}={8}-W`, tight.
* For `3<=m<=11` these are the only `Rigid` failures; the archive audit
  reports nullity 1 for `9<=m<=1000`.  `m=2,3` are rigid.

So the tight system is not vacuous and cannot be contradicted by pure
linear algebra: actual prefixes satisfy it at `m=4,8`.

---

## 3. Minimal `Pm` failure: exact necessary conditions

Assume `m>=31` is minimal among `m>=30` with `¬P_m`.  (The case `m=30`
is directly true: `P_30` passes and was checked; then minimality gives
`P_{m-1}` true.)  By `extension_of_P` (`P_{m-1} => Rigid m`),
`Rigid m` holds.  Let `w` be any normalized nonconstant `P_m` failure
witness on `S_m`, target `t=D_{m+1}`.  Put
`u=D_m`, `S=S_{m-1}=S_m\{u}`, `D=D_{m-1}`, `w1=w|S`.

### 3.1 The restriction cannot vanish (no one-point supported witness)
**Claim:** for every actual prefix `m>=5`, `w1 != 0` (equivalently `w1` is
nonconstant, since `w1(0)=w(0)=0`).

*Proof.* Suppose `w1=0`.  Then `w` is supported in `{u}`, and since `w` is
nonconstant, `w=e_u`.  The `P_m` failure condition on `k in B(S_m,t)` says
`<e_u,d_k^{S_m}>=0` for all such `k`.  But
```
d_k^{S_m}(u) = [u-k in S_m] + [u+k in S_m] = [u-k in S_m]
```
(`u=D_m` is maximal).  Hence every `k=u-q` with `q in S` must be outside
`B(S_m,t)`, i.e. `t-k in S_m`.  With `g=t-u>0` this says
`q+g in S_m` for all `q in S`, so `S+g ⊆ S_m`.  Translation is injective,
`|S+g|=|S_m|-1`, and `0 notin S+g`; therefore
`S+g = S_m \ {0}`.  Since `1 in S_m`, write `1=q+g` with `q in S`, and
`q>=0,g>=1` gives `g=1,q=0`.  Since `4 in S_m` as well, `4=q+1` with
`q in S`, so `3 in S`, impossible: `3` is not a shifted prime exponent
(`2*3+3=9` is not prime; equivalently `3` is not `Allowed`).  Contradiction. ∎

Numerically, for all actual `P_m` failures `m=9..29`, every normalized
witness has `w1!=0` (table in section 5).  The only small exception is
`m=3`: `S_3={0,1}`, `t=D_4=2`, `w=e_1`, where `4 notin S_3` so the
argument breaks.  This is exactly the tight witness extending to the
`Rigid` failure at `m=4`.

### 3.2 The `P_{m-1}`-defect set of `w1`
By Lemma 1 (or the `drow` formula) for every `k in B(S,u)` (so `u-k notin S`):
```
<w,d_k^{S_m}> = <w1,d_k^{S}>.
```
In particular
```
T_{w1}^{S} ∩ B(S,u) = T_w^{S_m} ∩ B(S,u).
```
Because `P_m` fails, `T_w^{S_m} ⊆ E(S_m,t)`.  Hence
```
K := T_{w1}^{S} ∩ B(S,u)  ⊆  E(S_m,t) ∩ [1,D].
```
Because `P_{m-1}` is true and `w1` is nonconstant, `K` is **nonempty**
(otherwise `w1` would be a nonconstant vector orthogonal to all
`B(S,u)`-rows, contradicting `P_{m-1}`).

This is a concrete finite system for any minimal `Pm` counterexample:
`w` is nonconstant on `S_m`, `w1=w|S_{m-1}` nonconstant, and its
`B(S_{m-1},D_m)`-defect set is a nonempty subset of
`E(S_m,D_{m+1}) = { D_{m+1}-q : q in S_m ∩ [D_{m+1}-D_m,D_m] }`.

### 3.3 Tightness / next `Rigid`
By Lemma 3, `T_w^{S_m} = D_{m+1} - supp(w)` iff `w` extends to a
nonconstant full-kernel vector on `S_{m+1}`, i.e. iff `¬Rigid(m+1)`.
Thus, when `Rigid(m+1)` holds (numerically true in the checked range),
every `P_m`-failure witness of a minimal `Pm` counterexample must be
**non-tight**: `T_w != D_{m+1} - supp(w)`.  Equivalently, the symmetric
difference `T_w Delta (D_{m+1}-supp(w))` is a nonempty subset of `[1,t]`.

Tight witnesses do not occur for any actual `P_m` failure with
`9<=m<=29`; they occur at `m=3` and `m=7`, exactly the predecessors of the
two actual `Rigid` failures `m=4,8`.  This is consistent with, and
numerically confirms, Lemma 3/Corollary.

---

## 4. New arithmetic obstruction: support cannot lie in the top two points

**Proposition.** Let `m>=32` and suppose `P_m` fails.  Then no normalized
`P_m`-failure witness `w` on `S_m` satisfies
`supp(w) ⊆ {D_{m-1},D_m}`.

Write `x=D_{m-1}<y=D_m`, `z=D_{m+1}`, `a=y-x`, `g=z-y`.  All elements
of every `S_j` are shifted prime exponents, hence are `Allowed`; in
particular no positive element of `S_j` is divisible by 3 (if `x>0`,
`x≡0 mod3` makes `2x+3` divisible by 3 and >3).

**(i) `supp(w)={y}`.**  This is section 3.1 (impossible for all `m>=5`).

**(ii) `supp(w)={x}`.**  Here `K` in 3.2 is nonempty; in fact
`T_{e_x}^{S_m} ∩ B(S_m,z)` contains all `x-q` (`q in S_{m-2}`) that lie
in `B(S_m,z)`.  For `q=0,1,2 in S_{m-2}` (valid for `m>=7`), if
`x-q in B(S_m,z)` then `z-(x-q)=q+h in S_m` where `h=z-x=a+g>0`.  Could
some `x-q` fail to be in `B`?  That would require `z-x+q in S_m`; either
way the same membership `q+h in S_m` is required.  So
`h,h+1,h+2 in S_m`.  One of three consecutive integers `h,h+1,h+2` is a
positive multiple of 3, contradiction.  Hence `{x}` is impossible for
`m>=7`.

**(iii) `supp(w)={x,y}`.**  By linearity
`T_w = T_{e_x} Delta T_{e_y}`.  Put `S0=S_{m-2}`.  The distance sets are
`T_{e_x} = {x-q:q in S0} union {a}` and
`T_{e_y} = {y-q:q in S0} union {a}`, so the `a` parts cancel and
```
T_w = {x-q:q in S0} Delta {y-q:q in S0}.
```
For `q in S0`: `x-q` equals `y-q'` with `q' in S0` iff `q+a in S0`; and
`y-q` equals `x-q'` iff `q-a in S0`.  Therefore the failure condition
`T_w ⊆ E(S_m,z)` gives
```
(C1)  for all q in S0 with q+a notin S0:  q+h in S_m,   h=z-x=a+g,
(C2)  for all q in S0 with q-a notin S0:  q+g in S_m.
```
If `a>=3`, then for `q=0,1,2 in S0` we have `q-a<0`, so (C2) forces
`g,g+1,g+2 in S_m`, impossible as above.  Hence `a<=2`.

If `a=1` or `a=2`, use `S_30 ⊂ S0` (`m>=32`).  For `q in S_30`,
`q-a in S0` iff `q-a in S_30` (all earlier exponents are fixed), and
similarly for `q+a`; the only `q+a>55` cases are `56` (`a=1`) and `57`
(`a=2`), neither `Allowed` (56 = 1 mod5; 57 = 0 mod3), hence not in `S0`.
Thus for all `q in S_30` with `q-a notin S_30`, `q+g` must be an
`Allowed` value; and for all `q in S_30` with `q+a notin S_30`, `q+a+g`
must be `Allowed`.  Checking the 1155 residue classes of `g` modulo
`3*5*7*11` against these conditions gives **no** residue class for either
`a=1` or `a=2` (`top2_mod.py`, output `top2_mod.out`:
`a 1 ... [] count 0`, `a 2 ... [] count 0`).  Contradiction.

Hence the top-two support is impossible for `m>=32`.  Direct exact F2
nullspace enumeration shows that no normalized witness with
`w|_{S_{m-2}}=0` exists for `8<=m<=29`; the three exceptions are
`m=5` (`W={2}`), `m=6` (`W={4,5}`), `m=7` (`W={5,7}`), all non-tight.
A separate check of the necessary conditions (C1),(C2) finds no actual
prefix `8<=m<=3000` (`top2_conditions.py`).

This is a genuine new necessary condition for a minimal actual-prefix
counterexample, but it is far from a contradiction: `m=26`'s witness is
supported well below the top two points.

---

## 5. Numerical tests: which candidate obstructions actually occur

All counts are over normalized (`w(0)=0`) nonconstant witnesses in the
exact F2 nullspace of the respective rows.  `localized` means
`W ⊆ [t-D,D]` (equivalently `w` vanishes on `S∩[0,t-D-1]`); `tight` means
`T_w = t-W`.  Script: `summary_small.py`, output `summary_small.out`.

### 5.1 Actual `P_m` failures `m=9..29`

```
 m   n  D  t   g  rankB n-1  nullB nw  w1=0  tight  localized
 9   8 10 13   3   5    7     3    3    0      0       1
10   9 13 14   1   5    8     4    7    0      0       7
11  10 14 17   3   7    9     3    3    0      0       0
12  11 17 19   2   8   10     3    3    0      0       3
13  12 19 20   1   8   11     4    7    0      0       7
14  13 20 22   2   9   12     4    7    0      0       3
15  14 22 25   3  11   13     3    3    0      0       0
16  15 25 28   3  13   14     2    1    0      0       0
17  16 28 29   1  13   15     3    3    0      0       3
18  17 29 32   3  14   16     3    3    0      0       1
19  18 32 34   2  15   17     3    3    0      0       1
20  19 34 35   1  15   18     4    7    0      0       7
21  20 35 38   3  18   19     2    1    0      0       1
22  21 38 40   2  19   20     2    1    0      0       0
23  22 40 43   3  19   21     3    3    0      0       1
24  23 43 47   4  21   22     2    1    0      0       0
26  25 49 50   1  23   24     2    1    0      0       1
27  26 50 52   2  24   25     2    1    0      0       0
28  27 52 53   1  24   26     3    3    0      0       3
29  28 53 55   2  26   27     2    1    0      0       1
```
`m=25` passes `P_25` and is omitted.  Observations:
* `w1=0` never occurs for `m>=9` (concordant with the proof for all `m>=5`).
* `tight` never occurs for `m=9..29`; it occurs at `m=3,7` (below).
* `localized` occurs at many `m` (all 7 witnesses at `m=10,13,20,28`,
  etc.) and does not occur at others.  It is not an obstruction.
* The defect-inclusion `K ⊆ E(S_m,D_{m+1})` of 3.2 was checked for every
  normalized witness and every `m=5..29`: always true
  (`defect_inclusion.out`).  Emptiness of `K` occurs only for some
  witnesses at `m=5,6,7,8,9,16`; at `m=26` (where `P_25` is true) `K` is
  nonempty as required.

### 5.2 `m=3..8`: exceptions and the tight witnesses

```
 m nw  w1=0 tight localized
 3  1    1     1      1    (w=e_1 on S_3={0,1}, T=D_4-supp(w)={1})
 4  1    0     0      0
 5  3    0     0      3    (top-two support W={2} occurs, non-tight)
 6  3    0     0      1    (top-two support W={4,5} occurs, non-tight)
 7  7    0     1      7    (top-two support W={5,7}; tight W={1,5,7})
 8  7    0     0      3
```
For `m=7`, `S_7={0,1,2,4,5,7}`, `t=D_8=8`: the tight witness is
`W={1,5,7}`, `T_w={1,3,7}=8-W`.  This is exactly the normalized full
kernel vector `1_{ {1,5,7} }` of `S_8`, explaining `¬Rigid 8`.
For `m=3`, `W={1}` gives `T={1}=2-W`, explaining `¬Rigid 4`.
No other tight witness occurs for `3<=m<=29`.

### 5.3 The decisive non-contradiction model: `m=26`

`P_25` is true (rank `B(S_25,D_26)=23=n-1`), `P_26` is false
(`rankB=23 < n-1=24`, nullity 2), and `Rigid 26` holds.  There is a
unique normalized nonconstant `P_26`-witness:
```
W = [1,2,4,7,8,13,19,20,22,29,35,38,47]          (|W|=13)
T = [1,16,18,21,31,36,37,42,45,48]               (|T|=10)
D_27-W = [3,12,15,21,28,30,31,37,42,43,46,48,49]
T != D_27-W  (non-tight).
```
It satisfies `W⊆[1,49]=[D_27-D_26,D_26]` (localized), and
`K = T_{w1}∩B(S_25,D_26) = [1,16,18,31,37]` is nonempty and contained
in `E(S_26,D_27)`.  Thus **every** necessary structural condition of
section 3 is realized by an actual prime prefix (`m=26`), with the single
exception of tightness.  Since `m=26<30`, any proof for `m>=30` must use
the size/base restriction beyond these local conditions.

### 5.4 N failures and the D=2309 C_PC counterexample

* **N failure at `S_30`, `t=68`** (`D=55`, `g=13`; from
  `dir22_minimal/REPORT.md`).  The `Res(68)` rows have rank 27, nullity 2;
  the normalized nonconstant witness is the complement of the weight-14
  vector listed there:
  ```
  W = [1,2,4,5,7,13,17,22,28,32,34,35,40,52,55]   (|W|=15)
  |T|=18,  T∩Res(68)=∅,  T⊄E(S_30,68) (not a P-row set),
  T != 68-W,  support not localized (contains 1,2,4,5,7<13).
  ```
  So the P-specific candidates `T⊆E` and localization **fail** on the
  smallest N-failure; N's orthogonality is to `Res(t)`, not to
  `B(S,t)`.  (`candidates_N.out`.)
* **D=2309 C_PC counterexample** (`D=2309,t=2330,c=2307`, `|S|=861`,
  `rank B=859<860`; witness `W0=[47,49,50,52,53,55,2252,2254,2255,
  2257,2258,2260]`, weight 12):
  ```
  |T_w|=8, T=[43,48,52,57,2248,2253,2257,2262],
  T∩B(S,t)=∅ (T⊆E),  T != 2330-W0,  W0 localized ([47,2260]⊆[21,2309]).
  ```
  It satisfies `T⊆E` and support localization, and is non-tight.  The
  full row rank is 860=`|S|-1`, so it is not a `Rigid` counterexample.
  (`candidates_CPC.out`.)

### 5.5 A small chain with two consecutive `P`-truths then a failure

Not an actual prefix, but a calibration that "two consecutive `P`-truths
before the failure" alone cannot be turned into a local theorem:
`S0=[0,1,2,4]`, then adding `13`, then `22`, then `25` gives
```
P(S0,13)=True,  P(S0∪{13},22)=True,  P(S0∪{13,22},25)=False,
Rigid(S0∪{13,22})=True.
```
The final witness is `W={1}`, `T={3,12,21}`, not tight, not localized.
(`search_chain.py`; this is a non-prefix prime-exponent chain, used only
to refute a structural implication, not as evidence about actual `S_m`.)

---

## 6. What is proved and what remains

**Proved (paper-level, exact algebra):**
1. Lemma 1 (lifting/defect symmetric difference).
2. Minimal `Rigid` failure `<=>` tight `P_{m-1}` witness on `S_{m-1}`
   (`T_w=D_m-supp(w)`).
3. For a minimal `Pm` failure `m>=31`: `P_{m-1}` true, `Rigid m` true;
   every normalized witness has nonconstant restriction to `S_{m-1}`;
   the `P_{m-1}`-defect set `K` of that restriction is nonempty and lies
   in `E(S_m,D_{m+1})`.
4. Top-two support exclusion for actual prefixes `m>=32` (and verified
   numerically for `8<=m<=3000`).

**Not proved:** `P_m` for all `m>=30`, or `Rigid m`.  No contradiction
was found.  The tight normal form is actually realized at `m=4,8`; the
non-tight minimal-`P`-style conditions are realized at the actual prefix
`m=26` (`P_25` true, `P_26` false), and the D=2309 witness realizes the
support/`T⊆E` candidates.  Therefore any next proof step has to use more
than the local one-step row algebra, e.g. the full run
`P_30,P_31,...,P_{m-1}` together with size/arithmetic or a genuinely new
argument for the tight linear system.

---

## 7. Files (all under `ar20_work/minactual/`)

Python (bundled `python`, exact integer/F2 bitmask arithmetic; no numpy):

* `explore1.py`, `explore2.py`, `explore3.py` — early checks: `Rigid`
  ranks `m=2..11`, `S_8` kernel, `P_m` nullspaces `m=9..29`, `P_m`/`Rigid`
  for `m=2..30`.
* `explore4.py` — `m=26`/`m=3` witness detail and the `S_30,t=68` row
  setup.
* `candidates.py` (output `candidates.out`), `candidates_rigid.py`
  (`candidates_rigid.out`) — candidate counts for `m=3,26`, the chain
  example, and the tight witnesses at `m=4,8`.
* `candidates_N.py` (`candidates_N.out`) — `S_30,t=68` N-failure witness.
* `candidates_CPC.py` (`candidates_CPC.out`) — reconstructed D=2309
  C_PC counterexample, rank 859/860, witness `W0`, `T`.
* `summary_small.py` (`summary_small.out`) — table of section 5.1/5.2.
* `defect_inclusion.py` (`defect_inclusion.out`) — `K⊆E` and nonempty
  counts for `m=5..29`.
* `restrict2.py` (`restrict2.out`) — `w|_{S_{m-2}}=0` counts.
* `support_depth.py` — lowest support indices; `inspect_m7.py`,
  `inspect_small_top2.py` — top-two witness details at `m=5,6,7`.
* `top2_mod.py` (`top2_mod.out`), `top2_mod_exact.py`,
  `top2_conditions.py` (`top2_conditions.out`), `translate_check2.py`
  (`translate_check2.out`), `translate_check.py` — residue/translation
  checks for the top-two exclusion.
* `defect_inclusion.py`, `Rfail.py` — R-failure classes `m=30..42`
  (used only for reference).
* `search_chain.py` — the two-consecutive-`P`-truths chain finder.

No changes were made outside `ar20_work/minactual/`; no archive/Lean source
was modified.
