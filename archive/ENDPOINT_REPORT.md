# AR20 endpoint: `P_m` / Conjecture C ⇒ frozen AR20

Date: 2026-12-19.
New file: `F:\GoldBach\markel-lean\Ar20Endpoint.lean` (758 lines, 31 KB).

## Build

From `F:\GoldBach\markel-lean`:

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false Ar20Endpoint.lean
```

Exit 0.  (Timed 23.7 s on the second strict compile, log
`ar20_work/endpoint_compile_strict.out`.)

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
`sorryAx`, no `Lean.ofReduceBool`).  No `native_decide`, `decide`-by-compiler,
`sorry`, `admit` or `axiom` is used.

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
* `ConjectureC` — the explicit hypothesis:
  for every finite `S` with `shiftedExponents 30 ⊆ S`,
  all elements residue-allowed, and every admissible `t > sup S`:
  every vector supported on `S` orthogonal to all `F*` rows is constant.
  (Dual form of “rank rows F* = |S|-1”; equivalent over F2 to the row-span
  statement because all rows have even weight.  The equivalence itself is
  not formalized; the dual form is the hypothesis used.)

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
  Helper lemmas: `reflect_polyOf`, `coeff_polyOf_mul_reflect_polyOf`,
  `coeff_reflect_polyOf_mul_polyOf`, `drow_eq_indicators`.
* `kernelSupportRigid_of_rigid {m} (hm : 9 ≤ m) (hrigid : Rigid m) :
    KernelSupportRigid (primePoly m)`
  — via `reciprocal_kernel_parameterization_iff` and `dpair_eq_coeff`.

* `conjectureC_implies_Pm (hC : ConjectureC) :
    ∀ m, 30 ≤ m → Pm m`
  — uses `shiftedExponents_mono`, `allowed_of_mem_shiftedExponents`,
  `admissible_stepPoint`, and `Fstar_subset_B` (`F* ⊆ B` for
  residue-allowed `S`).

* `kernelSupportRigid_of_Pm_and_base
    (hP : ∀ m, 30 ≤ m → Pm m) (hbase : FiniteBase) :
    ∀ m, 9 ≤ m → KernelSupportRigid (primePoly m)`

* `ar20_of_Pm_and_base
    (hP : ∀ m, 30 ≤ m → Pm m) (hbase : FiniteBase) :
    ∀ m, 9 ≤ m → <frozen AR20 statement at m>`
  — applies the existing `ar20_of_kernelSupportRigid` to the previous line.

* `ar20_of_conjectureC_and_base
    (hC : ConjectureC) (hbase : FiniteBase) :
    ∀ m, 9 ≤ m → <frozen AR20 statement at m>`

* `kernelSupportRigid_of_conjectureC_and_base`
  — the same with the `KernelSupportRigid` conclusion.

## What remains (exactly)

1. `FiniteBase` is an **explicit hypothesis**: `Rigid m` for `9 ≤ m < 30`.
   No kernel-checkable finite-base certificate is produced here.  (Existing
   `Ar20Final.crossing_even_nine` and `Ar20M11.crossing_even_eleven` cover
   only m=9 and m=11 in the crossing-even form; they are not converted to
   `Rigid` in this file.  m=10 and m=12..29 remain only numerically checked
   in the archive.)
2. `Pm m` for all `m ≥ 30` is not proved; `ConjectureC` is a hypothesis.
   The implication `ConjectureC → ∀ m ≥ 30, Pm m` is proved here.
3. `ConjectureC` is stated in the dual (orthogonality) form “every vector
   orthogonal to all `F*` rows is constant”, not as a literal matrix rank.
   Equivalence to `rank rows F* = |S|-1` is standard finite-dimensional
   duality and is not formalized in this file.
4. Only the direction `Rigid → KernelSupportRigid → frozen AR20` is
   formalized; the reverse equivalence `frozen AR20 → Rigid` is not needed
   and is not proved here.

In short: the entire *conditional architecture* is now machine-checked; the
two open inputs are kept as explicit hypotheses `FiniteBase` and `Pm` (or
`ConjectureC`).
