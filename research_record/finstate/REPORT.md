# finstate: finite-state / transducer exploration for N(S)

Date: 2026-12-19.  Work dir: `F:\GoldBach\markel-lean\ar20_work\finstate`.

Read: `ar20_archive/README.md`, `dir20_rough/REPORT_PRIMECOMPLETE.md`,
`dir20_rough/REPORT.md` (and the dir20 N scripts), `dir19/REPORT.md`,
`dir19/REPORT_C.md`, `dir18/REPORT.md`.  All ranks below are exact F2
bitmask ranks; `rows_all` is `dir19/lib19.py`'s definition
`d_k(p)=[p-k in S]+[p+k in S] (mod 2)`.

## 0. Result in one paragraph

No finite-state proof and no finite certificate were obtained.  The
natural finite states are false:

* the vector of **all 480 per-residue ranks** (equivalently all
  deficiencies `n-1-rank Res(a)`) is **not a Markov transition state**
  even inside the residue-allowed class: two allowed sets S,T with
  max=1210, |S|=|T|=32 are related by the reflection p -> 2307-p, which
  carries every distance row `d_k` to `d_k`, so all unlabelled row data,
  all 480 ranks and N itself agree; after adding the same allowed
  x=1217 the rank vectors differ (one set is bad at 3 residue classes,
  the other at 2);
* residue-count data is not sufficient in the larger (non-allowed)
  class (explicit same-count pair below), while a search inside the
  allowed class for a same-count dichotomy found none.

The reason is structural: the transition under adding x needs the
**actual membership x-k in S and the coordinate label x-k** (the row
modification `d_k' = d_k + [x-k in S](e_{x-k}+e_x)` plus new rows
`e_{x-k}+e_x`).  Abstract spans/ranks and residue counts lose this
labelled-position information.  Thus a finite residue-level invariant
would have to be replaced by something that tracks positional data,
which appears unbounded.  I cannot prove there is no finite invariant in
the logical sense (a one-bit predicate "I(S)" could be invented if the
theorem were true); I can only report that every natural finite quotient
tested fails, with explicit witnesses.

Positive evidence for N itself was also extended: N holds for the actual
prefix S_345 (D=1165>1155, hence all 480 residue classes) and for three
prime-complete sets at D=1210 (minimal, maximal, random optional rough).
The known failure is still S30 at t=68.  So any induction must start after
the small base; N survives every new test.

## 1. Exact reformulation of N at D > 1155

Let Q={3,5,7,11}, r_q=(q-3)/2, and

```
Res_D(a) = {1<=k<=D : exists q in Q, k == a-r_q (mod q)}.
```

For D>1155 every admissible residue a mod 1155 has a representative in
(D,2D], so N(S) is the all-residue statement R(S): rank Res_D(a)=|S|-1
for all 480 admissible a.

For w:S->F2 let

```
T_w = { k in [1,D] : <w,d_k> = 1 }        (the correlation syndrome)
U_q(w) = { k mod q : k in T_w }.
```

Then:

```
N(S) fails  <=>  exists admissible a with w nonconstant orthogonal to
                 all rows in Res_D(a)
           <=>  exists nonconstant w such that for EVERY q in Q,
                 U_q(w) does not contain all nonzero residues mod q.
```

Proof of the last equivalence: w is orthogonal to Res(a) iff for all
k in T_w and all q, k != a-r_q (mod q), i.e. a-r_q is not in U_q(w).
For each q we need an admissible a_q (a_q != r_q) not of the form
r_q+u with u in U_q(w).  Such an a_q exists iff some nonzero u mod q is
missing from U_q(w); then take a_q=r_q+u.  CRT gives a.  Conversely if
U_q(w) contains every nonzero residue, every admissible a_q has
a_q-r_q nonzero, hence in U_q(w), so a row in Res(a) meets T_w.

Equivalently: **N holds iff every nonconstant w has at least one
q in {3,5,7,11} for which T_w hits every nonzero residue mod q.**

This is the cleanest "finite residue" statement available, but it is a
statement about the support SET of the syndrome T_w, not about its
linear reduction.  Two cautions:

1. `F_w=A W*+A* W` reduced modulo x^q-1 only records the parity of
   T_w in each residue (and, because F_w is symmetric, only parities of
   r and -r paired together).  It cannot decide whether a residue class
   is hit.  Example: in S_345 take the collision pair p=10, p'=1165
   (both shifted primes 23 and 2333, difference 1155) and
   w=e_10+e_1165.  Then W(x) = x^10+x^1165 is 0 modulo x^1155-1 (and
   W(x^{-1}) too), so F_w is 0 modulo x^1155-1, yet T_w has 542 indices
   and hits every residue modulo every q (verified; this w is not an N
   counterexample).  So quotient ring/transfer-matrix data modulo q is
   strictly weaker than the needed support data.
