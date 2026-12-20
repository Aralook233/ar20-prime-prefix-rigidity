import Ar20Endpoint
import Ar20FiniteBase

/-!
# AR20: the prime-complete hypothesis `C_PC`

This file adds the *prime-complete* target described in
`ar20_work/dir20_rough/REPORT.md`: the actual prime prefix `S_m` contains
every `r ≤ sup S_m` with `2r+3` prime.  `PrimeComplete S` formalizes that
condition, and `C_PC` is the corrected B-row / `Pcond` spanning statement on
the subclass of prime-complete, residue-allowed `S ⊇ S_30`.

The main results are:

* `shiftedExponents_primeComplete` — the actual prefix `S_m` (`m ≥ 2`) is
  prime-complete.
* `C_PC_implies_Pm` — `C_PC` implies `P_m` for all `m ≥ 30`.
* `ar20_of_C_PC` — `C_PC` implies the frozen AR20 statement with no finite
  base hypothesis (the finite base is supplied by
  `Ar20FiniteBase.FINITE_BASE`).
* `ar20_of_C_PC_Fstar` — the same from the `F*`-row variant `C_PC_Fstar`
  (which implies the B-row version via `Fstar_subset_B`).

No `sorry`, `native_decide` or compiler-trusted reduction is used here; the
finite base is imported from `Ar20FiniteBase`, whose certificates are
kernel-checked by `decide`.
-/

open scoped Classical BigOperators Pointwise
open Polynomial

namespace Conjectures.TriangleLogSaving

/--
`PrimeComplete S`: every `r ≤ sup S` with `2r + 3` prime belongs to `S`.
(For the actual prefixes `S_m = shiftedExponents m` this is the
"prime-completeness" hypothesis of `ar20_work/dir20_rough`.)
-/
def PrimeComplete (S : Finset ℕ) : Prop :=
  ∀ r : ℕ, r ≤ S.sup id → Nat.Prime (2 * r + 3) → r ∈ S

/-- Every actual prime prefix `S_m` (`m ≥ 2`) is prime-complete. -/
theorem shiftedExponents_primeComplete {m : ℕ} (hm : 2 ≤ m) :
    PrimeComplete (shiftedExponents m) := by
  intro r hr hq
  have hsup : (shiftedExponents m).sup id = topPoint m := by
    apply le_antisymm
    · apply Finset.sup_le
      intro p hp
      exact le_topPoint (by omega) hp
    · exact Finset.le_sup (f := id) (topPoint_mem hm)
  have hrt : r ≤ topPoint m := by
    rw [← hsup]
    exact hr
  have hm1 : 1 ≤ m - 1 := by omega
  have hodd := nth_prime_odd hm1
  have hge := nth_prime_ge_three hm1
  have htop : 2 * topPoint m + 3 = Nat.nth Nat.Prime (m - 1) := by
    unfold topPoint
    exact two_mul_halfShift_add_three hodd hge
  have hqle : 2 * r + 3 ≤ Nat.nth Nat.Prime (m - 1) := by omega
  have hrange : 2 * r + 3 ∈ Set.range (Nat.nth Nat.Prime) :=
    Nat.subset_range_nth hq
  rcases hrange with ⟨j, hj⟩
  have hjle : j ≤ m - 1 := by
    have hle : Nat.nth Nat.Prime j ≤ Nat.nth Nat.Prime (m - 1) := by omega
    exact (Nat.nth_le_nth Nat.infinite_setOfPred_prime).mp hle
  have hjpos : 1 ≤ j := by
    by_contra hlt
    have hj0 : j = 0 := by omega
    rw [hj0, Nat.nth_prime_zero_eq_two] at hj
    omega
  refine Finset.mem_image.mpr ⟨2 * r + 3, ?_, by omega⟩
  simp only [primeSet, Finset.mem_image, Finset.mem_Ico]
  exact ⟨j, ⟨hjpos, by omega⟩, hj⟩

/--
**The prime-complete B-row target `C_PC`**: for every finite `S` with
`S_30 ⊆ S`, prime-complete, residue-allowed and every admissible
`t > sup S`, the B-rows `d_k` (`k ≤ sup S`, `t - k ∉ S`) span the
even-weight space; equivalently `Pcond S t (S.sup id)`.
-/
def C_PC : Prop :=
  ∀ S : Finset ℕ,
    shiftedExponents 30 ⊆ S →
    PrimeComplete S →
    (∀ x ∈ S, Allowed x) →
    S.Nonempty →
    ∀ t : ℕ, S.sup id < t → Admissible t →
      Pcond S t (S.sup id)

/--
The `F*`-row variant of the prime-complete target: every vector supported
on `S` orthogonal to all `F*` rows is constant on `S`.
-/
def C_PC_Fstar : Prop :=
  ∀ S : Finset ℕ,
    shiftedExponents 30 ⊆ S →
    PrimeComplete S →
    (∀ x ∈ S, Allowed x) →
    S.Nonempty →
    ∀ t : ℕ, S.sup id < t → Admissible t →
      ∀ w : ℕ → F2,
        (∀ p, p ∉ S → w p = 0) →
        (∀ k ∈ Fstar S t, dpair S w k = 0) →
        ∃ c : F2, ∀ p ∈ S, w p = c

