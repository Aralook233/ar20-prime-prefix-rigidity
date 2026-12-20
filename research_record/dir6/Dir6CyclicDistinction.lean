import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

open scoped BigOperators

/-!
# dir6: truncated prefix convolution versus cyclic convolution

This file formalizes the elementary distinction behind the cyclic-code
analysis of AR20.  Let `a` be a finitely supported vector (the coefficient
vector of `A`) and let `rho` be `T`-periodic.  For `n >= L = deg A` the
coefficient

  `e_n = sum_{j=0}^n a_j rho_{n-j}`

of the ordinary (truncated) convolution agrees with the cyclic convolution
with `rho`.  Below degree `L`, terms with `j > n` are omitted; this is not a
shift-invariant condition.

The final example shows that cyclic convolution can vanish at *every* index
while a truncated prefix coefficient is nonzero.  Hence parity checks saying
"the cyclic convolution vanishes" do not encode coefficient zeros of `E`
below the degree bound.
-/

namespace AR20Dir6

abbrev F2 := ZMod 2

/-- Truncated prefix convolution, using the natural representative of `rho`. -/
def prefixConv (a rho : ℕ → F2) (n : ℕ) : F2 :=
  ∑ j ∈ Finset.range (n + 1), a j * rho (n - j)

/-- Cyclic convolution of finite vector `a` with the `T`-periodic vector `rho`.
The shift `T * L` only chooses a nonnegative representative. -/
def cyclicConv (T L : ℕ) (a rho : ℕ → F2) (n : ℕ) : F2 :=
  ∑ j ∈ Finset.range (L + 1), a j * rho (n + T * L - j)

/-- Forward `T`-periodicity of an infinite coefficient sequence. -/
def IsTPeriodic (T : ℕ) (rho : ℕ → F2) : Prop :=
  ∀ m : ℕ, rho (m + T) = rho m

/-- A forward-periodic sequence is periodic under any multiple of the period. -/
lemma IsTPeriodic.add_mul {T : ℕ} {rho : ℕ → F2}
    (h : IsTPeriodic T rho) (m k : ℕ) :
    rho (m + T * k) = rho m := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [Nat.mul_succ, ← Nat.add_assoc]
      exact (h (m + T * k)).trans ih

/-- The cyclic convolution is `T`-periodic in its index. -/
lemma cyclicConv_add_T {T L : ℕ} {a rho : ℕ → F2}
    (hT : 0 < T) (hper : IsTPeriodic T rho) (n : ℕ) :
    cyclicConv T L a rho (n + T) = cyclicConv T L a rho n := by
  unfold cyclicConv
  apply Finset.sum_congr rfl
  intro j hj
  have hjle : j ≤ L := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
  have hTL : L ≤ T * L := by
    obtain ⟨t, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.pos_iff_ne_zero.mp hT)
    rw [Nat.succ_mul]
    omega
  have harg : n + T + T * L - j = (n + T * L - j) + T := by omega
  rw [harg, hper (n + T * L - j)]

/-- The truncated prefix convolution agrees with the cyclic convolution once
`n >= L`, provided `a` is supported in degrees `<= L` and `rho` is
`T`-periodic. -/
lemma prefixConv_eq_cyclicConv {T L n : ℕ} {a rho : ℕ → F2}
    (hL : L ≤ n) (ha : ∀ j, L < j → a j = 0) (hper : IsTPeriodic T rho) :
    prefixConv a rho n = cyclicConv T L a rho n := by
  unfold prefixConv cyclicConv
  have hsub : Finset.range (L + 1) ⊆ Finset.range (n + 1) := by
    intro j hj
    exact Finset.mem_range.mpr (by
      have := Finset.mem_range.mp hj
      omega)
  -- discard the terms `j > L` from the prefix sum
  have hdrop :
      (∑ j ∈ Finset.range (n + 1), a j * rho (n - j)) =
        ∑ j ∈ Finset.range (L + 1), a j * rho (n - j) := by
    exact (Finset.sum_subset hsub (fun j hjN hjL => by
      have hjgt : L < j := by
        have hnot : ¬ j < L + 1 := by simpa using hjL
        omega
      simp [ha j hjgt])).symm
  rw [hdrop]
  apply Finset.sum_congr rfl
  intro j hj
  have hjle : j ≤ L := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
  have hjle_n : j ≤ n := le_trans hjle hL
  have harg : n + T * L - j = (n - j) + T * L := by omega
  rw [harg, hper.add_mul (n - j) L]

/-! ### A concrete witness that cyclic vanishing is strictly weaker -/

/-- `a_0 = a_1 = 1`, all other coefficients zero. -/
def aTwo : ℕ → F2 := fun j => if j = 0 ∨ j = 1 then 1 else 0

/-- The constant sequence `1` (a period-2 periodic sequence). -/
def rhoOne : ℕ → F2 := fun _ => 1

lemma rhoOne_periodic_two : IsTPeriodic 2 rhoOne := by
  intro m
  rfl

/-- Every cyclic convolution coefficient of `aTwo` with `rhoOne` vanishes. -/
lemma cyclicConv_aTwo_rhoOne_zero :
    ∀ n : ℕ, cyclicConv 2 1 aTwo rhoOne n = 0 := by
  intro n
  unfold cyclicConv
  rw [Finset.sum_range_succ]
  simp [aTwo, rhoOne]
  decide

/-- Yet the truncated prefix coefficient at index zero is `1`. -/
lemma prefixConv_aTwo_rhoOne_zero :
    prefixConv aTwo rhoOne 0 = 1 := by
  simp [prefixConv, aTwo, rhoOne]

/-- The exact logical distinction: all shift-invariant cyclic checks can hold
while a truncated prefix check at a low index fails. -/
theorem cyclic_checks_do_not_imply_prefix_check :
    (∀ n : ℕ, cyclicConv 2 1 aTwo rhoOne n = 0) ∧
      prefixConv aTwo rhoOne 0 = 1 := by
  exact ⟨cyclicConv_aTwo_rhoOne_zero, prefixConv_aTwo_rhoOne_zero⟩

end AR20Dir6