2. The criterion needs the actual k in T_w, i.e. actual differences
   between positions, not just S modulo 1155.  This is exactly where the
   positional information enters.

Small-check of the equivalence: `verify_cover_equivalence.py` checks
the rank verdict against direct enumeration of all 2^n-1 nonconstant w
for 12 random small allowed sets (all agree), and prints the S30 dual
witnesses.  For S30 at the actual failure t=68, the corrected dual
w (support {0,8,10,14,19,20,25,29,38,43,47,49,50,53}) has
T=[1,4,15,16,18,19,21,25,28,33,34,36,39,40,46,48,51,55], with missing
nonzero residues q3:[2], q5:[2], q7:[3], q11:[9].  Choosing
a_q=r_q+missing gives a=68 mod1155 (2,3,5,2), confirming the criterion.
(`dir15/gf2.nullspace` is buggy; all duals here use the corrected
`dir18/gf2.nullspace` or the copy in the certificates.)

## 2. Candidate finite states and the computational obstructions

### 2.1 Per-residue rank / deficiency vector is not a transition state

This is the main objection to "track the span of row classes".  For
allowed S,T below (both subsets of the residue-allowed A, both max
D=1210, n=32):

```
S = [1097,1100,1103,1109,1114,1117,1118,1120,1123,1135,1138,1142,1144,
     1145,1153,1154,1160,1168,1169,1172,1175,1177,1180,1183,1184,1187,
     1198,1204,1205,1207,1208,1210]
T = 2307 - S
  = [1097,1099,1100,1102,1103,1109,1120,1123,1124,1127,1130,1132,1135,
     1138,1139,1147,1153,1154,1162,1163,1165,1169,1172,1184,1187,1189,
     1190,1193,1198,1204,1207,1210]
```

`2307 == 2*r_q (mod q)` for q=3,5,7,11, so the reflection p -> 2307-p
preserves residue-allowedness.  Direct check: for every k=1..1210 and
every p in S, d_k^T(2307-p)=d_k^S(p).  Hence:

* all 480 rank values (and N truth) are identical;
* the bad classes before are the same for both: [(52,1),(55,2)]
  (entry = (a, deficiency));
* after adding the same allowed x=1217:
  S+x is bad at [(52,1),(55,1),(62,1)] (still fails N),
  T+x is bad at [(55,1),(62,1)] (still fails N, but a different vector);
* the two post-addition rank vectors are unequal.

So any deterministic state computed from the vector of per-residue ranks
(or from the unlabelled row-span configuration) is not a congruence for
the allowed-addition transition.  To update it one must know how the old
coordinates are labelled by actual integers; the reflection changes that
labelling while preserving all row vectors.  Reproduce:
`certify_reflection_allowed.py` (writes `reflection_allowed_certificate.json`).

A related random reflection pair with the same phenomenon but one side
passing after addition (the other side is NOT allowed there) was also
found; it is not needed.  The allowed-class certificate above is the
strong one.

### 2.2 Residue-count vector

Counts of S modulo 1155 (plus D,n) do not determine N on the larger
class of all sets: with
`Sfail=S30+1155` and `Spass` the mixed lift
`[0,1,2,4,5,7,8,17,19,22,28,34,35,47,49,52,53,1165,1168,1169,1175,
1180,1184,1187,1193,1195,1198,1205,1210]`,
both have the same 29 residue classes each with count 1, D=1210,n=29;
Sfail has 40 bad classes and Spass has 0.  However **Sfail is not
residue-allowed**: residues 0,1,2,4 are the exceptional r_q and may
only occur at their low representatives.  So this only kills a
residue-count invariant on the unrestricted class.

Inside the allowed class I searched for a same-count dichotomy and did
not find one:

* all 120 random allowed lifts of the full S30 residue multiset
  (special residues 0,1,2,4 fixed low, residue 55 lifted to 1210)
  pass N;
* 30 more such lifts, after adding x=1217, all still pass;
* sparse subsets of the S30 residue set (omitting one of the 24
  non-special residues) failed in every sampled lift (all-same outcome);
  the full residue vector passed in every sampled lift.

Thus within A, "N is determined by the residue-count vector" is still
numerically viable for these probes (we did not prove/disprove it; no
mixed pair found).  It would be a very special positive phenomenon if
true: the reflection pair in 2.1 has the same unlabelled row data but
different residue counts, so a count-based invariant is not ruled out by
2.1.  Reproduce: `certify_residue_counts.py` (auxiliary non-allowed pair),
`allowed_lift_search.py`, `allowed_lift_transition.py`,
`same_counts_search.py` (an additional ad-hoc probe dropping one
non-special residue from the full pool also had all sampled lifts fail;
its temporary file is not kept).

