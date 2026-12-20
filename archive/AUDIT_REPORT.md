# AR20 adversarial audit — final (includes the D=2309 counterexample)

Date: 2026-12-19 (last revision after the lead's D=2309 notice).
Auditor: ar20-auditor.
Scope: `F:\GoldBach\ar20_archive\README.md`, the current verified Lean sources
(`Ar20Reduction.lean`, `Ar20M9.lean`, `Ar20Bridge.lean`, `Ar20Gcd.lean`,
`Ar20Final.lean`, `Ar20Kernel.lean`, `Ar20Mod3.lean`,
`Ar20LowWindowConditional.lean`, `Ar20Dir15Block.lean`, `Ar20Endpoint.lean`,
`Ar20FiniteBase.lean`, `Ar20PrimeComplete.lean`), and recent reports/work in
`ar20_work\{dir20_rough,dir15,finstate,dir21_line5,dir21,dir22_minimal,audit}`.

## 0. Bottom line

1. **C_PC is FALSE.**  An independent re-implementation from the Lean
   definitions reproduces the counterexample
   `D=2309, c=2307, t=2330, |S|=861`: all `C_PC` hypotheses hold, but
   the B-rows have rank `859 < |S|-1 = 860`.  A weight-12 nonconstant
   supported vector is orthogonal to **all 1461 B-rows** and all 1358
   F* rows.  Details in §2.
2. **C_PC_Fstar is FALSE as well** (same `S,t,w`; rank F* = 859 < 860).
3. **ConjectureC_B is also FALSE** (same `S,t`: its definition lacks the
   `PrimeComplete` hypothesis).  The older `ConjectureC_Fstar` was
   already false.  Hence `ar20_of_C_PC`, `ar20_of_C_PC_Fstar`,
   `ar20_of_conjectureC_B_and_base` and the other theorems whose only
   route goes through these hypotheses are **formally valid but vacuous**:
   their antecedent is false.  They cannot support the frozen AR20
   statement for `m >= 30`.
4. **No remaining Lean declaration asserts `C_PC` (or `C_PC_Fstar`,
   `ConjectureC_B`) as an unconditional theorem, and no other archive
   file uses those theorems.**  All occurrences are implications with the
   hypothesis as an explicit argument.  However `README.md` and
   `PRIMECOMPLETE_REPORT.md` are now stale: they present C_PC as an
   unproved/open hypothesis and the "prime-complete endpoint" as the
   current endpoint.  That must be marked FALSE/withdrawn.
5. **FINITE_BASE and the conditional chain are still valid.**
   I freshly rebuilt all 12 files in dependency order from source
   (Lean 4.36.0, exit 0) and checked `#print axioms`: only
   `propext`, `Classical.choice`, `Quot.sound`; no `sorryAx`,
   `Lean.ofReduceBool`, `Lean.trustCompiler`, `native_decide`, `axiom`,
   `unsafe`, `extern`.  My independent Python recomputation checks all 21
   finite-base certificates (`m=9..29`): rank `n-1`, nullity 1, certificate
   OK, in all 21 cases.
6. **New consequence of FINITE_BASE (verified in the audit Lean file):**
   the frozen literal AR20 statement is now unconditional for
   **every `9 <= m < 30`**, not just `m=9` (and the previously known
   `m=11`).  `README.md`'s status line "Only m=9 is done" is stale.
   For `m >= 30` the result remains conditional: the surviving endpoint is
   `ar20_of_Pm_and_base`, with `Pm m` for all `m >= 30` still unproved
   (and `Rigid`/`Pm` for actual prefixes is not refuted by the D=2309 S,
   which is not a prime prefix).
7. Recent reports: `finstate/REPORT.md` is mostly careful and its
   certificates reproduce; an earlier collision-parity argument is
   correctly retracted (but the old file remains under a warning name).
   `dir21_line5` initially had a residue-class bug (484 vs 480 classes),
   which I reported and which the owner fixed; its R-failures are NOT
   N/C_PC failures.  `dir21` and `dir22_minimal` reproduce the D=2309
   counterexample.  Minor wording issue: `dir22_minimal/REPORT.md` says
   "the first counterexample is at D=2309" while `dir21/REPORT.md`
   correctly says no minimality of D=2309 is claimed.

---

## 1. Fresh compile and axiom audit

All the archive/source files in `F:\GoldBach\ar20_archive` are byte-identical
to the working copies in `F:\GoldBach\markel-lean` (checked), and all entries
of `ar20_archive\SHA256SUMS.txt` match.

**Stale-olean caution.**  The pre-existing `.lake/build/lib/lean` oleans for
`Ar20Kernel` (12:51) and `Ar20LowWindowConditional` (16:11) were older than
their source files (12:59 and 16:22).  A plain `lake env lean File.lean`
just imports whatever olean is on LEAN_PATH; it does not re-check the imported
source.  Therefore I did not rely on the shipped oleans.  I rebuilt the whole
chain into a separate directory
`ar20_work\audit\olean`, running the elan `lean` executable directly with that
directory first in `LEAN_PATH` (so every import resolves to the freshly
rebuilt olean, recursively).  Script: `rebuild_chain_fresh.ps1`; log:
`rebuild_chain_fresh.log`.

Fresh chain (all exit 0, no errors/warnings from the AR20 files):

| file | seconds |
|---|---:|
| Ar20Reduction.lean | 29.5 |
| Ar20M9.lean | 24.3 |
| Ar20Bridge.lean | 24.4 |
| Ar20Gcd.lean | 25.4 |
| Ar20Final.lean | 19.7 |
| Ar20Kernel.lean | 26.4 |
| Ar20Mod3.lean | 21.4 |
| Ar20LowWindowConditional.lean | 19.5 |
| Ar20Dir15Block.lean | 22.8 |
| Ar20Endpoint.lean | 32.4 |
| Ar20FiniteBase.lean | 123.3 |
| Ar20PrimeComplete.lean | 15.0 |

Axiom audit (`audit\axioms_audit.lean`, `axioms_audit.out`, exit 0;
`audit\extra_theorems.lean`, `extra_theorems.out`, exit 0).  Every one of
`FINITE_BASE`, `shiftedExponents_primeComplete`, `C_PC_implies_Pm`,
`C_PC_iff_rank_B`, `kernelSupportRigid_of_C_PC`, `ar20_of_C_PC`,
`ar20_of_C_PC_Fstar`, `Pm_rigid`, `rigid_succ_of_Pm`, `rigid_of_forall_Pm`,
`kernelSupportRigid_of_rigid`, `kernelSupportRigid_of_Pm_and_base`,
`ar20_of_Pm_and_base`, `ar20_of_kernelSupportRigid`,
`crossing_even_of_kernelSupportRigid`, `Pcond_iff_rank_B`,
`crossing_even_nine`, `audit_ar20_lt30`, `audit_C_PC_hyp_satisfied`
depends only on
`[propext, Classical.choice, Quot.sound]`.  No `sorryAx` or
`Lean.ofReduceBool` appears.  The printed definitions of `C_PC`, `Allowed`,
`Admissible`, `Pcond`, `Pm` in `axioms_audit.out` are exactly the source
definitions.

Source grep over the 12 files finds no `sorry`, `admit`, `axiom`,
`native_decide`, `unsafe`, `implemented_by`, `extern` outside a docstring
sentence in `Ar20PrimeComplete.lean:24`.

Arithmetic of `Allowed`: `rq 3=0, rq 5=1, rq 7=2, rq 11=4`; with the exact
predicate `not (rq q < x ∧ x % q = rq q)`, the small values
`0,1,2,4` are allowed (not just `1,2,4`), and the forbidden values in
`0..30` are `3,6,9,11,12,15,16,18,21,23,24,26,27,30`.  `S_30` (29 elements,
max 55) is all allowed and prime-complete (checked independently); its
`shiftedExponents 30` agrees with the Lean `S_30`.

---

## 2. Confirmed counterexample to C_PC / C_PC_Fstar / ConjectureC_B

Construction (`ar20_work\dir21\REPORT.md`, `dir21\sym_construction.py`),
re-implemented from scratch in
`ar20_work\audit\verify_cpc_counterexample.py` (no project imports):

```
c = 2307, D = 2309, t = 2330, g = t-D = 21
B  = { r : 0 <= r <= D and 2r+3 is prime }          |B| = 623
S  = B union { c-r : r in B, 0 <= c-r <= D, Allowed(c-r) }   (D already in B)
```

Independent results (`verify_cpc_counterexample.out` / `.json`):

* `|S| = 861`, `max S = D = 2309`, all elements distinct; 623 base
  prime-exponents + 237 reflected points + D.
* `S_30 subset S`: True.  All `x in S` satisfy `Allowed`: True.
  `PrimeComplete S`: 0 violations among all `0<=r<=2309` with `2r+3`
  prime.  `t=2330 > D` and `Admissible t`: True.
  (As a sanity check `t mod (3,5,7,11) = (2,0,6,9)`, none equals
  `(0,1,2,4)`.)
* `B(S,t) = {k in [1,D] : t-k not in S}` has 1461 elements,
  **rank 859 < 860 = |S|-1**.  (This is exactly the Lean `Bset`/`Pcond`
  index set.)
* `F*(S,t)` has 1358 rows, **rank 859**; `Res(t)` has 1350 rows,
  **rank 859**.  `Res subset F* subset B` checked.
* All rows `{d_k:1<=k<=D}` have rank 860 = |S|-1 (so this `S` is actually
  rigid in the full `Rigid` sense; the failure is the missing boundary rows
  in `Pcond`, not a failure of full-row rigidity).
* Explicit nonconstant witness:
  `W0 = {47,49,50,52,53,55,2252,2254,2255,2257,2258,2260}` (weight 12;
  six reflection pairs `{p,2307-p}`), contained in `S`.
  Define `w = 1_{W0}`.  Then for **all 1461** `k in B(S,2330)` the pairing
  `<w,d_k>` is 0 (`B-row violations = {}`).  Also all 1358 F* rows have
  pairing 0.
  Hence `w` is a nonconstant supported vector in the kernel of the B rows:
  `Pcond S 2330 (sup S)` is false → **C_PC is false**.
  The same `w` shows `C_PC_Fstar` is false (it is orthogonal to all F* rows).
  Since `C_PC`'s extra `PrimeComplete` hypothesis is not part of
  `ConjectureC_B`, the same `S,t,w` also refutes `ConjectureC_B`.
* `T_w = {43,48,52,57,2248,2253,2257,2262}`; missing nonzero residues
  `q=3:{2}, q=5:{1,4}, q=7:{2,4,5}, q=11:{1,3,5,6}`.  Thus this also
  refutes the all-residue cover criterion (and N/R/F* at this t).
  These values agree with `dir21/counterexample_certificate.json`.

The certificate is a finite exact integer computation; it was reproduced by
two independent implementations (dir21's and mine).  I did not find a Lean
formalization of `¬C_PC` among the files present at audit time; the
counterexample is therefore recorded as a computationally verified finite
counterexample, not as a kernel-checked Lean theorem.

Relations: `C_PC -> P_m` and `C_PC -> AR20` remain valid formal implications,
but with a false hypothesis.  In particular `ar20_of_C_PC (hC : C_PC) : AR20`
is **vacuous**; `kernelSupportRigid_of_C_PC`, `C_PC_Fstar_implies_Pm`,
`ar20_of_C_PC_Fstar`, `kernelSupportRigid_of_C_PC_Fstar` are all vacuous.
`C_PC_iff_rank_B` is a valid equivalence between two now-false propositions.
Because ConjectureC_B is false, `conjectureC_B_implies_Pm`,
`ar20_of_conjectureC_B_and_base`, `kernelSupportRigid_of_conjectureC_B_and_base`,
`conjectureC_B_iff_rank_B` are vacuous (or equivalences of false sides) too.
I checked (grep over all archive Lean files) that no other file uses these
theorems and that no declaration proves `C_PC`, `C_PC_Fstar` or
`ConjectureC_B` unconditionally.

**Still valid:** `FINITE_BASE`; `kernelSupportRigid_of_rigid`;
`ar20_of_kernelSupportRigid`; `ar20_of_Pm_and_base` (hypothesis `Pm` still
open); `ar20_of_lowWindowRigid` (window hypothesis open);
`Pcond_iff_rank_B` and the other algebraic lemmas.  The Pm→Rigid one-step
chain is not affected by the counterexample.

---

## 3. FINITE_BASE and the unconditional small range

`Ar20FiniteBase.lean` proves `FINITE_BASE : FiniteBase`, where
`FiniteBase = ∀ m, 9 <= m -> m < 30 -> Rigid m`
(`Ar20Endpoint.lean:766-767`).  I independently parsed `cert9..cert29` out of
the Lean source and recomputed, with a fresh GF(2) implementation:

* every `S_m` for `m=9..29` has rank `n-1` and nullity 1 on all rows;
* every `(p, ks)` certificate entry has `p in S_m`, `p != 0`, all `ks > 0`,
  and XOR of the rows `k in ks` is exactly the indicator of `{p,0}` on
  `S_m`;
* every `p in S_m \ {0}` is covered;
* all 21 `certOK_*` are True.

Output: `audit\indep_check.out` (table for all 21; `ALL_OK=True`).  This
matches the source `CertOK`/`kerConst_of_certOK` reasoning.  Note the
`#print axioms FINITE_BASE` result is the standard three axioms only.

Consequences:
* The proof of `FINITE_BASE` is genuine and does not depend on C_PC.
* Combining `FINITE_BASE` with `kernelSupportRigid_of_rigid` and
  `crossing_even_of_kernelSupportRigid` gives, unconditionally, the literal
  frozen AR20 statement for **every `9 <= m < 30`**.  I put this in
  `audit\extra_theorems.lean` as `audit_ar20_lt30`; it compiles (exit 0) and
  has only the standard axioms.  The README top status ("Only m=9 is done")
  is therefore outdated.  (The existing `crossing_even_nine` and the
  separately existing m=11 theorem are of course still valid.)
* `FINITE_BASE` does NOT cover `m=30`; for `m>=30` the only route in the
  archive is through the now-refuted C_PC/ConjectureC_B hypotheses or the
  still-open Pm hypothesis.

Independently, direct exhaustive enumeration of the literal frozen
condition on the prime prefixes for `m=9..15` (`audit\direct_ar20.out`)
finds exactly the two trivial subsets `∅` and `S` in every case.

---

## 4. Other independent recomputations

* **`Pm` for actual prefixes**: `audit\pcheck.py` computes the B-row rank at
  `t = stepPoint m` for `m=9..130`.  All `m=30..130` pass
  (`rank B = n-1`).  For `m<30` it fails for 20 of 21 cases (only m=25
  passes).  That is expected: `Pm` is the strengthened invariant assumed for
  `m>=30`; the small `m` are handled by `FINITE_BASE` (Rigid only), not by
  Pm.  It is not a contradiction with the formal chain.
* **`Pcond` / rank equivalence**: I inspected the proof of
  `Pcond_iff_matrix_kernel` and `Pcond_iff_rank_B`; it is the standard
  kernel/rank-nullity argument with `sum_drow_eq_zero` giving that the
  constants lie in the kernel.  No off-by-one: `Bset` is
  `{k ∈ [1,sup S] : t-k ∉ S}`, and `Pcond` uses exactly the same indices.
  With `0 ∈ S`, any `k > t` has `t-k = 0 ∈ S` and is excluded automatically.
* **`dpair_eq_coeff` / `kernelSupportRigid_of_rigid`**: the coefficient
  identity and the `D-k` reflection index were checked against the
  definitions; the direction Rigid → KernelSupportRigid is consistent.
* **`extension_of_P`**: uses the row modification
  `d_k' = d_k + [t-k ∈ S](e_{t-k}+e_t)` and the new rows; its hypotheses
  (`0 ∈ S`, `t ∉ S`, all `p < t`, `g > 0`) match the uses in
  `rigid_succ_of_Pm`.  No missing `t-k` vs `k` or index-shift error found.
* **Non-vacuity of the C_PC hypotheses** (before it was refuted):
  `audit_C_PC_hyp_satisfied` proves in Lean that the hypotheses of C_PC are
  satisfiable at `S = shiftedExponents 30`, `t = stepPoint 30`.  So the
  falsehood is a genuine failure of the conclusion (at D=2309), not a
  contradictory antecedent.

---

## 5. Audit of recent finstate / dir21_line5 / dir22 claims

### 5.1 finstate (`ar20_work\finstate\REPORT.md`)

* Its central equivalence `N(S) fails ⇔ ∃ nonconstant w with U_q(w) missing
  a nonzero residue for every q` was derived/inspected; the argument using
  CRT on the four moduli is correct.  `verify_cover_equivalence.py` was
  re-run: all 12 random small sets agree between direct rank and cover
  enumeration.
* `scanN_actual.py 345` was re-run (`audit\scanN_345.out`):
  `m=345 D=1165 n=344 bad classes 0` among the proper 480 classes.  The
  report's S_345 N-pass claim is confirmed.  (This is now only a
  small-scale fact: the D=2309 counterexample shows N is false in general.)
* The reflection certificate was re-run: both S and T=2307-S are allowed,
  row-isomorphic, same 480 rank vector before addition, different vectors
  after adding x=1217.  This is a valid statement that the full per-residue
  rank vector is not a Markov state for same-label addition.  It does not by
  itself refute N and the report is careful about that.
* The `Sfail`/`Spass` residue-count certificate was re-run.  It is valid
  numerically (same residue counts, 40 bad classes vs 0), but `Sfail` is
  NOT Allowed (its exceptional residues are lifted above `r_q`); the report
  correctly says this is auxiliary only.  Do not cite it as an allowed-class
  counterexample.
* **Earlier invalid argument, now retracted:** the script now named
  `failed_collision_parity_attempt.py` (formerly `n_obstruction.py`) claimed
  that `p=10, p'=1165` (difference 1155) gives a dual witness
  `w=e_10+e_1165` for S_345, because `F_w ≡ 0 mod (x^1155-1)`.  That
  implication is wrong: vanishing mod `x^1155-1` only gives the sum of
  coefficients in each residue; individual coefficients `<w,d_k>` need not
  vanish.  Directly: `<w,d_k>=1` for k=2,4,5,... (many), and
  `rank Res(1168) = 343 = n-1`; the report's §1/§6 now correctly retracts
  the argument and warns not to cite it.  Do not use that old script's
  docstring.
* Its "natural finite states fail" conclusions are hedged and not claimed
  as unconditional no-go theorems.  No overclaim found in the final report
  beyond ordinary numerical language.

### 5.2 dir21_line5 (`ar20_work\dir21_line5\REPORT_line5.md`)

* I found that the (then) `cpclib.all_adm_residues()` returned **484**
  classes (it applied the number-level `allowed(a)`, which keeps the low
  exceptions 0,1,2,4) and `near_residues(D)` included these 4
  non-admissible classes for D≥578.  The correct number of admissible
  residue classes is 480.  I reported this; the owner added
  `class_admissible` and fixed both functions.  All earlier `bad` lists
  were empty, so no false counterexample resulted; for D≥578 those scans
  were simply testing 4 extra classes (a stronger test).
* The R-failures found by the exhaustive R scan (D=62,67,68,80,82,83,85,88,
  95; listed in REPORT_line5 §2) are failures of the all-residue
  strengthening R at **non-near** classes.  They are NOT failures of N
  (near `t∈(D,2D]`), NOT F*/B/Pcond failures, and NOT counterexamples to
  C_PC.  The report makes this distinction; my independent check of the
  listed D=85/95 sets confirms their all-row rank is n-1 and they pass
  near classes.
* The report's exhaustive N scan D=201..245 was partial at the time
  (25,696/36,864 sets, 0 N-failures).  The later D=2309 counterexample
  supersedes the positive expectation; do not interpret the partial zero as
  evidence for N.

### 5.3 dir21 (`ar20_work\dir21\REPORT.md`) and dir22_minimal

* `dir21/REPORT.md` is consistent with my independent reproduction:
  same D,c,t,S,w, ranks, missing residues.  Its statement that no minimality
  of D=2309 is claimed is the correct one.
* `dir22_minimal/REPORT.md` correctly derives that the D=2309 example also
  refutes N, R, F* (using `Res(t) ⊆ F*(S,t) ⊆ B(S,t)` for g=21>4); my
  computation verifies `rankRes=rankF*=rankB=859`, so the implication is
  sound.  Minor overclaim: its §0 says "the first counterexample is at
  D=2309"; no minimality proof is supplied and `dir21/REPORT.md` explicitly
  disclaims it.  Call it the smallest found / the current counterexample,
  not "the first" unless minimality is proved.
* `dir22_minimal`'s earlier "lifting" and "deletion" identities look
  correct on their face (they evaluate the changed rows at x); they are
  numerical identities, not a proof of C_PC.  No reliance on them for
  AR20 is present.

---

## 6. Confirmed flaws / suspicious items / what is genuinely verified

**Confirmed flaws**

1. C_PC is false (D=2309 construction).  So is C_PC_Fstar, and
   ConjectureC_B (and the older ConjectureC_Fstar).
2. Consequently `ar20_of_C_PC` and every theorem deriving Pm/AR20 from
   C_PC/C_B/C_PC_Fstar is vacuous.  The archive README and
   `PRIMECOMPLETE_REPORT.md` still present the C_PC route as verified/open;
   they must be marked withdrawn/refuted.  (No such theorem claims C_PC
   true unconditionally, and no other file calls them.)
3. `README.md` still says "Only m=9 is done"; now frozen AR20 for all
   `9<=m<30` follows unconditionally from FINITE_BASE (verified in
   `audit_ar20_lt30`).
4. finstate's former collision-parity counterexample was invalid; it is
   retracted in the final report but the old script/docstring remains.
   `dir21_line5`'s residue-class count was 484 instead of 480 (fixed).
5. `dir22_minimal`'s "first counterexample at D=2309" is an unproved
   minimality phrasing.

**Suspicious but unconfirmed**

* Whether any group plans/claims a Lean kernel proof of `¬C_PC`; I did not
  find one.  The D=2309 verification here is a finite exact Python
  computation, not a Lean theorem.
* `C_PC` does not refute `Pm m` for actual prime prefixes and it does not
  refute full-row `Rigid` for the D=2309 set (full rows have rank 860).
  Therefore the actual-prefix Pm/Rigid route remains open; its numerical
  support (dir15 m=30..500; my independent m=30..130) is not a proof.
* Pre-existing standard `.lake` oleans for Kernel/LowWindow were older than
  their sources; my fresh audit olean rebuild resolves this.  Rebuild from
  source (or use the audit oleans) before citing any compile logs made
  against the old oleans.

**Genuinely verified (kernel-checked, fresh compile, standard axioms only)**

* `FINITE_BASE : FiniteBase`; all 21 certificates independently
  re-checked.
* `kernelSupportRigid_of_rigid`, `kernelSupportRigid_of_Pm_and_base`,
  `ar20_of_Pm_and_base`, `ar20_of_kernelSupportRigid`,
  `crossing_even_of_kernelSupportRigid`, `Pcond_iff_rank_B`,
  `Pcond_iff_matrix_kernel`, `extension_of_P`, and the structural
  reductions (Reciprocal kernel parameterization, bridge, etc.).
* Conditional: `ar20_of_Pm_and_base` (Pm for all m>=30 open);
  `ar20_of_lowWindowRigid` (window hypothesis open).
* Unconditional now: frozen AR20 for every `9 <= m < 30` (from FINITE_BASE
  + the proven interface, `audit_ar20_lt30`), the earlier m=9/m=11
  theorems, and all algebraic lemmas unaffected by C_PC.
* The only previously claimed route to `m>=30` via C_PC/C_B is dead.

---

## 7. Audit evidence files (all under `ar20_work\audit\` unless noted)

* `AUDIT_REPORT.md` — this report.
* `rebuild_chain_fresh.ps1`, `rebuild_chain_fresh.log` — fresh
  audit-first rebuild (12/12 exit 0).
* `oleans\` — freshly rebuilt oleans used for all audit Lean files.
* `axioms_audit.lean`, `axioms_audit.out` — axiom/type/definition audit.
* `extra_theorems.lean`, `extra_theorems.out` — `audit_ar20_lt30` and
  `audit_C_PC_hyp_satisfied` (standard axioms).
* `indep_check.py`, `indep_check.out` — independent finite-base certificate
  recomputation.
* `verify_cpc_counterexample.py`, `.out`, `.json` — independent D=2309
  C_PC counterexample verification.
* `pcheck.py`, `pcheck.out` — Pm check for actual prefixes m=9..130.
* `direct_ar20.py`, `direct_ar20.out` — literal frozen AR20 enumeration
  m=9..15.
* `scanN_345.out`, `verify_cover_equivalence.out` — reproduced finstate
  claims.
* Independent evidence in other dirs: `dir21\counterexample_certificate.json`,
  `dir21\REPORT.md`, `dir21_line5\REPORT_line5.md`,
  `finstate\REPORT.md`, `dir22_minimal\REPORT.md`.
