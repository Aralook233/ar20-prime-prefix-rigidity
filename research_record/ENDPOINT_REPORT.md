# AR20 endpoint: `P_m` / Conjecture C_B ⇒ frozen AR20

Date: 2026-12-19 (updated after the dir19 counterexample to the old `F*` version).
New file: `F:\GoldBach\markel-lean\Ar20Endpoint.lean` (1022 lines, ~42 KB).

## IMPORTANT correction (dir19)

The first version of this file defined `ConjectureC` using the **`F*` rows**
of `ar20_work/dir19`.  That statement is **FALSE** as stated: dir19 found
the counterexample `S41 \ {64}`, `t = 89`.

Repair applied in this version:

* the old definition is renamed `ConjectureC_Fstar` and marked
  `@[deprecated]`, with a docstring saying it is false;
* all old theorems using it are renamed with `_Fstar` and marked
  `@[deprecated]`:
  `conjectureC_Fstar_implies_Pm`,
  `ar20_of_conjectureC_Fstar_and_base`,
  `kernelSupportRigid_of_conjectureC_Fstar_and_base`;
* the **corrected** hypothesis is `ConjectureC_B`, which uses the B-rows
  (`k ≤ sup S` and `t - k ∉ S`), i.e. it is literally
  `Pcond S t (S.sup id)`;
* all corrected final theorems use only `ConjectureC_B` and `Pm`;
* `Fstar` and `Fstar_subset_B` are still present: those two lemmas are
  true, but no theorem now derives `Pm` or AR20 from an `F*`-spanning
  hypothesis (the old deprecated theorem is the only place).

No corrected theorem depends on any `_Fstar` declaration.

## Build

From `F:\GoldBach\markel-lean`:

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false Ar20Endpoint.lean
```

Exit 0.  (Log `ar20_work/endpoint_compile_strict.out`.)
A transient Windows/Mathlib olean read error can occur; simply retry the
same command.

`Ar20Endpoint.lean` imports `Ar20Dir15Block` (a verbatim copy of
`ar20_work/dir15/Dir15Block.lean`, SHA-256
`1268E1A703A8F3414A52805C3F9878603FA1D9E2DDF2EFC0299612B598C3E7E9`,
identical to the original).  The copy is needed because the root Lean
search path has no `ar20_work` module root.  Its olean was built with

```
lake env lean -o .lake\build\lib\lean\Ar20Dir15Block.olean Ar20Dir15Block.lean
```

and the endpoint olean with

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false -o .lake\build\lib\lean\Ar20Endpoint.olean Ar20Endpoint.lean
```

`ar20_work/endpoint_axioms.lean` prints the axiom sets; every named
theorem depends only on `[propext, Classical.choice, Quot.sound]` (no
`sorryAx`, no `Lean.ofReduceBool`).  No `native_decide`, compiler-trusted
`decide`, `sorry`, `admit` or `axiom` is used.

## Definitions in `Ar20Endpoint.lean`

* `stepPoint m = (Nat.nth Nat.Prime m - 3) / 2` — the new point `D_{m+1}`;
  `topPoint m = (Nat.nth Nat.Prime (m-1) - 3) / 2` — the max `D_m` of `S_m`.
* `Pcond S t D` — the dual form of `P(S,t)` of `ar20_work/dir15`:
  every `w` supported on `S` orthogonal to the rows `d_k` with
  `1 ≤ k ≤ D` and `t-k ∉ S` is constant.
  (`dpair`, `drow` are re-used from `Ar20Dir15Block`.)
* `Pm m := Pcond (shiftedExponents m) (stepPoint m) (topPoint m)` — `P_m`.
* `KerConst S` — every vector supported on `S` orthogonal to all distance
  rows `d_k` (`k>0`) is constant (`ker M_S = span{1_S}`).
* `Rigid m := KerConst (shiftedExponents m)`; `FiniteBase` is
  `∀ m, 9 ≤ m → m < 30 → Rigid m`.
* `Qsmall = {3,5,7,11}`, `rq q = (q-3)/2`,
  `Allowed x`, `Admissible t` (residue avoidance), and
  `Fstar S t = {k ∈ [1,sup S] : k < t - sup S ∨ ∃ q∈Qsmall,
  rq q < t-k ∧ (t-k) % q = rq q}`.
* `Bset S t = {k ∈ [1,sup S] : t - k ∉ S}` and
  `rowMatrix S t : Matrix {k // k ∈ Bset S t} ↥S F2`,
  `(rowMatrix S t) k p = drow S k p`.
* `ConjectureC_B` — the corrected explicit hypothesis:
  for every finite `S` with `shiftedExponents 30 ⊆ S`,
  all elements residue-allowed, and every admissible `t > sup S`:
  `Pcond S t (S.sup id)`.
  Equivalently (lemma `conjectureC_B_iff_rank_B`), for every such `S,t`,
  `(rowMatrix S t).rank = S.card - 1`.

