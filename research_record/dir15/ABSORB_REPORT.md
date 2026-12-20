# dir15 round 7: concrete absorption attempt for modified rows

Date: 2026-12-19. Uses `dir18/gf2.py` rank only. No persistence claim.

We tested the proposed concrete gate: can the unit modifications
`(e_{x-k},1)` (equivalently the modified rows `(d_k+e_{x-k},1)`) be
written from the unmodified target rows using the core?  The answer is:
**only partially at S30, and not at all for a concrete actual S42
transition.**  This is an explicit obstruction to the naive absorption
identity, not a refutation of heredity.

## Concrete instance 1: S = S_30, x=64, t=67

`S30 = S_of_m(30)` (n=29, D=55):
`[0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]`
(printed by the script).
x=64 is 11-admissible, t=67 is 11-admissible, c=t-x=3.

`B_{S'}(t)` has 37 rows, target rank 29 = |S'|-1 (P holds).  Split by
`b_k=[x-k in S]`:

* unmodified (`b=0`) target rows: 29 rows, rank **27**;
* modified (`b=1`) rows: k in `{9,11,21,26,30,36,44,51}` (8 rows);
* tail rows k=56 (q=8) and k=64 (q=0).

Let U = span of the unmodified target rows (including tail rows).  We
computed exact combinations in U.  For q in `{0,8,17,19,53,55}` the unit
augmented vector `(e_q,1)` lies in U (for the other q in S it does not).
Explicit combinations, with rows numbered by their k in the unmodified
list (rows are those of `M_{S'}` at index k):

```
q=0 :  (e_0,1)  = row 64
q=8 :  (e_8,1)  = row 56
q=17:  (e_17,1) = rows [1,2,6,8,10,13,19,22,23,37,46,52,56]
q=19:  (e_19,1) = rows [1,5,6,7,13,22,23,31,34,37,40,49,52,55,56]
q=53:  (e_53,1) = rows [1,6,7,13,16,22,23,25,28,31,34,37,41,55,56]
q=55:  (e_55,1) = rows [55,64]
```

(These are actual GF(2) linear combinations: the XOR of the listed rows
equals the augmented unit vector in `F2^{S'}`, verified via the echelon
basis in the script.)

Consequences:

* For a modified row k with q=x-k in this list, the unit addition can be
  removed: `(d_k+e_q,1) + (e_q,1) = (d_k,0)`.  In this instance q=55
  (k=9) and q=53 (k=11) are absorbable this way.  The modified row k=11
  itself is already in U.
* For the remaining modified rows q in `{43,38,34,28,20,13}` the unit
  vector `(e_q,1)` is NOT in U (its class in the 2-dimensional quotient
  `E_{S'}/U` is nonzero), and the modified rows are genuinely needed.
  The target rank is 29 while rank U=27: the 8 modified rows contribute
  the two missing dimensions.

Thus at the smallest valid instance the "core absorbs the unit
modifications" idea works for only 2 of the 8 modified rows.

## Concrete instance 2: actual S42, x=D43=94, t=D44=95

S=S42 (n=41, D=89), x=94 (11-admissible), t=95 (c=1).  B_{S'}(t) has 53
rows, target rank 41 = |S'|-1 (P holds).

* unmodified rows: 26, rank 26;
* modified rows: 27, with q list
  `{89,85,82,80,77,74,68,64,62,55,53,50,47,43,40,38,35,32,29,25,22,20,17,14,10,8,5}`;
* For **none** of these 27 q is `(e_q,1)` in U (span of the unmodified
  target rows): all 27 classes are nonzero in `E_{S'}/U`.
* For none of the 27 modified rows is the whole row in U.

So the naive "S30 core/unmodified rows absorb the modified rows" identity
does not hold at the actual transition S42 -> S42∪{94}, t=95.  (Same for
t=96, c=2.)  This is the requested obstruction to that identity: the
modified rows cannot be removed from the spanning set by expressing their
unit additions in the unmodified target-row span.

## Interpretation

The obstruction shows that a proof cannot simply (a) discard modified
rows or (b) replace them by embedded old rows using combinations of
unmodified target rows.  Any absorption must use additional rows (e.g.
old rows certified by Q(S) at other admissible parameters) or a more
global argument in the dual system (M1)-(M2).  We did not find such an
argument, so fixed-core heredity remains open.

## Files / reproducibility

The two scripts are short inline Python invocations over
`dir18/gf2.py`; all ranks were computed by the corrected `rank_rows`;
the unit-vector combinations were obtained by an echelon basis with
coefficient tracking over the unmodified target rows.
