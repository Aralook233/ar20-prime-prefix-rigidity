# dir21-line5: targeted C_PC / N counterexample search — status at stop

Lead stopped this line when C_PC was confirmed FALSE elsewhere (D=2309, n=861,
t=2330, rank 859 < 860).  This line produced NO counterexample to C_PC / N /
F* / Pcond.  It did produce new refutations of the stronger all-residue
statement R(S) (all admissible residue classes mod 1155) inside the
prime-complete class, at D=85 and D=95.

## Correct residue-class predicate (auditor caught an early bug)

`Allowed/Admissible` as a *number* predicate has low exceptions 0,1,2,4.
A residue class a mod 1155 is admissible iff `a % q != rq q` for all
q in {3,5,7,11}; this gives 480 classes, not 484.  Early batch scans and the
exhaustive R scan used the number predicate on the representative and so
included the four extra classes {0,1,2,4} (484).  Every `bad` list from those
scans was empty, so restricting to the correct 480 classes cannot introduce a
failure; scans whose range could include those classes (D>=578) are thus
supersets of the intended test.  `cpclib.py` was corrected:
`class_admissible`, `all_adm_residues()` (480), `near_residues(D)`.
The exhaustive N run D=201..245 is below 578 and is unaffected.

## New R-failures (all-residue strengthening, NOT N/C_PC counterexamples)

R(S): for every admissible residue class a mod 1155,
rank{d_k : k in Res(a)} = |S|-1.

Exhaustive R over all prime-complete allowed S >= S30 with sup S = D, D<=200
(all 484 representative classes; equivalently all 480 proper classes plus 4
extra) found exactly these failing sets (D, mask) and classes:

* D=62 (S_31), n=30: a=32,137,295,524,557,629,650,662,944; nullity 2.
* D=67 (S_33), n=32: a=64.
* D=68 (S_34), n=33: a=893.
* D=80 (S_38), n=37: a=67,802.
* D=82 (S_39), n=38: a=487,802.
* D=83, S = S_39 ∪ {83} (base prime exponents <=83 plus rough 83; note D=83
  itself is rough since 169=13^2), n=39: a=190,610.
* D=88 (S_41), n=40: a=655.
* **D=85, S = S_40 ∪ {83} = prime exponents <=85 plus rough 83, n=40:
  a=533.**
* **D=95, S = S_44 ∪ {83} = prime exponents <=95 plus rough 83, n=44:
  a=40,670,703.**

The last two are new (outside the previously reported D<=88 R-failing
prefixes and not covered by the earlier tested sparse families).  All these
a are non-near for their D (no representative in (D,2D]); hence they are NOT
failures of N(S), F*(S), B/Pcond, or C_PC.  Direct check for the D=95 set:
rank all rows = 43 = n-1; all 39 admissible t in (95,190] have rank F* = B =
43; so no near/actual failure.  D=85 set: rank all rows 39 = n-1; all 33
admissible t in (85,170] pass F* and B.

Family scan S = prime_exps(D) ∪ {83} (plus D) for allowed D=84..400, all
classes: R fails only at D=85 and D=95.

## Exhaustive N (near residues, actual t in (D,2D])

N(S): for every admissible t with D < t <= 2D, rank{d_k : k in Res(t)} = |S|-1.

* Exhaustively (all prime-complete allowed S, all near admissible residue
  classes) for D=201..245: stopped per lead after **25,696 / 36,864 sets**,
  **0 N-failures**.
* For D<=200, the completed all-class R exhaustive scan above implies N holds
  for every set tested except the already-known S30 (D=55) N-failure at
  t=68,a=68 (S30 is below the D>=56 exhaustive range; from dir20).  No near
  failures among the non-near R-failing classes.
* Prior dir20 exhaustive F* / rigidity D<=200: 0 F*/rigidity defects.

## Structured all-residue scans at larger D

Deterministic families (28 kinds: none/all rough, low/high fractions, bands,
alternating rough indices, parity of r, squares r / 2r+3, first/last roughs,
densities 10..90%, residue classes mod 3/4) were tested for **all** 484
representative classes (superset of 480):
* 196 sets: D = 650,749,850,949,1048,1198,1349 (28 kinds each) — 0 bad.
* 101 sets: D = 1499,1750,2000 (28 kinds each) and D=2500 (17 kinds) —
  0 bad.
Total 297 large structured sets, all classes, zero R failures.

## SAT encoding (no completed large UNSAT campaign)

`sat_N.py` builds a CNF for an N-failure at fixed (D,a): variables x_p for
rough allowed p<=D, w_p for p in allowed<=D, w_p => x_p, parity constraints
for k in Res(a), and nonconstancy (OR w_p, OR_p x_p & ~w_p).  Validated: for
D=55,a=68 it is SAT in 0.04s and recovers S30 with rank 27<28.  A general
UNSAT check at D=200,a=0 did not finish in >5 min with Cadical153, so no
systematic SAT coverage beyond the exhaustive runs is claimed.  The lead's
counterexample D=2309 is outside the ranges/families this line finished.

## Files

`cpclib.py`, `families.py`, `run_jobs.py`, `run_exhaustive_R.py`,
`run_exhaustive_N.py`, `sat_N.py`, `analyze_candidate.py`,
`results_batch1.jsonl`, `results_batch2.jsonl`,
`results_exhaustive_230.jsonl`, `results_exh_N_201_245.jsonl`.
