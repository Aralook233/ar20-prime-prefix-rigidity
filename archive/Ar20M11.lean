import Ar20Mod3

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

/-! # AR20 at m = 11

The prime polynomial is `A11 = 1+X+X^2+X^4+X^5+X^7+X^8+X^10+X^13+X^14`,
its reciprocal gcd is `H11 = 1+X+X^2+X^3`, and `A11/H11 = A11_0`.
For the 4 symmetric multipliers of degree at most 3 the only two outside
`{0,H11}` are `1+X^3` and `X+X^2`; both give coefficient 1 at `X^12`
(12 is a positive multiple of 3).  Hence `Mod3Hits (primePoly 11)`, and
`crossing_even_of_mod3Hits` gives the literal m=11 AR20 statement.
-/

noncomputable def A11 : F2[X] :=
  1 + X + X ^ 2 + X ^ 4 + X ^ 5 + X ^ 7 + X ^ 8 + X ^ 10 + X ^ 13 + X ^ 14

noncomputable def A11rev : F2[X] :=
  1 + X + X ^ 4 + X ^ 6 + X ^ 7 + X ^ 9 + X ^ 10 + X ^ 12 + X ^ 13 + X ^ 14

noncomputable def H11 : F2[X] := 1 + X + X ^ 2 + X ^ 3

noncomputable def A11_0 : F2[X] := 1 + X ^ 3 + X ^ 6 + X ^ 9 + X ^ 11

noncomputable def R11 : F2[X] := 1 + X ^ 2 + X ^ 5 + X ^ 8 + X ^ 11

noncomputable def P11 : F2[X] := 1 + X ^ 2 + X ^ 6 + X ^ 10

noncomputable def Q11 : F2[X] :=
  X ^ 2 + X ^ 3 + X ^ 4 + X ^ 6 + X ^ 7 + X ^ 8 + X ^ 10

theorem A11_two : (2 : F2) = 0 := by decide

theorem A11_two_poly : (2 : F2[X]) = 0 := by
  change Polynomial.C (2 : F2) = 0
  rw [A11_two]
  simp

theorem A11_four_poly : (4 : F2[X]) = 0 := by
  have h : (4 : F2[X]) = (2 : F2[X]) * (2 : F2[X]) := by norm_num
  rw [h, A11_two_poly, zero_mul]

theorem nth_prime_nine : Nat.nth Nat.Prime 9 = 29 := by
  rw [show 9 = Nat.count Nat.Prime 29 by decide]
  exact Nat.nth_count (by norm_num)

theorem nth_prime_ten : Nat.nth Nat.Prime 10 = 31 := by
  rw [show 10 = Nat.count Nat.Prime 31 by decide]
  exact Nat.nth_count (by norm_num)

theorem shiftedExponents_eleven :
    shiftedExponents 11 = {0, 1, 2, 4, 5, 7, 8, 10, 13, 14} := by
  ext n
  simp only [shiftedExponents, primeSet, Finset.mem_image, Finset.mem_Ico,
    Finset.mem_insert, Finset.mem_singleton]
  constructor
  · rintro ⟨p, ⟨k, hk, rfl⟩, rfl⟩
    rcases hk with ⟨hk1, hk2⟩
    interval_cases k <;> simp_all [Nat.nth_prime_one_eq_three,
      Nat.nth_prime_two_eq_five, Nat.nth_prime_three_eq_seven,
      Nat.nth_prime_four_eq_eleven, nth_prime_five, nth_prime_six,
      nth_prime_seven, nth_prime_eight, nth_prime_nine, nth_prime_ten]
  · rintro (rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl)
    · exact ⟨Nat.nth Nat.Prime 1, ⟨1, by norm_num, rfl⟩, by simp⟩
    · exact ⟨Nat.nth Nat.Prime 2, ⟨2, by norm_num, rfl⟩, by simp⟩
    · exact ⟨Nat.nth Nat.Prime 3, ⟨3, by norm_num, rfl⟩, by simp⟩
    · exact ⟨Nat.nth Nat.Prime 4, ⟨4, by norm_num, rfl⟩, by simp⟩
    · exact ⟨Nat.nth Nat.Prime 5, ⟨5, by norm_num, rfl⟩, by simp [nth_prime_five]⟩
    · exact ⟨Nat.nth Nat.Prime 6, ⟨6, by norm_num, rfl⟩, by simp [nth_prime_six]⟩
    · exact ⟨Nat.nth Nat.Prime 7, ⟨7, by norm_num, rfl⟩, by simp [nth_prime_seven]⟩
    · exact ⟨Nat.nth Nat.Prime 8, ⟨8, by norm_num, rfl⟩, by simp [nth_prime_eight]⟩
    · exact ⟨Nat.nth Nat.Prime 9, ⟨9, by norm_num, rfl⟩, by simp [nth_prime_nine]⟩
    · exact ⟨Nat.nth Nat.Prime 10, ⟨10, by norm_num, rfl⟩, by simp [nth_prime_ten]⟩

theorem primePoly_eleven_eq : primePoly 11 = A11 := by
  rw [primePoly, shiftedExponents_eleven]
  norm_num [polyOf, A11]
  ring

