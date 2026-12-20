import Mathlib

namespace Dir19

/-- A residue-consistent set of shifted-prime-like exponents (all elements avoid
the four forbidden classes r_q mod q, q in {3,5,7,11}), of size 44. -/
def S44 : List ℕ :=
  [0,1,2,4,5,7,8,13,14,17,19,20,22,25,28,29,32,34,35,38,40,47,49,50,52,53,55,
   62,64,67,68,73,74,77,80,82,83,85,88,89,94,95,97,98]

/-- Support of a nonconstant vector w on S44 (values 1 on this list, 0 else). -/
def W44 : List ℕ :=
  [49,50,52,53]

def QS : List ℕ := [3,5,7,11]

def rq (q : ℕ) : ℕ := (q - 3) / 2

def inS (p : ℕ) : Bool := decide (p ∈ S44)

def inW (p : ℕ) : Bool := decide (p ∈ W44)

/-- `rowVal k` is the F2 pairing of w with row d_k:
sum over p in S44 of w_p * ([p-k in S44] + [p+k in S44]) mod 2. -/
def rowVal (k : ℕ) : ℕ :=
  (S44.filter (fun p => inW p)).foldr
    (fun p acc => acc + ((if p ≥ k then (if inS (p - k) then 1 else 0) else 0) +
      (if inS (p + k) then 1 else 0)))
    0 % 2

/-- F* membership for D=98, t=115 (gap g=17): k<17 or t-k in a forbidden
residue class r_q mod q, q in {3,5,7,11}. -/
def isF (k : ℕ) : Bool :=
  k < 17 || QS.any (fun q => decide (115 - k > rq q ∧ (115 - k - rq q) % q = 0))

theorem witness_nonconstant : inW 49 = true ∧ inS 49 = true ∧ inS 7 = true ∧ inW 7 = false := by
  native_decide

/-- Every k in [1,98] satisfying the F* condition is orthogonal to w. -/
theorem witness_orthogonal_F :
    (List.range 99).all (fun k =>
      !(1 ≤ k ∧ k ≤ 98 ∧ isF k) || rowVal k == 0) = true := by
  native_decide

/-- The t=115 is 11-admissible: not t>r_q and t=r_q mod q for q in {3,5,7,11}. -/
theorem t115_admissible :
    QS.all (fun q => decide (¬ (115 > rq q ∧ (115 - rq q) % q = 0))) = true := by
  native_decide

/-- S44 is residue-consistent: every element >r_q avoids r_q mod q. -/
theorem S44_residue_consistent :
    S44.all (fun p => QS.all (fun q => decide (¬ (p > rq q ∧ (p - rq q) % q = 0)))) = true := by
  native_decide

theorem S44_card : S44.length = 44 := by native_decide
theorem S44_max : S44.getLast? = some 98 := by native_decide

end Dir19
