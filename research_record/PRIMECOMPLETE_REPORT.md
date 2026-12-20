# AR20 prime-complete target (`C_PC`) — Lean integration report

Date: 2026-12-19.
New file: `F:\GoldBach\markel-lean\Ar20PrimeComplete.lean` (205 lines, 8096 bytes).

It imports `Ar20Endpoint` (the corrected B-row endpoint) and
`Ar20FiniteBase` (`FINITE_BASE`).  The finite base is now **discharged**, not
an extra hypothesis.

## Build

From `F:\GoldBach\markel-lean`:

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false Ar20PrimeComplete.lean
```

Exit 0.  Log: `ar20_work/primecomplete_compile.out` (0 errors).

Olean build (needed for the import-based axiom audit):

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false \
  -o .lake\build\lib\lean\Ar20PrimeComplete.olean Ar20PrimeComplete.lean
```

(`Ar20FiniteBase.olean` was built from `Ar20FiniteBase.lean` in the same
way; its own compile log / audit are `Ar20FiniteBase_compile.out` /
`Ar20FiniteBase_AUDIT.md` and report only the three standard axioms.)

Windows Mathlib olean reads occasionally fail transiently; retrying the same
command succeeds.  The final logs here are from successful attempts.

## New definitions

```lean
def PrimeComplete (S : Finset ℕ) : Prop :=
  ∀ r : ℕ, r ≤ S.sup id → Nat.Prime (2 * r + 3) → r ∈ S
```

```lean
def C_PC : Prop :=
  ∀ S : Finset ℕ,
    shiftedExponents 30 ⊆ S →
    PrimeComplete S →
    (∀ x ∈ S, Allowed x) →
    S.Nonempty →
    ∀ t : ℕ, S.sup id < t → Admissible t →
      Pcond S t (S.sup id)
```

This is the B-row / `Pcond` form of the prime-complete target: for every
prime-complete residue-allowed `S ⊇ S30` and admissible `t > sup S`, every
vector supported on `S` orthogonal to all `d_k` with `k ≤ sup S` and
`t − k ∉ S` is constant.

An `F*`-row variant is also defined:

```lean
def C_PC_Fstar : Prop :=
  ∀ S, shiftedExponents 30 ⊆ S → PrimeComplete S →
    (∀ x ∈ S, Allowed x) → S.Nonempty →
    ∀ t, S.sup id < t → Admissible t →
      ∀ w, (∀ p, p ∉ S → w p = 0) →
        (∀ k ∈ Fstar S t, dpair S w k = 0) →
        ∃ c : F2, ∀ p ∈ S, w p = c
```

## Theorems in `Ar20PrimeComplete.lean`

* `shiftedExponents_primeComplete {m} (hm : 2 ≤ m) :
    PrimeComplete (shiftedExponents m)`
  — the actual prime prefix is prime-complete (via the nth-prime
  enumeration: `2r+3 ≤ nth(m−1)` and `2r+3` prime imply
  `r = (nth j − 3)/2` for some `1 ≤ j ≤ m−1`).
* `C_PC_Fstar_implies_C_PC (h : C_PC_Fstar) : C_PC`
  — `F* ⊆ B` (`Fstar_subset_B`), so `F*`-spanning implies B-row spanning.
* `C_PC_implies_Pm (hC : C_PC) : ∀ m, 30 ≤ m → Pm m`
  — instantiate `C_PC` at `S = shiftedExponents m`, using
  `shiftedExponents_primeComplete`, `Allowed`/`Admissible` facts and
  `(shiftedExponents m).sup id = topPoint m`.
* `C_PC_Fstar_implies_Pm (h : C_PC_Fstar) : ∀ m, 30 ≤ m → Pm m`
* `C_PC_iff_rank_B` — `C_PC` rewritten as “`(rowMatrix S t).rank = |S| − 1`”
  for all prime-complete residue-allowed `S ⊇ S30` and admissible
  `t > sup S` (via `Pcond_iff_rank_B`).
* `kernelSupportRigid_of_C_PC (hC : C_PC) :
    ∀ m, 9 ≤ m → KernelSupportRigid (primePoly m)`
  — uses `FINITE_BASE`, no finite-base hypothesis remains.
* **`ar20_of_C_PC (hC : C_PC) :` the frozen AR20 statement for every `m ≥ 9`**
  — the headline prime-complete endpoint theorem.
* `ar20_of_C_PC_Fstar (h : C_PC_Fstar)` — the same from the `F*` variant.
* `kernelSupportRigid_of_C_PC_Fstar (h : C_PC_Fstar)` — same conclusion.

## Axiom audit

`ar20_work/primecomplete_axioms.lean` / `.out`:

Every theorem above, and `FINITE_BASE`, depends only on
`[propext, Classical.choice, Quot.sound]`.  No `sorryAx`,
`Lean.ofReduceBool`, `Lean.trustCompiler` or extra axiom is present.
The file uses no `sorry`, `native_decide` or compiler-trusted reduction.

## Remaining hypothesis

`C_PC` itself is still an explicit hypothesis (not proved here).  What is
new is that **no separate `FiniteBase` hypothesis is needed anymore**:
`ar20_of_C_PC` has only the single hypothesis `hC : C_PC` and concludes the
frozen AR20 statement `∀ m ≥ 9`.
