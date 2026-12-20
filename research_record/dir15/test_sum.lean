import Ar20Bridge
open scoped Classical BigOperators
#check @Finset.sum_product
#check @Finset.sum_involution
#check @Finset.sum_ite_eq'
#check @Finset.product_eq_sprod
example (S : Finset ℕ) : S.product S = S ×ˢ S := rfl
