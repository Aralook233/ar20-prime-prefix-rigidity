# dir20-rough round 2: prime-complete F*-spanning target

Date: 2026-12-19. Work dir `F:\GoldBach\markel-lean\ar20_work\dir20_rough`.

Target now: for every `S ⊇ S30` that is **PrimeComplete** (contains every
`r ≤ D` with `2r+3` prime) and residue-allowed (`S ⊆ A`), for every
11-admissible `t>D`, the F* rows span `E_S`.

## 0. Result of this round

**No proof and no counterexample was found.**  The target remains open.
What was obtained:

1. A stronger finite-range verification: all 3712 prime-complete sets with
   `D ≤ 200`, all 285642 admissible `(S,t)` pairs, have full F*-rank and are
   rigid (0 deficiencies, 0 rigidity failures).
2. A clean reduction of F*-spanning (for `g>4`) to a purely residue-class
   statement `N(S)` / `R(S)` about rows `d_k` with
   `k ≡ t-r_q (mod q)` for some `q∈{3,5,7,11}` (no initial-segment rows).
   All prime-complete tests support that residue-only spanning is true
   already for `t∈(D,2D]`; but this is still unproved.
3. Several preservation tests: the near-residue property is preserved under
   prime-complete-preserving additions in all 135 exhaustive small cases and
   120 random large cases.  It is **not** preserved for arbitrary allowed
   additions (explicit D=62, add x=77, residue a=89), so any induction needs
   the prime-complete move restriction.
4. A structural obstruction: the target includes `t>2D`, where `F*=B` is the
   full row set.  So it implies rigidity of every prime-complete S, in
   particular the original AR20 rigidity for all actual prefixes.  It cannot
   be obtained from residue arithmetic alone without solving that open
   problem.

## 1. Exact reduction to near residue rows

For `S⊆[0,D]`, `t>D`, `g=t-D`, define

```
Res(t) = { 1 ≤ k ≤ D : exists q in {3,5,7,11}, k ≡ t-r_q (mod q) },
r_q = (q-3)/2 = 0,1,2,4.
```

`F* = [1,g-1] ∪ { k∈[g,D] : t-k∈A^c }` where `A^c` means residue-forbidden.
For `g>4` and `k∈[g,D]`, `t-k > 4 ≥ r_q`, so the boundary condition
`t-k>r_q` is automatic, and

```
F* = [1,g-1] ∪ (Res(t) ∩ [g,D])    (g>4).
```

Since `Res(t) ∩ [1,g-1] ⊆ [1,g-1]`, this gives `Res(t) ⊆ F*` for `g>4`.
Hence if

> **N(S):** for every admissible `t` with `D < t ≤ 2D`, the rows
> `{d_k : k∈Res(t)}` span `E_S`,

then F* spans for all admissible `t≤2D` with `g>4`, and also for `t>2D`
(because F*=all rows contains Res(t0) for any admissible `t0∈(D,2D]`).
The cases `g=1,2,3,4` differ from Res(t) by at most four boundary rows
`k=t-r_q`; they are covered by the finite exhaustive check and are the only
technical residue of this reduction.  (`N` fails for S30 at t=68,g=13;
D=55 is covered by the finite check; all prime-complete sets with D≥62
pass every tested N check.)

Equivalent all-residue statement: define rows `R(a)` by `k≡a-r_q mod q`
for `a` admissible.  Then `N(S)` says `span R(a)=E_S` for every admissible
`a mod 1155` having a representative in `(D,2D]`.  For `D>1155` this is all
admissible `a`.  The stronger statement `R(S)` (all admissible a) was true
for all prime-complete sets tested from D≈109 onward (random to D=700).

## 2. New exhaustive / search data

* **Exhaustive prime-complete, D≤200, all admissible t:**
  `primecomplete_rigidity.py`:
  `nsets=3712, rigdef=0, allg_def_sets=0, totalg=285642, time=224s`.
  For every prime-complete S (all prime exponents ≤D plus any subset of
  the rough allowed exponents ≤D with max D), all gaps `g=1..D` with
  admissible t satisfy rank F*=n-1 and rank all rows=n-1.
* Prime-complete D≤104 also checked separately (`primecomplete_small.py`,
  `primecomplete_search.py`: 10,034 random (S,t) tests with D<260, all g≤25
  plus random g: 0 deficits).
* Random prime-complete D∈[200,600], 80 sets, sampled gaps and full-rigidity:
  0. Random prime-complete D≤700 (30 sets, all admissible residue patterns
  R): 0.
* Random arbitrary S⊇S30 (not necessarily prime-complete): D∈[100,400],
  250 sets, sampled gaps: 0 F* failures; D∈[100,170], 100 sets all gaps:
  5593 checks, 0 failures.  Sparse S=S30∪{D} for D≤260 and
  S30∪{D,x} for D≤160: 50,851 checks, 0 failures.
* Annealing over optional rough composites (prime-complete), 150 trials
  D∈[150,350], objective deficiency, max deficiency found 0.

The exhaustive evidence strongly supports the prime-complete target but is
not a proof.

## 3. Preservation experiments

Let `N(S)` be the near-residue property above.

* Exhaustive prime-complete S with `D≤140`, every prime-complete-preserving
  maximal addition `x` (either the next shifted-prime exponent, or a rough
  composite before it): 135 transitions, 0 failures.
* Random prime-complete S, D 62..400, one random prime-complete move:
  120 transitions, 0 failures.
* Random **unrestricted** allowed addition: fails (expected).  Explicit
  counterexample: D=62, S=P_62=S_of_m(31), add x=77 (a shifted-prime
  exponent, but skipping primes 64..74), then at residue a=89 the Res rows
  do not span (`N` fails).  So an induction must add the next prime exponent
  or a rough composite below it, i.e. preserve prime-completeness.

## 4. Obstruction and status

For `t>2D`, `g=t-D>D`, so `F*=B=[1,D]` and the target says
`rank{d_k:k=1..D}=n-1`, i.e. rigidity of every prime-complete S.  Taking
`S=S_m` (the actual shifted-prime prefix) recovers the original AR20
rigidity statement.  Thus a proof of the new target would prove AR20 for all
prime-complete prefixes; conversely it is a strengthening of the open
P/Q problem on the prime-complete subclass.  Neither the residue-only
reduction nor the finite-state/preservation tests currently yield a proof
of that rigidity.  The target is still open; no Lean proof of it is claimed.

## 5. Files (this round)

* `primecomplete_rigidity.py` — exhaustive D≤200 all gaps, all prime-complete.
* `primecomplete_random_big.py` — random D 200–600 full rank / sampled gaps.
* `residue_only_test.py`, `residue_only_gscan.py`,
  `residue_only_random_big.py` — Res-only R/N checks.
* `N_preservation_test.py`, `N_preservation_primecomplete.py`,
  `R_preservation_test.py`, `R_preservation_small.py` — preservation tests.
* `random_s30_findfails.py`, `random_s30_allg.py`, `sparse_s30_scan.py`,
  `anneal_primecomplete.py` — counterexample searches.
