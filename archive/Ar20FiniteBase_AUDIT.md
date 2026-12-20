# Ar20FiniteBase audit

Command (run in `F:\GoldBach\markel-lean`):

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false Ar20FiniteBase.lean
```

Result: exit code `0` (118.9 s).

`Ar20FiniteBase.lean` also sets `autoImplicit false` and `relaxedAutoImplicit false`
inside the file.  Full stdout/stderr is in `Ar20FiniteBase_compile.out`.

Axiom audit (`#print axioms Conjectures.TriangleLogSaving.FINITE_BASE`):

```
'Conjectures.TriangleLogSaving.FINITE_BASE' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No `Lean.ofReduceBool` / `Lean.trustCompiler` axiom is present: all 21 finite
certificates are checked by kernel reduction (`decide`), not compiler evaluation.
The only additional imported axioms are the three standard ones above.
