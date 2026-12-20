# dir15 round 6: fixed-core allowed-addition heredity — exact block/Schur reduction, no proof yet

Date: 2026-12-19 (round 6, beam A).  All ranks over F2 with the corrected
`dir18/gf2.py` (rank only).  Previous round-4 closure is retracted
(`AUDIT_RETRACTION.md`); this file makes no persistence claim.

## 0. Status

We did **not** prove or refute `Q(S) => Q(S∪{x})` for `S ⊇ S_30`,
`x>D` 11-admissible, where `Q(S)` means P(S,t) for every 11-admissible
`t>D`.  We give:

1. the exact row/Schur reduction that a correct proof has to handle
   (including the modified rows and the value range of `c=t-x`);
2. a check of the defensive tests (all three are blocked by `S ⊇ S_30`);
3. an explicit demonstration that `Q(S)` alone is insufficient
   (the dir18 `E[:27]\{50}` example, re-verified with `dir18/gf2.py`);
4. a warning that the old R_inf proof is invalid and why (the row
   modification term).

No new Lean formalization (Dir15Block.lean's one-step `extension_of_P`
remains valid and does not address heredity).

## 1. Exact comparison, including modified rows

Let `S` have max `D`, `n=|S|`, `x>D`, `S'=S∪{x}`, and `t>x` with
`c:=t-x>=1`.  For `k in [1,x]`:

```
d^{(S')}_k = ( d^{(S)}_k + [x-k in S] e_{x-k} , [x-k in S] ),
```

where `d^{(S)}_k=0` for `k>D`.  This is exact: for `p in S`,
`d'_k(p)=d_k(p)+[p=x-k]=d_k(p)+[p+k=x]`; and the last coordinate is
`[x-k in S]`.

Let `B' := B_{S'}(t) = {k in [1,x] : t-k notin S'}`.  Put `K:=B'∩[1,D]`.
For `k in [1,D]`, `t-k=x+c-k`, so
`k in K  <=>  k in B_S(t) and k != c`.
(If `c<=D`: `K=B_S(t)\{c}`; if `c>D`, `K=B_S(t)=[1,D]`, since `t>2D`.)

So the rows of the target matrix are:

* `k in K` with `x-k notin S`:  `(d_k, 0)` (unchanged old rows);
* `k in K` with `x-k in S`:    `(d_k + e_{x-k}, 1)` (modified rows!);
* `k in [D+1,x]`, writing `q=x-k in [0,x-D-1]`: row is
  `[q in S](e_q,1)`, and it is present iff `c+q notin S` and `c+q != x`.

The target `P(S',t)` is: the rows in these three classes span the
even-weight space `E_{S'}` (dimension `n`, since `|S'|=n+1`).  Since every
row has even weight, this is equivalent to: the only vector
`v : S' -> F2` orthogonal to all of them is constant.

### 1.1 Dual Schur form (the system a proof must kill)

Let `v` be such an orthogonal vector, write `lambda=v(x)`, and put
`w_p := v_p + lambda` for `p in S`.  Using
`<v, d'_k> = <w,d_k> + [x-k in S] w_{x-k}` (the `<1_S,d_k>` term is 0),
the orthogonality conditions become the following **exact** system (M):

```
(M1)  <w,d_k> + [x-k in S] w_{x-k} = 0        for every k in K ;
(M2)  w_q = 0                                  for every q in S∩[0,x-D-1]
                                                with c+q notin S and c+q != x.
```

Moreover `v` constant on `S'` iff `w=0`.  Hence

```
P(S',t)  <=>  the only solution of (M) is w=0.          (Schur form)
```

The block matrix behind (M): rows `K` split by `b_k=[x-k in S]`:
`b_k=0` rows are `(d_k,0)`; `b_k=1` rows are `(d_k+e_{x-k},1)`; tail rows
are `(e_q,1)`.  The old-coordinate parts of the `b_k=1` rows are NOT the
`R_inf(S)`/`B_S(t)` rows `d_k`; they differ by the unit vector `e_{x-k}`,
and their last coordinate is already 1.  This is exactly the error of the
retracted round-4 R_inf propagation proof (there the `b_k=1` rows were
treated as embedded `(d_k,0)`).

