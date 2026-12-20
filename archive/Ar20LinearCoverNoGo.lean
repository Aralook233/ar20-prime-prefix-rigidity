import Ar20Bridge

open scoped Classical BigOperators

namespace Conjectures.TriangleLogSaving

/-!
# The linear-form cover reformulation of the AR20 distance-row matrix

For a finite support `S` and `k > 0`, `distanceRow S k p` is the parity of
the neighbours `q ∈ S` of `p` at distance `k`.  Thus it is the row `d_k`
used in the AR20 cut-parity reformulation.

This file records the part of the linear-polynomial/Combinatorial
Nullstellensatz analysis that is purely linear algebra:

* the all-ones vector is orthogonal to every distance row;
* the constructive statement "every `v` outside `span {1}` has a row with
  `v ⬝ d_k = 1`" is equivalent to the common kernel being exactly
  `span {1}` (equivalently to its dimension being one).

It does not prove anything prime-specific about that common kernel.
-/

variable (S : Finset ℕ)

/-- The `k`-distance row `d_k`, written as a vector on `S` over `F₂`. -/
noncomputable def distanceRow (k : ℕ) (p : S) : F2 :=
  ∑ q : S,
    if (p : ℕ) + k = (q : ℕ) ∨ (q : ℕ) + k = (p : ℕ)
    then (1 : F2) else 0

/-- The all-ones vector on `S`. -/
noncomputable def onesVec : S → F2 := fun _ => 1

/-- Pairing of a vector with the `k`-distance row. -/
noncomputable def distancePairing (v : S → F2) (k : ℕ) : F2 :=
  ∑ p : S, v p * distanceRow S k p

