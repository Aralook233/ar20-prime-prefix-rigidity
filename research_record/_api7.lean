import Ar20Endpoint
open scoped Pointwise
#check @Submodule.mem_span_singleton
#check @Submodule.span_singleton_eq_range
example : (F2 ∙ (fun _ : Fin 1 => (1 : Conjectures.TriangleLogSaving.F2))) = Submodule.span Conjectures.TriangleLogSaving.F2 {fun _ : Fin 1 => (1 : Conjectures.TriangleLogSaving.F2)} := rfl
