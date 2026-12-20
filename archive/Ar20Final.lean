import Ar20Bridge
import Ar20Gcd

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

theorem A9_coeff_zero : A9.coeff 0 = 1 := by
  simp [A9]

theorem A9_ne_zero : A9 ≠ 0 := by
  intro h
  have hdeg := A9Gcd_natDegree
  rw [h] at hdeg
  simp at hdeg

theorem coeff_zero_primePoly_nine : (primePoly 9).coeff 0 = 1 := by
  rw [primePoly_nine_eq]
  exact A9_coeff_zero

theorem primePoly_nine_ne_zero : primePoly 9 ≠ 0 := by
  rw [primePoly_nine_eq]
  exact A9_ne_zero

theorem gcd_primePoly_nine_reverse :
    gcd (primePoly 9) (primePoly 9).reverse = X + 1 := by
  rw [primePoly_nine_eq]
  exact gcd_A9_reverse

theorem crossing_even_nine :
    ∀ V : Finset ℕ, V ⊆ primeSet 9 →
      (∀ k : ℕ, 0 < k → Even (((primeSet 9).filter
        (fun p => p + k ∈ primeSet 9 ∧ ¬ (p ∈ V ↔ p + k ∈ V))).card)) →
      V = ∅ ∨ V = primeSet 9 := by
  intro V hV hcross
  by_cases hVempty : V = ∅
  · exact Or.inl hVempty
  · right
    have hVne : V.Nonempty := Finset.nonempty_iff_ne_empty.mpr hVempty
    let W : Finset ℕ := V.image (fun p => (p - 3) / 2)
    have hWne : W.Nonempty := by
      rcases hVne with ⟨v, hv⟩
      exact ⟨(v - 3) / 2, Finset.mem_image.mpr ⟨v, hv, rfl⟩⟩
    have hB : subsetPoly 9 V ≠ 0 := by
      have h := polyOf_ne_zero_of_nonempty hWne
      simpa [subsetPoly, W] using h
    have hsym := bridge_of_crossing_even (m := 9) (by norm_num) hV hcross
    have hBA : subsetPoly 9 V = primePoly 9 :=
      eq_of_reciprocal_gcd_eq_X_add_one (A := primePoly 9) (B := subsetPoly 9 V)
        coeff_zero_primePoly_nine primePoly_nine_ne_zero hB hsym
        gcd_primePoly_nine_reverse
    apply Finset.Subset.antisymm hV
    intro p hp
    have hpodd : Odd p := mem_primeSet_odd hp
    have hp3 : 3 ≤ p := mem_primeSet_ge_three hp
    have hleft : (p - 3) / 2 ∈ shiftedExponents 9 ↔ p ∈ primeSet 9 :=
      halfShift_mem_shiftedExponents_iff hpodd hp3
    have hright : (p - 3) / 2 ∈ V.image (fun p => (p - 3) / 2) ↔ p ∈ V :=
      halfShift_mem_image_iff hV hpodd hp3
    have hco := congrArg (fun f : F2[X] => f.coeff ((p - 3) / 2)) hBA
    simp only [subsetPoly, primePoly, polyOf_coeff] at hco
    simp only [hright, hleft, hp, ite_true] at hco
    by_contra hpV
    simp [hpV] at hco

end Conjectures.TriangleLogSaving