/-- The `F*`-row prime-complete hypothesis implies the B-row one, because
`F* ⊆ B` for residue-allowed `S`. -/
theorem C_PC_Fstar_implies_C_PC (h : C_PC_Fstar) : C_PC := by
  intro S hsub hpc hallow hne t htD hadm w hw hB
  apply h S hsub hpc hallow hne t htD hadm w hw
  intro k hk
  have hkB := Fstar_subset_B hne hallow hk
  simp only [Finset.mem_filter, Finset.mem_Ico] at hkB
  rcases hkB with ⟨hkI, hkcond⟩
  have hnotS : t - k ∉ S := by
    rcases hkcond with hlt | hnot
    · intro hmem
      have hle : t - k ≤ S.sup id := Finset.le_sup (f := id) hmem
      omega
    · exact hnot
  exact hB k (by omega) (by omega) hnotS

/-- **`C_PC` implies `P_m` for all `m ≥ 30`**, using that the actual prefix
`shiftedExponents m` is prime-complete. -/
theorem C_PC_implies_Pm (hC : C_PC) :
    ∀ m : ℕ, 30 ≤ m → Pm m := by
  intro m hm
  have hm2 : 2 ≤ m := by omega
  have hsup : (shiftedExponents m).sup id = topPoint m := by
    apply le_antisymm
    · apply Finset.sup_le
      intro p hp
      exact le_topPoint (by omega) hp
    · exact Finset.le_sup (f := id) (topPoint_mem hm2)
  have hsub30 : shiftedExponents 30 ⊆ shiftedExponents m :=
    shiftedExponents_mono (by omega)
  have hpc : PrimeComplete (shiftedExponents m) := shiftedExponents_primeComplete hm2
  have hallowed : ∀ x ∈ shiftedExponents m, Allowed x :=
    fun x hx => allowed_of_mem_shiftedExponents hx
  have hne : (shiftedExponents m).Nonempty := shiftedExponents_nonempty hm2
  have hadm : Admissible (stepPoint m) := admissible_stepPoint (by omega)
  have htD : (shiftedExponents m).sup id < stepPoint m := by
    rw [hsup]
    exact topPoint_lt_stepPoint hm2
  have h := hC (shiftedExponents m) hsub30 hpc hallowed hne (stepPoint m) htD hadm
  unfold Pm
  rw [← hsup]
  exact h

/-- The `F*`-row prime-complete hypothesis implies `P_m` for all `m ≥ 30`. -/
theorem C_PC_Fstar_implies_Pm (h : C_PC_Fstar) :
    ∀ m : ℕ, 30 ≤ m → Pm m :=
  C_PC_implies_Pm (C_PC_Fstar_implies_C_PC h)

/-- `C_PC` written directly as a B-row rank statement. -/
theorem C_PC_iff_rank_B :
    C_PC ↔
      ∀ S : Finset ℕ,
        shiftedExponents 30 ⊆ S →
        PrimeComplete S →
        (∀ x ∈ S, Allowed x) →
        S.Nonempty →
        ∀ t : ℕ, S.sup id < t → Admissible t →
          (rowMatrix S t).rank = S.card - 1 := by
  constructor
  · intro hC S hsub hpc hallow hS t htD hadm
    exact (Pcond_iff_rank_B hS).mp (hC S hsub hpc hallow hS t htD hadm)
  · intro hR S hsub hpc hallow hS t htD hadm
    exact (Pcond_iff_rank_B hS).mpr (hR S hsub hpc hallow hS t htD hadm)

/-- **`C_PC` implies `KernelSupportRigid` for all `m ≥ 9`**, with the finite
base discharged by `Ar20FiniteBase.FINITE_BASE`. -/
theorem kernelSupportRigid_of_C_PC (hC : C_PC) :
    ∀ m : ℕ, 9 ≤ m → KernelSupportRigid (primePoly m) :=
  kernelSupportRigid_of_Pm_and_base (C_PC_implies_Pm hC) FINITE_BASE

/-- **The prime-complete endpoint theorem**: `C_PC` alone implies the frozen
AR20 statement for every `m ≥ 9`.  No `FiniteBase` hypothesis is needed. -/
theorem ar20_of_C_PC (hC : C_PC) :
    ∀ m : ℕ, 9 ≤ m →
      let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
      ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
        Even ((S.filter fun p => p + k ∈ S ∧ ¬ (p ∈ V ↔ p + k ∈ V)).card)) →
      V = ∅ ∨ V = S :=
  ar20_of_Pm_and_base (C_PC_implies_Pm hC) FINITE_BASE

/-- The same endpoint theorem from the `F*`-row prime-complete hypothesis. -/
theorem ar20_of_C_PC_Fstar (h : C_PC_Fstar) :
    ∀ m : ℕ, 9 ≤ m →
      let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
      ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
        Even ((S.filter fun p => p + k ∈ S ∧ ¬ (p ∈ V ↔ p + k ∈ V)).card)) →
      V = ∅ ∨ V = S :=
  ar20_of_C_PC (C_PC_Fstar_implies_C_PC h)

/-- The same endpoint theorem from the `F*`-row prime-complete hypothesis,
with the `KernelSupportRigid` conclusion. -/
theorem kernelSupportRigid_of_C_PC_Fstar (h : C_PC_Fstar) :
    ∀ m : ℕ, 9 ≤ m → KernelSupportRigid (primePoly m) :=
  kernelSupportRigid_of_C_PC (C_PC_Fstar_implies_C_PC h)

end Conjectures.TriangleLogSaving
