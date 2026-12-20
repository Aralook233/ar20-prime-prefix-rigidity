# dir19: independent attack on Q(S_m) / the F* row set

Date: 2026-12-19. Work dir: `F:\GoldBach\markel-lean\ar20_work\dir19`.

> **Update (round 2, see `REPORT_C.md`).**  The "Conjecture C" stated below
> used F*-spanning and is now REFUTED even with S_30 subseteq S:
> S=S_41\{64}, t=89 has rank F*=37<n-1=38 but rank B=38 (so Q/P holds).
> The lead's C(Q) (B-row P for all admissible t) remains open; all
> S_30-supersets D<=98 were exhaustively Q-checked (0 Q failures; 6 F*
> failures).  All Q checks in this file that used F* remain valid as
> sufficient tests (F* spanning implies P).
Inputs: `ar20_archive/README.md`, `dir15/{REPORT.md,PERSISTENCE_REPORT.md,
Dir15Block.lean}` (and the later retraction note).
All ranks are exact over F2 (bitmask Gaussian elimination). Scripts are in
this directory; Lean file compiled with Lean 4.36 / Mathlib, exit 0.

## 0. Outcome (short)

* **No proof of Q was obtained.**  But the residue-class/F* route is
  **obstructed in a precise, machine-checkable way**: residue avoidance mod
  3,5,7,11 plus the size threshold n>=30 does **not** imply F*-spanning.
  There are 11-admissible t and residue-consistent S of size 44 (and of
  size 29, > threshold for m) for which `rank F* = rank B = n-2 < n-1`.
  A nonconstant kernel vector of the F* rows is an explicit weight-4 vector
  and is Lean-verified (`Dir19Obstruction.lean`, exit 0).
* The numerical status of Q is improved: F*-spanning (hence P, since
  F* subset B) was checked for **every 11-admissible gap** not only for the
  actual next t:
  * m = 30..300: all admissible gaps g=1..D_m, 0 failures
    (`scanQ.py`, `scanQ_151_300.out`, total 372.8 s for 151..300);
  * samples m = 350,400,450,500: all admissible gaps, 0 failures
    (`scanQ_big.out`); further samples at 600,... are in `scanQ_1000.out`
    (see §4 for what had finished).
  This extends the earlier check m<=80 (all admissible t) to the above range.
* `rank F* = rank B` was further verified for all gaps g=1..D_m for
  m=101.. the completed range in `rankFB_121_300.out` (the earlier report
  had m=9..100).  No mismatch was found in the completed range.
* A **sharpened conjecture** is isolated (§3): Q/F*-spanning holds for every
  residue-consistent S containing the entire actual initial core
  `S_30` (all residue-allowed numbers <= 55).  It passes exhaustive and
  random tests; it fails as soon as one removes one element of S_30 even
  when large allowed tails are added.  This identifies exactly which
  input beyond residues a proof would have to use.  We have no proof.
* A proposed induction "Q is preserved on adding an allowed point" is
  consistent with all tests (2403 chained additions, 5854 deletion tests)
  but unproved; it is a sharper target than Q.

## 1. Definitions used

`S_m = {(p_i-3)/2 : i=2..m}`, n=|S_m|=m-1, D_m=max S_m,
t=D_m+g, and for p in S, `d_k(p)=a_{p-k}+a_{p+k}` (a_j=[j in S], 0 outside
[0,D]); p-k<0 is treated as 0.

Residue-consistent (admissible-set in the sieve sense):
`S & (r_q + q Z) = {r_q}` for q in Q={3,5,7,11}, where r_q=(q-3)/2.
Equivalently every element p of S has 2p+3 not divisible by 3,5,7,11
(except the four small exceptions p=r_q).  Actual S_m, m>=5, has this
property.

11-admissible t: for q in Q, not (t>r_q and t=r_q mod q), i.e. 2t+3 is
not divisible by any q in Q.  (The actual next exponent D_{m+1} is
11-admissible because 2D_{m+1}+3=p_{m+1} is prime.)

F* = {k in [1,D] : k<g or exists q in Q, t-k>r_q and t-k = r_q mod q}.
B = {k in [1,D] : k<g or t-k not in S}.
Always F* subset B (for residue-consistent S).  Every d_k has even weight,
so `P(S,t)` (span of B rows = even space) is equivalent to rank = n-1;
F* spanning implies P.  The n=44 counterexample below has rank F*=rank B
= n-2, so it also violates P, not only the sufficient F* criterion.

## 2. Obstruction: residue classes + size do not suffice

### 2.1 A weight-4 witness (Lean-verified)

