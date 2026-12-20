import Ar20Bridge

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

/-!
# Kernel parameterization for the reciprocal symmetry equation

Let `A` be a nonzero polynomial over `F₂` with `A.coeff 0 = 1`, let
`D = natDegree A`, `H = gcd A A.reverse`, `h = natDegree H`, and
`A0 = A / H`.  Every polynomial `E` of degree at most `D` satisfying

  `E * A.reverse = reflect D E * A`

is of the form `E = A0 * G` for a polynomial `G` with `reflect h G = G`
(its coefficient support is symmetric about `h/2`).  Conversely every such
`G` gives a solution.

Thus the AR20 residual statement is exactly the support-exclusion statement

  `support (A0 * G) ⊆ support A  ->  G = 0 ∨ G = H`.
-/

theorem reflect_natDegree_eq_reverse (f : F2[X]) :
    reflect f.natDegree f = f.reverse := rfl

/-- Reversal of a nonzero `F₂`-polynomial with constant coefficient one keeps
the degree. -/
theorem natDegree_reverse_eq_of_coeff_zero_one {f : F2[X]}
    (hf : f ≠ 0) (h0 : f.coeff 0 = 1) :
    f.reverse.natDegree = f.natDegree := by
  have htr : f.natTrailingDegree = 0 := by
    apply Polynomial.natTrailingDegree_eq_zero.mpr
    exact Or.inr (by simp [h0])
  rw [Polynomial.reverse_natDegree, htr, Nat.sub_zero]

/-- Reversal preserves the constant coefficient in the following sense. -/
theorem coeff_zero_reverse_F2 {f : F2[X]} (hf : f ≠ 0) :
    f.reverse.coeff 0 = 1 := by
  rw [Polynomial.coeff_zero_reverse]
  exact lead_coeff_F2_eq_one hf

/-- `gcd A A.reverse` is palindromic (for `A.coeff 0 = 1`). -/
theorem gcd_reverse_palindromic {A : F2[X]} (hA : A ≠ 0) (hA0 : A.coeff 0 = 1) :
    (gcd A A.reverse).reverse = gcd A A.reverse := by
  let H := gcd A A.reverse
  have hHne : H ≠ 0 := by
    intro hH
    have hdvd : H ∣ A := gcd_dvd_left A A.reverse
    exact hA (by simpa [hH] using hdvd)
  have hHdvdA : H ∣ A := gcd_dvd_left A A.reverse
  have hHdvdAr : H ∣ A.reverse := gcd_dvd_right A A.reverse
  have hH0 : H.coeff 0 = 1 := by
    have hne : H.coeff 0 ≠ 0 := by
      intro hc
      obtain ⟨Q, hQ⟩ := hHdvdA
      have hco := congrArg (fun f : F2[X] => f.coeff 0) hQ
      rw [hA0] at hco
      simp [hc] at hco
    exact F2_eq_one_of_ne_zero hne
  have hArdeg : A.reverse.natDegree = A.natDegree :=
    natDegree_reverse_eq_of_coeff_zero_one hA hA0
  have hArev_rev : A.reverse.reverse = A := by
    calc
      A.reverse.reverse = reflect A.reverse.natDegree A.reverse := rfl
      _ = reflect A.natDegree (reflect A.natDegree A) := by
        rw [hArdeg]
        rfl
      _ = A := Polynomial.reflect_reflect
  have hHrevne : H.reverse ≠ 0 := by
    intro h
    exact hHne (Polynomial.reverse_eq_zero.mp h)
  have hHrevdeg : H.reverse.natDegree = H.natDegree :=
    natDegree_reverse_eq_of_coeff_zero_one hHne hH0
  have hrevH_dvd_Ar : H.reverse ∣ A.reverse := by
    obtain ⟨Q, hQ⟩ := hHdvdA
    refine ⟨Q.reverse, ?_⟩
    rw [hQ, Polynomial.reverse_mul_of_domain]
  have hrevH_dvd_A : H.reverse ∣ A := by
    obtain ⟨Q, hQ⟩ := hHdvdAr
    refine ⟨Q.reverse, ?_⟩
    have h := congrArg Polynomial.reverse hQ
    rw [hArev_rev, Polynomial.reverse_mul_of_domain] at h
    exact h
  have hHrev_dvd_H : H.reverse ∣ H := by
    exact dvd_gcd hrevH_dvd_A hrevH_dvd_Ar
  obtain ⟨Q, hQ⟩ := hHrev_dvd_H
  have hQne : Q ≠ 0 := by
    intro hQ0
    rw [hQ0, mul_zero] at hQ
    exact hHne hQ
  have hdegQ : Q.natDegree = 0 := by
    have hd := congrArg Polynomial.natDegree hQ
    rw [Polynomial.natDegree_mul hHrevne hQne] at hd
    omega
  obtain ⟨c, hc⟩ := Polynomial.natDegree_eq_zero.mp hdegQ
  have hcval : c = 1 := by
    have hco := congrArg (fun f : F2[X] => f.coeff 0) hQ
    rw [← hc, hH0] at hco
    have hleft : H.reverse.coeff 0 = 1 := coeff_zero_reverse_F2 hHne
    have hval : (H.reverse * Polynomial.C c).coeff 0 = c := by
      rw [mul_comm, Polynomial.coeff_C_mul, hleft]
      simp
    rw [hval] at hco
    exact hco.symm
  have hQ1 : Q = 1 := by
    rw [← hc, hcval]
    simp
  have hfinal : H = H.reverse := by
    calc
      H = H.reverse * Q := hQ
      _ = H.reverse * 1 := by rw [hQ1]
      _ = H.reverse := by rw [mul_one]
  exact hfinal.symm