theorem A11_fac : A11 = H11 * A11_0 := by
  simp only [A11, H11, A11_0]
  ring_nf
  simp [A11_two_poly]

theorem A11rev_fac : A11rev = H11 * R11 := by
  simp only [A11rev, H11, R11]
  ring_nf
  simp [A11_two_poly]

theorem A11_natDegree : A11.natDegree = 14 := by
  rw [A11]
  compute_degree <;> norm_num

theorem A11_reverse : A11.reverse = A11rev := by
  ext n
  rw [Polynomial.coeff_reverse, A11_natDegree]
  by_cases hn : n ≤ 14
  · rw [Polynomial.revAt_le hn]
    interval_cases n <;>
      simp [A11, A11rev, Polynomial.coeff_X_pow,
        Polynomial.coeff_X, Polynomial.coeff_one] <;> decide
  · rw [Polynomial.revAt_eq_self_of_lt (by omega)]
    have hAn : A11.coeff n = 0 := by
      apply Polynomial.coeff_eq_zero_of_natDegree_lt
      rw [A11_natDegree]
      omega
    have hRn : A11rev.coeff n = 0 := by
      apply Polynomial.coeff_eq_zero_of_natDegree_lt
      have : A11rev.natDegree ≤ 14 := by
        rw [A11rev]
        compute_degree
      have hn' : 14 < n := by omega
      exact lt_of_le_of_lt this hn'
    rw [hAn, hRn]

theorem bezout_core : P11 * A11_0 + Q11 * R11 = 1 := by
  simp only [P11, Q11, A11_0, R11]
  ring_nf
  simp [A11_two_poly, A11_four_poly]

theorem bezout_A11 : P11 * A11 + Q11 * A11rev = H11 := by
  rw [A11_fac, A11rev_fac]
  calc P11 * (H11 * A11_0) + Q11 * (H11 * R11)
      = H11 * (P11 * A11_0 + Q11 * R11) := by ring
    _ = H11 := by rw [bezout_core, mul_one]

theorem A11rev_natDegree_le : A11rev.natDegree ≤ 14 := by
  rw [A11rev]
  compute_degree

theorem A11rev_coeff_lt : ∀ n, 14 < n → A11rev.coeff n = 0 := by
  intro n hn
  apply Polynomial.coeff_eq_zero_of_natDegree_lt
  exact lt_of_le_of_lt A11rev_natDegree_le hn

theorem gcd_A11_reverse : gcd A11 A11.reverse = H11 := by
  have hdvdA : H11 ∣ A11 := ⟨A11_0, A11_fac⟩
  have hdvdR : H11 ∣ A11.reverse := by
    rw [A11_reverse]
    exact ⟨R11, A11rev_fac⟩
  have hHg : H11 ∣ gcd A11 A11.reverse := dvd_gcd hdvdA hdvdR
  have hgA : gcd A11 A11.reverse ∣ A11 := gcd_dvd_left A11 A11.reverse
  have hgR : gcd A11 A11.reverse ∣ A11.reverse := gcd_dvd_right A11 A11.reverse
  have hgH : gcd A11 A11.reverse ∣ H11 := by
    have hbez : P11 * A11 + Q11 * A11.reverse = H11 := by
      rw [A11_reverse]
      exact bezout_A11
    rw [← hbez]
    exact dvd_add (dvd_mul_of_dvd_right hgA P11) (dvd_mul_of_dvd_right hgR Q11)
  have hnormg : normalize (gcd A11 A11.reverse) = gcd A11 A11.reverse :=
    normalize_gcd A11 A11.reverse
  have hmonic : H11.Monic := by
    rw [H11]
    monicity <;> norm_num
  have hnormx : normalize H11 = H11 := hmonic.normalize_eq_self
  exact dvd_antisymm_of_normalize_eq hnormg hnormx hgH hHg

theorem H11_natDegree : H11.natDegree = 3 := by
  rw [H11]
  compute_degree <;> norm_num

