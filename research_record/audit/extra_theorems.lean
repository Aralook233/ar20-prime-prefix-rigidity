import Ar20PrimeComplete

/-!
Extra unconditional consequences of the fresh chain that are NOT separately
packaged in the archive: the frozen statement for every 9 <= m < 30, and
non-vacuity of the C_PC instance at S_30.
-/

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

/-- **Unconditional (modulo the three standard axioms) frozen AR20 for all
`9 <= m < 30`**: combine `FINITE_BASE` with `kernelSupportRigid_of_rigid`
and `crossing_even_of_kernelSupportRigid`. -/
theorem audit_ar20_lt30 (m : ℕ) (hm : 9 ≤ m) (hm30 : m < 30) :
    let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
    ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
      Even ((S.filter fun p => p + k ∈ S ∧ ¬ (p ∈ V ↔ p + k ∈ V)).card)) →
      V = ∅ ∨ V = S := by
  intro S V hVmem hcross
  have hV : V ⊆ primeSet m := Finset.mem_powerset.mp hVmem
  have h := crossing_even_of_kernelSupportRigid hm
    (kernelSupportRigid_of_rigid hm (FINITE_BASE m hm hm30)) V hV hcross
  simpa only [S, primeSet] using h

/-- The hypotheses of `C_PC` are simultaneously satisfiable at `S = S_30`,
`t = stepPoint 30` (the instance used by `C_PC_implies_Pm`). -/
theorem audit_C_PC_hyp_satisfied :
    shiftedExponents 30 ⊆ shiftedExponents 30 ∧
    PrimeComplete (shiftedExponents 30) ∧
    (∀ x ∈ shiftedExponents 30, Allowed x) ∧
    (shiftedExponents 30).Nonempty ∧
    (shiftedExponents 30).sup id < stepPoint 30 ∧
    Admissible (stepPoint 30) := by
  have hsup : (shiftedExponents 30).sup id = topPoint 30 := by
    apply le_antisymm
    · apply Finset.sup_le
      intro p hp
      exact le_topPoint (by omega) hp
    · exact Finset.le_sup (f := id) (topPoint_mem (by norm_num : 2 ≤ 30))
  refine ⟨subset_rfl, shiftedExponents_primeComplete (by norm_num),
    ?_, shiftedExponents_nonempty (by norm_num), ?_,
    admissible_stepPoint (by norm_num)⟩
  · intro x hx
    exact allowed_of_mem_shiftedExponents hx
  · rw [hsup]
    exact topPoint_lt_stepPoint (by norm_num : 2 ≤ 30)

end Conjectures.TriangleLogSaving

#print axioms Conjectures.TriangleLogSaving.audit_ar20_lt30
#print axioms Conjectures.TriangleLogSaving.audit_C_PC_hyp_satisfied
