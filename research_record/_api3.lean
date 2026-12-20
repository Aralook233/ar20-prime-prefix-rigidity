import Ar20LowWindowConditional
open scoped BigOperators
#check @Finset.image_insert
example (f : ℕ → ℕ) (a : ℕ) (s : Finset ℕ) :
    Finset.image f (insert a s) = insert (f a) (Finset.image f s) := by rw [Finset.image_insert]
#check @Odd