### 1.2 The range of c = t-x (case split for a proof)

* `c > x` (i.e. `t>2x`): `B'=[1,x]`, all rows of `M_{S'}`.  `P(S',t)` is
  just rigidity of `S'`, which follows from `P(S,x)` (Q(S) gives it, since
  x is 11-admissible) by the one-step lemma `extension_of_P` in
  `Dir15Block.lean`.
* `D < c <= x`: `B'=[1,x]\{c}` (rows all of `M_{S'}` except index c;
  `t-k>D` for k<=D, and among S' only x can equal t-k, at k=c).
  `P(S',t)` is "deleting row c from the full row set of the rigid set S'
  leaves rank n".  Row c is `[x-c in S](e_{x-c},1)`.  This is a deletion
  robustness statement for the new set and is another part of the target.
* `1 <= c <= D`: the genuinely modified-row case (M1)-(M2) above, with
  `K=B_S(t)\{c}`.

A correct heredity proof must cover all three cases.  Q(S) alone gives
`P(S,t)` (old rows `B_S(t)` span), but not (M1)-(M2) and not the deletion
case `D<c<=x`.

## 2. Q(S) alone is insufficient (re-verified)

Take the dir18 set `S = E[:27]\{50}` where E is the increasing list of
actual shifted prime exponents: `|S|=26, D=52`.
Re-checked with `dir18/gf2.py` (rank only):

* `Q(S)` holds: no 11-admissible `t in (52,104]` is bad (and `t>2D`
  reduces to rigidity, which holds).
* `x=53` is 11-admissible (`2*53+3=109` prime).
* `S' = S∪{53}` fails `P(S',55)` (and `P(S',54)`): Q(S') is false.
* `S` does **not** contain `S_30`; missing core elements are
  `{50,53,55}` (hence the hypothesis `S⊇S_30` blocks this example).

So any proof of heredity must genuinely use `S⊇S_30`, not only Q(S).

## 3. Defensive tests (all blocked by the core hypothesis)

Using `S_30 = S_of_m(30)` (n=29, D=55, all residue-allowed numbers <=55):

1. `E[:27]\{50}`: missing core `{50,53,55}`; Q(S) true, Q(S∪{53}) false
   at t=55 (also 54).  Blocked.
2. `S_30\{13}∪{64}`: missing core `{13}`; Q already fails at t=67
   (rank 27 < 28).  Not a valid premise, blocked.
3. dir19 `S44` (n=44, D=98): missing core `{10,43}`; t=115 is
   11-admissible and `P(S44,115)` is false (rank 42 < 43).  Blocked.

All three were verified in this round with the corrected rank routines.

## 4. What a corrected invariant would need

From (M1)-(M2), a corrected sufficient invariant for heredity must control
the **modified syndrome equations** `<w,d_k> = w_{x-k}` on `K`, not just the
old spanning property `Q(S)`.  In particular:

* the old-coordinate parts `d_k+e_{x-k}` of the `b_k=1` rows are not in
  `B_S(t)`'s row span in any controlled way; the additional unit vectors
  `e_{x-k}` sit exactly at the columns hit by the new point;
* the tail equations (M2) state a zero condition on `w` on the small part
  `S∩[0,x-D-1]` only outside the shifted set `c+S`; for large gap x-D this
  kills most of the core `S_30`, but for small gap x-D it gives almost
  nothing;
* the cases `D<c<=x` reduce to row-deletion robustness of the full matrix
  of `S'`, again not implied by Q(S) alone as stated.

No proof or counterexample to the fixed-core heredity statement was
obtained.  The only honest conclusion is that the target is now reduced to
the explicit finite system (M) with the core hypothesis, and that the
previous simple invariants (R_inf, Q+R_1, residue-only F*) all fail for
documented reasons.

## 5. Files

* this report; `dir18/gf2.py` used for rank checks in §2-§3;
* verified numbers in the transcript of round 6:
  `E[:27]\{50}` Qbad=[] and Qbad(S+53)=[55]; `S_30\{13}∪{64}` Qbad=[67];
  `S44` P(115)=false, missing core {10,43}.
