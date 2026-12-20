@[deprecated "This is false; use bar"] def foo : Prop := True
def bar : Prop := True
example : foo := by simp [foo]
#check foo
