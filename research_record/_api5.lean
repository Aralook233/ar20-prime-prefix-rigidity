import Mathlib
#check @Nat.Prime.ne_one
#check @Nat.Prime.one_lt
#check @Nat.Prime.two_le
#check @Nat.div_add_mod
#check @Nat.mod_eq_of_lt
#check @Nat.dvd_iff_mod_eq_zero
#check @Nat.Prime.dvd_iff_eq
example : Nat.Prime 3 := by norm_num
example : Nat.Prime 11 := by norm_num
