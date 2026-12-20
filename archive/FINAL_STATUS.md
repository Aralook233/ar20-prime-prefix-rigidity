# AR20 final archive — 2026-12-20

## Task identity

- Gap id: `L-triangle-log-saving-ar20`
- Desk: `triangle-log-saving`, route `multiplicative-phase`
- Module: `Conjectures.TriangleLogSaving.Ar20`
- File expected by the task: `lean/Conjectures/TriangleLogSaving/Ar20.lean`
- Note: this is a task on the **triangle-log-saving** desk, not on the `goldbach` desk.

## End state

- **No submitted proof.**
- The frozen `∀ m ≥ 9` statement is **not proved**.
- All `9 ≤ m < 30` are machine-checked unconditionally (from FINITE_BASE + audited chain).
- All generic strengthenings tried (C_B, C_PC, C_PC_Fstar, N, R, F* routes, etc.) are **false**;
  the final counterexample is D=2309, c=2307, |S|=861, t=2330, rank B=859<860.
- Actual-prefix `Rigid m` (the original statement, equivalently all-row rank m−1)
  is unproved for all m but numerically verified for 9≤m≤100000.
- The only remaining target is the actual-prefix conjecture (Pm/Rigid); no proof route is known.

## Main verified results (Lean, exit 0, standard axioms only)

- `Ar20Reduction.lean` — F2 reduction and reciprocal polynomial reduction.
- `Ar20M9.lean`, `Ar20Gcd.lean`, `Ar20Bridge.lean`, `Ar20Final.lean` — m=9 chain.
- `Ar20M11.lean` — m=11 case.
- `Ar20Kernel.lean`, `Ar20Mod3.lean` — kernel parametrization and mod-3 conditional.
- `Ar20Endpoint.lean`, `Ar20LowWindowConditional.lean`, `Ar20FiniteBase.lean`,
  `Ar20PrimeComplete.lean` — conditional endgames;
  `FINITE_BASE` is unconditional and the audit's `audit_ar20_lt30` gives the
  frozen AR20 for every 9≤m<30.
- `Ar20RigidEquiv.lean` — `Rigid m ↔ KernelSupportRigid (primePoly m)`,
  so the 100000 largecheck transfers to literal all-row Rigid.
- Note: conditional endpoints involving C_B / C_PC are vacuous because their
  hypotheses were disproved.

## Numerical evidence

- `ar20_largecheck`: exact kernel/support-exclusion check passes for every
  9≤m≤100000 (99992 m); 500 chunk files; report + TSV.
- Direct all-row scan: m=1001..5000 all RIGID, plus spot checks at 6330, 7541, 13720.
- h = deg gcd(A,A*) maximum observed 29 at m=45703.

## Dead routes (permanent record; see README and reports)

Fixed coordinate hitting sets, six-point injectivity (false at m=800),
circulant/BCH, LRS/Hankel, spectral criteria, mod-1155 residue-only targets,
C_PC/C_B/N/R (refuted by D=2309), deletion monotonicity (retracted),
unique-difference graph (disconnected everywhere tested), matroid single-element
extension, density/PNT-AP, analytic Goldbach endpoints, symbolic elimination,
CEGIS simple invariants, etc.

## Files

- `ar20_archive/` — this directory: reports, verified Lean copies, compile logs.
- `ar20_literature/` — downloaded papers and index.
- `ar20_largecheck/` — 9..100000 exhaustive certificate and report.
- `ar20_rigid_scan/` — direct all-row Rigid scan.
- `markel-lean/ar20_work/` — all subagent work.
- `markel-lean/Ar20*.lean` — verified Lean source files.
