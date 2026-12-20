import Mathlib

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

abbrev F2 := ZMod 2

noncomputable def primeSet (m : ℕ) : Finset ℕ :=
  (Finset.Ico 1 m).image (Nat.nth Nat.Prime)

noncomputable def shiftedExponents (m : ℕ) : Finset ℕ :=
  (primeSet m).image (fun p => (p - 3) / 2)

noncomputable def polyOf (s : Finset ℕ) : F2[X] :=
  s.sum (fun n => X ^ n)

noncomputable def primePoly (m : ℕ) : F2[X] :=
  polyOf (shiftedExponents m)

noncomputable def subsetPoly (_m : ℕ) (V : Finset ℕ) : F2[X] :=
  polyOf (V.image (fun p => (p - 3) / 2))

def IsPalindromic (f : F2[X]) : Prop :=
  f.reverse = f

theorem F2_eq_one_of_ne_zero {x : F2} (h : x ≠ 0) : x = 1 := by
  have hx : x = 0 ∨ x = 1 := by
    fin_cases x
    · exact Or.inl rfl
    · exact Or.inr rfl
  rcases hx with h0 | h1
  · exact (h h0).elim
  · exact h1

theorem lead_coeff_F2_eq_one {f : F2[X]} (hf : f ≠ 0) : f.leadingCoeff = 1 :=
  F2_eq_one_of_ne_zero (Polynomial.leadingCoeff_ne_zero.mpr hf)

theorem coeff_zero_ne_zero_of_isCoprime_X {f : F2[X]} (h : IsCoprime f X) :
    f.coeff 0 ≠ 0 := by
  intro hf
  have hX : X ∣ f := Polynomial.X_dvd_iff.mpr hf
  rcases h with ⟨a, b, hab⟩
  have hdvd : X ∣ a * f + b * X := by
    exact dvd_add (hX.mul_left a) (dvd_mul_left X b)
  rw [hab] at hdvd
  obtain ⟨q, hq⟩ := hdvd
  have hqne : q ≠ 0 := by
    intro hq0
    rw [hq0, mul_zero] at hq
    exact zero_ne_one hq.symm
  have hdeg := congrArg Polynomial.natDegree hq
  simp [Polynomial.natDegree_mul Polynomial.X_ne_zero hqne] at hdeg
  omega

