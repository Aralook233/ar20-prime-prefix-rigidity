import Ar20LowWindowConditional
import Ar20Dir15Block

/-!
# AR20: the combinatorial `P_m` endpoint and the conditional architecture

This file formalizes the *combinatorial* endpoint of the AR20 programme.
It adds the strengthened row-spanning predictor `P_m` of `ar20_work/dir15`
(called `P(S_m, D_{m+1})` there), shows that it implies the rank-one kernel
statement (`Rigid`), and closes the implication to the frozen AR20 statement.

Main results (all conditional; kernel-checked with no forbidden compiler-trusted steps):

* `Pm_rigid` and `rigid_succ_of_Pm`: `P_m` gives the row/kernel rigidity of
  `S_m` and (via the verified `Dir15Block.extension_of_P`) of `S_{m+1}`.
* `rigid_of_forall_Pm`: `∀ m ≥ 30, P_m` gives `Rigid m` for every `m ≥ 30`.
* `kernelSupportRigid_of_rigid`: the row-kernel statement implies the
  support-exclusion `KernelSupportRigid (primePoly m)`.
* `ar20_of_Pm_and_base`: `(∀ m ≥ 30, P_m)` together with the finite base
  `Rigid m` for `9 ≤ m < 30` implies the frozen AR20 statement for all `m ≥ 9`.
* `conjectureC_B_implies_Pm`: the corrected B-row statement `ConjectureC_B`
  implies `P_m` for all `m ≥ 30`.
* `ar20_of_conjectureC_B_and_base`: the corrected combined conditional theorem.
* `Pcond_iff_rank_B`: `Pcond S t (sup S)` is equivalent to
  `(rowMatrix S t).rank = |S| - 1`.

The old `F*`-row variant is kept only under the names `ConjectureC_Fstar` /
`conjectureC_Fstar_implies_Pm` / `ar20_of_conjectureC_Fstar_and_base`, marked
`@[deprecated]`: it is FALSE as stated (dir19 counterexample `S41 \ {64}`,
`t = 89`).  No corrected theorem uses it.
-/

open scoped Classical BigOperators Pointwise
open Polynomial

namespace Conjectures.TriangleLogSaving

/-- The new exponent added when passing from `S_m` to `S_{m+1}`:
`(p_{m+1} - 3) / 2` in zero-based `Nat.nth` indexing. -/
noncomputable def stepPoint (m : ℕ) : ℕ := (Nat.nth Nat.Prime m - 3) / 2

/-- The largest exponent in `S_m = shiftedExponents m`. -/
noncomputable def topPoint (m : ℕ) : ℕ := (Nat.nth Nat.Prime (m - 1) - 3) / 2

/--
`Pcond S t D` is the dual (orthogonality) form of the row-spanning condition
`P(S,t)` of `ar20_work/dir15`: every `w` supported on `S` which is orthogonal
to all old rows `d_k` with `1 ≤ k ≤ D` and `t - k ∉ S` is constant on `S`.
-/
def Pcond (S : Finset ℕ) (t D : ℕ) : Prop :=
  ∀ w : ℕ → F2,
    (∀ p, p ∉ S → w p = 0) →
    (∀ k : ℕ, 0 < k → k ≤ D → t - k ∉ S → dpair S w k = 0) →
    ∃ c : F2, ∀ p ∈ S, w p = c

/-- `P_m`, the strengthened invariant of `ar20_work/dir15` at the actual
prime prefix `S_m`: the unchanged old rows already span the even-weight
space. -/
noncomputable def Pm (m : ℕ) : Prop :=
  Pcond (shiftedExponents m) (stepPoint m) (topPoint m)

/--
`KerConst S`: every vector supported on `S` which is orthogonal to all
distance rows `d_k` (`k > 0`) is constant on `S`.  This is the statement
`ker M_S = span {1_S}` (equivalently `rank M_S = |S| - 1`).
-/
def KerConst (S : Finset ℕ) : Prop :=
  ∀ v : ℕ → F2,
    (∀ p, p ∉ S → v p = 0) →
    (∀ k : ℕ, 0 < k → dpair S v k = 0) →
    ∃ c : F2, ∀ p ∈ S, v p = c

/-- The row-kernel rigidity statement for the actual prime prefix `S_m`. -/
noncomputable def Rigid (m : ℕ) : Prop := KerConst (shiftedExponents m)

/-! ## Arithmetic of the prime prefixes -/

lemma nth_prime_ge_three {i : ℕ} (hi : 1 ≤ i) : 3 ≤ Nat.nth Nat.Prime i := by
  have h := Nat.nth_monotone Nat.infinite_setOfPred_prime hi
  rwa [Nat.nth_prime_one_eq_three] at h

lemma nth_prime_odd {i : ℕ} (hi : 1 ≤ i) : Odd (Nat.nth Nat.Prime i) := by
  have hmem : Nat.nth Nat.Prime i ∈ primeSet (i + 1) := by
    simp only [primeSet, Finset.mem_image, Finset.mem_Ico]
    exact ⟨i, ⟨hi, by omega⟩, rfl⟩
  exact (mem_primeSet_prime hmem).odd_of_ne_two (by
    have h3 := nth_prime_ge_three hi
    omega)

lemma nth_prime_injective : Function.Injective (Nat.nth Nat.Prime) :=
  (Nat.nth_strictMono Nat.infinite_setOfPred_prime).injective

lemma shiftedExponents_succ {m : ℕ} (hm : 1 ≤ m) :
    shiftedExponents (m + 1) = insert (stepPoint m) (shiftedExponents m) := by
  unfold shiftedExponents primeSet stepPoint
  have hI : Finset.Ico 1 (m + 1) = insert m (Finset.Ico 1 m) := by
    ext x
    simp only [Finset.mem_Ico, Finset.mem_insert]
    omega
  simp only [hI, Finset.image_insert]

lemma shiftedExponents_mono {a b : ℕ} (h : a ≤ b) :
    shiftedExponents a ⊆ shiftedExponents b := by
  intro x hx
  simp only [shiftedExponents, Finset.mem_image] at hx ⊢
  rcases hx with ⟨p, hp, rfl⟩
  refine ⟨p, ?_, rfl⟩
  simp only [primeSet, Finset.mem_image, Finset.mem_Ico] at hp ⊢
  rcases hp with ⟨i, hi, rfl⟩
  exact ⟨i, ⟨hi.1, lt_of_lt_of_le hi.2 h⟩, rfl⟩

lemma stepPoint_not_mem {m : ℕ} (hm : 1 ≤ m) :
    stepPoint m ∉ shiftedExponents m := by
  intro h
  simp only [shiftedExponents, Finset.mem_image, stepPoint] at h
  rcases h with ⟨q, hq, hqe⟩
  have hpm : Nat.nth Nat.Prime m ∈ primeSet (m + 1) := by
    simp only [primeSet, Finset.mem_image, Finset.mem_Ico]
    exact ⟨m, ⟨hm, by omega⟩, rfl⟩
  have heq : q = Nat.nth Nat.Prime m :=
    halfShift_inj_of_odd (mem_primeSet_ge_three hq) (mem_primeSet_ge_three hpm)
      (mem_primeSet_odd hq) (mem_primeSet_odd hpm) hqe
  simp only [primeSet, Finset.mem_image, Finset.mem_Ico] at hq
  rcases hq with ⟨i, hi, rfl⟩
  have him : i = m := nth_prime_injective heq
  omega