/-- The common kernel of all positive-distance rows. -/
noncomputable def distanceKernel : Submodule F2 (S → F2) where
  carrier := {v | ∀ k, 0 < k → distancePairing S v k = 0}
  add_mem' := by
    intro a b ha hb k hk
    have ha' : ∑ x : S, a x * distanceRow S k x = 0 := by
      simpa [distancePairing] using ha k hk
    have hb' : ∑ x : S, b x * distanceRow S k x = 0 := by
      simpa [distancePairing] using hb k hk
    simp only [distancePairing, Pi.add_apply, add_mul, Finset.sum_add_distrib]
    rw [ha', hb', add_zero]
  zero_mem' := by
    intro k _hk
    simp [distancePairing]
  smul_mem' := by
    intro c a ha k hk
    have ha' : ∑ x : S, a x * distanceRow S k x = 0 := by
      simpa [distancePairing] using ha k hk
    simp only [distancePairing, Pi.smul_apply, smul_eq_mul]
    calc
      ∑ x : S, c * a x * distanceRow S k x =
          c * ∑ x : S, a x * distanceRow S k x := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro x _hx
        ring
      _ = 0 := by rw [ha', mul_zero]

lemma mem_distanceKernel_iff (v : S → F2) :
    v ∈ distanceKernel S ↔ ∀ k, 0 < k → distancePairing S v k = 0 := Iff.rfl

/-- Every distance row has even weight, hence is orthogonal to `onesVec`. -/
lemma sum_distanceRow_eq_zero {k : ℕ} (hk : 0 < k) :
    ∑ p : S, distanceRow S k p = 0 := by
  let e : S × S → F2 := fun z =>
    if (z.1 : ℕ) + k = (z.2 : ℕ) ∨ (z.2 : ℕ) + k = (z.1 : ℕ)
    then (1 : F2) else 0
  simp only [distanceRow]
  change (∑ p : S, ∑ q : S, e (p, q)) = 0
  rw [← Fintype.sum_prod_type]
  change (∑ z : S × S, e z) = 0
  apply Finset.sum_involution (f := e) (fun z _ => Prod.swap z)
  · intro z _hz
    have hsym : e z = e (Prod.swap z) := by
      by_cases hP :
          (z.1 : ℕ) + k = (z.2 : ℕ) ∨ (z.2 : ℕ) + k = (z.1 : ℕ)
      · have hQ :
            (z.2 : ℕ) + k = (z.1 : ℕ) ∨ (z.1 : ℕ) + k = (z.2 : ℕ) := by
          tauto
        simp [e, Prod.swap, hP, hQ]
      · have hQ :
            ¬ ((z.2 : ℕ) + k = (z.1 : ℕ) ∨ (z.1 : ℕ) + k = (z.2 : ℕ)) := by
          tauto
        simp [e, Prod.swap, hP, hQ]
    rw [hsym]
    exact CharTwo.add_self_eq_zero _
  · intro z _hz hne
    intro hswap
    have hrel :
        (z.1 : ℕ) + k = (z.2 : ℕ) ∨ (z.2 : ℕ) + k = (z.1 : ℕ) := by
      by_contra h
      apply hne
      simp [e, h]
    have h12 : (z.2 : ℕ) = (z.1 : ℕ) := by
      simpa [Prod.swap] using congrArg (fun x : S × S => (x.1 : ℕ)) hswap
    omega
  · intro _ _ 
    simp
  · intro _ _
    simp

lemma onesVec_mem_distanceKernel : onesVec S ∈ distanceKernel S := by
  intro k hk
  simp only [distancePairing, onesVec, one_mul]
  exact sum_distanceRow_eq_zero S hk

lemma onesVec_ne_zero (hS : S.Nonempty) : onesVec S ≠ 0 := by
  intro h
  obtain ⟨p, hp⟩ := hS
  have hp' := congrFun h ⟨p, hp⟩
  simp [onesVec] at hp'

/-- The corrected constructive parity statement: its quantifier excludes
both the zero vector and the all-ones vector (the latter is always in the
common kernel). -/
noncomputable def linearWitnessStatement : Prop :=
  ∀ v : S → F2, v ≠ 0 → v ≠ onesVec S →
    ∃ k, 0 < k ∧ distancePairing S v k = 1

/-- The constructive statement is exactly triviality of the common kernel
modulo its forced vector `onesVec`. -/
theorem linearWitnessStatement_iff_kernel_eq_span :
    linearWitnessStatement S ↔
      distanceKernel S = Submodule.span F2 {onesVec S} := by
  constructor
  · intro h
    apply le_antisymm
    · intro v hv
      by_contra hnot
      by_cases hv0 : v = 0
      · subst hv0
        exact hnot (Submodule.zero_mem _)
      · have hv1 : v ≠ onesVec S := by
          intro hveq
          apply hnot
          rw [hveq]
          exact Submodule.mem_span_singleton_self _
        obtain ⟨k, hk, hp⟩ := h v hv0 hv1
        have hzero := (mem_distanceKernel_iff S v).mp hv k hk
        rw [hzero] at hp
        exact zero_ne_one hp
    · exact (Submodule.span_singleton_le_iff_mem (onesVec S) (distanceKernel S)).mpr
        (onesVec_mem_distanceKernel S)
  · intro heq v hv0 hv1
    have hnotmem : v ∉ distanceKernel S := by
      intro hv
      have hvspan : v ∈ Submodule.span F2 {onesVec S} := by
        rwa [heq] at hv
      rw [Submodule.mem_span_singleton] at hvspan
      obtain ⟨c, hc⟩ := hvspan
      by_cases hc0 : c = 0
      · apply hv0
        rw [← hc, hc0, zero_smul]
      · have hc1 := F2_eq_one_of_ne_zero hc0
        apply hv1
        rw [← hc, hc1, one_smul]
    have hnotall : ¬ ∀ k, 0 < k → distancePairing S v k = 0 := by
      intro hall
      exact hnotmem ((mem_distanceKernel_iff S v).mpr hall)
    push Not at hnotall
    obtain ⟨k, hk, hne⟩ := hnotall
    exact ⟨k, hk, F2_eq_one_of_ne_zero hne⟩

/-- For nonempty `S`, the constructive statement is equivalent to the common
kernel having dimension one. -/
theorem linearWitnessStatement_iff_finrank_kernel_eq_one
    (hS : S.Nonempty) :
    linearWitnessStatement S ↔ Module.finrank F2 (distanceKernel S) = 1 := by
  rw [linearWitnessStatement_iff_kernel_eq_span]
  constructor
  · intro h
    rw [h]
    exact finrank_span_singleton (onesVec_ne_zero S hS)
  · intro h
    apply le_antisymm
    · by_contra hnot
      -- `span {1}` is a one-dimensional subspace contained in the kernel.
      have hle : Submodule.span F2 {onesVec S} ≤ distanceKernel S :=
        (Submodule.span_singleton_le_iff_mem (onesVec S) (distanceKernel S)).mpr
          (onesVec_mem_distanceKernel S)
      have hspan : Module.finrank F2 (Submodule.span F2 {onesVec S}) = 1 :=
        finrank_span_singleton (onesVec_ne_zero S hS)
      have hne : Submodule.span F2 {onesVec S} ≠ distanceKernel S := by
        intro heq
        exact hnot (le_of_eq heq.symm)
      have hlt_sub : Submodule.span F2 {onesVec S} < distanceKernel S :=
        lt_of_le_of_ne hle hne
      have hlt := Submodule.finrank_lt_finrank_of_lt hlt_sub
      rw [hspan, h] at hlt
      omega
    · exact (Submodule.span_singleton_le_iff_mem (onesVec S) (distanceKernel S)).mpr
        (onesVec_mem_distanceKernel S)

end Conjectures.TriangleLogSaving