theorem isCoprime_X_of_coeff_zero_ne_zero {f : F2[X]} (h : f.coeff 0 ≠ 0) :
    IsCoprime f X := by
  have hf0 : f.coeff 0 = 1 := F2_eq_one_of_ne_zero h
  let T : F2[X] := f.divX * X
  have hT : T = f.divX * X := rfl
  have hdiv0 : T + Polynomial.C (f.coeff 0) = f := by
    simpa [T] using Polynomial.divX_mul_X_add f
  have hdiv' : T + 1 = f := by
    simpa [hf0, Polynomial.C_1] using hdiv0
  refine ⟨1, f.divX, ?_⟩
  change 1 * f + T = 1
  rw [one_mul, ← hdiv']
  calc
    (T + 1) + T = 1 + (T + T) := by abel
    _ = 1 := by rw [CharTwo.add_self_eq_zero, add_zero]

theorem core_palindromic_decomposition
    (A B1 g C D : F2[X]) (r : ℕ)
    (hA0 : A.coeff 0 = 1) (hB10 : B1.coeff 0 ≠ 0)
    (hA : A ≠ 0) (hB1 : B1 ≠ 0)
    (hAsplit : A = g * C) (hBsplit : B1 = g * D)
    (hcop : IsCoprime C D)
    (hgsym : X ^ (2 * r + B1.natDegree) * B1 * A.reverse =
             X ^ A.natDegree * B1.reverse * A) :
    C.reverse = C ∧ D.reverse = D ∧
      C.natDegree = D.natDegree + 2 * r ∧
      A.natDegree = B1.natDegree + 2 * r := by
  have hCne : C ≠ 0 := by
    intro hC
    apply hA
    rw [hAsplit, hC, mul_zero]
  have hDne : D ≠ 0 := by
    intro hD
    apply hB1
    rw [hBsplit, hD, mul_zero]
  have hgne : g ≠ 0 := by
    intro hg
    apply hA
    rw [hAsplit, hg, zero_mul]
  have hD0 : D.coeff 0 ≠ 0 := by
    intro hD0
    apply hB10
    rw [hBsplit]
    simp [hD0]
  have hC0 : C.coeff 0 ≠ 0 := by
    intro hC0
    have h := hA0
    rw [hAsplit] at h
    simp [hC0] at h
  have hgrev : g.reverse ≠ 0 := by
    intro h
    rw [Polynomial.reverse_eq_zero] at h
    exact hgne h
  have hgdeg : A.natDegree = g.natDegree + C.natDegree := by
    rw [hAsplit, Polynomial.natDegree_mul hgne hCne]
  have hBdeg1 : B1.natDegree = g.natDegree + D.natDegree := by
    rw [hBsplit, Polynomial.natDegree_mul hgne hDne]
  have hEq1 :
      X ^ (2 * r + B1.natDegree) * (g * D) * (g.reverse * C.reverse) =
        X ^ A.natDegree * (g.reverse * D.reverse) * (g * C) := by
    simpa [hAsplit, hBsplit, Polynomial.reverse_mul_of_domain] using hgsym
  have hfac :
      (X ^ g.natDegree * (g * g.reverse)) *
          (X ^ (D.natDegree + 2 * r) * D * C.reverse) =
        (X ^ g.natDegree * (g * g.reverse)) *
          (X ^ C.natDegree * D.reverse * C) := by
    rw [hBdeg1, hgdeg] at hEq1
    simpa [pow_add, mul_comm, mul_left_comm, mul_assoc] using hEq1
  have hKne : X ^ g.natDegree * (g * g.reverse) ≠ 0 := by
    exact mul_ne_zero (pow_ne_zero _ Polynomial.X_ne_zero) (mul_ne_zero hgne hgrev)
  have hcancel0 :
      X ^ (D.natDegree + 2 * r) * D * C.reverse =
        X ^ C.natDegree * D.reverse * C :=
    mul_left_cancel₀ hKne hfac
  have hcopDX : IsCoprime D X := isCoprime_X_of_coeff_zero_ne_zero hD0
  have hcopDXpow : IsCoprime D (X ^ C.natDegree) := hcopDX.pow_right
  have hDdvdRev : D ∣ D.reverse := by
    have hdvd : D ∣ X ^ C.natDegree * D.reverse * C := by
      refine ⟨X ^ (D.natDegree + 2 * r) * C.reverse, ?_⟩
      rw [← hcancel0]
      ring
    have hdvd' : D ∣ X ^ C.natDegree * (D.reverse * C) := by
      simpa [mul_assoc] using hdvd
    have hdvd2 : D ∣ D.reverse * C := hcopDXpow.dvd_of_dvd_mul_left hdvd'
    exact hcop.symm.dvd_of_dvd_mul_right hdvd2
  obtain ⟨h, hh⟩ := hDdvdRev
  have hhne : h ≠ 0 := by
    intro hh0
    apply hDne
    have hr : D.reverse = 0 := by simpa [hh, hh0] using hh
    exact (Polynomial.reverse_eq_zero.mp hr)
  have hDrevNe : D.reverse ≠ 0 := by
    simpa using hDne
  have hDtr : D.natTrailingDegree = 0 :=
    Polynomial.natTrailingDegree_eq_zero.mpr (Or.inr hD0)
  have hDrevDeg : D.reverse.natDegree = D.natDegree := by
    rw [Polynomial.reverse_natDegree, hDtr, Nat.sub_zero]
  have hhdeg : D.natDegree = D.natDegree + h.natDegree := by
    have h1 : D.reverse.natDegree = D.natDegree + h.natDegree := by
      rw [hh, Polynomial.natDegree_mul hDne hhne]
    omega
  have hhdeg0 : h.natDegree = 0 := by omega
  obtain ⟨c, hc⟩ := Polynomial.natDegree_eq_zero.mp hhdeg0
  have hcval : c = 1 := by
    have hco := congrArg (fun p : F2[X] => p.coeff 0) hh
    rw [← hc] at hco
    have hleft : D.reverse.coeff 0 = 1 := by
      rw [Polynomial.coeff_zero_reverse]
      exact lead_coeff_F2_eq_one hDne
    have hright : (D * Polynomial.C c).coeff 0 = D.coeff 0 * c := by
      simp
    rw [hleft, hright] at hco
    have hco2 : (1 : F2) = D.coeff 0 * c := by
      exact hco
    have hDco1 : D.coeff 0 = 1 := F2_eq_one_of_ne_zero hD0
    rw [hDco1, one_mul] at hco2
    exact hco2.symm
  have hh1 : h = 1 := by
    rw [← hc, hcval]
    simp
  have hDpal : D.reverse = D := by
    rw [hh, hh1, mul_one]
  have hcancel1 :
      X ^ (D.natDegree + 2 * r) * D * C.reverse =
        X ^ C.natDegree * D * C := by
    simpa [hDpal] using hcancel0
  have hcancel2 :
      X ^ (D.natDegree + 2 * r) * C.reverse = X ^ C.natDegree * C := by
    apply mul_left_cancel₀ hDne
    simpa [mul_comm, mul_left_comm, mul_assoc] using hcancel1
  have hCtr : C.natTrailingDegree = 0 :=
    Polynomial.natTrailingDegree_eq_zero.mpr (Or.inr hC0)
  have hCrevDeg : C.reverse.natDegree = C.natDegree := by
    rw [Polynomial.reverse_natDegree, hCtr, Nat.sub_zero]
  have hCrevNe : C.reverse ≠ 0 := by
    simpa using hCne
  have hdegEq : (D.natDegree + 2 * r) + C.natDegree = C.natDegree + C.natDegree := by
    have h1 := congrArg Polynomial.natDegree hcancel2
    simpa [Polynomial.natDegree_mul, hCrevDeg, hCne, hCrevNe,
      pow_ne_zero, Polynomial.X_ne_zero] using h1
  have hcdeg : C.natDegree = D.natDegree + 2 * r := by omega
  have hCpal : C.reverse = C := by
    apply mul_left_cancel₀ (pow_ne_zero C.natDegree Polynomial.X_ne_zero)
    have h' : X ^ C.natDegree * C.reverse = X ^ C.natDegree * C := by
      simpa [hcdeg] using hcancel2
    exact h'
  have hABdeg : A.natDegree = B1.natDegree + 2 * r := by
    omega
  exact ⟨hCpal, hDpal, hcdeg, hABdeg⟩

set_option maxHeartbeats 2000000 in
theorem exists_palindromic_reduction
    {A B : F2[X]} (hA0 : A.coeff 0 = 1) (hA : A ≠ 0) (hB : B ≠ 0)
    (hsym : B * X ^ B.natDegree * A.reverse =
             X ^ A.natDegree * B.reverse * A) :
    ∃ (r : ℕ) (B1 g C D : F2[X]),
      B = X ^ r * B1 ∧ B1.coeff 0 ≠ 0 ∧
      A = g * C ∧ B1 = g * D ∧ IsCoprime C D ∧
      C.reverse = C ∧ D.reverse = D ∧
      C.natDegree = D.natDegree + 2 * r ∧
      B.natDegree + r = A.natDegree := by
  let r := B.natTrailingDegree
  have hdvd : X ^ r ∣ B := by
    rw [Polynomial.X_pow_dvd_iff]
    intro d hd
    exact Polynomial.coeff_eq_zero_of_lt_natTrailingDegree hd
  obtain ⟨B1, hB1eq⟩ := hdvd
  have hB1ne : B1 ≠ 0 := by
    intro hB10
    apply hB
    rw [hB1eq, hB10, mul_zero]
  have hB1_0 : B1.coeff 0 ≠ 0 := by
    have hco : B.coeff r = B1.coeff 0 := by
      rw [hB1eq]
      simpa using (Polynomial.coeff_X_pow_mul B1 r 0)
    rw [← hco]
    exact Polynomial.coeff_natTrailingDegree_ne_zero.mpr hB
  let g := gcd A B1
  let C := A / g
  let D := B1 / g
  have hgne : g ≠ 0 := by
    intro hg0
    have hdiv := gcd_dvd_left A B1
    change g ∣ A at hdiv
    exact hA (by simpa [hg0] using hdiv)
  have hAsplit : A = g * C := by
    exact (EuclideanDomain.mul_div_cancel' hgne (gcd_dvd_left A B1)).symm
  have hBsplit : B1 = g * D := by
    exact (EuclideanDomain.mul_div_cancel' hgne (gcd_dvd_right A B1)).symm
  have hcop : IsCoprime C D :=
    isCoprime_div_gcd_div_gcd (p := A) (q := B1) hB1ne
  have hBdeg : B.natDegree = r + B1.natDegree := by
    rw [hB1eq, Polynomial.natDegree_mul (pow_ne_zero r Polynomial.X_ne_zero) hB1ne,
      Polynomial.natDegree_X_pow]
  have hsym1 :
      X ^ (2 * r + B1.natDegree) * B1 * A.reverse =
        X ^ A.natDegree * B1.reverse * A := by
    have hrevB : B.reverse = B1.reverse := by
      rw [hB1eq, Polynomial.reverse_X_pow_mul]
    rw [hBdeg, hrevB, hB1eq] at hsym
    calc
      X ^ (2 * r + B1.natDegree) * B1 * A.reverse
          = X ^ r * B1 * X ^ (r + B1.natDegree) * A.reverse := by
            rw [show 2 * r + B1.natDegree = r + (r + B1.natDegree) by omega, pow_add]
            ring
      _ = X ^ A.natDegree * B1.reverse * A := hsym
  have hcore := core_palindromic_decomposition A B1 g C D r
    hA0 hB1_0 hA hB1ne hAsplit hBsplit hcop hsym1
  refine ⟨r, B1, g, C, D, hB1eq, hB1_0, hAsplit, hBsplit, hcop, hcore.1, hcore.2.1, hcore.2.2.1, ?_⟩
  rw [hBdeg, hcore.2.2.2]
  omega

end Conjectures.TriangleLogSaving