lemma shiftedExponents_zero_mem {m : ℕ} (hm : 2 ≤ m) : 0 ∈ shiftedExponents m := by
  unfold shiftedExponents
  refine Finset.mem_image.mpr ⟨3, ?_, by norm_num⟩
  simp only [primeSet, Finset.mem_image, Finset.mem_Ico]
  exact ⟨1, ⟨le_rfl, by omega⟩, Nat.nth_prime_one_eq_three⟩

lemma topPoint_mem {m : ℕ} (hm : 2 ≤ m) : topPoint m ∈ shiftedExponents m := by
  unfold topPoint shiftedExponents
  refine Finset.mem_image.mpr ⟨Nat.nth Nat.Prime (m - 1), ?_, rfl⟩
  simp only [primeSet, Finset.mem_image, Finset.mem_Ico]
  exact ⟨m - 1, ⟨by omega, by omega⟩, rfl⟩

lemma le_topPoint {m : ℕ} (hm : 1 ≤ m) {p : ℕ} (hp : p ∈ shiftedExponents m) :
    p ≤ topPoint m := by
  simp only [shiftedExponents, Finset.mem_image] at hp
  rcases hp with ⟨q, hq, rfl⟩
  simp only [primeSet, Finset.mem_image, Finset.mem_Ico] at hq
  rcases hq with ⟨i, hi, rfl⟩
  have hle : i ≤ m - 1 := by omega
  have hle' : Nat.nth Nat.Prime i ≤ Nat.nth Nat.Prime (m - 1) :=
    Nat.nth_monotone Nat.infinite_setOfPred_prime hle
  unfold topPoint
  exact Nat.div_le_div_right (by omega)

lemma topPoint_lt_stepPoint {m : ℕ} (hm : 2 ≤ m) : topPoint m < stepPoint m := by
  unfold topPoint stepPoint
  have hlt : Nat.nth Nat.Prime (m - 1) < Nat.nth Nat.Prime m :=
    Nat.nth_strictMono Nat.infinite_setOfPred_prime (by omega : m - 1 < m)
  have hm1 : 1 ≤ m - 1 := by omega
  have hodd1 : Odd (Nat.nth Nat.Prime (m - 1)) := nth_prime_odd hm1
  have hodd2 : Odd (Nat.nth Nat.Prime m) := nth_prime_odd (by omega : 1 ≤ m)
  have hg1 : 3 ≤ Nat.nth Nat.Prime (m - 1) := nth_prime_ge_three hm1
  have hg2 : 3 ≤ Nat.nth Nat.Prime m := nth_prime_ge_three (by omega : 1 ≤ m)
  rcases hodd1 with ⟨a, ha⟩
  rcases hodd2 with ⟨b, hb⟩
  rw [ha, hb] at hlt ⊢
  omega

lemma shiftedExponents_nonempty {m : ℕ} (hm : 2 ≤ m) :
    (shiftedExponents m).Nonempty :=
  ⟨0, shiftedExponents_zero_mem hm⟩

lemma max'_shiftedExponents_eq_topPoint {m : ℕ} (hm : 2 ≤ m) :
    (shiftedExponents m).max' (shiftedExponents_nonempty hm) = topPoint m := by
  apply le_antisymm
  · apply Finset.max'_le
    intro p hp
    exact le_topPoint (by omega) hp
  · exact Finset.le_max' _ _ (topPoint_mem hm)

