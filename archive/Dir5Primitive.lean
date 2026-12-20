import Ar20Kernel

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

/-!
# Primitive-pair reductions for the low-window support lemma

We work with `F₂[X]`.  If `A0 * H = A` and `G` is `h`-symmetric, the
low-window support condition is

  `GoodWindow A A0 G N :  ∀ n ≤ N, A.coeff n = 0 → (A0 * G).coeff n = 0`.

This file records the elementary "primitive" reductions:
* adding `H` preserves the condition (`GoodWindow A A0 G N → GoodWindow A A0 (G+H) N`);
* a common palindromic factor can be cancelled (`GoodWindow` descends);
* if `G` satisfies the condition and `G.coeff 0 = 1`, then `G + H` has
  coefficient `0` at `0` (valuation at least one) and remains a witness;
* a nonzero symmetric `G` of valuation `t` has `t ≤ h/2` (degree `h - t`).
-/

/-- The low-window support condition at window `N`. -/
def GoodWindow (A A0 G : F2[X]) (N : ℕ) : Prop :=
  ∀ n ≤ N, A.coeff n = 0 → (A0 * G).coeff n = 0

variable {A A0 H G : F2[X]}

/-- Adding `H` preserves the support condition when `A0 * H = A`. -/
lemma goodWindow_add_H {N : ℕ} (hA : A0 * H = A)
    (hgood : GoodWindow A A0 G N) :
    GoodWindow A A0 (G + H) N := by
  intro n hn hcomp
  have hG := hgood n hn hcomp
  have hHS : (A0 * (G + H)).coeff n = (A0 * G).coeff n + A.coeff n := by
    rw [mul_add, coeff_add]
    rw [hA]
  rw [hHS, hG, hcomp]
  simp

/-- A common factor `K` of `H` and `G` can be cancelled in the support
condition.  The reduced pair is `(H/K, G/K)` with `H' = H/K`, `G' = G/K`. -/
lemma goodWindow_common_factor {K H' G' : F2[X]} {N : ℕ}
    (hH : H = K * H') (hG : G = K * G') (hA : A0 * H = A)
    (hgood : GoodWindow A A0 G N) :
    GoodWindow A (A0 * K) G' N := by
  intro n hn hcomp
  have h := hgood n hn hcomp
  have hprod : (A0 * K) * G' = A0 * G := by
    rw [hG]
    ring
  rw [hprod]
  exact h

/-- Coprimality is preserved by complementing `G` with `H`. -/
lemma isCoprime_add_H {R : Type*} [CommRing R] {x y : R} (h : IsCoprime x y) :
    IsCoprime x (y + x) := by
  simpa using h.add_mul_right_right (1 : R)

/-! ### Valuation and degree of a symmetric polynomial -/

/-- Symmetry about `h` implies that adding `H` (also `h`-symmetric) keeps
symmetry. -/
lemma reflect_add_H {h : ℕ} (hG : reflect h G = G) (hH : reflect h H = H) :
    reflect h (G + H) = G + H := by
  rw [Polynomial.reflect_add, hG, hH]

/-- Coefficients of an `h`-symmetric polynomial are symmetric about `h/2`. -/
lemma coeff_eq_coeff_sub_of_reflect_eq_local {h i : ℕ}
    (hGsym : reflect h G = G) (hi : i ≤ h) :
    G.coeff i = G.coeff (h - i) := by
  have hcoeff := congrArg (fun f : F2[X] => f.coeff (h - i)) hGsym
  rw [Polynomial.coeff_reflect] at hcoeff
  have hr : revAt h (h - i) = i := by
    rw [Polynomial.revAt_le (by omega)]
    omega
  rw [hr] at hcoeff
  exact hcoeff

/-- A nonzero `h`-symmetric `G` with valuation `t` (least nonzero index)
has `t ≤ h/2`. -/
lemma valuation_le_half_of_reflect_eq {h t : ℕ} (hGsym : reflect h G = G)
    (hGt : G.coeff t ≠ 0) (hGlower : ∀ j < t, G.coeff j = 0) (htle : t ≤ h) :
    t ≤ h / 2 := by
  by_contra ht
  have hhalf : h / 2 < t := by omega
  have hlt : h - t < t := by omega
  have hle : h - t ≤ h := Nat.sub_le h t
  have hsym := coeff_eq_coeff_sub_of_reflect_eq_local (G := G) hGsym hle
  have hz : G.coeff (h - t) = 0 := hGlower (h - t) hlt
  rw [show h - (h - t) = t by omega] at hsym
  rw [hsym] at hz
  exact hGt hz

/-- A nonzero symmetric `G` with `G.coeff 0 = 1` is not the zero polynomial,
and its complement `G + H` has coefficient `0` at `0` when `H.coeff 0 = 1`. -/
lemma coeff_zero_add_H (hG0 : G.coeff 0 = 1) (hH0 : H.coeff 0 = 1) :
    (G + H).coeff 0 = 0 := by
  rw [coeff_add, hG0, hH0]
  decide

end Conjectures.TriangleLogSaving
