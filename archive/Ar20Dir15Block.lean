import Ar20Bridge

open scoped Classical BigOperators

namespace Conjectures.TriangleLogSaving

noncomputable def drow (S : Finset ℕ) (k : ℕ) (p : ℕ) : F2 :=
  ∑ q ∈ S, if p + k = q ∨ q + k = p then (1 : F2) else 0

noncomputable def dpair (S : Finset ℕ) (v : ℕ → F2) (k : ℕ) : F2 :=
  ∑ p ∈ S, v p * drow S k p

lemma sum_drow_eq_zero (S : Finset ℕ) {k : ℕ} (hk : 0 < k) :
    ∑ p ∈ S, drow S k p = 0 := by
  let e : ℕ × ℕ → F2 := fun z =>
    if z.1 + k = z.2 ∨ z.2 + k = z.1 then (1 : F2) else 0
  have h1 : (∑ p ∈ S, drow S k p) = ∑ z ∈ S ×ˢ S, e z := by
    rw [Finset.sum_product]
    apply Finset.sum_congr rfl
    intro p hp
    simp only [drow, e]
  rw [h1]
  refine Finset.sum_involution (f := e) (fun z _ => Prod.swap z) ?_ ?_ ?_ ?_
  · intro z hz
    have hsym : e (Prod.swap z) = e z := by
      by_cases hP : z.1 + k = z.2 ∨ z.2 + k = z.1
      · have hQ : z.2 + k = z.1 ∨ z.1 + k = z.2 := by tauto
        simp [e, Prod.swap, hP, hQ]
      · have hQ : ¬ (z.2 + k = z.1 ∨ z.1 + k = z.2) := by tauto
        simp [e, Prod.swap, hP, hQ]
    rw [hsym]
    exact CharTwo.add_self_eq_zero _
  · intro z hz hrel hfix
    have h12 : z.1 = z.2 := by
      have := congrArg (fun w : ℕ × ℕ => w.1) hfix
      simpa [Prod.swap] using this.symm
    apply hrel
    have hf : ¬ (z.1 + k = z.2 ∨ z.2 + k = z.1) := by omega
    simp [e, hf]
  · intro a ha
    simp only [Finset.mem_product] at ha ⊢
    exact ⟨ha.2, ha.1⟩
  · intro _ _
    simp

lemma drow_eq_zero_of_lt (S : Finset ℕ) {D k p : ℕ} (hp : p ∈ S)
    (hD : ∀ q ∈ S, q ≤ D) (hk : D < k) :
    drow S k p = 0 := by
  unfold drow
  apply Finset.sum_eq_zero
  intro q hq
  have hqD := hD q hq
  have hpD := hD p hp
  have h1 : p + k ≠ q := by omega
  have h2 : q + k ≠ p := by omega
  simp [h1, h2]

lemma drow_insert_left (S : Finset ℕ) (t : ℕ) (ht : t ∉ S) (hDt : ∀ p ∈ S, p < t)
    (p : ℕ) (hp : p ∈ S) {k : ℕ} (hk : 0 < k) :
    drow (insert t S) k p = drow S k p + (if p + k = t then (1 : F2) else 0) := by
  unfold drow
  rw [Finset.sum_insert ht]
  have h2 : ¬ (t + k = p) := by have := hDt p hp; omega
  have hif : (if p + k = t ∨ t + k = p then (1 : F2) else 0)
      = (if p + k = t then (1 : F2) else 0) := by
    by_cases h : p + k = t
    · simp [h]
    · have : ¬ (p + k = t ∨ t + k = p) := by tauto
      simp [h, this, h2]
  rw [hif]
  rw [add_comm]