lemma natDegree_primePoly {m : ℕ} (hm : 2 ≤ m) :
    (primePoly m).natDegree = topPoint m := by
  rw [primePoly, natDegree_polyOf_of_nonempty (shiftedExponents_nonempty hm),
    max'_shiftedExponents_eq_topPoint hm]

lemma primePoly_ne_zero_of_ge {m : ℕ} (hm : 2 ≤ m) : primePoly m ≠ 0 := by
  apply polyOf_ne_zero_of_nonempty
  exact shiftedExponents_nonempty hm

/-! ## Basic implications of `P_m` -/

/-- `P_m` implies the row-kernel rigidity statement for `S_m` itself: the
`P`-rows are a subset of the full distance rows. -/
theorem Pm_rigid {m : ℕ} (h : Pm m) : Rigid m := by
  intro v hv hvk
  exact h v hv (fun k hk _ hnot => hvk k hk)

/-- General one-point step in the dual (orthogonality) language. -/
theorem kerConst_insert_of_P {S : Finset ℕ} {t D : ℕ}
    (ht : t ∉ S) (h0 : 0 ∈ S) (hD : ∀ p ∈ S, p ≤ D) (hDt : D < t)
    (hP : Pcond S t D) : KerConst (insert t S) := by
  intro v _ hv
  exact extension_of_P S t D ht h0 hD hDt hP v (fun k hk hkt => hv k hk)

/-- `P_m` implies the rank-one kernel statement for `S_{m+1}` via the
one-step theorem `Dir15Block.extension_of_P`. -/
theorem rigid_succ_of_Pm {m : ℕ} (hm : 2 ≤ m) (h : Pm m) : Rigid (m + 1) := by
  unfold Rigid
  rw [shiftedExponents_succ (by omega : 1 ≤ m)]
  exact kerConst_insert_of_P (stepPoint_not_mem (by omega : 1 ≤ m))
    (shiftedExponents_zero_mem hm)
    (fun p hp => le_topPoint (by omega : 1 ≤ m) hp)
    (topPoint_lt_stepPoint hm) h

/-- `∀ m ≥ 30, P_m` implies `Rigid m` for all `m ≥ 30`.  At `m = 30` we
forget rows (`Pm_rigid`); for `m > 30` we use the one-step theorem at
`m - 1` (`rigid_succ_of_Pm`). -/
theorem rigid_of_forall_Pm (hP : ∀ m : ℕ, 30 ≤ m → Pm m) :
    ∀ m : ℕ, 30 ≤ m → Rigid m := by
  intro m hm
  by_cases h30 : m = 30
  · subst h30
    exact Pm_rigid (hP 30 le_rfl)
  · have hm1 : 1 ≤ m := by omega
    have hm' : m = (m - 1) + 1 := by omega
    rw [hm']
    exact rigid_succ_of_Pm (by omega) (hP (m - 1) (by omega))

/-! ## Coefficient form of the distance pairing -/

lemma reflect_X_pow_of_le {D q : ℕ} (hq : q ≤ D) :
    reflect D ((X : F2[X]) ^ q) = X ^ (D - q) := by
  rw [Polynomial.reflect_monomial, Polynomial.revAt_le hq]

lemma reflect_polyOf (S : Finset ℕ) {D : ℕ} (hD : ∀ q ∈ S, q ≤ D) :
    reflect D (polyOf S) = ∑ q ∈ S, (X : F2[X]) ^ (D - q) := by
  have hall : ∀ T : Finset ℕ, (∀ q ∈ T, q ≤ D) →
      reflect D (polyOf T) = ∑ q ∈ T, (X : F2[X]) ^ (D - q) := by
    intro T
    refine Finset.induction_on T ?_ ?_
    · intro _; simp [polyOf]
    · intro a s ha ih hT
      have hpoly : polyOf (insert a s) = X ^ a + polyOf s := by
        rw [polyOf, polyOf, Finset.sum_insert ha]
      rw [hpoly, Polynomial.reflect_add, ih (fun q hq => hT q (Finset.mem_insert_of_mem hq)),
        reflect_X_pow_of_le (hT a (Finset.mem_insert_self a s))]
      exact (Finset.sum_insert ha).symm
  exact hall S hD

lemma coeff_polyOf_mul_reflect_polyOf {S T : Finset ℕ} {D k : ℕ}
    (hT : T ⊆ S) (hD : ∀ q ∈ S, q ≤ D) (hk : k ≤ D) :
    (polyOf T * reflect D (polyOf S)).coeff (D - k)
      = ∑ p ∈ T, if p + k ∈ S then (1 : F2) else 0 := by
  rw [polyOf, Finset.sum_mul, Polynomial.finsetSum_coeff]
  refine Finset.sum_congr rfl ?_
  intro p hp
  have hpD : p ≤ D := hD p (hT hp)
  rw [Polynomial.coeff_X_pow_mul']
  by_cases hpk : p ≤ D - k
  · rw [if_pos hpk, Polynomial.coeff_reflect, Polynomial.revAt_le (by omega), polyOf_coeff]
    have heq : D - (D - k - p) = p + k := by omega
    rw [heq]
  · rw [if_neg hpk]
    have hnot : p + k ∉ S := by
      intro hmem
      have := hD _ hmem
      omega
    rw [if_neg hnot]

lemma coeff_reflect_polyOf_mul_polyOf {S T : Finset ℕ} {D k : ℕ}
    (hT : T ⊆ S) (hD : ∀ q ∈ S, q ≤ D) (hk : k ≤ D) :
    (reflect D (polyOf T) * polyOf S).coeff (D - k)
      = ∑ p ∈ T, if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0 := by
  rw [reflect_polyOf T (fun q hq => hD q (hT hq)), Finset.sum_mul,
    Polynomial.finsetSum_coeff]
  refine Finset.sum_congr rfl ?_
  intro p hp
  have hpD : p ≤ D := hD p (hT hp)
  rw [Polynomial.coeff_X_pow_mul']
  by_cases hkp : k ≤ p
  · rw [if_pos (by omega : D - p ≤ D - k)]
    have hsub : D - k - (D - p) = p - k := by omega
    rw [hsub, polyOf_coeff]
    by_cases hmem : p - k ∈ S
    · simp [hkp, hmem]
    · simp [hkp, hmem]
  · rw [if_neg (by omega : ¬ D - p ≤ D - k), if_neg (by omega : ¬ (k ≤ p ∧ p - k ∈ S))]

lemma drow_eq_indicators {S : Finset ℕ} {k p : ℕ} (hp : p ∈ S) (hk : 0 < k) :
    drow S k p =
      (if p + k ∈ S then (1 : F2) else 0) +
        (if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0) := by
  unfold drow
  have hpoint : ∀ q ∈ S,
      (if p + k = q ∨ q + k = p then (1 : F2) else 0)
        = (if q = p + k then (1 : F2) else 0)
          + (if q + k = p then (1 : F2) else 0) := by
    intro q _
    by_cases h1 : p + k = q
    · have h2 : q + k ≠ p := by omega
      simp [h1, h2]
    · by_cases h2 : q + k = p
      · have h1' : q ≠ p + k := by omega
        simp [h1, h2, h1']
      · have h1' : q ≠ p + k := by omega
        simp [h1, h2, h1']
  rw [Finset.sum_congr rfl hpoint, Finset.sum_add_distrib]
  have hfirst : (∑ q ∈ S, if q = p + k then (1 : F2) else 0)
      = if p + k ∈ S then (1 : F2) else 0 := by
    rw [Finset.sum_ite_eq']
  have hsecond : (∑ q ∈ S, if q + k = p then (1 : F2) else 0)
      = if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0 := by
    by_cases hkp : k ≤ p
    · have hcongr : ∀ q ∈ S, (if q + k = p then (1 : F2) else 0)
          = (if q = p - k then (1 : F2) else 0) := by
        intro q _
        by_cases hq : q = p - k
        · have : q + k = p := by omega
          simp [hq, this, hkp]
        · have : q + k ≠ p := by omega
          simp [hq, this]
      rw [Finset.sum_congr rfl hcongr, Finset.sum_ite_eq']
      simp [hkp]
    · have hzero : ∀ q ∈ S, (if q + k = p then (1 : F2) else 0) = 0 := by
        intro q _
        have : q + k ≠ p := by omega
        simp [this]
      rw [Finset.sum_eq_zero hzero]
      simp [hkp]
  rw [hfirst, hsecond]

lemma dpair_eq_coeff {S : Finset ℕ} {D k : ℕ} (hD : ∀ q ∈ S, q ≤ D) (hk : 0 < k)
    (hkle : k ≤ D) (v : ℕ → F2) :
    dpair S v k =
      (polyOf (S.filter (fun p => v p = 1)) * reflect D (polyOf S)).coeff (D - k)
        + (reflect D (polyOf (S.filter (fun p => v p = 1))) * polyOf S).coeff (D - k) := by
  set T := S.filter (fun p => v p = 1) with hTdef
  have hTsub : T ⊆ S := Finset.filter_subset _ _
  rw [coeff_polyOf_mul_reflect_polyOf hTsub hD hkle,
    coeff_reflect_polyOf_mul_polyOf hTsub hD hkle]
  have hdrow : ∀ p ∈ S, drow S k p =
      (if p + k ∈ S then (1 : F2) else 0) +
        (if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0) :=
    fun p hp => drow_eq_indicators hp hk
  have hsum1 : (∑ p ∈ S, v p * (if p + k ∈ S then (1 : F2) else 0))
      = ∑ p ∈ T, (if p + k ∈ S then (1 : F2) else 0) := by
    have hpoint : ∀ p ∈ S, v p * (if p + k ∈ S then (1 : F2) else 0)
        = if v p = 1 then (if p + k ∈ S then (1 : F2) else 0) else 0 := by
      intro p _
      by_cases hv : v p = 1
      · simp [hv]
      · have hv0 : v p = 0 := by
          by_contra hne
          exact hv (F2_eq_one_of_ne_zero hne)
        simp [hv0, hv]
    rw [Finset.sum_congr rfl hpoint,
      ← Finset.sum_filter (s := S) (p := fun p => v p = 1)
        (f := fun p => if p + k ∈ S then (1 : F2) else 0)]
  have hsum2 : (∑ p ∈ S, v p * (if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0))
      = ∑ p ∈ T, (if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0) := by
    have hpoint : ∀ p ∈ S, v p * (if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0)
        = if v p = 1 then (if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0) else 0 := by
      intro p _
      by_cases hv : v p = 1
      · simp [hv]
      · have hv0 : v p = 0 := by
          by_contra hne
          exact hv (F2_eq_one_of_ne_zero hne)
        simp [hv0, hv]
    rw [Finset.sum_congr rfl hpoint,
      ← Finset.sum_filter (s := S) (p := fun p => v p = 1)
        (f := fun p => if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0)]
  calc dpair S v k = ∑ p ∈ S, v p * drow S k p := rfl
    _ = ∑ p ∈ S, v p * ((if p + k ∈ S then (1 : F2) else 0) +
          (if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0)) := by
        refine Finset.sum_congr rfl ?_
        intro p hp
        rw [hdrow p hp]
    _ = (∑ p ∈ S, v p * (if p + k ∈ S then (1 : F2) else 0))
          + (∑ p ∈ S, v p * (if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0)) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl ?_
        intro p _
        ring
    _ = (∑ p ∈ T, if p + k ∈ S then (1 : F2) else 0)
          + (∑ p ∈ T, if k ≤ p ∧ p - k ∈ S then (1 : F2) else 0) := by
        rw [hsum1, hsum2]

/--
The row-kernel rigidity `Rigid m` implies the polynomial support-exclusion
`KernelSupportRigid (primePoly m)`.  The passage uses the complete kernel
parameterization `reciprocal_kernel_parameterization_iff` and the
coefficient form of the distance pairing (`dpair_eq_coeff`).
-/
theorem kernelSupportRigid_of_rigid {m : ℕ} (hm : 9 ≤ m) (hrigid : Rigid m) :
    KernelSupportRigid (primePoly m) := by
  classical
  unfold KernelSupportRigid
  change (∀ G : F2[X],
    reflect (gcd (primePoly m) (primePoly m).reverse).natDegree G = G →
    G.natDegree ≤ (gcd (primePoly m) (primePoly m).reverse).natDegree →
    (∀ e : ℕ,
      ((primePoly m / gcd (primePoly m) (primePoly m).reverse) * G).coeff e = 1 →
        (primePoly m).coeff e = 1) →
    G = 0 ∨ G = gcd (primePoly m) (primePoly m).reverse)
  intro G hGsym hGdeg hsub
  set A : F2[X] := primePoly m with hAdef
  set S : Finset ℕ := shiftedExponents m with hSdef
  set D : ℕ := topPoint m with hDdef
  have hA0coeff : A.coeff 0 = 1 := by
    rw [hAdef, primePoly, polyOf_coeff]
    have hmem : 0 ∈ shiftedExponents m := shiftedExponents_zero_mem (m := m) (by omega)
    simp [hmem]
  have hAne : A ≠ 0 := by
    rw [hAdef]
    exact primePoly_ne_zero_of_ge (by omega)
  have hAD : A.natDegree = D := by
    rw [hAdef, hDdef]
    exact natDegree_primePoly (by omega)
  have hDbound : ∀ q ∈ S, q ≤ D := by
    intro q hq
    rw [hDdef]
    apply le_topPoint (by omega)
    simpa [hSdef] using hq
  let H : F2[X] := gcd A A.reverse
  let A0 : F2[X] := A / H
  have hHdvd : H ∣ A := by
    simpa [H] using gcd_dvd_left A A.reverse
  have hHne : H ≠ 0 := by
    intro hH0
    exact hAne (by simpa [H, hH0] using hHdvd)
  have hAsplit : A = H * A0 := by
    exact (EuclideanDomain.mul_div_cancel' hHne hHdvd).symm
  have hA0ne : A0 ≠ 0 := by
    intro h0
    apply hAne
    rw [hAsplit, h0, mul_zero]
  have hAdeg : A.natDegree = H.natDegree + A0.natDegree := by
    rw [hAsplit, Polynomial.natDegree_mul hHne hA0ne]
  let E : F2[X] := A0 * G
  have hGsym' : reflect H.natDegree G = G := by simpa [H] using hGsym
  have hGdeg' : G.natDegree ≤ H.natDegree := by simpa [H] using hGdeg
  have hEle : E.natDegree ≤ A.natDegree := by
    by_cases hG0 : G = 0
    · simp [E, hG0]
    · change (A0 * G).natDegree ≤ A.natDegree
      rw [Polynomial.natDegree_mul hA0ne hG0, hAdeg]
      omega
  have hker : E * A.reverse = reflect A.natDegree E * A := by
    apply (reciprocal_kernel_parameterization_iff (A := A) (E := E)
      hAne hA0coeff hEle).mpr
    refine ⟨G, ?_, hGsym', hGdeg'⟩
    simp [E, A0, H]
  let v : ℕ → F2 := fun p => E.coeff p
  have hsupp : ∀ p, p ∉ S → E.coeff p = 0 := by
    intro p hp
    by_contra hne
    have h1 : E.coeff p = 1 := F2_eq_one_of_ne_zero hne
    have hA1 : A.coeff p = 1 := by
      apply hsub p
      simpa [E] using h1
    have hA0' : A.coeff p = 0 := by
      rw [hAdef, primePoly, polyOf_coeff]
      have hpS : p ∉ shiftedExponents m := by simpa [hSdef] using hp
      simp [hpS]
    rw [hA0'] at hA1
    exact zero_ne_one hA1
  have hTE : polyOf (S.filter (fun p => v p = 1)) = E := by
    ext n
    rw [polyOf_coeff]
    by_cases hn : n ∈ S
    · have hvn : v n = E.coeff n := rfl
      by_cases hv : v n = 1
      · have hmem : n ∈ S.filter (fun p => v p = 1) := by simp [hn, hv]
        rw [if_pos hmem]
        rw [show E.coeff n = 1 from by rw [← hvn]; exact hv]
      · have hv0 : v n = 0 := by
          by_contra hne
          exact hv (F2_eq_one_of_ne_zero hne)
        have hmem : n ∉ S.filter (fun p => v p = 1) := by simp [hv]
        rw [if_neg hmem]
        rw [← hvn, hv0]
    · have hzero : E.coeff n = 0 := hsupp n hn
      have hmem : n ∉ S.filter (fun p => v p = 1) := by simp [hn]
      rw [if_neg hmem, hzero]
  have hrev : A.reverse = reflect D (polyOf S) := by
    rw [← reflect_natDegree_eq_reverse A, hAD]
    simp [hAdef, hSdef, primePoly]
  have hrigid' : KerConst S := by
    simpa [Rigid, hSdef] using hrigid
  have hdpair : ∀ k : ℕ, 0 < k → dpair S v k = 0 := by
    intro k hk
    by_cases hkD : k ≤ D
    · have hcoefeq :
          (polyOf (S.filter (fun p => v p = 1)) * reflect D (polyOf S)).coeff (D - k)
            = (reflect D (polyOf (S.filter (fun p => v p = 1))) * polyOf S).coeff (D - k) := by
        rw [hTE]
        have h := congrArg (fun f : F2[X] => f.coeff (D - k)) hker
        rw [hrev] at h
        rw [hAD] at h
        simpa [hAdef, hSdef, primePoly] using h
      rw [hTE] at hcoefeq
      rw [dpair_eq_coeff hDbound hk hkD v, hTE, hcoefeq]
      exact CharTwo.add_self_eq_zero _
    · have hzero : ∀ p ∈ S, drow S k p = 0 :=
        fun p hp => drow_eq_zero_of_lt S hp hDbound (by omega)
      unfold dpair
      apply Finset.sum_eq_zero
      intro p hp
      rw [hzero p hp, mul_zero]
  obtain ⟨c, hc⟩ := hrigid' v hsupp hdpair
  have hc_cases : c = 0 ∨ c = 1 := by
    fin_cases c
    · exact Or.inl rfl
    · exact Or.inr rfl
  rcases hc_cases with hc0 | hc1
  · left
    have hE0 : E = 0 := by
      ext n
      by_cases hn : n ∈ S
      · have hvn : v n = c := hc n hn
        rw [hc0] at hvn
        exact hvn
      · exact hsupp n hn
    have hAG : A0 * G = 0 := by simpa [E] using hE0
    exact (mul_eq_zero.mp hAG).resolve_left hA0ne
  · right
    have hAcoeff : ∀ n : ℕ, A.coeff n = if n ∈ S then (1 : F2) else 0 := by
      intro n
      rw [hAdef, primePoly, polyOf_coeff]
    have hEA : E = A := by
      ext n
      by_cases hn : n ∈ S
      · have hvn : v n = c := hc n hn
        rw [hc1] at hvn
        have hEn : E.coeff n = 1 := hvn
        rw [hEn, hAcoeff n, if_pos hn]
      · have hEn : E.coeff n = 0 := hsupp n hn
        rw [hEn, hAcoeff n, if_neg hn]
    have hAG : A0 * G = A0 * H := by
      calc A0 * G = E := rfl
        _ = A := hEA
        _ = H * A0 := hAsplit
        _ = A0 * H := mul_comm H A0
    exact mul_left_cancel₀ hA0ne hAG

/-! ## The residue-allowed core and Conjecture C of `ar20_work/dir19` -/

/-- The four sieve moduli used in Conjecture C. -/
def Qsmall : Finset ℕ := {3, 5, 7, 11}

/-- The exceptional residue `r_q = (q - 3) / 2` modulo `q`. -/
noncomputable def rq (q : ℕ) : ℕ := (q - 3) / 2

/-- A number `x` is residue-allowed if it avoids the exceptional residue
`r_q` modulo each of `q = 3, 5, 7, 11` above `r_q`. -/
def Allowed (x : ℕ) : Prop :=
  ∀ q ∈ Qsmall, ¬ (rq q < x ∧ x % q = rq q)

/-- A step `t` is admissible if it avoids the same exceptional residues. -/
def Admissible (t : ℕ) : Prop :=
  ∀ q ∈ Qsmall, ¬ (rq q < t ∧ t % q = rq q)

/--
The `F*` row set of `ar20_work/dir19`: for `S` with `D = sup S` and `g = t - D`,
`F* = {k ∈ [1,D] : k < g or t-k is in one of the forbidden residue classes}`.
-/
noncomputable def Fstar (S : Finset ℕ) (t : ℕ) : Finset ℕ :=
  (Finset.Ico 1 (S.sup id + 1)).filter (fun k =>
    k < t - S.sup id ∨ ∃ q ∈ Qsmall, rq q < t - k ∧ (t - k) % q = rq q)

/--
**DEPRECATED / FALSE.**  This is the old `F*`-row version of Conjecture C
(dual form): every vector supported on `S` orthogonal to all `F*` rows is
constant.  It is FALSE as stated; `ar20_work/dir19` found the counterexample
`S41 \ {64}` with `t = 89`.  It is kept only under the explicit name
`ConjectureC_Fstar` and is marked deprecated.  Do not use it; use
`ConjectureC_B` (the B-row / `Pcond` statement) instead.
-/
@[deprecated "False as stated (dir19 counterexample S41 minus {64}, t=89); use ConjectureC_B"
  (since := "2026-12-19")]
def ConjectureC_Fstar : Prop :=
  ∀ S : Finset ℕ,
    shiftedExponents 30 ⊆ S →
    (∀ x ∈ S, Allowed x) →
    S.Nonempty →
    ∀ t : ℕ, S.sup id < t → Admissible t →
      ∀ w : ℕ → F2,
        (∀ p, p ∉ S → w p = 0) →
        (∀ k ∈ Fstar S t, dpair S w k = 0) →
        ∃ c : F2, ∀ p ∈ S, w p = c

/--
**Corrected Conjecture C (B-row / `Pcond` form).**
For every finite residue-allowed `S` containing the core `shiftedExponents 30`
and every admissible `t > sup S`, every vector supported on `S` orthogonal to
all *unchanged old* rows `d_k` with `k ≤ sup S` and `t - k ∉ S` is constant
on `S`.  This is exactly `Pcond S t (S.sup id)`, the dual form of
`span {d_k : k ∈ B(S,t)} = {r : ∑ r = 0}` (see `Pcond_iff_rank_B`).
-/
def ConjectureC_B : Prop :=
  ∀ S : Finset ℕ,
    shiftedExponents 30 ⊆ S →
    (∀ x ∈ S, Allowed x) →
    S.Nonempty →
    ∀ t : ℕ, S.sup id < t → Admissible t →
      Pcond S t (S.sup id)

lemma prime_of_mem_Qsmall {q : ℕ} (hq : q ∈ Qsmall) : Nat.Prime q := by
  simp only [Qsmall, Finset.mem_insert, Finset.mem_singleton] at hq
  rcases hq with rfl | rfl | rfl | rfl <;> norm_num

lemma two_mul_rq_add_three {q : ℕ} (hq : q ∈ Qsmall) : 2 * rq q + 3 = q := by
  simp only [Qsmall, Finset.mem_insert, Finset.mem_singleton] at hq
  rcases hq with rfl | rfl | rfl | rfl <;> norm_num [rq]

lemma dvd_of_mod_eq_rq {q x : ℕ} (hq : q ∈ Qsmall) (h : x % q = rq q) :
    q ∣ 2 * x + 3 := by
  have hx : q * (x / q) + rq q = x := by
    rw [← h]
    exact Nat.div_add_mod x q
  refine ⟨2 * (x / q) + 1, ?_⟩
  calc 2 * x + 3 = 2 * (q * (x / q) + rq q) + 3 := by rw [hx]
    _ = q * (2 * (x / q)) + (2 * rq q + 3) := by ring
    _ = q * (2 * (x / q)) + q := by rw [two_mul_rq_add_three hq]
    _ = q * (2 * (x / q) + 1) := by ring

lemma two_mul_halfShift_add_three {p : ℕ} (hpodd : Odd p) (hp3 : 3 ≤ p) :
    2 * ((p - 3) / 2) + 3 = p := by
  rcases hpodd with ⟨k, hk⟩
  omega

lemma allowed_of_mem_shiftedExponents {m x : ℕ} (hx : x ∈ shiftedExponents m) :
    Allowed x := by
  intro q hq hcon
  rcases hcon with ⟨hgt, hmod⟩
  have hdvd : q ∣ 2 * x + 3 := dvd_of_mod_eq_rq hq hmod
  simp only [shiftedExponents, Finset.mem_image] at hx
  rcases hx with ⟨p, hp, rfl⟩
  have hpodd := mem_primeSet_odd hp
  have hp3 := mem_primeSet_ge_three hp
  have hval : 2 * ((p - 3) / 2) + 3 = p := two_mul_halfShift_add_three hpodd hp3
  rw [hval] at hdvd
  have hpq : Nat.Prime q := prime_of_mem_Qsmall hq
  have hp_eq : p = q :=
    (Nat.Prime.dvd_iff_eq (mem_primeSet_prime hp) hpq.ne_one).mp hdvd
  subst hp_eq
  exact absurd hgt (lt_irrefl _)

lemma admissible_stepPoint {m : ℕ} (hm : 1 ≤ m) : Admissible (stepPoint m) := by
  intro q hq hcon
  rcases hcon with ⟨hgt, hmod⟩
  have hdvd : q ∣ 2 * stepPoint m + 3 := dvd_of_mod_eq_rq hq hmod
  have hodd := nth_prime_odd hm
  have hge := nth_prime_ge_three hm
  have hdvd' : q ∣ 2 * ((Nat.nth Nat.Prime m - 3) / 2) + 3 := by
    simpa [stepPoint] using hdvd
  have hval : 2 * ((Nat.nth Nat.Prime m - 3) / 2) + 3 = Nat.nth Nat.Prime m :=
    two_mul_halfShift_add_three hodd hge
  rw [hval] at hdvd'
  have hpm : Nat.nth Nat.Prime m ∈ primeSet (m + 1) := by
    simp only [primeSet, Finset.mem_image, Finset.mem_Ico]
    exact ⟨m, ⟨hm, by omega⟩, rfl⟩
  have hpq : Nat.Prime q := prime_of_mem_Qsmall hq
  have heq : Nat.nth Nat.Prime m = q :=
    (Nat.Prime.dvd_iff_eq (mem_primeSet_prime hpm) hpq.ne_one).mp hdvd'
  subst heq
  exact absurd hgt (lt_irrefl _)

/-- For residue-allowed `S`, the `F*` rows are a subset of the unchanged old
rows `B(S,t)` (so `F*`-spanning implies `P(S,t)`). -/
lemma Fstar_subset_B {S : Finset ℕ} {t : ℕ} (hS : S.Nonempty)
    (hallow : ∀ x ∈ S, Allowed x) :
    Fstar S t ⊆
      (Finset.Ico 1 (S.sup id + 1)).filter (fun k => k < t - S.sup id ∨ t - k ∉ S) := by
  intro k hk
  simp only [Fstar, Finset.mem_filter, Finset.mem_Ico] at hk ⊢
  rcases hk with ⟨hkI, hkcond⟩
  refine ⟨hkI, ?_⟩
  rcases hkcond with hkg | ⟨q, hq, hlt, hmod⟩
  · exact Or.inl hkg
  · exact Or.inr (fun hmem => hallow (t - k) hmem q hq ⟨hlt, hmod⟩)

/-- **DEPRECATED (false hypothesis).**  The old `F*` version of Conjecture C
implies `P_m`, but that hypothesis is false (dir19).  Use
`conjectureC_B_implies_Pm` instead. -/
@[deprecated "False hypothesis (dir19); use conjectureC_B_implies_Pm" (since := "2026-12-19")]
theorem conjectureC_Fstar_implies_Pm (hC : ConjectureC_Fstar) :
    ∀ m : ℕ, 30 ≤ m → Pm m := by
  intro m hm
  unfold Pm Pcond
  intro w hw hwB
  set S : Finset ℕ := shiftedExponents m with hSdef
  set t : ℕ := stepPoint m with htdef
  set D : ℕ := topPoint m with hDdef
  have hm2 : 2 ≤ m := by omega
  have hSne : S.Nonempty := by
    rw [hSdef]
    exact shiftedExponents_nonempty hm2
  have hDsup : S.sup id = D := by
    rw [hSdef, hDdef]
    apply le_antisymm
    · apply Finset.sup_le
      intro p hp
      exact le_topPoint (by omega) hp
    · exact Finset.le_sup (f := id) (topPoint_mem hm2)
  have hsub30 : shiftedExponents 30 ⊆ S := by
    rw [hSdef]
    exact shiftedExponents_mono (by omega)
  have hallowed : ∀ x ∈ S, Allowed x := by
    intro x hx
    apply allowed_of_mem_shiftedExponents
    simpa [hSdef] using hx
  have hadm : Admissible t := by
    rw [htdef]
    exact admissible_stepPoint (by omega)
  have htD : S.sup id < t := by
    rw [hDsup, htdef]
    exact topPoint_lt_stepPoint hm2
  have hF : ∀ k ∈ Fstar S t, dpair S w k = 0 := by
    intro k hk
    have hkB := Fstar_subset_B hSne hallowed hk
    simp only [Finset.mem_filter, Finset.mem_Ico] at hkB
    rcases hkB with ⟨hkI, hkcond⟩
    have hnotS : t - k ∉ S := by
      rcases hkcond with hlt | hnot
      · intro hmem
        have hle : t - k ≤ D := by
          rw [← hDsup]
          exact Finset.le_sup (f := id) hmem
        omega
      · exact hnot
    apply hwB k (by omega) (by omega)
    simpa [hSdef, htdef] using hnotS
  obtain ⟨c, hc⟩ := hC S hsub30 hallowed hSne t htD hadm w hw hF
  exact ⟨c, hc⟩

/-- **Corrected Conjecture C (`ConjectureC_B`) implies `P_m` for all
`m ≥ 30`.**  On the actual prefix, `S_m.sup id = topPoint m`, so
`Pcond S_m (stepPoint m) (S_m.sup id)` is definitionally `Pm m`. -/
theorem conjectureC_B_implies_Pm (hC : ConjectureC_B) :
    ∀ m : ℕ, 30 ≤ m → Pm m := by
  intro m hm
  have hm2 : 2 ≤ m := by omega
  have hsup : (shiftedExponents m).sup id = topPoint m := by
    apply le_antisymm
    · apply Finset.sup_le
      intro p hp
      exact le_topPoint (by omega) hp
    · exact Finset.le_sup (f := id) (topPoint_mem hm2)
  have hsub30 : shiftedExponents 30 ⊆ shiftedExponents m :=
    shiftedExponents_mono (by omega)
  have hallowed : ∀ x ∈ shiftedExponents m, Allowed x :=
    fun x hx => allowed_of_mem_shiftedExponents hx
  have hne : (shiftedExponents m).Nonempty := shiftedExponents_nonempty hm2
  have hadm : Admissible (stepPoint m) := admissible_stepPoint (by omega)
  have htD : (shiftedExponents m).sup id < stepPoint m := by
    rw [hsup]
    exact topPoint_lt_stepPoint hm2
  have h := hC (shiftedExponents m) hsub30 hallowed hne (stepPoint m) htD hadm
  unfold Pm
  rw [← hsup]
  exact h

/-! ## The conditional endpoint theorems -/

/-- The finite base hypothesis: the row-kernel rigidity statement has been
checked for the finitely many `9 ≤ m < 30`. -/
def FiniteBase : Prop :=
  ∀ m : ℕ, 9 ≤ m → m < 30 → Rigid m

/-- `∀ m ≥ 30, P_m` together with the finite base gives `KernelSupportRigid`
for every actual prime polynomial `primePoly m`, `m ≥ 9`. -/
theorem kernelSupportRigid_of_Pm_and_base
    (hP : ∀ m : ℕ, 30 ≤ m → Pm m) (hbase : FiniteBase) :
    ∀ m : ℕ, 9 ≤ m → KernelSupportRigid (primePoly m) := by
  intro m hm
  apply kernelSupportRigid_of_rigid hm
  by_cases hlt : m < 30
  · exact hbase m hm hlt
  · exact rigid_of_forall_Pm hP m (by omega)

/--
**Conditional endpoint theorem.**  If the strengthened invariant `P_m` holds
for all `m ≥ 30` and the finite base `Rigid m` (`9 ≤ m < 30`) has been
checked, then the frozen AR20 statement holds for every `m ≥ 9`.
-/
theorem ar20_of_Pm_and_base
    (hP : ∀ m : ℕ, 30 ≤ m → Pm m) (hbase : FiniteBase) :
    ∀ m : ℕ, 9 ≤ m →
      let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
      ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
        Even ((S.filter fun p => p + k ∈ S ∧ ¬ (p ∈ V ↔ p + k ∈ V)).card)) →
      V = ∅ ∨ V = S :=
  ar20_of_kernelSupportRigid (kernelSupportRigid_of_Pm_and_base hP hbase)

/--
**DEPRECATED (false hypothesis).**  The old `F*`-row version of Conjecture C
implies the frozen AR20 statement conditional on the finite base, but its
hypothesis is false (dir19: `S41 \ {64}`, `t = 89`).  Use
`ar20_of_conjectureC_B_and_base` instead.
-/
@[deprecated "False hypothesis (dir19); use ar20_of_conjectureC_B_and_base"
  (since := "2026-12-19")]
theorem ar20_of_conjectureC_Fstar_and_base
    (hC : ConjectureC_Fstar) (hbase : FiniteBase) :
    ∀ m : ℕ, 9 ≤ m →
      let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
      ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
        Even ((S.filter fun p => p + k ∈ S ∧ ¬ (p ∈ V ↔ p + k ∈ V)).card)) →
      V = ∅ ∨ V = S :=
  ar20_of_Pm_and_base (conjectureC_Fstar_implies_Pm hC) hbase

/-- **DEPRECATED (false hypothesis).**  Old `F*` version of the
`KernelSupportRigid` corollary; use
`kernelSupportRigid_of_conjectureC_B_and_base`. -/
@[deprecated "False hypothesis (dir19); use kernelSupportRigid_of_conjectureC_B_and_base"
  (since := "2026-12-19")]
theorem kernelSupportRigid_of_conjectureC_Fstar_and_base
    (hC : ConjectureC_Fstar) (hbase : FiniteBase) :
    ∀ m : ℕ, 9 ≤ m → KernelSupportRigid (primePoly m) :=
  kernelSupportRigid_of_Pm_and_base (conjectureC_Fstar_implies_Pm hC) hbase

/--
**Corrected conditional endpoint theorem.**  `ConjectureC_B` (the B-row /
`Pcond` statement) together with the finite base implies the frozen AR20
statement for every `m ≥ 9`.
-/
theorem ar20_of_conjectureC_B_and_base
    (hC : ConjectureC_B) (hbase : FiniteBase) :
    ∀ m : ℕ, 9 ≤ m →
      let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
      ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
        Even ((S.filter fun p => p + k ∈ S ∧ ¬ (p ∈ V ↔ p + k ∈ V)).card)) →
      V = ∅ ∨ V = S :=
  ar20_of_Pm_and_base (conjectureC_B_implies_Pm hC) hbase

/-- The corrected conditional theorem with the `KernelSupportRigid`
conclusion. -/
theorem kernelSupportRigid_of_conjectureC_B_and_base
    (hC : ConjectureC_B) (hbase : FiniteBase) :
    ∀ m : ℕ, 9 ≤ m → KernelSupportRigid (primePoly m) :=
  kernelSupportRigid_of_Pm_and_base (conjectureC_B_implies_Pm hC) hbase

/-! ## `Pcond` is equivalent to the B-row rank condition -/

/-- `B(S,t) = {k ∈ [1, sup S] : t - k ∉ S}`, the index set of the unchanged
old distance rows of `P(S,t)`. -/
noncomputable def Bset (S : Finset ℕ) (t : ℕ) : Finset ℕ :=
  (Finset.Ico 1 (S.sup id + 1)).filter (fun k => t - k ∉ S)

lemma mem_Bset_iff {S : Finset ℕ} {t k : ℕ} :
    k ∈ Bset S t ↔ 0 < k ∧ k ≤ S.sup id ∧ t - k ∉ S := by
  simp only [Bset, Finset.mem_filter, Finset.mem_Ico]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    exact ⟨by omega, by omega, h3⟩
  · rintro ⟨h1, h2, h3⟩
    exact ⟨⟨by omega, by omega⟩, h3⟩

/-- The B-row matrix: rows are indexed by `k ∈ B(S,t)`, columns by `p ∈ S`,
and the entry is `drow S k p`. -/
noncomputable def rowMatrix (S : Finset ℕ) (t : ℕ) :
    Matrix {k // k ∈ Bset S t} ↥S F2 :=
  fun k p => drow S k.1 p.1

lemma rowMatrix_mulVec_apply {S : Finset ℕ} {t : ℕ} (v : ↥S → F2)
    (k : {k // k ∈ Bset S t}) :
    (rowMatrix S t).mulVec v k = ∑ p : ↥S, v p * drow S k.1 p.1 := by
  simp only [Matrix.mulVec, dotProduct, rowMatrix]
  apply Finset.sum_congr rfl
  intro p _
  ring

/-- `Pcond S t (sup S)` is the assertion that the kernel of the B-row matrix
map consists of the constant vectors. -/
lemma Pcond_iff_matrix_kernel {S : Finset ℕ} {t : ℕ} :
    Pcond S t (S.sup id) ↔
      ∀ v : ↥S → F2, (rowMatrix S t).mulVec v = 0 →
        ∃ c : F2, ∀ p : ↥S, v p = c := by
  constructor
  · intro hP v hv
    let W : ℕ → F2 := fun p => if hp : p ∈ S then v ⟨p, hp⟩ else 0
    have hW0 : ∀ p, p ∉ S → W p = 0 := by
      intro p hp
      simp [W, hp]
    have hWk : ∀ k : ℕ, 0 < k → k ≤ S.sup id → t - k ∉ S → dpair S W k = 0 := by
      intro k hk hkD hnot
      have hkB : k ∈ Bset S t := (mem_Bset_iff).mpr ⟨hk, hkD, hnot⟩
      have hmv : (rowMatrix S t).mulVec v ⟨k, hkB⟩ = 0 := by
        rw [hv]
        rfl
      rw [rowMatrix_mulVec_apply] at hmv
      have hdp : dpair S W k = ∑ p : ↥S, v p * drow S k p.1 := by
        unfold dpair
        rw [← Finset.sum_coe_sort S (fun p => W p * drow S k p)]
        apply Finset.sum_congr rfl
        intro p _
        simp [W, p.2]
      rw [hdp, hmv]
    obtain ⟨c, hc⟩ := hP W hW0 hWk
    refine ⟨c, ?_⟩
    intro p
    have h := hc p.1 p.2
    simpa [W, p.2] using h
  · intro hkern W hW0 hWk
    let v : ↥S → F2 := fun p => W p.1
    have hmv : (rowMatrix S t).mulVec v = 0 := by
      funext k
      rw [rowMatrix_mulVec_apply]
      have hkpos := (mem_Bset_iff.mp k.2).1
      have hkD := (mem_Bset_iff.mp k.2).2.1
      have hknot := (mem_Bset_iff.mp k.2).2.2
      have hdp : dpair S W k.1 = ∑ p : ↥S, v p * drow S k.1 p.1 := by
        unfold dpair
        rw [← Finset.sum_coe_sort S (fun p => W p * drow S k.1 p)]
      rw [← hdp]
      exact hWk k.1 hkpos hkD hknot
    obtain ⟨c, hc⟩ := hkern v hmv
    refine ⟨c, ?_⟩
    intro p hp
    have h := hc ⟨p, hp⟩
    simpa [v] using h

/-- **`Pcond S t (sup S)` ↔ the B-row rank equals `|S| - 1`.**  For nonempty
`S`, the row space of `rowMatrix S t` lies in the even-weight hyperplane,
and `Pcond` says its orthogonal complement is exactly the constant line;
rank-nullity then gives the dimension count. -/
theorem Pcond_iff_rank_B {S : Finset ℕ} {t : ℕ} (hS : S.Nonempty) :
    Pcond S t (S.sup id) ↔ (rowMatrix S t).rank = S.card - 1 := by
  classical
  let M := rowMatrix S t
  let T : (↥S → F2) →ₗ[F2] ({k // k ∈ Bset S t} → F2) := M.mulVecLin
  let C : Submodule F2 (↥S → F2) :=
    F2 ∙ (fun _ : ↥S => (1 : F2))
  have hCmem : ∀ v : ↥S → F2, v ∈ C ↔ ∃ c : F2, ∀ p : ↥S, v p = c := by
    intro v
    rw [Submodule.mem_span_singleton]
    constructor
    · rintro ⟨a, ha⟩
      refine ⟨a, ?_⟩
      intro p
      have h := congrFun ha p
      simp only [Pi.smul_apply, smul_eq_mul, mul_one] at h
      exact h.symm
    · rintro ⟨a, ha⟩
      refine ⟨a, ?_⟩
      funext p
      simp [ha p]
  have hCfin : Module.finrank F2 C = 1 := by
    have hne : (fun _ : ↥S => (1 : F2)) ≠ 0 := by
      intro hzero
      rcases hS with ⟨x, hx⟩
      have := congrFun hzero ⟨x, hx⟩
      simp at this
    exact finrank_span_singleton hne
  have hCker : C ≤ LinearMap.ker T := by
    apply Submodule.span_le.mpr
    intro x hx
    rw [Set.mem_singleton_iff] at hx
    subst hx
    rw [SetLike.mem_coe, LinearMap.mem_ker]
    funext k
    have hkpos : 0 < k.1 := (mem_Bset_iff.mp k.2).1
    change (M.mulVec (fun _ : ↥S => (1 : F2))) k = 0
    change (∑ p : ↥S, drow S k.1 p.1 * (1 : F2)) = 0
    simp only [mul_one]
    rw [Finset.sum_coe_sort S (fun p => drow S k.1 p)]
    exact sum_drow_eq_zero S hkpos
  have hdom : Module.finrank F2 (↥S → F2) = S.card := by
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_coe]
  have hcardpos : 0 < S.card := Finset.card_pos.mpr hS
  have hrn := LinearMap.finrank_range_add_finrank_ker T
  constructor
  · intro hP
    have hkerC : LinearMap.ker T ≤ C := by
      intro v hv
      have hmv : M.mulVec v = 0 := by
        simpa [T, LinearMap.mem_ker] using hv
      exact (hCmem v).mpr
        ((Pcond_iff_matrix_kernel.mp hP) v (by simpa [M] using hmv))
    have hceq : LinearMap.ker T = C := le_antisymm hkerC hCker
    have hkfin : Module.finrank F2 (LinearMap.ker T) = 1 := by
      rw [hceq]
      exact hCfin
    change Module.finrank F2 (LinearMap.range T) = S.card - 1
    rw [hdom] at hrn
    rw [hkfin] at hrn
    omega
  · intro hrank
    have hrange : Module.finrank F2 (LinearMap.range T) = S.card - 1 := by
      simpa [T, M, Matrix.rank] using hrank
    rw [hdom] at hrn
    have hkfin : Module.finrank F2 (LinearMap.ker T) = 1 := by omega
    have hceq : LinearMap.ker T = C := by
      have hfin : Module.finrank F2 (LinearMap.ker T) = Module.finrank F2 C := by
        rw [hkfin, hCfin]
      exact (Submodule.eq_of_le_of_finrank_eq hCker hfin.symm).symm
    apply Pcond_iff_matrix_kernel.mpr
    intro v hv
    have hvker : v ∈ LinearMap.ker T := by
      rw [LinearMap.mem_ker]
      simpa [T, M] using hv
    have hvC : v ∈ C := by
      rw [hceq] at hvker
      exact hvker
    exact (hCmem v).mp hvC

/-- The corrected Conjecture C written directly as a B-row rank statement. -/
theorem conjectureC_B_iff_rank_B :
    ConjectureC_B ↔
      ∀ S : Finset ℕ,
        shiftedExponents 30 ⊆ S →
        (∀ x ∈ S, Allowed x) →
        S.Nonempty →
        ∀ t : ℕ, S.sup id < t → Admissible t →
          (rowMatrix S t).rank = S.card - 1 := by
  constructor
  · intro hC S hsub hallow hS t htD hadm
    exact (Pcond_iff_rank_B hS).mp (hC S hsub hallow hS t htD hadm)
  · intro hR S hsub hallow hS t htD hadm
    exact (Pcond_iff_rank_B hS).mpr (hR S hsub hallow hS t htD hadm)

end Conjectures.TriangleLogSaving
