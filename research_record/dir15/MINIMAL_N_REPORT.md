# dir15 round 11: minimal-counterexample analysis for N (prime-complete residue rows)

Date: 2026-12-19. Uses dir18/gf2 rank only. No proof of N and no
counterexample found.

## 0. Definitions

`A` = residue-allowed numbers; `R` = its complement residues.  For
`S⊆A`, max D, `|S|=n`:

```
Res(t) = { 1<=k<=D : exists q in {3,5,7,11}, k = t - r_q  (mod q) }
N(S):   for every 11-admissible t with D < t <= 2D,
        rows {d_k : k in Res(t)} span E_S.
```

(Equivalently for every admissible residue a=t mod 1155 represented in
(D,2D].  This is dir20's residue-only strengthening; for g>4 F* equals
[1,g-1]∪(Res∩[g,D]), so N implies F* for those g, and N at one t implies
rigidity by inclusion Res⊂[1,D].)

## 1. Minimal counterexample setup

Assume `S` is a prime-complete (all r≤D with 2r+3 prime in S),
residue-allowed set with `S⊇S30`, minimal in D (and then in |S|), failing
N(S): there exist admissible `t∈(D,2D]` and a nonconstant
`w∈F2^S` with

```
s_k := <w,d_k> = 0      for all k in Res(t),                 (D)
```

i.e. `supp(s) ⊆ K_a := [1,D]\Res(t) = {k : t-k is strictly
admissible modulo all four q}`.  Write `T_w=supp(s)`.

### Deletion / addition structure

Let x=D.  Because S is prime-complete and min in D, `S'=S\{D}` is still
prime-complete (there is no prime exponent strictly between max S' and D)
and by minimality N(S') holds.  `S` is obtained from S' by a legal
prime-complete move: either x is the next shifted prime exponent, or x is
a rough composite before the next prime exponent.  So a minimal
counterexample is exactly a failed preservation transition
`N(S') -> N(S)`.  Dir20 tested all such transitions for D≤140
exhaustively (135 transitions) and 120 random large transitions: 0
failures; this is numerical evidence against a minimal counterexample but
not a proof.

### Row relation at the last move

For k≤D'=max S':

```
d^{(S)}_k = ( d^{(S')}_k + [D-k in S'] e_{D-k},\ [D-k in S'] )
```

and for k>D' the row is `[D-k in S'](e_{D-k},1)`.  If `lambda=w(D)` and
`w'=w|S'`, then for k∈Res(t)∩[1,D'],

```
<w', d^{(S')}_k> + [D-k in S'] (w_{D-k}+lambda) = 0,
```

and for k∈Res(t)∩(D',D], `w_{D-k}+lambda=0` when `D-k∈S'`.
This is the same modified-row obstruction as rounds 6-9; N's Res(t) is a
subset of the F*/B index sets, so the previous negative absorption results
apply a fortiori (not a contradiction, just no known elimination).

## 2. Residue modulus 1155 constraints

Let `M=1155`, G=∏_{q∈{3,5,7,11}} Z/qZ.  For a residue class `a=t mod M`:

```
Res(t) = { k : a-k ∉ R }        (within [1,D]),
K_a   = { k : a-k ∈ R } .
```

Thus (D) says every nonzero coefficient of the syndrome polynomial
`S_w` lies in the translate `a-R` of the allowed residue product set.
In group-algebra notation (mod X^M-1), with `A,W` supported in R:
`S_w = W A^* + W^* A` has support inside `(a-R) ∪ (R-a) ∪ {0}`.
Equivalently `supp_+(S_w) ⊆ a-R`.

This is a pure residue/modM condition on the pair (A,W).  It is not
vacuous: the dir20 N-failure D=62, S=P62∪{77}, a=89 is a residue-allowed
counterexample in this reduced sense, and its defect w exists because
D<M (no wrap collisions).  For a minimal S (D large) one would need to
combine this residue support condition with the actual degree bound
D<M (if true) or with the prime-completeness of S to rule it out.  We
found no such argument.

## 3. Searches

* Random prime-complete S⊇S30: D=100,150,200,300,400,500,600, 20 sets
  each, all admissible t∈(D,2D]: **0 N-failures**.  (dir20 exhaustive
  prime-complete D≤200 all admissible t: 285642 checks, 0.)
* No SAT result: z3-solver was installed but the N-failure existence
  problem is a bilinear (membership x w) Boolean system; a direct SAT
  encoding is possible (variables x_r for rough membership, w_p, and
  parity constraints ∑_p w_p(x_{p-k}+x_{p+k})=0 for k∈Res(a), plus
  w≠0 and w≠1_S) but was not run to a conclusion in this round.
* Structural attempts all stall at the same point: N does not imply an
  easy deletion/absorption property; the residue support condition
  alone has small-D models (non-prime-complete); prime-completeness
  removes those only by adding the missing prime-exponent rows.

## 4. Conclusion

Minimal counterexample analysis reduces the problem to a failed legal
prime-complete addition and to a defect w whose syndrome is supported
in a translate of the allowed residue set mod 1155.  No finite list or
contradiction was obtained; no counterexample found.  N remains open.
No new Lean formalization.
