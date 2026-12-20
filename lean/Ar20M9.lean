import Ar20Reduction

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

noncomputable def A9 : F2[X] :=
  1 + X + X ^ 2 + X ^ 4 + X ^ 5 + X ^ 7 + X ^ 8 + X ^ 10

theorem nth_prime_five : Nat.nth Nat.Prime 5 = 13 := by
  rw [show 5 = Nat.count Nat.Prime 13 by decide]
  exact Nat.nth_count (by norm_num)

theorem nth_prime_six : Nat.nth Nat.Prime 6 = 17 := by
  rw [show 6 = Nat.count Nat.Prime 17 by decide]
  exact Nat.nth_count (by norm_num)

theorem nth_prime_seven : Nat.nth Nat.Prime 7 = 19 := by
  rw [show 7 = Nat.count Nat.Prime 19 by decide]
  exact Nat.nth_count (by norm_num)

theorem nth_prime_eight : Nat.nth Nat.Prime 8 = 23 := by
  rw [show 8 = Nat.count Nat.Prime 23 by decide]
  exact Nat.nth_count (by norm_num)

theorem shiftedExponents_nine :
    shiftedExponents 9 = {0, 1, 2, 4, 5, 7, 8, 10} := by
  ext n
  simp only [shiftedExponents, primeSet, Finset.mem_image, Finset.mem_Ico,
    Finset.mem_insert, Finset.mem_singleton]
  constructor
  · rintro ⟨p, ⟨k, hk, rfl⟩, rfl⟩
    rcases hk with ⟨hk1, hk2⟩
    interval_cases k <;> simp_all [Nat.nth_prime_one_eq_three,
      Nat.nth_prime_two_eq_five, Nat.nth_prime_three_eq_seven,
      Nat.nth_prime_four_eq_eleven, nth_prime_five, nth_prime_six,
      nth_prime_seven, nth_prime_eight]
  · rintro (rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl)
    · exact ⟨Nat.nth Nat.Prime 1, ⟨1, by norm_num, rfl⟩, by simp⟩
    · exact ⟨Nat.nth Nat.Prime 2, ⟨2, by norm_num, rfl⟩, by simp⟩
    · exact ⟨Nat.nth Nat.Prime 3, ⟨3, by norm_num, rfl⟩, by simp⟩
    · exact ⟨Nat.nth Nat.Prime 4, ⟨4, by norm_num, rfl⟩, by simp⟩
    · exact ⟨Nat.nth Nat.Prime 5, ⟨5, by norm_num, rfl⟩, by simp [nth_prime_five]⟩
    · exact ⟨Nat.nth Nat.Prime 6, ⟨6, by norm_num, rfl⟩, by simp [nth_prime_six]⟩
    · exact ⟨Nat.nth Nat.Prime 7, ⟨7, by norm_num, rfl⟩, by simp [nth_prime_seven]⟩
    · exact ⟨Nat.nth Nat.Prime 8, ⟨8, by norm_num, rfl⟩, by simp [nth_prime_eight]⟩

theorem primePoly_nine_eq : primePoly 9 = A9 := by
  rw [primePoly, shiftedExponents_nine]
  norm_num [polyOf, A9]
  ring


theorem eq_one_of_natDegree_zero_F2 {f : F2[X]} (hf : f ≠ 0)
    (h0 : f.natDegree = 0) : f = 1 := by
  have hC := Polynomial.eq_C_of_natDegree_eq_zero h0
  have hc : f.coeff 0 ≠ 0 := by
    intro h
    apply hf
    rw [hC, h]
    simp
  have hc1 : f.coeff 0 = 1 := F2_eq_one_of_ne_zero hc
  rw [hC, hc1]
  simp

theorem eq_X_add_one_of_natDegree_one_F2 {f : F2[X]} (hf : f ≠ 0)
    (h1 : f.natDegree = 1) (hpal : f.reverse = f)
    (h0 : f.coeff 0 ≠ 0) : f = X + 1 := by
  have hmonic : f.Monic := by
    rw [Polynomial.Monic, lead_coeff_F2_eq_one hf]
  have hfX := hmonic.eq_X_add_C h1
  have hc0 : f.coeff 0 = 1 := F2_eq_one_of_ne_zero h0
  simpa [hc0] using hfX

