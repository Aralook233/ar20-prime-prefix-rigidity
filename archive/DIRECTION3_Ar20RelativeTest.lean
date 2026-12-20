import Mathlib

namespace Ar20Relative

/-- Among `4h-1, 4h+1, 4h+3` one is divisible by 3. -/
theorem three_dvd_endpoint (h : ℕ) :
    (3 ∣ 4*h - 1) ∨ (3 ∣ 4*h + 1) ∨ (3 ∣ 4*h + 3) := by
  have hdm : 3 * (h / 3) + h % 3 = h := Nat.div_add_mod h 3
  have hlt : h % 3 < 3 := Nat.mod_lt h (by norm_num)
  interval_cases hr : h % 3
  · right; right
    refine ⟨4 * (h / 3) + 1, ?_⟩
    omega
  · left
    refine ⟨4 * (h / 3) + 1, ?_⟩
    omega
  · right; left
    refine ⟨4 * (h / 3) + 3, ?_⟩
    omega

/-- For `h ≥ 2`, at least one of `4h-1, 4h+1, 4h+3` is composite (not prime). -/
theorem endpoint_not_prime (h : ℕ) (hh : 2 ≤ h) :
    (¬ Nat.Prime (4*h - 1)) ∨ (¬ Nat.Prime (4*h + 1)) ∨ (¬ Nat.Prime (4*h + 3)) := by
  rcases three_dvd_endpoint h with hd | hd | hd
  · left
    intro hp
    have h1 := hp.eq_one_or_self_of_dvd 3 hd
    omega
  · right; left
    intro hp
    have h1 := hp.eq_one_or_self_of_dvd 3 hd
    omega
  · right; right
    intro hp
    have h1 := hp.eq_one_or_self_of_dvd 3 hd
    omega

/-- The named endpoint arithmetic hypothesis. -/
def EndpointArith (h : ℕ) : Prop :=
  (¬ Nat.Prime (4*h - 1)) ∨ (¬ Nat.Prime (4*h + 1)) ∨ (¬ Nat.Prime (4*h + 3))

theorem endpointArith_true (h : ℕ) (hh : 2 ≤ h) : EndpointArith h :=
  endpoint_not_prime h hh

end Ar20Relative
