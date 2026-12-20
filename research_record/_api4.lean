import Ar20LowWindowConditional
open scoped BigOperators
example (m : ℕ) (hm : 1 ≤ m) :
    (Finset.Ico 1 (m+1)).image (Nat.nth Nat.Prime) = insert (Nat.nth Nat.Prime m) ((Finset.Ico 1 m).image (Nat.nth Nat.Prime)) := by
  have hI : Finset.Ico 1 (m + 1) = insert m (Finset.Ico 1 m) := by
    ext x; simp only [Finset.mem_Ico, Finset.mem_insert]; omega
  rw [hI, Finset.image_insert]
example (m : ℕ) (hm : 1 ≤ m) :
    Conjectures.TriangleLogSaving.shiftedExponents (m + 1) = insert (Conjectures.TriangleLogSaving.stepPoint m) (Conjectures.TriangleLogSaving.shiftedExponents m) := by
  unfold Conjectures.TriangleLogSaving.shiftedExponents Conjectures.TriangleLogSaving.primeSet Conjectures.TriangleLogSaving.stepPoint
  have hI : Finset.Ico 1 (m + 1) = insert m (Finset.Ico 1 m) := by
    ext x; simp only [Finset.mem_Ico, Finset.mem_insert]; omega
  rw [hI, Finset.image_insert]