set_option maxHeartbeats 1000000 in
/-- **Kernel parameterization.**  If `E` is a nonzero kernel element of the
reciprocal symmetry equation with `A`, then `E = A0 * G` where
`A0 = A / gcd A A.reverse` and `G` is symmetric about `h/2`, with
`h = natDegree (gcd A A.reverse)`. -/
theorem reciprocal_kernel_parameterization
    {A E : F2[X]} (hA : A ≠ 0) (hA0 : A.coeff 0 = 1) (hE : E ≠ 0)
    (hEle : E.natDegree ≤ A.natDegree)
    (heq : E * A.reverse = reflect A.natDegree E * A) :
    ∃ G : F2[X],
      E = (A / gcd A A.reverse) * G ∧
      reflect (gcd A A.reverse).natDegree G = G ∧
      G ≠ 0 ∧
      G.natDegree ≤ (gcd A A.reverse).natDegree := by
  let H := gcd A A.reverse
  let h := H.natDegree
  let A0 := A / H
  have hHne : H ≠ 0 := by
    intro hH
    have hdvd : H ∣ A := gcd_dvd_left A A.reverse
    exact hA (by simpa [hH] using hdvd)
  have hHdvdA : H ∣ A := gcd_dvd_left A A.reverse
  have hHdvdAr : H ∣ A.reverse := gcd_dvd_right A A.reverse
  have hAsplit : A = H * A0 := by
    exact (EuclideanDomain.mul_div_cancel' hHne hHdvdA).symm
  have hA0ne : A0 ≠ 0 := by
    intro hA00
    apply hA
    rw [hAsplit, hA00, mul_zero]
  have hHle : h ≤ A.natDegree := by
    exact Polynomial.natDegree_le_of_dvd hHdvdA hA
  have hAdeg : A.natDegree = h + A0.natDegree := by
    rw [hAsplit, Polynomial.natDegree_mul hHne hA0ne]
  have hA0nat : A0.natDegree = A.natDegree - h := by omega
  have hHpal : H.reverse = H := gcd_reverse_palindromic hA hA0
  have hArevsplit : A.reverse = H * A0.reverse := by
    calc
      A.reverse = (H * A0).reverse := by rw [hAsplit]
      _ = H.reverse * A0.reverse := Polynomial.reverse_mul_of_domain H A0
      _ = H * A0.reverse := by rw [hHpal]
  have hArevne : A.reverse ≠ 0 := by
    simpa using hA
  have hA0revne : A0.reverse ≠ 0 := by
    intro h
    apply hA0ne
    exact Polynomial.reverse_eq_zero.mp h
  have hArdiv : A.reverse / H = A0.reverse := by
    have hd : H ∣ A.reverse := hHdvdAr
    have htmp := EuclideanDomain.mul_div_cancel' hHne hd
    have htmp' : H * (A.reverse / H) = H * A0.reverse :=
      htmp.trans hArevsplit
    exact mul_left_cancel₀ (a := H) hHne htmp'
  have hcop : IsCoprime A0 A0.reverse := by
    have hc := isCoprime_div_gcd_div_gcd (p := A) (q := A.reverse) hArevne
    simpa [A0, H, hArdiv] using hc
  have heq1 : E * A0.reverse = reflect A.natDegree E * A0 := by
    apply mul_right_cancel₀ hHne
    calc
      (E * A0.reverse) * H = E * (H * A0.reverse) := by ring
      _ = E * A.reverse := by rw [hArevsplit]
      _ = reflect A.natDegree E * A := heq
      _ = reflect A.natDegree E * (H * A0) := by rw [hAsplit]
      _ = (reflect A.natDegree E * A0) * H := by ring
  have hA0dvd : A0 ∣ E := by
    apply hcop.dvd_of_dvd_mul_right
    refine ⟨reflect A.natDegree E, ?_⟩
    rw [heq1, mul_comm]
  obtain ⟨G, hG⟩ := hA0dvd
  have hGne : G ≠ 0 := by
    intro hG0
    apply hE
    rw [hG, hG0, mul_zero]
  have hEnat : E.natDegree = A0.natDegree + G.natDegree := by
    rw [hG, Polynomial.natDegree_mul hA0ne hGne]
  have hGdeg : G.natDegree ≤ h := by
    rw [hA0nat] at hEnat
    omega
  have hrefl : reflect A.natDegree (A0 * G) = A0.reverse * reflect h G := by
    have htmp := Polynomial.reflect_mul A0 G (F := A.natDegree - h) (G := h)
      (by omega) hGdeg
    have hsum : (A.natDegree - h) + h = A.natDegree := Nat.sub_add_cancel hHle
    have hsubeq : A.natDegree - h = A0.natDegree := hA0nat.symm
    have hsum2 : A0.natDegree + h = A.natDegree := by
      rw [Nat.add_comm]
      exact hAdeg.symm
    simpa [hsum, hsum2, h, hsubeq, reflect_natDegree_eq_reverse] using htmp
  have heq3 : A0 * G * A0.reverse = A0 * reflect h G * A0.reverse := by
    calc
      A0 * G * A0.reverse = E * A0.reverse := by rw [hG]
      _ = reflect A.natDegree E * A0 := heq1
      _ = reflect A.natDegree (A0 * G) * A0 := by rw [hG]
      _ = (A0.reverse * reflect h G) * A0 := by rw [hrefl]
      _ = A0 * reflect h G * A0.reverse := by ring
  have hcancel := mul_right_cancel₀ hA0revne heq3
  have hG_eq : G = reflect h G := mul_left_cancel₀ (a := A0) hA0ne hcancel
  refine ⟨G, hG, ?_, hGne, hGdeg⟩
  exact hG_eq.symm

set_option maxHeartbeats 1000000 in
/-- **Complete kernel parameterization.**  Among polynomials of degree at most
`natDegree A`, the solutions of the reciprocal symmetry equation are exactly
the multiples `A0 * G` with `G` symmetric about `h / 2`. -/
theorem reciprocal_kernel_parameterization_iff
    {A E : F2[X]} (hA : A ≠ 0) (hA0 : A.coeff 0 = 1)
    (hEle : E.natDegree ≤ A.natDegree) :
    (E * A.reverse = reflect A.natDegree E * A) ↔
      ∃ G : F2[X],
        E = (A / gcd A A.reverse) * G ∧
        reflect (gcd A A.reverse).natDegree G = G ∧
        G.natDegree ≤ (gcd A A.reverse).natDegree := by
  constructor
  · intro heq
    by_cases hE : E = 0
    · refine ⟨0, ?_, ?_, ?_⟩
      · simp [hE]
      · simp
      · simp
    · obtain ⟨G, hG, hGsym, _hGne, hGdeg⟩ :=
        reciprocal_kernel_parameterization hA hA0 hE hEle heq
      exact ⟨G, hG, hGsym, hGdeg⟩
  · rintro ⟨G, hEG, hGsym, hGdeg⟩
    let H := gcd A A.reverse
    let h := H.natDegree
    let A0 := A / H
    have hHne : H ≠ 0 := by
      intro hH
      have hdvd : H ∣ A := gcd_dvd_left A A.reverse
      exact hA (by simpa [hH] using hdvd)
    have hHdvdA : H ∣ A := gcd_dvd_left A A.reverse
    have hAsplit : A = H * A0 := by
      exact (EuclideanDomain.mul_div_cancel' hHne hHdvdA).symm
    have hA0ne : A0 ≠ 0 := by
      intro hA00
      apply hA
      rw [hAsplit, hA00, mul_zero]
    have hHle : h ≤ A.natDegree :=
      Polynomial.natDegree_le_of_dvd hHdvdA hA
    have hAdeg : A.natDegree = h + A0.natDegree := by
      rw [hAsplit, Polynomial.natDegree_mul hHne hA0ne]
    have hA0nat : A0.natDegree = A.natDegree - h := by omega
    have hHpal : H.reverse = H := gcd_reverse_palindromic hA hA0
    have hArevsplit : A.reverse = H * A0.reverse := by
      calc
        A.reverse = (H * A0).reverse := by rw [hAsplit]
        _ = H.reverse * A0.reverse := Polynomial.reverse_mul_of_domain H A0
        _ = H * A0.reverse := by rw [hHpal]
    have hrefl : reflect A.natDegree (A0 * G) = A0.reverse * reflect h G := by
      have htmp := Polynomial.reflect_mul A0 G (F := A.natDegree - h) (G := h)
        (by omega) hGdeg
      have hsubeq : A.natDegree - h = A0.natDegree := hA0nat.symm
      have hsum2 : A0.natDegree + h = A.natDegree := by
        rw [Nat.add_comm]
        exact hAdeg.symm
      simpa [hsum2, h, hsubeq, reflect_natDegree_eq_reverse] using htmp
    have hEG' : E = A0 * G := by simpa [A0, H] using hEG
    rw [hEG', hrefl, hGsym, hArevsplit, hAsplit]
    ring

/-!
## Low-degree boundary recurrences

The following lemmas extract the first coefficients of a product `A0 * G`
when `G` has positive valuation.  They are the algebraic part of the mod-3
boundary-zero argument.
-/

lemma coeff_mul_eq_sum_range (f g : F2[X]) (n : ℕ) :
    (f * g).coeff n =
      ∑ k ∈ Finset.range (n + 1), f.coeff k * g.coeff (n - k) := by
  rw [Polynomial.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]

lemma sum_range_eq_prefix_of_zero {M : Type*} [AddCommMonoid M]
    {f : ℕ → M} {r N : ℕ} (hr : r ≤ N)
    (hzero : ∀ k, r ≤ k → k < N → f k = 0) :
    ∑ k ∈ Finset.range N, f k = ∑ k ∈ Finset.range r, f k := by
  have hsub : Finset.range r ⊆ Finset.range N := by
    intro k hk
    simp only [Finset.mem_range] at hk ⊢
    omega
  exact (Finset.sum_subset hsub (by
    intro k hkN hknot
    have hkr : r ≤ k := by
      have hnlt : ¬ k < r := by
        simpa using hknot
      omega
    exact hzero k hkr (by simpa using hkN))).symm

lemma coeff_mul_at_t_of_coeff_lt_zero {A0 G : F2[X]} {t : ℕ}
    (ht : 0 < t)
    (hGzero : ∀ j < t, G.coeff j = 0) :
    (A0 * G).coeff t = A0.coeff 0 * G.coeff t := by
  rw [coeff_mul_eq_sum_range]
  rw [sum_range_eq_prefix_of_zero (f := fun k => A0.coeff k * G.coeff (t - k))
    (r := 1) (N := t + 1) (by omega)]
  · simp
  · intro k hk1 hkN
    have hkt : t - k < t := by omega
    simp [hGzero (t - k) hkt]

lemma coeff_mul_at_t_add_one_of_coeff_lt_zero {A0 G : F2[X]} {t : ℕ}
    (ht : 0 < t)
    (hGzero : ∀ j < t, G.coeff j = 0) :
    (A0 * G).coeff (t + 1) =
      A0.coeff 0 * G.coeff (t + 1) + A0.coeff 1 * G.coeff t := by
  rw [coeff_mul_eq_sum_range]
  rw [sum_range_eq_prefix_of_zero
    (f := fun k => A0.coeff k * G.coeff (t + 1 - k))
    (r := 2) (N := t + 2) (by omega)]
  · simp [Finset.sum_range_succ, add_comm, add_left_comm, add_assoc]
  · intro k hk2 hkN
    have hkt : t + 1 - k < t := by omega
    simp [hGzero (t + 1 - k) hkt]

lemma coeff_mul_at_t_add_two_of_coeff_lt_zero {A0 G : F2[X]} {t : ℕ}
    (ht : 0 < t)
    (hGzero : ∀ j < t, G.coeff j = 0) :
    (A0 * G).coeff (t + 2) =
      A0.coeff 0 * G.coeff (t + 2) + A0.coeff 1 * G.coeff (t + 1)
        + A0.coeff 2 * G.coeff t := by
  rw [coeff_mul_eq_sum_range]
  rw [sum_range_eq_prefix_of_zero
    (f := fun k => A0.coeff k * G.coeff (t + 2 - k))
    (r := 3) (N := t + 3) (by omega)]
  · simp [Finset.sum_range_succ, add_comm, add_left_comm, add_assoc]
  · intro k hk3 hkN
    have hkt : t + 2 - k < t := by omega
    simp [hGzero (t + 2 - k) hkt]

lemma coeff_eq_coeff_sub_of_reflect_eq {G : F2[X]} {h i : ℕ}
    (hGsym : reflect h G = G) (hi : i ≤ h) :
    G.coeff i = G.coeff (h - i) := by
  have hcoeff := congrArg (fun f : F2[X] => f.coeff (h - i)) hGsym
  rw [Polynomial.coeff_reflect] at hcoeff
  have hr : revAt h (h - i) = i := by
    rw [Polynomial.revAt_le (by omega)]
    omega
  rw [hr] at hcoeff
  exact hcoeff

lemma natDegree_eq_sub_of_reflect_eq {G : F2[X]} {h t : ℕ}
    (hGsym : reflect h G = G) (hGdeg_le : G.natDegree ≤ h)
    (hGt : G.coeff t ≠ 0) (hGlower : ∀ j < t, G.coeff j = 0)
    (htle : t ≤ h) :
    G.natDegree = h - t := by
  have hGne : G ≠ 0 := by
    intro hG0
    apply hGt
    simp [hG0]
  have hupper : G.natDegree ≤ h - t := by
    apply Polynomial.natDegree_le_iff_coeff_eq_zero.mpr
    intro n hn
    by_cases hnh : n ≤ h
    · have hsym := coeff_eq_coeff_sub_of_reflect_eq hGsym hnh
      have hlow : h - n < t := by omega
      rw [hsym]
      exact hGlower (h - n) hlow
    · exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
  have hlow : h - t ≤ G.natDegree := by
    apply Polynomial.le_natDegree_of_ne_zero
    rw [← coeff_eq_coeff_sub_of_reflect_eq hGsym htle]
    exact hGt
  omega

lemma reverse_coeff_eq_shift_of_reflect_eq {G : F2[X]} {h t j : ℕ}
    (hGsym : reflect h G = G) (hGdeg : G.natDegree = h - t)
    (htle : t ≤ h) (ht : 0 < t) :
    G.reverse.coeff j = G.coeff (t + j) := by
  by_cases hj : j ≤ G.natDegree
  · rw [Polynomial.coeff_reverse, Polynomial.revAt_le hj, hGdeg]
    have hi : t + j ≤ h := by omega
    have hsym := coeff_eq_coeff_sub_of_reflect_eq hGsym hi
    rw [show h - (t + j) = h - t - j by omega] at hsym
    exact hsym.symm
  · have hdegj : G.natDegree < j := by omega
    rw [Polynomial.coeff_reverse, Polynomial.revAt_eq_self_of_lt hdegj]
    have hcoeff : G.coeff j = 0 :=
      Polynomial.coeff_eq_zero_of_natDegree_lt hdegj
    rw [hcoeff]
    have hgt : G.natDegree < t + j := by omega
    exact (Polynomial.coeff_eq_zero_of_natDegree_lt hgt).symm

lemma coeff_mul_at_top_one {A0 G : F2[X]} {D h t : ℕ}
    (hA0deg : A0.natDegree = D - h) (hGdeg : G.natDegree = h - t)
    (hGsym : reflect h G = G) (hA0ne : A0 ≠ 0) (hGne : G ≠ 0)
    (htle : t ≤ h) (hhD : h ≤ D) (htD : t + 2 ≤ D) (ht : 0 < t)
    (hGt : G.coeff t = 1) :
    (A0 * G).coeff (D - t - 1) =
      G.coeff (t + 1) + A0.reverse.coeff 1 * G.coeff t := by
  have hproddeg : (A0 * G).natDegree = D - t := by
    rw [Polynomial.natDegree_mul hA0ne hGne, hA0deg, hGdeg]
    omega
  have hrevcoeff : (A0 * G).reverse.coeff 1 = (A0 * G).coeff (D - t - 1) := by
    rw [Polynomial.coeff_reverse, hproddeg]
    congr 1
    rw [Polynomial.revAt_le (by omega)]
  rw [← hrevcoeff, Polynomial.reverse_mul_of_domain]
  rw [coeff_mul_eq_sum_range]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add]
  have hA0lead : A0.reverse.coeff 0 = 1 := by
    rw [Polynomial.coeff_zero_reverse]
    exact lead_coeff_F2_eq_one hA0ne
  have hGlead : G.reverse.coeff 0 = 1 := by
    rw [Polynomial.coeff_zero_reverse]
    exact lead_coeff_F2_eq_one hGne
  have hGrev1 : G.reverse.coeff 1 = G.coeff (t + 1) :=
    reverse_coeff_eq_shift_of_reflect_eq hGsym hGdeg htle ht (j := 1)
  rw [hA0lead, hGlead, hGrev1, hGt]
  simp

lemma coeff_mul_at_top_two {A0 G : F2[X]} {D h t : ℕ}
    (hA0deg : A0.natDegree = D - h) (hGdeg : G.natDegree = h - t)
    (hGsym : reflect h G = G) (hA0ne : A0 ≠ 0) (hGne : G ≠ 0)
    (htle : t ≤ h) (hhD : h ≤ D) (htD : t + 2 ≤ D) (ht : 0 < t)
    (hGt : G.coeff t = 1) :
    (A0 * G).coeff (D - t - 2) =
      G.coeff (t + 2) + A0.reverse.coeff 1 * G.coeff (t + 1)
        + A0.reverse.coeff 2 * G.coeff t := by
  have hproddeg : (A0 * G).natDegree = D - t := by
    rw [Polynomial.natDegree_mul hA0ne hGne, hA0deg, hGdeg]
    omega
  have hrevcoeff : (A0 * G).reverse.coeff 2 = (A0 * G).coeff (D - t - 2) := by
    rw [Polynomial.coeff_reverse, hproddeg]
    congr 1
    rw [Polynomial.revAt_le (by omega)]
  rw [← hrevcoeff, Polynomial.reverse_mul_of_domain]
  rw [coeff_mul_eq_sum_range]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add]
  have hA0lead : A0.reverse.coeff 0 = 1 := by
    rw [Polynomial.coeff_zero_reverse]
    exact lead_coeff_F2_eq_one hA0ne
  have hGlead : G.reverse.coeff 0 = 1 := by
    rw [Polynomial.coeff_zero_reverse]
    exact lead_coeff_F2_eq_one hGne
  have hGrev1 : G.reverse.coeff 1 = G.coeff (t + 1) :=
    reverse_coeff_eq_shift_of_reflect_eq hGsym hGdeg htle ht (j := 1)
  have hGrev2 : G.reverse.coeff 2 = G.coeff (t + 2) :=
    reverse_coeff_eq_shift_of_reflect_eq hGsym hGdeg htle ht (j := 2)
  rw [hA0lead, hGlead, hGrev1, hGrev2, hGt]
  simp

set_option maxHeartbeats 600000 in
/-- The two sets of coefficient recurrences forced by the mod-3 boundary
zeros.  The first conjunction is the case `2*t+3 == 1 (mod 3)`, the second
the case `2*t+3 == 2 (mod 3)`. -/
theorem mod3_boundary_recurrences
    {A0 G : F2[X]} {D h t : ℕ}
    (hA0deg : A0.natDegree = D - h) (hGdeg : G.natDegree = h - t)
    (hGsym : reflect h G = G) (hA0ne : A0 ≠ 0) (hGne : G ≠ 0)
    (htle : t ≤ h) (hhD : h ≤ D) (htD : t + 2 ≤ D) (ht : 0 < t)
    (hGt : G.coeff t = 1) (hGlower : ∀ j < t, G.coeff j = 0)
    (hA00 : A0.coeff 0 = 1) :
    (((A0 * G).coeff (t + 1) = 0 ∧
        (A0 * G).coeff (D - t - 2) = 0) →
      (G.coeff (t + 1) + A0.coeff 1 = 0 ∧
        G.coeff (t + 2) + A0.reverse.coeff 1 * G.coeff (t + 1)
          + A0.reverse.coeff 2 = 0)) ∧
    (((A0 * G).coeff (t + 2) = 0 ∧
        (A0 * G).coeff (D - t - 1) = 0) →
      (G.coeff (t + 1) + A0.reverse.coeff 1 = 0 ∧
        G.coeff (t + 2) + A0.coeff 1 * G.coeff (t + 1)
          + A0.coeff 2 = 0)) := by
  constructor
  · rintro ⟨hzlow, hztop⟩
    constructor
    · have h := coeff_mul_at_t_add_one_of_coeff_lt_zero (A0 := A0) (G := G)
        (t := t) ht hGlower
      rw [h, hA00, hGt] at hzlow
      simpa using hzlow
    · have h := coeff_mul_at_top_two (A0 := A0) (G := G) (D := D) (h := h) (t := t)
        hA0deg hGdeg hGsym hA0ne hGne htle hhD htD ht hGt
      rw [h, hGt] at hztop
      simpa [add_assoc] using hztop
  · rintro ⟨hzlow, hztop⟩
    constructor
    · have h := coeff_mul_at_top_one (A0 := A0) (G := G) (D := D) (h := h) (t := t)
        hA0deg hGdeg hGsym hA0ne hGne htle hhD htD ht hGt
      rw [h, hGt] at hztop
      simpa using hztop
    · have h := coeff_mul_at_t_add_two_of_coeff_lt_zero (A0 := A0) (G := G)
        (t := t) ht hGlower
      rw [h, hA00, hGt] at hzlow
      simpa [add_assoc] using hzlow

/-!
## Prime-polynomial support and the mod-3 forced zeros
-/

lemma primePoly_coeff_eq_one_iff {m n : ℕ} :
    (primePoly m).coeff n = 1 ↔ 2 * n + 3 ∈ primeSet m := by
  rw [primePoly, polyOf_coeff]
  have hodd : Odd (2 * n + 3) := ⟨n + 1, by omega⟩
  have hthree : 3 ≤ 2 * n + 3 := by omega
  have hsub : (2 * n + 3 - 3) / 2 = n := by omega
  have hmem : n ∈ shiftedExponents m ↔ 2 * n + 3 ∈ primeSet m := by
    simpa [hsub] using
      halfShift_mem_shiftedExponents_iff (m := m) hodd hthree
  by_cases h : n ∈ shiftedExponents m
  · simp [h, hmem.mp h]
  · have hnot : 2 * n + 3 ∉ primeSet m := by
      intro hq
      exact h (hmem.mpr hq)
    simp [h, hnot]

lemma prime_of_primePoly_coeff_one {m n : ℕ}
    (h : (primePoly m).coeff n = 1) : Nat.Prime (2 * n + 3) :=
  mem_primeSet_prime ((primePoly_coeff_eq_one_iff).mp h)

lemma primePoly_coeff_eq_zero_of_mod3 {m n : ℕ}
    (hn : 3 < 2 * n + 3) (hmod : (2 * n + 3) % 3 = 0) :
    (primePoly m).coeff n = 0 := by
  by_contra hne
  have hcoeff : (primePoly m).coeff n = 1 := F2_eq_one_of_ne_zero hne
  have hp : Nat.Prime (2 * n + 3) :=
    prime_of_primePoly_coeff_one hcoeff
  have hdvd : 3 ∣ 2 * n + 3 := Nat.dvd_of_mod_eq_zero hmod
  have heq : 3 = 2 * n + 3 :=
    (Nat.dvd_prime_two_le hp (by norm_num)).mp hdvd
  omega

lemma mod3_add_two_of_eq_one (q : ℕ) (h : q % 3 = 1) : (q + 2) % 3 = 0 := by
  omega

lemma mod3_add_four_of_eq_two (q : ℕ) (h : q % 3 = 2) : (q + 4) % 3 = 0 := by
  omega

lemma mod3_sub_four_of_eq_one {q : ℕ} (h : q % 3 = 1) (hq : 4 ≤ q) :
    (q - 4) % 3 = 0 := by
  omega

lemma mod3_sub_two_of_eq_two {q : ℕ} (h : q % 3 = 2) (hq : 2 ≤ q) :
    (q - 2) % 3 = 0 := by
  omega

set_option maxHeartbeats 400000 in
/-- The mod-3 boundary zeros for the prime polynomial.  When
`2*t+3` and `2*(D-t)+3` have the same nonzero residue modulo 3, the first
composite shifted exponent is forced on each side. -/
theorem primePoly_mod3_boundary_zeros {m D t : ℕ}
    (hD : D = (primePoly m).natDegree) (ht : 0 < t) (htD : t + 3 ≤ D) :
    (((2 * t + 3) % 3 = 1 ∧ (2 * (D - t) + 3) % 3 = 1) →
      (primePoly m).coeff (t + 1) = 0 ∧
        (primePoly m).coeff (D - t - 2) = 0) ∧
    (((2 * t + 3) % 3 = 2 ∧ (2 * (D - t) + 3) % 3 = 2) →
      (primePoly m).coeff (t + 2) = 0 ∧
        (primePoly m).coeff (D - t - 1) = 0) := by
  constructor
  · rintro ⟨hq, hQ⟩
    have hq4 : 4 ≤ 2 * (D - t) + 3 := by omega
    constructor
    · apply primePoly_coeff_eq_zero_of_mod3 (m := m)
      · have hgt : 3 < 2 * (t + 1) + 3 := by omega
        exact hgt
      · have heq : 2 * (t + 1) + 3 = (2 * t + 3) + 2 := by omega
        rw [heq]
        exact mod3_add_two_of_eq_one (2 * t + 3) hq
    · apply primePoly_coeff_eq_zero_of_mod3 (m := m)
      · have hgt : 3 < 2 * (D - t - 2) + 3 := by
          clear hq hQ hD
          omega
        exact hgt
      · have heq : 2 * (D - t - 2) + 3 = (2 * (D - t) + 3) - 4 := by
          clear hq hQ hD
          omega
        rw [heq]
        exact mod3_sub_four_of_eq_one hQ hq4
  · rintro ⟨hq, hQ⟩
    have hQ2 : 2 ≤ 2 * (D - t) + 3 := by omega
    constructor
    · apply primePoly_coeff_eq_zero_of_mod3 (m := m)
      · have hgt : 3 < 2 * (t + 2) + 3 := by omega
        exact hgt
      · have heq : 2 * (t + 2) + 3 = (2 * t + 3) + 4 := by omega
        rw [heq]
        exact mod3_add_four_of_eq_two (2 * t + 3) hq
    · apply primePoly_coeff_eq_zero_of_mod3 (m := m)
      · have hgt : 3 < 2 * (D - t - 1) + 3 := by
          clear hq hQ hD
          omega
        exact hgt
      · have heq : 2 * (D - t - 1) + 3 = (2 * (D - t) + 3) - 2 := by
          clear hq hQ hD
          omega
        rw [heq]
        exact mod3_sub_two_of_eq_two hQ hQ2

end Conjectures.TriangleLogSaving