## 3. Why no natural finite certificate emerged

* Adding x to S changes all old rows by
  `d_k' = d_k + [x-k in S](e_{x-k}+e_x)` for k<=D, and adds
  `d_k'=e_{x-k}+e_x` for D<k<=x (only when x-k in S).  The predicate
  depends on whether x-k is an ACTUAL element of S and on which
  coordinate it is.  Neither residue counts nor any isomorphism class
  of the row configuration records that.
* The row rank data is `480` subspaces of a space of dimension
  n-1, with n unbounded; not even a fixed-dimensional object.  A
  transfer matrix over residues would have to predict these ranks after
  a position-dependent shear of every row.  The reflection certificate
  shows the shear is not invisible.
* N failure is equivalent to a support-covering property (Section 1),
  not to vanishing of a linear map modulo q; reductions modulo q only
  give symmetric parity counts.  The collision-pair example in Section
  1 (T_w huge while F_w=0 mod x^1155-1) is a concrete witness that
  transfer-matrix / linear quotient state loses exactly the needed
  information.
* Numerical search for an N-failing prime-complete set beyond the
  known small base found none.  This leaves open a positive proof of N,
  but does not supply a finite state: the only natural finite summaries
  fail as above.

## 4. New numerical evidence for N (all exact ranks)

* S_345: m=345 (primes through 2333), n=344, D=1165>1155.  All 480
  admissible residue classes: 0 bad.  This is the first prefix with two
  shifted primes congruent mod 1155 (10 and 1165); the finite-state
  warning from that collision does not break N.  `scanN_actual.py 345`
  (7.0 s).
* Prime-complete sets at D=1210, n=359 (base only), 509 (all rough),
  450 (p=0.6 random rough): all 480 classes full, 0 bad.
  `primecomplete_N_probe.py 1210 3`.
* S30 remains an N failure at t=68 (see Section 1); all other actual
  prefix N checks in dir20's `finite_base_check.out` (m=31..50) had no
  N failure.
* Dir20's 135 exhaustive + 120 random prime-complete-preserving
  transitions and exhaustive D<=200 prime-complete tests remain the
  main preservation evidence; nothing here contradicts them.

## 5. Honest feasibility

**Proof:** not obtained.  A finite-state proof based only on residue
counts / ranks / row spaces is obstructed by the certificates above.
A positive route would need a genuinely positional invariant (e.g. one
that controls the labelled difference set `(x-S) cap [1,x]` and the
row-shear effect), or a direct arithmetic argument; no finite compression
of that data is known.  If one is willing to conjecture that N is
determined by the residue-count vector within A, that is a separate
unproved combinatorial statement and the reflection pair shows the
automorphism group of the row system is too small to imply it.

**Obstruction status:** explicit, machine-reproducible obstructions:
(1) full rank-vector state is not Markov under allowed addition
(reflection pair, both allowed); (2) residue-count state fails on the
larger class (with caveat); (3) linear reductions mod q cannot see the
support-covering condition.  No unconditional theorem "no finite
invariant exists" is claimed, and N itself is not refuted at large
prime-complete sets.

## 6. Files in this directory

* `verify_cover_equivalence.py` - covers criterion vs direct rank.
* `analyze_s30_fail.py` - corrected dual for S30 at t=68.
* `certify_reflection_allowed.py`, `reflection_allowed_certificate.json`
  - main allowed-class rank-vector transition counterexample.
* `reflection_allowed_search.py` - search that found it.
* `certify_reflection.py`, `reflection_certificate.json`,
  `reflection_random.py`, `reflection_transition_search.py`,
  `reflection_search_failing.py`, `reflection_dense_search.py`,
  `reflection_wide_search.py` - auxiliary reflection probes (some pairs
  are not allowed; do not cite them as allowed-class witnesses).
* `certify_residue_counts.py`, `residue_count_certificate.json` -
  auxiliary same-count pair (Sfail not allowed).
* `allowed_lift_search.py`, `allowed_lift_transition.py`,
  `same_counts_search.py`, `probe_lifts.py`, `random_lift_search.py` -
  allowed-lift and same-count probes.
* `single_class_probe.py`, `qclass_stats.py` - single-q row-class rank
  statistics (q=3 class alone spans for one of the two nonzero classes
  at m=345; the union in Res is needed in general).
* `scanN_actual.py`, `primecomplete_N_probe.py`, `collision_probe.py` -
  N scans / collision probes.  **Warning:**
  `failed_collision_parity_attempt.py` was an early attempted
  "collision kills N" argument and is superseded; its parity reasoning
  was wrong (mod x^1155-1 only gives paired parities), and S345 actually
  passes.  It is retained only as a record of that failed argument; do
  not cite its claimed obstruction.
