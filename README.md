# AR20 — verified reductions, finite checks, and an open residue

**Status (2026-12-20): OPEN. This repository does not contain a proof of AR20.**

This is an archival research record for the task `L-triangle-log-saving-ar20`
(desk `triangle-log-saving`, module `Conjectures.TriangleLogSaving.Ar20`).
It is not a proof of the frozen statement for all `m ≥ 9`. The purpose is to
preserve what is machine-checked, what is only finite numerical evidence, and
which natural proof routes have already been disproved.

## The frozen statement

```lean
open scoped Classical in
∀ m : ℕ, 9 ≤ m →
 let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
 ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
  Even ((S.filter fun p => p + k ∈ S ∧ ¬ (p ∈ V ↔ p + k ∈ V)).card)) →
 V = ∅ ∨ V = S
```

Ordered in a probability-friendly way: for a subset `V` of the first `m−1`
odd primes, if every difference colour has an even number of crossing pairs,
then `V` is empty or all of `S`.

## What is actually verified

### Lean-checked (unconditional)

- `lean/Ar20FiniteBase.lean`: `FINITE_BASE : FiniteBase`, i.e. the required
  statement for every `9 ≤ m < 30`. Its certificates are checked by `decide`
  in the kernel (21 rows; originally compile exit 0, standard axioms only).
- `research_record/audit/extra_theorems.lean`: `audit_ar20_lt30`, which
  combines `FINITE_BASE` with the endpoint chain to give the literal frozen
  statement for every `9 ≤ m < 30`.
- `lean/Ar20RigidEquiv.lean`: `rigid_iff_kernelSupportRigid` and
  `forall_rigid_iff_forall_kernelSupportRigid` (for `m ≥ 9`), plus
  `rigid_of_kernelSupportRigid`. Here `Rigid m` is the all-distance-row
  kernel statement and `KernelSupportRigid` is its reciprocal-polynomial
  support-exclusion form.
- The conditional chain `Pm m → Rigid m → KernelSupportRigid → frozen AR20`
  is formalized in `Ar20Endpoint.lean`, `Ar20LowWindowConditional.lean`,
  and related files. These theorems are conditional; they are not a proof of
  `Pm`.

Other verified files include `Ar20Reduction.lean`, `Ar20Kernel.lean`,
`Ar20M9.lean`, `Ar20M11.lean`, `Ar20Bridge.lean`, `Ar20Final.lean`,
`Ar20Gcd.lean`, `Ar20Mod3.lean`, `Ar20PrimeComplete.lean`,
`Ar20Dir15Block.lean`. Many of the conditional endpoints named after
`C_B`/`C_PC` are vacuous because their hypotheses were later disproved; see
`archive/AUDIT_REPORT.md`.

### Numerical evidence (not a Lean proof)

- `data/largecheck/ar20_check_9_100000.tsv`: exhaustive exact F₂ rank check
  for every `9 ≤ m ≤ 100000`, 99,992 values, all with rank `d−1` (no gaps,
  no counterexample). 500 chunk certificates are alongside it.
- By `rigid_iff_kernelSupportRigid`, this is numerical evidence for the
  literal all-row `Rigid m` for that range. It is still finite computation,
  not a proof for all `m`.
- `data/rigid_scan/`: direct all-row Rigid scan for `m = 1001..5000`, plus
  spot checks at 6330, 7541, 13720 (all nullity 1).
- Observed maximum `h = deg gcd(A,A*)` is 29 at `m = 45703`; `h` is not
  bounded by 28. See `data/largecheck/REPORT.md`.

### Explicit counterexamples to stronger conjectures

The natural superset/closure strengthenings `C_PC`, `C_B`, `C_PC_Fstar`,
`N`, `R`, etc. are **false**. The audit counterexample has
`c = 2307`, `D = 2309`, `t = 2330`, `|S| = 861`, a prime-complete allowed
set containing `S_30`, and the B-row rank is `859 < 860`. A 12-weight dual
vector witnesses the corank. Details, files and proofs are in
`archive/AUDIT_REPORT.md` and `research_record/`.

A second obstruction is a non-actual 832-step `P`-true chain starting from
`S_30` and ending at that false `P` at `t=2330`. Hence a proof cannot use
only generic allowed/prime-complete/rigidity hypotheses; it must use the
exact actual prime prefix. See `research_record/longrun/REPORT.md`.

## What remains open

The only surviving clean target is the actual-prefix statement `Pm` for all
`m ≥ 30` (equivalently, ultimately `Rigid m` for all `m ≥ 9`). Extensive
finite checks and many proposed strengthenings are recorded here, but no
all-`m` proof was found.

## Repository map

- `lean/` — the verified Lean source files (flat imports; checked inside the
  original project with Lean 4.36.0 and the pinned Mathlib revision in
  `archive/`; see also `lean-toolchain` and `lakefile.toml`).
- `archive/` — the main audit report, early reports, compile logs, checksums.
- `research_record/` — all raw work directories, including later reports:
  `fresh_attack/`, `minactual/`, `longrun/`, `wild/`, `tcdense/`, `tcmono/`,
  `tc/`, `audit/`, etc. These are lab notes, not a proof.
- `data/largecheck/` — exhaustive 9..100000 rank certificate, report, code.
- `data/rigid_scan/` — direct all-row scan data.
- `literature/README.md` — citation index only (no PDFs are redistributed).

## Reproduction notes

Original checks used Python 3.12, C#/csc, and Lean 4.36.0 with the pinned
Mathlib (revision recorded in the build logs). The Lean files in `lean/`
use flat imports such as `import Ar20Endpoint`; run them in a proof-library
workspace with the `Ar20*.lean` files present, e.g.

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false Ar20RigidEquiv.lean
```

Do not run `lake update` if using the locked project. Numerical scripts and
their exact commands/output are in the corresponding `REPORT.md` files.

## Honest scope

- **No submission** was made for AR20.
- The snapshot is a research archive, not a claimed solution.
- Finite verification, conditional theorems, and negative results are kept
  separate deliberately. A reader should not cite any item here as a proof
  of the frozen statement for all `m ≥ 9`.

## Checksums, license, citation

- `SHA256SUMS.txt` at the repository root covers every file except itself.
- No license has been chosen yet; add one before making the repository public.
- If citing, please link to the repository and say clearly that this is a
  partial research archive, not a solution of AR20.
