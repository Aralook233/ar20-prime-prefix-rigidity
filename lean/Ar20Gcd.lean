import Ar20M9

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

noncomputable def A9Gcd_P : F2[X] :=
  X + X ^ 3 + X ^ 4 + X ^ 6 + X ^ 7 + X ^ 9

noncomputable def A9Gcd_Q : F2[X] :=
  X ^ 8 + X ^ 7 + X ^ 5 + X ^ 4 + X ^ 2 + X

theorem A9Gcd_two : (2 : F2) = 0 := by decide

theorem A9Gcd_two_poly : (2 : F2[X]) = 0 := by
  change Polynomial.C (2 : F2) = 0
  rw [A9Gcd_two]
  simp

theorem A9Gcd_natDegree : A9.natDegree = 10 := by
  rw [A9]
  compute_degree <;> norm_num

theorem A9Gcd_reverse_eq_add : A9.reverse = A9 + A9Gcd_P := by
  have hdeg : A9.natDegree = 10 := A9Gcd_natDegree
  ext n
  rw [Polynomial.coeff_add, Polynomial.coeff_reverse, hdeg]
  by_cases hn : n ≤ 10
  · have hrev : Polynomial.revAt 10 n = 10 - n := Polynomial.revAt_le hn
    rw [hrev]
    interval_cases n <;>
      simp [A9, A9Gcd_P, Polynomial.coeff_X_pow,
        Polynomial.coeff_X, Polynomial.coeff_one] <;> decide
  · have hrev : Polynomial.revAt 10 n = n :=
      Polynomial.revAt_eq_self_of_lt (by omega)
    rw [hrev]
    have hAn : A9.coeff n = 0 := by
      apply Polynomial.coeff_eq_zero_of_natDegree_lt
      omega
    have hPn : A9Gcd_P.coeff n = 0 := by
      apply Polynomial.coeff_eq_zero_of_natDegree_lt
      have : A9Gcd_P.natDegree ≤ 9 := by
        rw [A9Gcd_P]
        compute_degree
      omega
    rw [hAn, hPn]
    simp

theorem A9Gcd_P_eq : A9Gcd_P = (X + 1) * A9Gcd_Q := by
  simp only [A9Gcd_P, A9Gcd_Q]
  ring_nf
  simp [A9Gcd_two_poly]

theorem A9Gcd_reverse_eq_mul_add :
    A9.reverse = (X + 1) * A9Gcd_P + (X + 1) := by
  rw [A9Gcd_reverse_eq_add]
  simp only [A9, A9Gcd_P]
  ring_nf

theorem gcd_A9_reverse : gcd A9 A9.reverse = X + 1 := by
  have hR : A9.reverse = A9 + A9Gcd_P := A9Gcd_reverse_eq_add
  have hP : A9Gcd_P = (X + 1) * A9Gcd_Q := A9Gcd_P_eq
  have hR2 : A9.reverse = (X + 1) * A9Gcd_P + (X + 1) :=
    A9Gcd_reverse_eq_mul_add
  have hgA : gcd A9 A9.reverse ∣ A9 := gcd_dvd_left A9 A9.reverse
  have hgR : gcd A9 A9.reverse ∣ A9.reverse := gcd_dvd_right A9 A9.reverse
  have hgP : gcd A9 A9.reverse ∣ A9Gcd_P := by
    have hPeq : A9Gcd_P = A9.reverse - A9 := by
      rw [hR]
      ring
    rw [hPeq]
    exact dvd_sub hgR hgA
  have hgX : gcd A9 A9.reverse ∣ (X + 1) := by
    have hXeq : X + 1 = A9.reverse - (X + 1) * A9Gcd_P := by
      rw [hR2]
      ring
    rw [hXeq]
    exact dvd_sub hgR (dvd_mul_of_dvd_right hgP (X + 1))
  have hxP : (X + 1) ∣ A9Gcd_P := ⟨A9Gcd_Q, hP⟩
  have hxR : (X + 1) ∣ A9.reverse := by
    refine ⟨A9Gcd_P + 1, ?_⟩
    rw [hR2]
    ring
  have hxA : (X + 1) ∣ A9 := by
    have hAeq : A9 = A9.reverse - A9Gcd_P := by
      rw [hR]
      ring
    rw [hAeq]
    exact dvd_sub hxR hxP
  have hxg : (X + 1) ∣ gcd A9 A9.reverse := dvd_gcd hxA hxR
  have hnormg : normalize (gcd A9 A9.reverse) = gcd A9 A9.reverse :=
    normalize_gcd A9 A9.reverse
  have hmonic : (X + 1 : F2[X]).Monic := by
    simpa using Polynomial.monic_X_add_C (1 : F2)
  have hnormx : normalize (X + 1 : F2[X]) = X + 1 := hmonic.normalize_eq_self
  exact dvd_antisymm_of_normalize_eq hnormg hnormx hgX hxg

end Conjectures.TriangleLogSaving
