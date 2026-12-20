import Mathlib

namespace Dir19Core

/-- S0 = S_41 \ {64}: contains the full core S_30, residue-consistent. -/
def S0 : List ℕ :=
  [0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,
   52,53,55,62,67,68,73,74,77,80,82,85,88]

/-- The actual core S_30 = residue-allowed numbers <= 55. -/
def S30 : List ℕ :=
  [0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,
   52,53,55]

def W0 : List ℕ := [0,2,10,13,28,29,34,35,38,40,47,52,53,55,68,74,82,88]

def QS : List ℕ := [3,5,7,11]
def rq (q : ℕ) : ℕ := (q - 3) / 2
def inS (p : ℕ) : Bool := decide (p ∈ S0)
def inW (p : ℕ) : Bool := decide (p ∈ W0)

def rowVal (k : ℕ) : ℕ :=
  (S0.filter (fun p => inW p)).foldr
    (fun p acc => acc + ((if p ≥ k then (if inS (p - k) then 1 else 0) else 0) +
      (if inS (p + k) then 1 else 0))) 0 % 2

/-- F* for D=88, t=89 (g=1): also k<1 is vacuous. -/
def isF (k : ℕ) : Bool :=
  k < 1 || QS.any (fun q => decide (89 - k > rq q ∧ (89 - k - rq q) % q = 0))

theorem contains_core : S30.all (fun p => decide (p ∈ S0)) = true := by native_decide
theorem card_S0 : S0.length = 39 := by native_decide
theorem max_S0 : S0.getLast? = some 88 := by native_decide
theorem t89_admissible :
    QS.all (fun q => decide (¬ (89 > rq q ∧ (89 - rq q) % q = 0))) = true := by
  native_decide
theorem prime181 : Nat.Prime (2 * 89 + 3) := by native_decide

theorem S0_residue_consistent :
    S0.all (fun p => QS.all (fun q => decide (¬ (p > rq q ∧ (p - rq q) % q = 0)))) = true := by
  native_decide

theorem W0_nonconstant : inW 0 = true ∧ inS 0 = true ∧ inS 1 = true ∧ inW 1 = false := by
  native_decide

theorem W0_orthogonal_F :
    (List.range 89).all (fun k => !(1 ≤ k ∧ k ≤ 88 ∧ isF k) || rowVal k == 0) = true := by
  native_decide

end Dir19Core