```
S44 = [0,1,2,4,5,7,8,13,14,17,19,20,22,25,28,29,32,34,35,38,40,47,49,50,52,53,
       55,62,64,67,68,73,74,77,80,82,83,85,88,89,94,95,97,98]
D=98, n=44, t=115, g=t-D=17.
```

* S44 is residue-consistent: no element lies in r_q mod q above r_q
  (`S44_residue_consistent` in the Lean file).
* t=115 is 11-admissible (2*115+3=233 is prime) (`t115_admissible`).
* `rank rows{F*(S44,t)} = 42 = n-2`; `rank rows{B(S44,t)} = 42` too.
  Here B\F* = {72} only (t-72=43 is an allowed number, not in S44).
* An explicit nonconstant kernel vector: `w = 1_{49,50,52,53}`, i.e.
  support {49,50,52,53} (weight 4; w_49=w_50=w_52=w_53=1, all other
  w_p=0).  It satisfies `<w,d_k>=0` for **every** k in F*(S44,115), and
  w is nonconstant on S44 (49 in support, 7 not in support).
  This is the line `witness_orthogonal_F` in `Dir19Obstruction.lean`,
  checked by `native_decide`; `witness_nonconstant` checks nonconstancy.

`Dir19Obstruction.lean` (imports Mathlib) compiles exit 0 under
`lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false
ar20_work/dir19/Dir19Obstruction.lean` from `F:\GoldBach\markel-lean`
(compile log `Dir19Obstruction_compile.out`).  It contains NO `sorry`,
no axiom; it is a finite witness certificate, not a proof of Q.

Consequence: **any proof of "F* spans for S with |S|>=30 and
residue-consistent" from the mod-3/5/7/11 covering alone is false.**
S44 has n=44>30 and fails.  Hence any proof of Q for actual S_m has to use
some property of the actual initial prime-prefix beyond residue avoidance
and cardinality.

### 2.2 Smaller failures and the role of the initial core S_30

Two smaller residue-consistent failures (all 11-admissible t):

* n=29: `S29 = S_30 \ {13} union {64}`, D=64, t=67 (g=3),
  rank F*=rank B=27<28.  (`S_30` below is the actual m=30 prefix.)
* n=29: the earlier found `S = S_30 \ {13} union {64}` is exactly this;
  another from exhaustive small enumeration.
* Removing one element of S_30 and adding an allowed tail still fails at
  larger n: e.g. n=43, D=98, missing 25:
  `S = [0,1,2,4,5,7,8,10,13,14,17,19,20,22,28,29,32,34,35,38,40,43,47,49,50,
        52,53,55,62,64,67,68,73,80,82,83,85,88,89,94,95,97,98]`,
  t=104, g=6 (11-admissible: 211 prime), rank=41<42.
  (Random search `missing-one-core + random allowed tail`, 1432 tests,
  1 hit.)
* Earlier n=44 failure (above) is also missing the core elements 10 and 43:
  adding either one (or S_30) restored F*-spanning in that test.

So the threshold is not a size/numerical threshold; the actual initial
core matters.

## 3. Sharpened conjecture (experimental)

Let `A = {x : for all q in Q, not (x>r_q and x=r_q mod q)}` (the
"allowed"/residue-allowed numbers), and let `S_30` be the actual m=30
prefix (= A cap [0,55]; list below).

**Conjecture C.** If `S_30 subseteq S subseteq A`, S finite with
D=max S, then for every 11-admissible t>D:
`rank rows{F*(S,t)} = |S|-1`.

Since `S_m` contains `S_30` and is contained in A for every m>=30,
Conjecture C would give Q for all actual m>=30.  Evidence:

* Exhaustive: all 2^{|A cap [56,D]|} subsets containing S_30 for every
  D<=85 (a few thousand sets; `enum_core.py`), checking all admissible
  gaps: 0 failures.
* Random S_30-supersets:
  * 7500 random sets (mixed densities, D up to 200) - all pass;
  * 400 random sets D in [100,400], and 150+ sets D in [200,1000]
    (`random_core_1000.out`) - no failures in completed trials;
  * dense sets `S=A cap [0,D]` for D up to 1198 - all pass;
  * chain experiment: start at S_30, add random allowed points one by one,
    test Q after each addition; 2403 checks - no Q-breaking addition;
  * "one-deletion of the next allowed point": for random S_30 supersets,
    x = least allowed > D, deleted row k=t-x from F*(S,t); 5854 tests,
    0 failures.  For actual m this deletion also holds for all checked m.
* In contrast, Conjecture C fails without the full S_30 (see §2.2), and
  fails without residue-consistency (known m<=29 actual prefixes).

