import Ar20M9

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

theorem polyOf_coeff (s : Finset ℕ) (n : ℕ) :
    (polyOf s).coeff n = if n ∈ s then (1 : F2) else 0 := by
  simp [polyOf, Polynomial.finsetSum_coeff, Polynomial.coeff_X_pow, eq_comm]

theorem natDegree_polyOf_of_nonempty {s : Finset ℕ} (hs : s.Nonempty) :
    (polyOf s).natDegree = s.max' hs := by
  apply le_antisymm
  · rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
    intro n hn
    rw [polyOf_coeff]
    have hnot : n ∉ s := fun hmem => (not_le_of_gt hn) (Finset.le_max' s n hmem)
    simp [hnot]
  · apply Polynomial.le_natDegree_of_ne_zero
    rw [polyOf_coeff]
    have hm : s.max' hs ∈ s := Finset.max'_mem s hs
    simp [hm]

theorem polyOf_ne_zero_of_nonempty {s : Finset ℕ} (hs : s.Nonempty) :
    polyOf s ≠ 0 := by
  intro h
  rcases hs with ⟨x, hx⟩
  have hc := congrArg (fun f : F2[X] => f.coeff x) h
  rw [polyOf_coeff] at hc
  simp [hx] at hc

theorem halfShift_add_two_mul (p d : ℕ) (hp3 : 3 ≤ p) (hpodd : Odd p) :
    (p + 2 * d - 3) / 2 = (p - 3) / 2 + d := by
  rcases hpodd with ⟨t, rfl⟩
  omega

theorem halfShift_inj_of_odd {a b : ℕ} (ha3 : 3 ≤ a) (hb3 : 3 ≤ b)
    (ha : Odd a) (hb : Odd b) (h : (a - 3) / 2 = (b - 3) / 2) : a = b := by
  rcases ha with ⟨x, rfl⟩
  rcases hb with ⟨y, rfl⟩
  omega

theorem primeSet_nonempty_of_pos {m : ℕ} (hm : 1 < m) : (primeSet m).Nonempty := by
  refine ⟨Nat.nth Nat.Prime 1, ?_⟩
  simp only [primeSet, Finset.mem_image, Finset.mem_Ico]
  exact ⟨1, ⟨by norm_num, hm⟩, rfl⟩

theorem mem_primeSet_prime {m p : ℕ} (hp : p ∈ primeSet m) : p.Prime := by
  simp only [primeSet, Finset.mem_image] at hp
  rcases hp with ⟨i, _, rfl⟩
  exact Nat.nth_mem_of_infinite Nat.infinite_setOfPred_prime i

theorem mem_primeSet_ge_three {m p : ℕ} (hp : p ∈ primeSet m) : 3 ≤ p := by
  simp only [primeSet, Finset.mem_image, Finset.mem_Ico] at hp
  rcases hp with ⟨i, ⟨hi1, _⟩, rfl⟩
  have hlt : Nat.nth Nat.Prime 0 < Nat.nth Nat.Prime i :=
    (Nat.nth_strictMono Nat.infinite_setOfPred_prime) hi1
  rw [Nat.nth_prime_zero_eq_two] at hlt
  omega

theorem mem_primeSet_odd {m p : ℕ} (hp : p ∈ primeSet m) : Odd p := by
  have hprime := mem_primeSet_prime hp
  have h3 := mem_primeSet_ge_three hp
  exact hprime.odd_of_ne_two (by omega)

theorem odd_add_two_mul {p d : ℕ} (hp : Odd p) : Odd (p + 2 * d) := by
  rcases hp with ⟨t, rfl⟩
  exact ⟨t + d, by omega⟩

theorem three_le_add_two_mul {p d : ℕ} (hp : 3 ≤ p) : 3 ≤ p + 2 * d := by
  omega

theorem halfShift_mem_shiftedExponents_iff {m x : ℕ} (hxodd : Odd x) (hx3 : 3 ≤ x) :
    (x - 3) / 2 ∈ shiftedExponents m ↔ x ∈ primeSet m := by
  constructor
  · intro hx
    simp only [shiftedExponents, Finset.mem_image] at hx
    rcases hx with ⟨q, hqS, hqeq⟩
    have hqodd := mem_primeSet_odd hqS
    have hq3 := mem_primeSet_ge_three hqS
    have hq : q = x := halfShift_inj_of_odd hq3 hx3 hqodd hxodd hqeq
    simpa [hq] using hqS
  · intro hxS
    exact Finset.mem_image.mpr ⟨x, hxS, rfl⟩

theorem halfShift_mem_image_iff {m x : ℕ} {V : Finset ℕ} (hV : V ⊆ primeSet m)
    (hxodd : Odd x) (hx3 : 3 ≤ x) :
    (x - 3) / 2 ∈ V.image (fun p => (p - 3) / 2) ↔ x ∈ V := by
  constructor
  · intro hx
    simp only [Finset.mem_image] at hx
    rcases hx with ⟨q, hqV, hqeq⟩
    have hqS := hV hqV
    have hqodd := mem_primeSet_odd hqS
    have hq3 := mem_primeSet_ge_three hqS
    have hq : q = x := halfShift_inj_of_odd hq3 hx3 hqodd hxodd hqeq
    simpa [hq] using hqV
  · intro hxV
    exact Finset.mem_image.mpr ⟨x, hxV, rfl⟩

theorem indicator_xor_eq_add (A B C : Prop) [Decidable A] [Decidable B] [Decidable C]
    (h : C → A) :
    (if A ∧ ¬(B ↔ C) then (1 : F2) else 0)
      = (if B then (if A then (1 : F2) else 0) else 0) + (if C then 1 else 0) := by
  by_cases hA : A <;> by_cases hB : B <;> by_cases hC : C <;> simp_all
  rw [show (1 : F2) + 1 = 0 from CharTwo.add_self_eq_zero 1]

theorem cross_card_cast_eq_add_filter_cards
    (E W : Finset ℕ) (hWE : W ⊆ E) (d : ℕ) :
    (((E.filter (fun e => e + d ∈ E ∧ ¬(e ∈ W ↔ e + d ∈ W))).card : ℕ) : F2)
      = ((W.filter (fun i => i + d ∈ E)).card : F2)
        + ((E.filter (fun e => e + d ∈ W)).card : F2) := by
  classical
  rw [← Finset.sum_boole]
  rw [← Finset.sum_boole]
  rw [← Finset.sum_boole]
  -- all three are sums over E? first over E, second over W, third over E
  have hU : (∑ i ∈ W, if i + d ∈ E then (1 : F2) else 0)
      = ∑ e ∈ E, (if e ∈ W then (if e + d ∈ E then (1 : F2) else 0) else 0) := by
    conv_rhs => rw [← Finset.sum_filter]
    have hfilter : E.filter (fun e => e ∈ W) = W := by
      ext x
      simp only [Finset.mem_filter]
      exact ⟨fun hx => hx.2, fun hx => ⟨hWE hx, hx⟩⟩
    rw [hfilter]
  rw [hU, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl ?_
  intro e he
  have hC : e + d ∈ W → e + d ∈ E := fun h => hWE h
  exact indicator_xor_eq_add (e + d ∈ E) (e ∈ W) (e + d ∈ W) hC

theorem coeff_lhs_sub (E W : Finset ℕ) (hWE : W ⊆ E)
    (hE : E.Nonempty) (hW : W.Nonempty) (d : ℕ)
    (hd : d ≤ E.max' hE + W.max' hW) :
    ((polyOf W) * X ^ (polyOf W).natDegree * (polyOf E).reverse).coeff
        (E.max' hE + W.max' hW - d)
      = ((W.filter (fun i => i + d ∈ E)).card : F2) := by
  classical
  set a := E.max' hE with ha
  set b := W.max' hW with hb
  have hAdeg : (polyOf E).natDegree = a := natDegree_polyOf_of_nonempty hE
  have hBdeg : (polyOf W).natDegree = b := natDegree_polyOf_of_nonempty hW
  rw [hBdeg]
  have hWpoly : polyOf W = ∑ i ∈ W, (X : F2[X]) ^ i := rfl
  rw [hWpoly, Finset.sum_mul, Finset.sum_mul, Polynomial.finsetSum_coeff]
  trans ∑ i ∈ W, if i + d ∈ E then (1 : F2) else 0
  · refine Finset.sum_congr rfl ?_
    intro i hi
    rw [← pow_add, Polynomial.coeff_X_pow_mul']
    by_cases hle : i + d ≤ a
    · have hle2 : i + b ≤ a + b - d := by omega
      rw [if_pos hle2]
      have hsub : (a + b - d) - (i + b) = a - (i + d) := by omega
      rw [hsub, Polynomial.coeff_reverse, hAdeg]
      have h1 : a - (i + d) ≤ a := by omega
      rw [Polynomial.revAt_le h1]
      have h2 : a - (a - (i + d)) = i + d := by omega
      rw [h2, polyOf_coeff]
    · have hle2 : ¬ (i + b ≤ a + b - d) := by omega
      rw [if_neg hle2]
      have hnot : i + d ∉ E := by
        intro hmem
        have hlemax : i + d ≤ a := by
          simpa [a] using Finset.le_max' E (i + d) hmem
        omega
      rw [if_neg hnot]
  · rw [Finset.sum_boole]

theorem coeff_rhs_sub (E W : Finset ℕ) (hWE : W ⊆ E)
    (hE : E.Nonempty) (hW : W.Nonempty) (d : ℕ)
    (hd : d ≤ E.max' hE + W.max' hW) :
    ((X ^ (polyOf E).natDegree * (polyOf W).reverse * polyOf E).coeff
        (E.max' hE + W.max' hW - d))
      = ((E.filter (fun e => e + d ∈ W)).card : F2) := by
  classical
  set a := E.max' hE with ha
  set b := W.max' hW with hb
  have hAdeg : (polyOf E).natDegree = a := natDegree_polyOf_of_nonempty hE
  have hBdeg : (polyOf W).natDegree = b := natDegree_polyOf_of_nonempty hW
  rw [hAdeg]
  have hEpoly : polyOf E = ∑ j ∈ E, (X : F2[X]) ^ j := rfl
  rw [hEpoly, Finset.mul_sum, Polynomial.finsetSum_coeff]
  trans ∑ j ∈ E, if j + d ∈ W then (1 : F2) else 0
  · refine Finset.sum_congr rfl ?_
    intro j hj
    rw [mul_comm (X ^ a * (polyOf W).reverse) (X ^ j), ← mul_assoc, ← pow_add,
      Polynomial.coeff_X_pow_mul']
    by_cases hle : j + d ≤ b
    · have hle2 : j + a ≤ a + b - d := by omega
      rw [if_pos hle2]
      have hsub : (a + b - d) - (j + a) = b - (j + d) := by omega
      rw [hsub, Polynomial.coeff_reverse, hBdeg]
      have h1 : b - (j + d) ≤ b := by omega
      rw [Polynomial.revAt_le h1]
      have h2 : b - (b - (j + d)) = j + d := by omega
      rw [h2, polyOf_coeff]
    · have hle2 : ¬ (j + a ≤ a + b - d) := by omega
      rw [if_neg hle2]
      have hnot : j + d ∉ W := by
        intro hmem
        have hlemax : j + d ≤ b := by
          simpa [b] using Finset.le_max' W (j + d) hmem
        omega
      rw [if_neg hnot]
  · rw [Finset.sum_boole]

theorem card_filter_shift_eq (E W : Finset ℕ) (c : ℕ) :
    (W.filter (fun i => c ≤ i ∧ i - c ∈ E)).card
      = (E.filter (fun e => e + c ∈ W)).card := by
  classical
  let A : Finset ℕ := W.filter (fun i => c ≤ i ∧ i - c ∈ E)
  let L : Finset ℕ := E.filter (fun e => e + c ∈ W)
  have himage : L = A.image (fun i => i - c) := by
    ext e
    constructor
    · intro he
      rcases Finset.mem_filter.mp he with ⟨heE, heW⟩
      refine Finset.mem_image.mpr ⟨e + c, ?_, ?_⟩
      · rw [Finset.mem_filter]
        refine ⟨heW, by omega, ?_⟩
        have hsub : e + c - c = e := by omega
        rw [hsub]
        exact heE
      · omega
    · intro he
      rcases Finset.mem_image.mp he with ⟨i, hiA, rfl⟩
      rcases Finset.mem_filter.mp hiA with ⟨hiW, hci, hicE⟩
      rw [Finset.mem_filter]
      refine ⟨?_, ?_⟩
      · exact hicE
      · have hadd : i - c + c = i := by omega
        rw [hadd]
        exact hiW
  have hinj : Set.InjOn (fun i => i - c) (↑A : Set ℕ) := by
    intro x hx y hy hxy
    have hxc : c ≤ x := (Finset.mem_filter.mp hx).2.1
    have hyc : c ≤ y := (Finset.mem_filter.mp hy).2.1
    change x - c = y - c at hxy
    have hxadd : x - c + c = x := Nat.sub_add_cancel hxc
    have hyadd : y - c + c = y := Nat.sub_add_cancel hyc
    omega
  change A.card = L.card
  rw [himage, Finset.card_image_of_injOn hinj]

theorem coeff_lhs_plus (E W : Finset ℕ) (hWE : W ⊆ E)
    (hE : E.Nonempty) (hW : W.Nonempty) (c : ℕ) :
    ((polyOf W) * X ^ (polyOf W).natDegree * (polyOf E).reverse).coeff
        (E.max' hE + W.max' hW + c)
      = ((E.filter (fun e => e + c ∈ W)).card : F2) := by
  classical
  set a := E.max' hE with ha
  set b := W.max' hW with hb
  have hAdeg : (polyOf E).natDegree = a := natDegree_polyOf_of_nonempty hE
  have hBdeg : (polyOf W).natDegree = b := natDegree_polyOf_of_nonempty hW
  rw [hBdeg]
  have hWpoly : polyOf W = ∑ i ∈ W, (X : F2[X]) ^ i := rfl
  rw [hWpoly, Finset.sum_mul, Finset.sum_mul, Polynomial.finsetSum_coeff]
  trans ∑ i ∈ W, if c ≤ i ∧ i - c ∈ E then (1 : F2) else 0
  · refine Finset.sum_congr rfl ?_
    intro i hi
    rw [← pow_add, Polynomial.coeff_X_pow_mul']
    have hib : i ≤ b := by
      have hle : i ≤ W.max' hW := Finset.le_max' W i hi
      simpa [b] using hle
    have hba : b ≤ a := by
      have hbE : b ∈ E := by
        have hbW : b ∈ W := by simpa [b] using Finset.max'_mem W hW
        exact hWE hbW
      have hle : b ≤ E.max' hE := Finset.le_max' E b hbE
      simpa [a] using hle
    have hcond : i + b ≤ a + b + c := by omega
    rw [if_pos hcond]
    have hsub : (a + b + c) - (i + b) = a + c - i := by omega
    rw [hsub]
    by_cases hci : c ≤ i
    · have hrev : a + c - i ≤ a := by omega
      rw [Polynomial.coeff_reverse, hAdeg, Polynomial.revAt_le hrev]
      have h2 : a - (a + c - i) = i - c := by omega
      rw [h2, polyOf_coeff]
      simp [hci]
    · have hrev : a < a + c - i := by omega
      rw [Polynomial.coeff_reverse, hAdeg, Polynomial.revAt_eq_self_of_lt hrev]
      rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by rw [hAdeg]; omega)]
      rw [if_neg]
      intro hconj
      exact hci hconj.1
  · rw [Finset.sum_boole, card_filter_shift_eq]

theorem coeff_rhs_plus (E W : Finset ℕ) (hWE : W ⊆ E)
    (hE : E.Nonempty) (hW : W.Nonempty) (c : ℕ) :
    ((X ^ (polyOf E).natDegree * (polyOf W).reverse * polyOf E).coeff
        (E.max' hE + W.max' hW + c))
      = ((W.filter (fun i => i + c ∈ E)).card : F2) := by
  classical
  set a := E.max' hE with ha
  set b := W.max' hW with hb
  have hAdeg : (polyOf E).natDegree = a := natDegree_polyOf_of_nonempty hE
  have hBdeg : (polyOf W).natDegree = b := natDegree_polyOf_of_nonempty hW
  rw [hAdeg]
  have hEpoly : polyOf E = ∑ j ∈ E, (X : F2[X]) ^ j := rfl
  rw [hEpoly, Finset.mul_sum, Polynomial.finsetSum_coeff]
  trans ∑ j ∈ E, if c ≤ j ∧ j - c ∈ W then (1 : F2) else 0
  · refine Finset.sum_congr rfl ?_
    intro j hj
    rw [mul_comm (X ^ a * (polyOf W).reverse) (X ^ j), ← mul_assoc, ← pow_add,
      Polynomial.coeff_X_pow_mul']
    have hleba : b ≤ a := by
      have hbE : b ∈ E := by
        have hbW : b ∈ W := by simpa [b] using Finset.max'_mem W hW
        exact hWE hbW
      have hle : b ≤ E.max' hE := Finset.le_max' E b hbE
      simpa [a] using hle
    by_cases hcj : c ≤ j
    · by_cases hle : j ≤ b + c
      · have hcond : j + a ≤ a + b + c := by omega
        rw [if_pos hcond]
        have hsub : (a + b + c) - (j + a) = b + c - j := by omega
        rw [hsub, Polynomial.coeff_reverse, hBdeg]
        have hrev : b + c - j ≤ b := by omega
        rw [Polynomial.revAt_le hrev]
        have h2 : b - (b + c - j) = j - c := by omega
        rw [h2, polyOf_coeff]
        simp [hcj]
      · have hcond : ¬ (j + a ≤ a + b + c) := by omega
        rw [if_neg hcond]
        have hnot : j - c ∉ W := by
          intro hmem
          have hlemax : j - c ≤ b := by
            simpa [b] using Finset.le_max' W (j - c) hmem
          omega
        rw [if_neg]
        intro hconj
        exact hnot hconj.2
    · have hjc : j < c := by omega
      by_cases hcond : j + a ≤ a + b + c
      · rw [if_pos hcond]
        have hsub : (a + b + c) - (j + a) = b + c - j := by omega
        rw [hsub, Polynomial.coeff_reverse, hBdeg]
        have hrev : b < b + c - j := by omega
        rw [Polynomial.revAt_eq_self_of_lt hrev]
        have hzero : (polyOf W).coeff (b + c - j) = 0 :=
          Polynomial.coeff_eq_zero_of_natDegree_lt (by rw [hBdeg]; omega)
        rw [hzero]
        rw [if_neg]
        intro hconj
        exact hcj hconj.1
      · rw [if_neg hcond]
        rw [if_neg]
        intro hconj
        exact hcj hconj.1
  · rw [Finset.sum_boole, card_filter_shift_eq W E c]

theorem natCast_eq_zero_of_even {n : ℕ} (h : Even n) : (n : F2) = 0 := by
  rcases h with ⟨t, rfl⟩
  rw [Nat.cast_add, CharTwo.add_self_eq_zero]

theorem eq_of_add_eq_zero_F2 {x y : F2} (h : x + y = 0) : x = y := by
  rw [← add_zero x, ← CharTwo.add_self_eq_zero y, ← add_assoc, h, zero_add]

theorem polyOf_bridge
    (E W : Finset ℕ) (hWE : W ⊆ E)
    (hE : E.Nonempty) (hW : W.Nonempty)
    (hcross : ∀ d : ℕ,
      Even ((E.filter (fun e => e + d ∈ E ∧ ¬(e ∈ W ↔ e + d ∈ W))).card)) :
    polyOf W * X ^ (polyOf W).natDegree * (polyOf E).reverse =
      X ^ (polyOf E).natDegree * (polyOf W).reverse * polyOf E := by
  classical
  ext n
  by_cases hn : n ≤ E.max' hE + W.max' hW
  · let d := E.max' hE + W.max' hW - n
    have hdle : d ≤ E.max' hE + W.max' hW := by omega
    have hdn : E.max' hE + W.max' hW - d = n := by omega
    have hULE : ((W.filter (fun i => i + d ∈ E)).card : F2)
        = ((E.filter (fun e => e + d ∈ W)).card : F2) := by
      apply eq_of_add_eq_zero_F2
      rw [← cross_card_cast_eq_add_filter_cards E W hWE d,
        natCast_eq_zero_of_even (hcross d)]
    rw [← hdn, coeff_lhs_sub E W hWE hE hW d hdle,
      coeff_rhs_sub E W hWE hE hW d hdle, hULE]
  · have hgt : E.max' hE + W.max' hW < n := by omega
    let c := n - (E.max' hE + W.max' hW)
    have hcpos : 0 < c := by omega
    have hn_eq : n = E.max' hE + W.max' hW + c := by omega
    have hULE : ((W.filter (fun i => i + c ∈ E)).card : F2)
        = ((E.filter (fun e => e + c ∈ W)).card : F2) := by
      apply eq_of_add_eq_zero_F2
      rw [← cross_card_cast_eq_add_filter_cards E W hWE c,
        natCast_eq_zero_of_even (hcross c)]
    rw [hn_eq, coeff_lhs_plus E W hWE hE hW c,
      coeff_rhs_plus E W hWE hE hW c, hULE]

theorem bridge_of_crossing_even
    {m : ℕ} (hm : 9 ≤ m) {V : Finset ℕ} (hV : V ⊆ primeSet m)
    (h : ∀ k : ℕ, 0 < k → Even (((primeSet m).filter
      (fun p => p + k ∈ primeSet m ∧ ¬(p ∈ V ↔ p + k ∈ V))).card)) :
    subsetPoly m V * X ^ (subsetPoly m V).natDegree * (primePoly m).reverse =
      X ^ (primePoly m).natDegree * (subsetPoly m V).reverse * primePoly m := by
  classical
  by_cases hVne : V.Nonempty
  · let E := shiftedExponents m
    let W := V.image (fun p => (p - 3) / 2)
    have hWE : W ⊆ E := by
      intro x hx
      rcases Finset.mem_image.mp hx with ⟨v, hv, rfl⟩
      exact Finset.mem_image.mpr ⟨v, hV hv, rfl⟩
    have hSne : (primeSet m).Nonempty := primeSet_nonempty_of_pos (by omega)
    have hE : E.Nonempty := by
      rcases hSne with ⟨p, hp⟩
      exact ⟨(p - 3) / 2, Finset.mem_image.mpr ⟨p, hp, rfl⟩⟩
    have hW : W.Nonempty := by
      rcases hVne with ⟨v, hv⟩
      exact ⟨(v - 3) / 2, Finset.mem_image.mpr ⟨v, hv, rfl⟩⟩
    have hcross : ∀ d : ℕ,
        Even ((E.filter (fun e => e + d ∈ E ∧ ¬(e ∈ W ↔ e + d ∈ W))).card) := by
      intro d
      by_cases hd : d = 0
      · rw [hd]
        have hempty : E.filter (fun e => e + 0 ∈ E ∧ ¬(e ∈ W ↔ e + 0 ∈ W)) = ∅ := by
          ext e
          simp
        rw [hempty]
        exact ⟨0, rfl⟩
      · have hdpos : 0 < d := by omega
        let S := primeSet m
        let CS := S.filter (fun p => p + 2 * d ∈ S ∧ ¬(p ∈ V ↔ p + 2 * d ∈ V))
        have hEvenS : Even CS.card := h (2 * d) (by omega)
        have hinj : Set.InjOn (fun p : ℕ => (p - 3) / 2) (↑CS : Set ℕ) := by
          intro p hp q hq hpq
          have hpCS : p ∈ CS := hp
          have hqCS : q ∈ CS := hq
          have hpS : p ∈ primeSet m := (Finset.mem_filter.mp hpCS).1
          have hqS : q ∈ primeSet m := (Finset.mem_filter.mp hqCS).1
          change (p - 3) / 2 = (q - 3) / 2 at hpq
          exact halfShift_inj_of_odd (mem_primeSet_ge_three hpS) (mem_primeSet_ge_three hqS)
            (mem_primeSet_odd hpS) (mem_primeSet_odd hqS) hpq
        have hCEeq : E.filter (fun e => e + d ∈ E ∧ ¬(e ∈ W ↔ e + d ∈ W))
            = CS.image (fun p : ℕ => (p - 3) / 2) := by
          ext e
          constructor
          · intro he
            rcases Finset.mem_filter.mp he with ⟨heE, hedE, hxor⟩
            rcases Finset.mem_image.mp heE with ⟨p, hpS, rfl⟩
            have hpodd := mem_primeSet_odd hpS
            have hp3 := mem_primeSet_ge_three hpS
            have hxodd : Odd (p + 2 * d) := odd_add_two_mul hpodd
            have hx3 : 3 ≤ p + 2 * d := three_le_add_two_mul hp3
            have hshift : (p - 3) / 2 + d = (p + 2 * d - 3) / 2 := by
              rw [halfShift_add_two_mul p d hp3 hpodd]
            have hS2 : p + 2 * d ∈ S := by
              apply (halfShift_mem_shiftedExponents_iff hxodd hx3).mp
              rwa [← hshift]
            refine Finset.mem_image.mpr ⟨p, ?_, rfl⟩
            rw [Finset.mem_filter]
            refine ⟨hpS, hS2, ?_⟩
            have hmemW1 : (p - 3) / 2 ∈ W ↔ p ∈ V :=
              halfShift_mem_image_iff hV hpodd hp3
            have hmemW2 : (p - 3) / 2 + d ∈ W ↔ p + 2 * d ∈ V := by
              rw [hshift]
              exact halfShift_mem_image_iff hV hxodd hx3
            rw [hmemW1, hmemW2] at hxor
            exact hxor
          · intro he
            rcases Finset.mem_image.mp he with ⟨p, hpCS, rfl⟩
            rcases Finset.mem_filter.mp hpCS with ⟨hpS, hS2, hxor⟩
            have hpodd := mem_primeSet_odd hpS
            have hp3 := mem_primeSet_ge_three hpS
            have hxodd : Odd (p + 2 * d) := odd_add_two_mul hpodd
            have hx3 : 3 ≤ p + 2 * d := three_le_add_two_mul hp3
            have hshift : (p - 3) / 2 + d = (p + 2 * d - 3) / 2 := by
              rw [halfShift_add_two_mul p d hp3 hpodd]
            rw [Finset.mem_filter]
            refine ⟨Finset.mem_image.mpr ⟨p, hpS, rfl⟩, ?_, ?_⟩
            · rw [hshift]
              exact (halfShift_mem_shiftedExponents_iff hxodd hx3).mpr hS2
            · have hmemW1 : (p - 3) / 2 ∈ W ↔ p ∈ V :=
                halfShift_mem_image_iff hV hpodd hp3
              have hmemW2 : (p - 3) / 2 + d ∈ W ↔ p + 2 * d ∈ V := by
                rw [hshift]
                exact halfShift_mem_image_iff hV hxodd hx3
              rw [hmemW1, hmemW2]
              exact hxor
        have hcard : (E.filter (fun e => e + d ∈ E ∧ ¬(e ∈ W ↔ e + d ∈ W))).card
            = CS.card := by
          rw [hCEeq, Finset.card_image_of_injOn hinj]
        rw [hcard]
        exact hEvenS
    have hpoly := polyOf_bridge E W hWE hE hW hcross
    simpa [E, W, primePoly, subsetPoly] using hpoly
  · have hVempty : V = ∅ := by
      exact Finset.not_nonempty_iff_eq_empty.mp hVne
    rw [hVempty]
    simp [subsetPoly, polyOf]

end Conjectures.TriangleLogSaving
