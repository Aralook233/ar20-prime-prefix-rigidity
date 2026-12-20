import Ar20Bridge
import Ar20Kernel

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

/--
`Mod3Hits A` says that every nontrivial reciprocal-kernel multiplier `G`
(apart from the trivial multiplier `H = gcd(A, A.reverse)`) produces a
nonzero coefficient at a positive exponent divisible by three in
`(A / H) * G`.
-/
def Mod3Hits (A : F2[X]) : Prop :=
  let H := gcd A A.reverse
  let A0 := A / H
  ∀ G : F2[X],
    reflect H.natDegree G = G →
    G.natDegree ≤ H.natDegree →
    G ≠ 0 →
    G ≠ H →
    ∃ e : ℕ, 0 < e ∧ 3 ∣ e ∧ (A0 * G).coeff e = 1

/-- For `natDegree B ≤ D`, reflection at `D` is a power of `X` times
the ordinary reversal of `B`. -/
theorem reflect_eq_X_pow_sub_mul_reverse
    {B : F2[X]} {D : ℕ} (hBD : B.natDegree ≤ D) :
    reflect D B = X ^ (D - B.natDegree) * B.reverse := by
  ext i
  rw [Polynomial.coeff_reflect, Polynomial.coeff_X_pow_mul']
  by_cases hi : i ≤ D
  · rw [Polynomial.revAt_le hi]
    by_cases hle : D - B.natDegree ≤ i
    · rw [if_pos hle]
      have hi' : i - (D - B.natDegree) ≤ B.natDegree := by omega
      rw [Polynomial.coeff_reverse, Polynomial.revAt_le hi']
      congr 1
      omega
    · rw [if_neg hle]
      exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
  · have hilt : D < i := by omega
    rw [Polynomial.revAt_eq_self_of_lt hilt]
    have hcoeff0 : B.coeff i = 0 :=
      Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
    rw [hcoeff0]
    by_cases hle : D - B.natDegree ≤ i
    · rw [if_pos hle]
      have hgt : B.natDegree < i - (D - B.natDegree) := by omega
      have hrev0 : B.reverse.coeff (i - (D - B.natDegree)) = 0 := by
        rw [Polynomial.coeff_reverse]
        by_cases hle' : i - (D - B.natDegree) ≤ B.natDegree
        · omega
        · rw [Polynomial.revAt_eq_self_of_lt (by omega)]
          exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
      rw [hrev0]
    · rw [if_neg hle]

/-- The bridge symmetry equation, when both nonzero polynomials have the
same ambient degree bound, is the reciprocal-kernel equation used in
`Ar20Kernel`. -/
theorem kernel_eq_of_bridge
    {A B : F2[X]}
    (hBD : B.natDegree ≤ A.natDegree)
    (hsym : B * X ^ B.natDegree * A.reverse =
      X ^ A.natDegree * B.reverse * A) :
    B * A.reverse = reflect A.natDegree B * A := by
  let b := B.natDegree
  let D := A.natDegree
  have hbref : reflect D B = X ^ (D - b) * B.reverse :=
    reflect_eq_X_pow_sub_mul_reverse hBD
  have hDX : X ^ b * reflect D B = X ^ D * B.reverse := by
    rw [hbref]
    rw [← mul_assoc, ← pow_add, Nat.add_sub_of_le hBD]
  have hcancel : X ^ b * (B * A.reverse) = X ^ b * (reflect D B * A) := by
    calc
      X ^ b * (B * A.reverse) = B * X ^ b * A.reverse := by ring
      _ = X ^ D * B.reverse * A := hsym
      _ = (X ^ b * reflect D B) * A := by rw [hDX]
      _ = X ^ b * (reflect D B * A) := by ring
  exact mul_left_cancel₀ (pow_ne_zero b Polynomial.X_ne_zero) hcancel

/-- The coefficient at every positive multiple of three vanishes in the
prime-support polynomial. -/
theorem primePoly_coeff_eq_zero_of_three_dvd
    {m e : ℕ} (he : 0 < e) (h3 : 3 ∣ e) :
    (primePoly m).coeff e = 0 := by
  rw [primePoly, polyOf_coeff]
  refine if_neg ?_
  intro hmem
  simp only [shiftedExponents, Finset.mem_image] at hmem
  rcases hmem with ⟨p, hpS, hpe⟩
  have hpodd := mem_primeSet_odd hpS
  have hp3 := mem_primeSet_ge_three hpS
  have hpPrime := mem_primeSet_prime hpS
  rcases hpodd with ⟨t, rfl⟩
  have ht : e = t - 1 := by omega
  have hp : 2 * t + 1 = 2 * e + 3 := by omega
  have h3p : 3 ∣ 2 * t + 1 := by
    rw [hp]
    exact dvd_add (dvd_mul_of_dvd_right h3 2) (by norm_num : (3 : ℕ) ∣ 3)
  have hp_eq_three : 2 * t + 1 = 3 :=
    (hpPrime.dvd_iff_eq (by norm_num : (3 : ℕ) ≠ 1)).mp h3p
  omega

/-- If every nontrivial kernel multiplier has a nonzero coefficient at a
positive multiple of three, then a kernel polynomial whose coefficient
support is contained in `support A` can only be zero or `A`. -/
theorem support_trivial_of_mod3Hits
    {A E : F2[X]} (hA : A ≠ 0) (hA0 : A.coeff 0 = 1)
    (hA3 : ∀ e : ℕ, 0 < e → 3 ∣ e → A.coeff e = 0)
    (hmod : Mod3Hits A)
    (hEdeg : E.natDegree ≤ A.natDegree)
    (hker : E * A.reverse = reflect A.natDegree E * A)
    (hsub : ∀ e : ℕ, E.coeff e = 1 → A.coeff e = 1) :
    E = 0 ∨ E = A := by
  by_cases hE0 : E = 0
  · exact Or.inl hE0
  · right
    let H := gcd A A.reverse
    let A0 := A / H
    have hHne : H ≠ 0 := by
      intro hH
      have hdvd : H ∣ A := gcd_dvd_left A A.reverse
      exact hA (by simpa [H, hH] using hdvd)
    obtain ⟨G, hEG, hGsym, hGne, hGdeg⟩ :=
      reciprocal_kernel_parameterization hA hA0 hE0 hEdeg hker
    by_cases hGH : G = H
    · rw [hEG, hGH]
      simpa [A0, H, mul_comm] using
        (EuclideanDomain.mul_div_cancel' hHne (gcd_dvd_left A A.reverse))
    · obtain ⟨e, hepos, he3, hcoeff1⟩ :=
        hmod G (by simpa [H] using hGsym) (by simpa [H] using hGdeg)
          hGne hGH
      have hEcoeff1 : E.coeff e = 1 := by
        rw [hEG]
        simpa [A0, H] using hcoeff1
      have hA1 : A.coeff e = 1 := hsub e hEcoeff1
      rw [hA3 e hepos he3] at hA1
      exfalso
      exact zero_ne_one hA1

/-- Conditional mod-3 form of AR20 for the actual initial prime prefix. -/
theorem crossing_even_of_mod3Hits
    {m : ℕ} (hm : 9 ≤ m) (hmod : Mod3Hits (primePoly m))
    (V : Finset ℕ) (hV : V ⊆ primeSet m)
    (hcross : ∀ k : ℕ, 0 < k →
      Even (((primeSet m).filter
        (fun p => p + k ∈ primeSet m ∧ ¬ (p ∈ V ↔ p + k ∈ V))).card)) :
    V = ∅ ∨ V = primeSet m := by
  by_cases hVempty : V = ∅
  · exact Or.inl hVempty
  · right
    let E := subsetPoly m V
    have hVne : V.Nonempty := Finset.nonempty_iff_ne_empty.mpr hVempty
    have hWne : (V.image (fun p => (p - 3) / 2)).Nonempty := by
      rcases hVne with ⟨v, hv⟩
      exact ⟨(v - 3) / 2, Finset.mem_image.mpr ⟨v, hv, rfl⟩⟩
    have hEne : E ≠ 0 := by
      simpa [E, subsetPoly] using polyOf_ne_zero_of_nonempty hWne
    have hAne : primePoly m ≠ 0 := by
      apply polyOf_ne_zero_of_nonempty
      rcases primeSet_nonempty_of_pos (m := m) (by omega) with ⟨p, hp⟩
      exact ⟨(p - 3) / 2, Finset.mem_image.mpr ⟨p, hp, rfl⟩⟩
    have hA0coeff : (primePoly m).coeff 0 = 1 := by
      rw [primePoly, polyOf_coeff]
      have hmem : 0 ∈ shiftedExponents m := by
        have h3 : 3 ∈ primeSet m := by
          simp only [primeSet, Finset.mem_image, Finset.mem_Ico]
          refine ⟨1, ⟨by norm_num, by omega⟩, ?_⟩
          exact Nat.nth_prime_one_eq_three
        exact Finset.mem_image.mpr ⟨3, h3, by norm_num⟩
      simp [hmem]
    have hsym := bridge_of_crossing_even hm hV hcross
    have hEdeg : E.natDegree ≤ (primePoly m).natDegree := by
      rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
      intro n hn
      by_contra hne
      have hcoeff1 : E.coeff n = 1 := F2_eq_one_of_ne_zero hne
      have hEc : (polyOf (V.image (fun p => (p - 3) / 2))).coeff n = 1 := by
        simpa [E, subsetPoly] using hcoeff1
      rw [polyOf_coeff] at hEc
      have hmem : n ∈ V.image (fun p => (p - 3) / 2) := by
        by_contra hnot
        simp [hnot] at hEc
      have hmemS : n ∈ shiftedExponents m := by
        rcases Finset.mem_image.mp hmem with ⟨p, hpV, hpn⟩
        subst hpn
        exact Finset.mem_image.mpr ⟨p, hV hpV, rfl⟩
      have hcoeffA : (primePoly m).coeff n = 1 := by
        rw [primePoly, polyOf_coeff]
        simp [hmemS]
      have hzero : (primePoly m).coeff n = 0 :=
        Polynomial.coeff_eq_zero_of_natDegree_lt hn
      rw [hzero] at hcoeffA
      exact zero_ne_one hcoeffA
    have hker := kernel_eq_of_bridge hEdeg hsym
    have hsub : ∀ e : ℕ, E.coeff e = 1 → (primePoly m).coeff e = 1 := by
      intro e he
      have hEe : (polyOf (V.image (fun p => (p - 3) / 2))).coeff e = 1 := by
        simpa [E, subsetPoly] using he
      rw [polyOf_coeff] at hEe
      have hmem : e ∈ V.image (fun p => (p - 3) / 2) := by
        by_contra hnot
        simp [hnot] at hEe
      have hmemS : e ∈ shiftedExponents m := by
        rcases Finset.mem_image.mp hmem with ⟨p, hpV, hpe⟩
        subst hpe
        exact Finset.mem_image.mpr ⟨p, hV hpV, rfl⟩
      rw [primePoly, polyOf_coeff]
      simp [hmemS]
    have htriv := support_trivial_of_mod3Hits hAne hA0coeff
      (fun e he he3 => primePoly_coeff_eq_zero_of_three_dvd he he3)
      hmod hEdeg hker hsub
    rcases htriv with hE0 | hEA
    · exact (hEne hE0).elim
    · have hEA' : E = primePoly m := hEA
      apply Finset.Subset.antisymm hV
      intro p hp
      have hpodd : Odd p := mem_primeSet_odd hp
      have hp3 : 3 ≤ p := mem_primeSet_ge_three hp
      have hleft : (p - 3) / 2 ∈ shiftedExponents m ↔ p ∈ primeSet m :=
        halfShift_mem_shiftedExponents_iff hpodd hp3
      have hright : (p - 3) / 2 ∈ V.image (fun p => (p - 3) / 2) ↔ p ∈ V :=
        halfShift_mem_image_iff hV hpodd hp3
      have hco := congrArg (fun f : F2[X] => f.coeff ((p - 3) / 2)) (by simpa [E] using hEA')
      simp only [subsetPoly, primePoly, polyOf_coeff] at hco
      simp only [hright, hleft, hp, ite_true] at hco
      by_contra hpV
      simp [hpV] at hco

end Conjectures.TriangleLogSaving