**Status: conjecture, not proved.**  We found no algebraic proof of
preservation under adding an allowed point.  The naive obstruction is the
same one that killed the round-4 R_inf argument: for S'=S union {x} and
k in [1,D], `d^{(S')}_k = d^{(S)}_k + [x-k in S](e_{x-k}+e_x)`; the old
rows are modified, so Q(S) cannot be applied to their old-coordinate parts
without extra structure.  What is new here is that the F* deletion test
above does pass on all tested S_30 supersets, so any correct induction
must keep track of modified rows (or prove a new lifting lemma); simply
citing Q(S) is insufficient.

## 4. Numerical verification ranges

| test | range | result | file |
|---|---|---|---|
| Q(S_m), all 11-admissible gaps | m=30..300 | 0 failures | `scanQ_151_300.out` (plus direct run 30..150) |
| Q(S_m), all admissible gaps | m=350,400,450,500 | 0 failures | `scanQ_big.out` |
| Q(S_m), all admissible gaps | m=600,700 | 0 failures; m=800,1000 not reached (job stopped) | `scanQ_1000.out` |
| rank F* = rank B, all gaps | m=101..195 | 0 mismatches (job stopped at 196) | `rankFB_121_300.out` |
| Conjecture C exhaustive | D<=85, all S_30 subsets | 0 failures | `enum_core.py` |
| Conjecture C random | D in [200,1000], 150+ trials | 0 failures in completed trials | `random_core_1000.out` |

`scanQ.py` checks F*-rank = n-1 for all admissible g=1..D.  Since
F* subset B and every row has even weight, this already proves P(S_m,t)
for those t.

For comparison, earlier dir15 data: Q(S_m) for m=30..80, F*=B ranks for
m=9..100 all gaps.  Our new scans extend Q to m=300 (exhaustive all
admissible gaps), to sampled m=350,400,450,500,600,700, and the rank
equivalence to m=101..195 (all gaps, see log).

## 5. What was attempted and failed (summary)

1. **Residue-class proof of F*-spanning.** Refuted in the strong sense of
   S44: residues + |S|>=30 do not imply rank n-1.  The extra property of
   actual S_m is not just "S is a subset of shifted primes"; the initial
   core S_30 (all allowed numbers <=55) seems to be what matters.
2. **Direct identities for B\F* rough-composite rows.** For m=40,t=88
   (k=5, 2(t-k)+3=169=13^2) the expression in F* rows has support 21
   (list in `inspect_expr.py` output); for other examples support is
   dense/irregular.  No short universal identity found.
3. **Induction Q(S) => Q(S union {x}).** Numerically consistent on all
   S_30 supersets tested, but no proof; the row-modification term above
   is exactly the obstruction.  The known m<=29 failures (e.g. m=27,t=52;
   m=26,t=50; m=29,t=55) also show no small-n combinatorial theorem of
   this form.
4. **Angle 1 (`rank F* = rank B`) as a residue-class lemma.** False for
   general residue-consistent sets as well as for general admissible sets
   (e.g. an admissible mismatch n=21,D=52,t=53 found in random tests;
   rankF=18, rankB=20).  For actual S_m it remains numerically true in the
   checked range, so it is a genuine arithmetic property of the actual
   prefix, not a residue-class tautology.
5. **Lean formalization of the obstruction.** Compiled cleanly, see §2.1.

## 6. Files

* `lib19.py` - definitions and fast GF(2) routines (`rows_all`, F*, B).
* `scanQ.py`, `scanQ_151_300.out`, `scanQ_big.out`, `scanQ_1000.out`.
* `inspect_expr.py` - expressions of B\F* rows; supports printout.
* `random_residue_search.py` - random residue-consistent tests (found
  S44 and others).
* `enum_residue.py` - enumeration of small residue-consistent subsets
  (found S29-type failures); `enum_core.py` - exhaustive S_30-superset test
  (D<=85, 0 failures).
* `hill_def.py` - hill-climb search for deficiency (none found).
* `rankFB_121_300.out` - all-gap F*/B rank equivalence extension.
* `Dir19Obstruction.lean`, `Dir19Obstruction_compile.out` - Lean-certified
  n=44 counterexample to the residue-class F* theorem (exit 0).

## 7. Bottom line for the lead

Q is numerically true for all tested actual m (now all admissible gaps to
m=300, samples to 500+), but we could not prove it.  The proposed
finite residue-class/F* proof over modulus 1155 is **impossible from
residue avoidance and size alone**: the explicit Lean-checked set S44
(n=44, D=98, admissible t=115, weight-4 kernel vector) refutes it.  Any
successful proof must exploit the actual initial-segment structure beyond
the 4-prime sieve (empirically, containing the full core S_30 is the sharp
condition).  We have not found a counterexample to Q on actual prefixes.