theorem primePoly_eleven_div :
    primePoly 11 / gcd (primePoly 11) (primePoly 11).reverse = A11_0 := by
  rw [primePoly_eleven_eq, gcd_A11_reverse]
  have hHne : H11 ≠ 0 := by
    intro h0
    have hc := congrArg (fun f : F2[X] => f.coeff 0) h0
    simp [H11] at hc
  apply mul_left_cancel₀ hHne
  rw [EuclideanDomain.mul_div_cancel' hHne (by exact ⟨A11_0, A11_fac⟩)]
  exact A11_fac

theorem mod3Hits_eleven : Mod3Hits (primePoly 11) := by
  intro G hGsym hGdeg hGne hGH
  have hgcdn : (gcd (primePoly 11) (primePoly 11).reverse) = H11 := by
    rw [primePoly_eleven_eq, gcd_A11_reverse]
  have hhdeg : (gcd (primePoly 11) (primePoly 11).reverse).natDegree = 3 := by
    rw [hgcdn]
    exact H11_natDegree
  rw [hgcdn] at hGsym hGdeg hGH
  rw [H11_natDegree] at hGsym hGdeg
  -- G is determined by its coefficients 0 and 1
  have hsymm : ∀ i ≤ 3, G.coeff i = G.coeff (3 - i) := by
    intro i hi
    have h := congrArg (fun f : F2[X] => f.coeff i) hGsym
    rw [Polynomial.coeff_reflect] at h
    rw [Polynomial.revAt_le hi] at h
    exact h.symm
  have hGz : ∀ n, 3 < n → G.coeff n = 0 := by
    intro n hn
    apply Polynomial.coeff_eq_zero_of_natDegree_lt
    omega
  have hform : G = Polynomial.C (G.coeff 0) * (1 + X ^ 3)
      + Polynomial.C (G.coeff 1) * (X + X ^ 2) := by
    ext n
    by_cases hn : n ≤ 3
    · interval_cases n
      · simp [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow,
          Polynomial.coeff_X, Polynomial.coeff_one]
      · simp [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow,
          Polynomial.coeff_X, Polynomial.coeff_one]
      · rw [← hsymm 1 (by norm_num)]
        simp [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow,
          Polynomial.coeff_X, Polynomial.coeff_one]
      · rw [← hsymm 0 (by norm_num)]
        simp [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow,
          Polynomial.coeff_X, Polynomial.coeff_one]
    · have hn' : 3 < n := by omega
      have hleft : G.coeff n = 0 := hGz n hn'
      have hright : (Polynomial.C (G.coeff 0) * (1 + X ^ 3)
          + Polynomial.C (G.coeff 1) * (X + X ^ 2)).coeff n = 0 := by
        have hn0 : n ≠ 0 := by omega
        have hn0' : (0 : ℕ) ≠ n := by omega
        have hn1 : n ≠ 1 := by omega
        have hn1' : (1 : ℕ) ≠ n := by omega
        have hn2 : n ≠ 2 := by omega
        have hn2' : (2 : ℕ) ≠ n := by omega
        have hn3 : n ≠ 3 := by omega
        have hn3' : (3 : ℕ) ≠ n := by omega
        simp [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow,
          Polynomial.coeff_X, Polynomial.coeff_one,
          hn0, hn0', hn1, hn1', hn2, hn2', hn3, hn3']
      rw [hleft, hright]
  have h1 : A11_0 * (1 + X ^ 3) = 1 + X ^ 11 + X ^ 12 + X ^ 14 := by
    simp only [A11_0]
    ring_nf
    simp [A11_two_poly]
  have h2 : A11_0 * (X + X ^ 2) =
    X + X ^ 2 + X ^ 4 + X ^ 5 + X ^ 7 + X ^ 8 + X ^ 10 + X ^ 11 + X ^ 12 + X ^ 13 := by
    simp only [A11_0]
    ring_nf
  have hcoef : (A11_0 * G).coeff 12 = G.coeff 0 + G.coeff 1 := by
    rw [hform]
    have hdist : A11_0 * (Polynomial.C (G.coeff 0) * (1 + X ^ 3)
        + Polynomial.C (G.coeff 1) * (X + X ^ 2)) =
        Polynomial.C (G.coeff 0) * (A11_0 * (1 + X ^ 3))
          + Polynomial.C (G.coeff 1) * (A11_0 * (X + X ^ 2)) := by ring
    rw [hdist]
    simp only [Polynomial.coeff_add, Polynomial.coeff_C_mul]
    rw [h1, h2]
    simp [Polynomial.coeff_X_pow, Polynomial.coeff_X, Polynomial.coeff_one]
  -- case analysis on the two bits
  have hbit0 : G.coeff 0 = 0 ∨ G.coeff 0 = 1 := by
    by_cases h : G.coeff 0 = 0
    · exact Or.inl h
    · exact Or.inr (F2_eq_one_of_ne_zero h)
  have hbit1 : G.coeff 1 = 0 ∨ G.coeff 1 = 1 := by
    by_cases h : G.coeff 1 = 0
    · exact Or.inl h
    · exact Or.inr (F2_eq_one_of_ne_zero h)
  rcases hbit0 with h0 | h0
  · rcases hbit1 with h1' | h1'
    · exfalso
      apply hGne
      rw [hform, h0, h1']
      simp
    · refine ⟨12, by norm_num, by norm_num, ?_⟩
      rw [primePoly_eleven_div, hcoef, h0, h1']
      norm_num
  · rcases hbit1 with h1' | h1'
    · refine ⟨12, by norm_num, by norm_num, ?_⟩
      rw [primePoly_eleven_div, hcoef, h0, h1']
      norm_num
    · exfalso
      apply hGH
      rw [hform, h0, h1']
      simp [H11]
      ring

theorem crossing_even_eleven :
    ∀ V : Finset ℕ, V ⊆ primeSet 11 →
      (∀ k : ℕ, 0 < k → Even (((primeSet 11).filter
        (fun p => p + k ∈ primeSet 11 ∧ ¬ (p ∈ V ↔ p + k ∈ V))).card)) →
      V = ∅ ∨ V = primeSet 11 :=
  crossing_even_of_mod3Hits (m := 11) (by norm_num) mod3Hits_eleven

end Conjectures.TriangleLogSaving
