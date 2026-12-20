import Init

namespace Dir20Rough

/-- The actual core S_30 = residue-allowed numbers <= 55. -/
def S30 : List Nat :=
  [0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,
   52,53,55]

/-- One of the six dir19 F*-failures: D=95, t=98, g=3, n=32. -/
def S2 : List Nat :=
  [0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,
   52,53,55,74,94,95]

/-- The nonconstant dual vector of the F* rows: support {10,47}. -/
def W2 : List Nat := [10,47]

def QS : List Nat := [3,5,7,11]
def rq (q : Nat) : Nat := (q - 3) / 2
def primeB (n : Nat) : Bool :=
  (List.range n).all (fun d => decide (d < 2 || n % d != 0))
def inS (p : Nat) : Bool := decide (p ∈ S2)
def inW (p : Nat) : Bool := decide (p ∈ W2)

def rowVal (k : Nat) : Nat :=
  (S2.filter (fun p => inW p)).foldr
    (fun p acc => acc + ((if p >= k then (if inS (p - k) then 1 else 0) else 0) +
      (if inS (p + k) then 1 else 0))) 0 % 2

/-- F* for D=95, t=98 (g=3): k<3 or 98-k is in a forbidden residue class. -/
def isF (k : Nat) : Bool :=
  k < 3 || QS.any (fun q => decide (98 - k > rq q && (98 - k - rq q) % q = 0))

/-- `k` is a "rough composite" row: k in [3,95], 98-k is allowed and missing
from S2, and 2(98-k)+3 is composite with no prime factor <= 11. -/
def isRough (k : Nat) : Bool :=
  (decide (3 <= k) && decide (k <= 95)) &&
  (! isF k) &&
  decide (98 - k ∉ S2) &&
  QS.all (fun q => decide ((2 * (98 - k) + 3) % q != 0)) &&
  (! primeB (2 * (98 - k) + 3))

theorem contains_core : S30.all (fun p => decide (p ∈ S2)) = true := by native_decide
theorem card_S2 : S2.length = 32 := by native_decide
theorem max_S2 : S2.getLast? = some 95 := by native_decide
theorem t98_admissible :
    QS.all (fun q => decide (¬ (98 > rq q && (98 - rq q) % q = 0))) = true := by
  native_decide
theorem prime199 : primeB (2 * 98 + 3) = true := by native_decide

theorem S2_residue_consistent :
    S2.all (fun p => QS.all (fun q => decide (¬ (p > rq q && (p - rq q) % q = 0)))) = true := by
  native_decide

theorem W2_subset_S2 : W2.all (fun p => inS p) = true := by native_decide

theorem W2_nonconstant : inW 10 = true && inS 10 = true && inS 0 = true && inW 0 = false := by
  native_decide

/-- `w = 1_{10,47}` is orthogonal to every F* row. -/
theorem W2_orthogonal_F :
    (List.range 96).all (fun k => !(decide (1 <= k) && decide (k <= 95) && isF k) || rowVal k == 0) = true := by
  native_decide

/-- The only rough-composite row in B\F* is k=15 (98-15=83, 2*83+3=169=13^2),
and `w` is orthogonal to it. -/
theorem rough_rows_exact :
    (List.range 96).filter (fun k => decide (1 <= k) && decide (k <= 95) && isRough k) = [15] := by
  native_decide

theorem W2_orthogonal_rough15 : rowVal 15 = 0 := by native_decide
theorem k15_is_rough : isRough 15 = true := by native_decide

/-- Consequently the F* rows plus ALL rough-composite rows of B\F* still have
the nonconstant dual vector 1_{10,47}; they do not span E_S2. -/
theorem rough_do_not_fill :
    (inW 10 && !inW 0 && (rowVal 15 == 0) && isRough 15) = true := by
  native_decide

end Dir20Rough