## Theorems

* `Pm_rigid {m} (h : Pm m) : Rigid m` — forget rows.
* `kerConst_insert_of_P {S t D} ... (hP : Pcond S t D) : KerConst (insert t S)`
  — general one-point step, proved by applying
  `Conjectures.TriangleLogSaving.extension_of_P` from `Ar20Dir15Block`.
* `rigid_succ_of_Pm {m} (hm : 2 ≤ m) (h : Pm m) : Rigid (m+1)`
  — the actual `P_m ⇒ rank step` (via `extension_of_P`).
* `rigid_of_forall_Pm (hP : ∀ m, 30 ≤ m → Pm m) :
    ∀ m, 30 ≤ m → Rigid m`
  — `m=30` by `Pm_rigid`, `m>30` by `rigid_succ_of_Pm (m-1)`.
* `dpair_eq_coeff` — the coefficient identity
  `dpair S v k = coeff_{D-k}(polyOf (v=1) * reflect D (polyOf S))
                 + coeff_{D-k}(reflect D (polyOf (v=1)) * polyOf S)`.
* `kernelSupportRigid_of_rigid {m} (hm : 9 ≤ m) (hrigid : Rigid m) :
    KernelSupportRigid (primePoly m)`
  — via `reciprocal_kernel_parameterization_iff` and `dpair_eq_coeff`.
* `conjectureC_B_implies_Pm (hC : ConjectureC_B) :
    ∀ m, 30 ≤ m → Pm m`
  — immediate from `S_m.sup id = topPoint m`.
* `kernelSupportRigid_of_Pm_and_base
    (hP : ∀ m, 30 ≤ m → Pm m) (hbase : FiniteBase) :
    ∀ m, 9 ≤ m → KernelSupportRigid (primePoly m)`
* `ar20_of_Pm_and_base
    (hP : ∀ m, 30 ≤ m → Pm m) (hbase : FiniteBase) :
    ∀ m, 9 ≤ m → <frozen AR20 statement at m>`
  — applies the existing `ar20_of_kernelSupportRigid`.
* `ar20_of_conjectureC_B_and_base
    (hC : ConjectureC_B) (hbase : FiniteBase) :
    ∀ m, 9 ≤ m → <frozen AR20 statement at m>`
* `kernelSupportRigid_of_conjectureC_B_and_base` — same with the
  `KernelSupportRigid` conclusion.
* **Rank equivalence:** `Pcond_iff_matrix_kernel` and
  `Pcond_iff_rank_B {S t} (hS : S.Nonempty) :
    Pcond S t (S.sup id) ↔ (rowMatrix S t).rank = S.card - 1`,
  and `conjectureC_B_iff_rank_B`.

## Proof of `Pcond_iff_rank_B`

Let `M = rowMatrix S t`, `T = M.mulVecLin`, and `C = F2 ∙ (fun _ => 1)`.
`Pcond_iff_matrix_kernel` transports `Pcond` to "every vector in
`ker T` is constant".  `C ≤ ker T` by `sum_drow_eq_zero` (all rows have
even weight).  `finrank C = 1` for `S.Nonempty`.  Then rank-nullity
`LinearMap.finrank_range_add_finrank_ker` gives
`finrank (range T) = |S| - 1`, while `Matrix.rank M = finrank (range T)`
by definition.  The converse reverses the argument (rank `|S|-1` gives
`finrank (ker T) = 1`, and `C ≤ ker T` forces `C = ker T`).

## What remains (exactly)

1. `FiniteBase` is an **explicit hypothesis**: `Rigid m` for `9 ≤ m < 30`.
   No kernel-checkable finite-base certificate is produced here.
2. `ConjectureC_B` is the **corrected hypothesis**; it is not proved.
   (Equivalently, the statement “rank of the B rows is `|S|−1`” for all
   residue-allowed `S ⊇ S30` and admissible `t > sup S`.)  The implication
   `ConjectureC_B → ∀ m ≥ 30, Pm m` is proved here.
3. `Pm m` for all `m ≥ 30` is not proved unconditionally.
4. Only the direction `Rigid → KernelSupportRigid → frozen AR20` is
   formalized; the reverse equivalence `frozen AR20 → Rigid` is not needed
   and not proved here.

Old false `F*` declarations remain only as `@[deprecated]` items and are
not used by any corrected theorem.

## Follow-up: prime-complete target (2026-12-19)

See `Ar20PrimeComplete.lean` and `ar20_work/PRIMECOMPLETE_REPORT.md`.
`C_PC` (the corrected B-row/`Pcond` statement on prime-complete, residue-allowed
`S ⊇ S30`) implies `∀ m ≥ 30, Pm m` and, with `Ar20FiniteBase.FINITE_BASE`,
the frozen AR20 statement for all `m ≥ 9` with no extra finite-base hypothesis:
`ar20_of_C_PC : C_PC → ∀ m ≥ 9, <frozen AR20>`.