lemma drow_insert_t (S : Finset ℕ) (t : ℕ) (ht : t ∉ S) (hDt : ∀ p ∈ S, p < t)
    {k : ℕ} (hk : 0 < k) (hkt : k ≤ t) :
    drow (insert t S) k t = (if t - k ∈ S then (1 : F2) else 0) := by
  unfold drow
  rw [Finset.sum_insert ht]
  have hself : ¬ (t + k = t) := by omega
  simp only [hself, false_or]
  -- now sum over S of indicators q+k=t
  have hiff : ∀ q ∈ S, ((t + k = q ∨ q + k = t)) ↔ (q = t - k) := by
    intro q hq
    have := hDt q hq
    constructor
    · intro h
      omega
    · intro h
      omega
  rw [Finset.sum_congr rfl (fun q hq => by rw [if_congr (hiff q hq) rfl rfl])]
  have h2 : (∑ q ∈ S, if q = t - k then (1 : F2) else 0) = if t - k ∈ S then (1 : F2) else 0 := by
    rw [Finset.sum_ite_eq']
  rw [h2]
  simp

lemma dpair_insert (S : Finset ℕ) (t : ℕ) (ht : t ∉ S) (hDt : ∀ p ∈ S, p < t)
    (v : ℕ → F2) {k : ℕ} (hk : 0 < k) (hkt : k ≤ t) :
    dpair (insert t S) v k =
      dpair S (fun p => if p ∈ S then v p + v t else 0) k
        + (if t - k ∈ S then v (t - k) + v t else 0) := by
  unfold dpair
  rw [Finset.sum_insert ht]
  -- split off the p = t term, whose drow is drow_insert_t
  rw [drow_insert_t S t ht hDt hk hkt]
  have hleft : (∑ p ∈ S, v p * drow (insert t S) k p)
      = (∑ p ∈ S, v p * drow S k p)
        + (∑ p ∈ S, v p * (if p + k = t then (1 : F2) else 0)) := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro p hp
    rw [drow_insert_left S t ht hDt p hp hk]
    ring
  rw [hleft]
  have hextra : (∑ p ∈ S, v p * (if p + k = t then (1 : F2) else 0))
      = if t - k ∈ S then v (t - k) else 0 := by
    have hiff : ∀ p ∈ S, (if p + k = t then (1 : F2) else 0)
        = (if p = t - k then (1 : F2) else 0) := by
      intro p hp
      have : p + k = t ↔ p = t - k := by omega
      simp [this]
    rw [Finset.sum_congr rfl (fun p hp => by rw [hiff p hp])]
    simp only [mul_ite, mul_one, mul_zero]
    rw [Finset.sum_ite_eq']
  rw [hextra]
  have hmain : (∑ p ∈ S, (fun p => if p ∈ S then v p + v t else 0) p * drow S k p)
      = (∑ p ∈ S, v p * drow S k p) + (∑ p ∈ S, v t * drow S k p) := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro p hp
    simp only [hp, if_true]
    ring
  rw [hmain]
  have hzero : (∑ p ∈ S, v t * drow S k p) = 0 := by
    have h2 : (∑ p ∈ S, v t * drow S k p) = v t * ∑ p ∈ S, drow S k p := by
      rw [Finset.mul_sum]
    rw [h2, sum_drow_eq_zero S hk, mul_zero]
  rw [hzero, add_zero]
  -- now reconcile the two remaining pieces
  by_cases h : t - k ∈ S
  · simp [h]
    ring
  · simp [h]

/-- Main one-step theorem.  `hP` is the strengthened spanning invariant: every vector on `S`
whose pairings with all old rows `d_k` for which `t - k ∉ S` vanish is constant on `S`.
If `v` is in the kernel of all rows of `S ∪ {t}`, then `v` is constant on `S ∪ {t}`. -/
theorem extension_of_P (S : Finset ℕ) (t D : ℕ) (ht : t ∉ S) (h0 : 0 ∈ S)
    (hD : ∀ p ∈ S, p ≤ D) (hDt : D < t)
    (hP : ∀ w : ℕ → F2, (∀ p, p ∉ S → w p = 0) →
        (∀ k, 0 < k → k ≤ D → t - k ∉ S → dpair S w k = 0) →
        ∃ c : F2, ∀ p ∈ S, w p = c)
    (v : ℕ → F2) (hv : ∀ k, 0 < k → k ≤ t → dpair (insert t S) v k = 0) :
    ∃ c : F2, ∀ p ∈ insert t S, v p = c := by
  let c : F2 := v t
  let w : ℕ → F2 := fun p => if p ∈ S then v p + c else 0
  have hw_supp : ∀ p, p ∉ S → w p = 0 := by
    intro p hp
    simp [w, hp]
  have hlt : ∀ p ∈ S, p < t := by
    intro p hp
    have := hD p hp
    omega
  have hw_eq : ∀ k, 0 < k → k ≤ D → t - k ∉ S → dpair S w k = 0 := by
    intro k hk hkD hnot
    have hkt : k ≤ t := by omega
    have hvk := hv k hk hkt
    have hident := dpair_insert S t ht hlt v hk hkt
    rw [hident] at hvk
    have hzero2 : (if t - k ∈ S then v (t - k) + v t else 0) = 0 := by
      simp [hnot]
    rw [hzero2, add_zero] at hvk
    exact hvk
  obtain ⟨c0, hc0⟩ := hP w hw_supp hw_eq
  -- show c0 = 0 using the k = t equation
  have htpos : 0 < t := by
    have := hD 0 h0
    omega
  have hvt : dpair S w t = 0 := by
    unfold dpair
    apply Finset.sum_eq_zero
    intro p hp
    have hz : drow S t p = 0 := drow_eq_zero_of_lt S hp hD hDt
    rw [hz, mul_zero]
  have hident := dpair_insert S t ht hlt v htpos le_rfl
  have hv_t := hv t htpos le_rfl
  rw [hident] at hv_t
  have hsecond : (if t - t ∈ S then v (t - t) + v t else 0) = c0 := by
    rw [if_pos (by simpa using h0)]
    have hw0 : w 0 = c0 := hc0 0 h0
    have hw0' : v 0 + v t = c0 := by simpa [w, h0, c] using hw0
    simpa using hw0'
  rw [hvt, hsecond, zero_add] at hv_t
  have hc0zero : c0 = 0 := hv_t
  refine ⟨c, ?_⟩
  intro p hp
  rcases Finset.mem_insert.mp hp with rfl | hpS
  · rfl
  · have hwp : w p = c0 := hc0 p hpS
    have hwp' : w p = v p + c := by
      simp [w, hpS]
    have hvp : v p + c = 0 := by
      rw [← hwp', hwp, hc0zero]
    have hcc : c + c = 0 := CharTwo.add_self_eq_zero c
    calc v p = v p + (c + c) := by rw [hcc, add_zero]
      _ = (v p + c) + c := by ring
      _ = c := by rw [hvp, zero_add]

end Conjectures.TriangleLogSaving
