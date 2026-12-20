# dir19 round 2 (C agent): attacking Conjecture C

Date: 2026-12-19.  Follow-up to `REPORT.md`.

## 0. Corrected distinction: Q vs the stronger F* statement

The lead's Conjecture C is

> C(Q): if S_30 subseteq S subseteq A (A = residue-allowed numbers), then
> Q(S), i.e. P(S,t) holds for every 11-admissible t>D=max S.

Here P is about the **B** rows (`B(S,t)={k in [1,D]: t-k notin S}`), not
about their subset F*.  Earlier dir19 work (and the first draft of C) used
the stronger sufficient statement

> C_F: for S as above and every 11-admissible t, rank rows{F*(S,t)} = |S|-1.

We have now **refuted C_F**, while C(Q) remains open.  This is important
because any future proof of C via F*-spanning for S_30-supersets is
impossible.

## 1. Counterexample to C_F (F*-spanning) inside the core class

Take

```
S0 = S_41 \ {64}
   = [0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,
      50,52,53,55,62,67,68,73,74,77,80,82,85,88],
```

so n=|S0|=39, D=88.  S0 contains S_30, is residue-consistent (all its
elements avoid r_q mod q above r_q), and is a subset of A.

Take t=89 (g=1): 2*89+3=181 is prime, so t is 11-admissible.

* rank rows{F*(S0,89)} = 37 < n-1=38.
* rank rows{B(S0,89)} = 38 = n-1.  So **P(S0,89) is true**.
* B\F* = {6,25}; those two extra B rows add the missing dimension.
* F* nullspace is 2-dimensional (constants plus one nonconstant class).
  One nonconstant kernel vector has support
  `[0,2,10,13,28,29,34,35,38,40,47,52,53,55,68,74,82,88]` (weight 18).
* Q(S0) itself holds: rank of the B rows is n-1 for every 11-admissible
  gap g=1..88 (35 admissible t tested), so this is not a counterexample
  to C(Q).
* Lean certificate `Dir19CoreObstruction.lean` (imports Mathlib,
  `native_decide`, exit 0, no sorry; log `Dir19CoreObstruction_compile.out`)
  machine-checks: S30 subseteq S0, |S0|=39, max=88, residue-consistency,
  t=89 admissible (2*89+3=181 prime), w nonconstant (support W0, 0 in W0,
  1 not), and `<w,d_k>=0` for all k=1..88 satisfying the F* condition
  for D=88,t=89.  Thus S0 refutes C_F in a machine-checked way.

Interpretation: `F* = B`-rank / small-prime criterion is a genuine
arithmetic property of the actual prime prefixes, not of the whole class
{S: S_30 subseteq S subseteq A}.  Core containment does not extend it.

## 2. Exhaustive enumeration distinguishing C(Q) from C_F

All 2^17 = 131072 sets S with S_30 subseteq S subseteq A cap [0,98]
(equivalently all S_30-supersets with max(S)<=98) were enumerated; for
each S every 11-admissible gap g=1..D was checked with the F* rank, and
whenever F* was deficient the B rank was also computed
(`exhaustive_core98b.py`).

Result: `done 131072 / 131072, F* failures 6, Q failures 0`
(log `exhaustive_core98b.out`).  Thus

* there are 6 pairs/instances with F*-rank < n-1 in this range (examples
  include (D,t,g,n) = (88,89,1,39), (95,98,3,32), (95,98,3,33),
  (97,98,1,39));
* none of them is a Q failure: in all 6 B-rank = n-1;
* every S_30-superset with D<=98 satisfies Q numerically.

The extended exhaustive run for all S_30-supersets up to the next allowed
number D=104 (2^18=262144 sets, `exhaustive_core104.out`) also finished:
`FINISHED done 262144 F*fails 6 Qfails 0`.  So even up to D=104 there is
no Q failure; the same 6 F* failures remain and all satisfy B-rank n-1.

## 3. Defensive / targeted searches for a Q counterexample (none found)

All checks below use the **B** rows (the actual P/Q condition), not F*.

* Random S_30-supersets with D in [100,400], 80 trials, all admissible
  gaps: 0 Q failures.  (`random` script run recorded in transcript;
  `anneal_coreB.py` also searched with B-deficiency as objective, 100
  trials: 0.)
* Remove one tail element (>55) from the actual prefix S_m, m=42..65:
  564 sets, all admissible gaps: 0 Q failures.  (In particular
  S_41\{64}=S0 above is Q-good despite its F* failure.)
* Around S0: delete one further tail element, or add an allowed x in
  [56,120]; all Q-good.
* Dense allowed sets (maximal residue-allowed S=A cap [0,D]):
  D=1499 (n=627) and D=2000 (n=835), all admissible gaps: 0 failures
  (`dense_more.out`).
* Actual prefixes: Q verified for all admissible gaps at m=800
  (D=3065,n=799, 1273 admissible gaps; 0 failures) and m=1000
  (D=3958,n=999, 1646 admissible gaps; 0 failures, 690 s;
  `scanQ_more.out`). m=1200 was not reached (job stopped). Earlier
  covered m=30..300 all gaps, m=350..700 samples (all admissible gaps),
  0 failures.

No Q counterexample was found.

## 4. Status / conclusion on C

* **C_F (F*-spanning formulation) is false** even with S_30 subseteq S;
  explicit counterexample S0=S_41\{64}, t=89 above.
* **C(Q) is not refuted.** Exhaustive all 131072 S_30-supersets with
  D<=98 and all tested larger/structured families satisfy Q.
* We have no proof of C(Q).  The original small-prime F* proof route
  cannot prove C, because F* is strictly weaker than the needed B-span
  statement inside this class.  Any proof must use the full B row set
  (or explain the missing B\F* rows).

## 5. Files

* `exhaustive_core98b.py`, `exhaustive_core98b.out` - all S_30-supersets
  D<=98, F*/Q distinction.
* `exhaustive_core98b.py` with env `DIR19_DMAX=104`,
  `exhaustive_core104.out` - extended enumeration.
* `anneal_coreB.py` - B-deficiency annealing search (none found).
* `core_w_search.py`, `core_w_search2.py` - inverse linear-system searches
  for a kernel vector supported mostly on the core (none found).
* `dense_more.out`, `scanQ_more.out` - dense/actual Q scans.
* `Dir19CoreObstruction.lean`, `Dir19CoreObstruction_compile.out` - Lean
  witness refuting F*-spanning inside S_30-superset class.
