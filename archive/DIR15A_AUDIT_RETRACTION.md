# Audit and retraction: the R_inf propagation lemma (dir15 rounds 3-4)

Date: 2026-12-19 (round 5 audit, prompted by the lead's counterexample).

## Retracted claims

1. `PERSISTENCE2_REPORT.md` §2 "Lemma (R_inf propagation)" and its
   consequence: **FALSE**.
2. `PERSISTENCE2_REPORT.md` §2 / earlier round-2 claim
   `Q(S) & R_1(S) => Q(S∪{x})`: **FALSE** (same flaw).
3. `PERSISTENCE3_REPORT.md` §0/§2/§4 "the induction closes / P_m for
   all m>=30": **WITHDRAWN**.  No proof of P_m persistence is claimed.

The correct statements that remain valid are only the definitions, the
one-step sufficient implication `P(S,t) => rank M_{S∪{t}}=n`
(`Dir15Block.lean`, `extension_of_P`), and the numerical data/tables.

## The flaw, explicitly

Let S have max D, x>D, S'=S∪{x}.  For k in [1,D], by the round-1 row
identity (with new point x),

```
d^{(S')}_k = ( d^{(S)}_k + [x-k in S] e_{x-k} ,  [x-k in S] ).
```

The proof of the false lemma used the index identity

```
{ k in [1,D] : k in B_{S'}(t) } = B_S(t) \ {t-x}      (t>x)
```

and then silently replaced the left-hand *vectors* `d^{(S')}_k` by the
embedded old vectors `(d^{(S)}_k,0)`.  That is wrong whenever
`x-k in S`: then the old-coordinate part is `d_k + e_{x-k}` and the last
coordinate is 1.  Hence the surviving old-coordinate vectors are NOT the
`R_inf(S)` rows; `R_inf(S)` says nothing about them.

The last-coordinate-row argument in the false proof was correct in
isolation (a row `k=x-q` with `y=t-x+q` not a prime exponent survives and
has last coordinate 1), but it cannot be combined with the invalid
claim that `E_S x {0}` is already in the rowspace.  The missing part is
exactly the contribution of the modified rows `d_k+e_{x-k}` with last
coordinate 1.

## Explicit counterexample (independently re-verified here)

S = S_32, n=31, D=64.  x = D_33 = 67.  t = 1219 (t mod 1155 = 64).

* `R_inf(S_32)` holds for every strictly admissible t>64: t in (64,128]
  checked directly; t>128: all 480 admissible residue classes mod 1155,
  `rank C = n-1 = 30` where C = complement of A.
* `C(S_32)` holds (covering already holds for S_9).
* `x=67` is a strictly admissible prime exponent.
* `R_inf(S_33)` fails at t=1219: A = {k<=67 : 1219-k strictly admissible}
  has 28 elements; deleting all A rows leaves rank 30 < 31 = n-1
  (n=|S_33|=32).
* Equivalently, the exact margin table (`explore22.py/.out`) has
  `c_max(S_32)=infinity` and `c_max(S_33)=12`; the table itself already
  showed non-heredity.  That contradiction was overlooked in round 4.

(The lead's audit says n=31 in the m=32 step and n=32 in the m=33 step,
consistent with the above.)

## What remains valid

* Definitions `B_S(t)`, `A_S(t)`, `R_inf(S)`, `C(S)`, and the exact
  numeric values `c_max(S_m)` for m=30..70 (explore22*, explore22b).
* `C(S_9)` finite residue covering (for d>=1), hereditary.
* `R_inf(S_m)` holds numerically for all strictly admissible t for
  m=32,35,36,37,40,42..70; fails for some admissible t at m=30,31,33,34,
  38,39,41 (exact margins in the c_max table).  This is NOT a proof of
  persistence for any range, since the propagation lemma is false.
* Round-2 numerics: P(S_m,t) equivalent to F* rows spanning for
  m=9..100 all gaps; bad gap tables; Q(S_m) holds on checked range.
* `Dir15Block.lean` compiles and its theorem `extension_of_P` is only the
  one-step implication from P(S,t) for the actual new point to rank growth;
  it does not prove persistence and is unaffected.

## Correct direction for a revised invariant

A correct recurrence must track the modified rows: for S'=S∪{x} the rows
with `x-k in S` are `(d_k+e_{x-k},1)`.  Equivalently, for k in
`B_{S'}(t)∩[1,D]` the old part is `d_k` plus the indicator vector of the
set `{x-k}∩S`, and it already carries last coordinate 1 there.  One could
define an invariant for the pair (S,x) describing the span of
`{ (d_k + [x-k in S]e_{x-k}, [x-k in S]) : k in B_S(t) }`, but the simple
`R_c` hierarchy on old rows alone does not capture it.  No corrected
invariant with a proof was obtained in this round.