theorem eq_of_reciprocal_gcd_eq_X_add_one
    {A B : F2[X]} (hA0 : A.coeff 0 = 1) (hA : A ≠ 0) (hB : B ≠ 0)
    (hsym : B * X ^ B.natDegree * A.reverse =
             X ^ A.natDegree * B.reverse * A)
    (hH : gcd A A.reverse = X + 1) : B = A := by
  obtain ⟨r, B1, g, C, D, hBeq, hB10, hAsplit, hBsplit, hcop, hCpal, hDpal,
    hcdeg, hBdeg⟩ := exists_palindromic_reduction hA0 hA hB hsym
  have hCne : C ≠ 0 := by
    intro hC
    apply hA
    rw [hAsplit, hC, mul_zero]
  have hB1ne : B1 ≠ 0 := by
    intro hB10
    apply hB
    rw [hBeq, hB10, mul_zero]
  have hDne : D ≠ 0 := by
    intro hD
    apply hB1ne
    rw [hBsplit, hD, mul_zero]
  have hC_A : C ∣ A := by
    refine ⟨g, ?_⟩
    rw [hAsplit, mul_comm]
  have hC_revA : C ∣ A.reverse := by
    refine ⟨g.reverse, ?_⟩
    rw [hAsplit, Polynomial.reverse_mul_of_domain, hCpal]
    ring
  have hC_H : C ∣ gcd A A.reverse := dvd_gcd hC_A hC_revA
  rw [hH] at hC_H
  obtain ⟨q, hq⟩ := hC_H
  have hX1ne : (X + 1 : F2[X]) ≠ 0 := by
    simpa using (Polynomial.X_add_C_ne_zero (1 : F2))
  have hqne : q ≠ 0 := by
    intro hq0
    rw [hq0, mul_zero] at hq
    exact hX1ne hq
  have hdeg : C.natDegree + q.natDegree = 1 := by
    have h := congrArg Polynomial.natDegree hq
    rw [Polynomial.natDegree_mul hCne hqne] at h
    have hx : (X + 1 : F2[X]).natDegree = 1 := by
      simpa using (Polynomial.natDegree_X_add_C (1 : F2))
    omega
  have hCdeg_le : C.natDegree ≤ 1 := by omega
  have hC0 : C.coeff 0 ≠ 0 := by
    intro hC0
    have h := hA0
    rw [hAsplit] at h
    simp [hC0] at h
  have hD0 : D.coeff 0 ≠ 0 := by
    intro hD0
    apply hB10
    rw [hBsplit]
    simp [hD0]
  rcases Nat.eq_zero_or_pos C.natDegree with hCzero | hCpos
  · have hC1 : C = 1 := eq_one_of_natDegree_zero_F2 hCne hCzero
    have hd0 : D.natDegree = 0 := by omega
    have hr0 : r = 0 := by omega
    have hD1 : D = 1 := eq_one_of_natDegree_zero_F2 hDne hd0
    calc
      B = X ^ r * B1 := hBeq
      _ = X ^ 0 * (g * D) := by rw [hBsplit, hr0]
      _ = g := by simp [hD1]
      _ = g * C := by simp [hC1]
      _ = A := hAsplit.symm
  · have hCone : C.natDegree = 1 := by omega
    have hd1 : D.natDegree = 1 := by omega
    have hr0 : r = 0 := by omega
    have hCeq : C = X + 1 := eq_X_add_one_of_natDegree_one_F2 hCne hCone hCpal hC0
    have hDeq : D = X + 1 := eq_X_add_one_of_natDegree_one_F2 hDne hd1 hDpal hD0
    calc
      B = X ^ r * B1 := hBeq
      _ = X ^ 0 * (g * D) := by rw [hBsplit, hr0]
      _ = g * C := by simp [hDeq, hCeq]
      _ = A := hAsplit.symm

end Conjectures.TriangleLogSaving
