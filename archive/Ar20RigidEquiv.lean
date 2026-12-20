import Ar20Endpoint

/-!
# AR20: `Rigid m` is equivalent to `KernelSupportRigid (primePoly m)`

`kernelSupportRigid_of_rigid` (in `Ar20Endpoint.lean`) proves one direction.
Here we prove the converse.  The point is that the all-row distance kernel of
`S_m` is exactly the reciprocal-symmetry kernel of `A = primePoly m`, and
`KernelSupportRigid A` says that the only kernel elements with support inside
`support A` are `0` and `A`, i.e. the only vectors supported on `S_m`
orthogonal to all distance rows are `0` and `1_{S_m}`.

The only non-formal input is the coefficient computation `dpair_eq_coeff`:
the equations `dpair S v k = 0` for `1 ≤ k ≤ D` say that the two products
`E * A.reverse` and `reflect D E * A` agree in coefficients `0, ..., D-1`.
They are padded reverses of each other at the common degree `2D` (this is
`reflect (D + D) (E * A.reverse) = reflect D E * A`), so the lower half of
the coefficients determines the whole polynomial.  Hence the reciprocal
symmetry equation holds, and `eq_zero_or_eq_of_kernelSupportRigid` finishes.
-/

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

/-- If `R` is the degree-`N` reflection of `L` and `L`, `R` have degree at
most `N`, then agreement of the coefficients in the lower half
(`2 * i ≤ N`) forces `L = R`. -/
theorem eq_of_eq_reflect_of_coeff_eq_low {N : ℕ} {L R : F2[X]}
    (hR : R = reflect N L) (hLdeg : L.natDegree ≤ N) (hRdeg : R.natDegree ≤ N)
    (hlow : ∀ i : ℕ, 2 * i ≤ N → L.coeff i = R.coeff i) : L = R := by
  ext i
  by_cases hhalf : 2 * i ≤ N
  · exact hlow i hhalf
  · by_cases hiN : i ≤ N
    · have hj : N - i < i := by omega
      have hjN : N - i ≤ N := by omega
      have hlowj : 2 * (N - i) ≤ N := by omega
      have hRi : R.coeff i = L.coeff (N - i) := by
        rw [hR, Polynomial.coeff_reflect, Polynomial.revAt_le hiN]
      have hRj : R.coeff (N - i) = L.coeff i := by
        rw [hR, Polynomial.coeff_reflect, Polynomial.revAt_le hjN]
        congr 1
        omega
      calc L.coeff i = R.coeff (N - i) := hRj.symm
        _ = L.coeff (N - i) := (hlow (N - i) hlowj).symm
        _ = R.coeff i := hRi.symm
    · have hLi : L.coeff i = 0 :=
        Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
      have hRi : R.coeff i = 0 :=
        Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
      rw [hLi, hRi]

/--
**Converse direction.**  For `m ≥ 2`, the polynomial support-exclusion
statement `KernelSupportRigid (primePoly m)` implies the all-row distance
kernel rigidity `Rigid m`.
-/
theorem rigid_of_kernelSupportRigid {m : ℕ} (hm : 2 ≤ m)
    (hrigid : KernelSupportRigid (primePoly m)) : Rigid m := by
  classical
  unfold Rigid KerConst
  intro v hsupp hv
  let S : Finset ℕ := shiftedExponents m
  let D : ℕ := topPoint m
  let A : F2[X] := primePoly m
  let T : Finset ℕ := S.filter (fun p => v p = 1)
  let E : F2[X] := polyOf T
  have hDbound : ∀ q ∈ S, q ≤ D := fun q hq => le_topPoint (by omega) hq
  have hAD : A.natDegree = D := natDegree_primePoly hm
  have hAcoeff : ∀ n : ℕ, A.coeff n = if n ∈ S then (1 : F2) else 0 := by
    intro n
    simp [A, primePoly, S, polyOf_coeff]
  have hAne : A ≠ 0 := primePoly_ne_zero_of_ge hm
  have hA0 : A.coeff 0 = 1 := by
    rw [hAcoeff 0]
    have h0 : 0 ∈ S := shiftedExponents_zero_mem hm
    simp [h0]
  have hArev : A.reverse = reflect D A := by
    rw [Polynomial.reverse, hAD]
  have hrevdeg : A.reverse.natDegree ≤ D := by
    have h := Polynomial.reverse_natDegree_le A
    omega
  -- Degree bound for the candidate kernel polynomial.
  have hEdegD : E.natDegree ≤ D := by
    rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
    intro n hn
    dsimp only [E]
    rw [polyOf_coeff]
    have hnS : n ∉ S := by
      intro hmem
      have := hDbound n hmem
      omega
    have hnT : n ∉ T := fun hmem => hnS (Finset.mem_filter.mp hmem).1
    simp [hnT]
  -- Support containment.
  have hsub : ∀ e : ℕ, E.coeff e = 1 → A.coeff e = 1 := by
    intro e he
    dsimp only [E] at he
    rw [polyOf_coeff] at he
    have heT : e ∈ T := by
      by_contra hnot
      simp [hnot] at he
    have heS : e ∈ S := (Finset.mem_filter.mp heT).1
    rw [hAcoeff e, if_pos heS]
  -- The two products whose lower-half coefficients are the distance pairings.
  let L : F2[X] := E * A.reverse
  let R : F2[X] := reflect D E * A
  have hArevP : reflect D (polyOf S) = A.reverse := by
    rw [hArev]
    congr 1
  have hpolyS : polyOf S = A := by
    simp [A, primePoly, S]
  have hlow : ∀ i : ℕ, i ≤ D → L.coeff i = R.coeff i := by
    intro i hi
    by_cases hiD : i = D
    · -- The middle coefficient is fixed by the reflection relation.
      subst hiD
      have hRL : R = reflect (D + D) L := by
        dsimp [R, L]
        rw [Polynomial.reflect_mul E A.reverse hEdegD hrevdeg]
        have hrefrev : reflect D A.reverse = A := by
          rw [hArev, Polynomial.reflect_reflect]
        rw [hrefrev]
      rw [hRL, Polynomial.coeff_reflect, Polynomial.revAt_le (by omega : D ≤ D + D)]
      congr 1
      omega
    · have hlt : i < D := Nat.lt_of_le_of_ne hi hiD
      have hk0 : 0 < D - i := by omega
      have hkle : D - i ≤ D := by omega
      have hk : D - (D - i) = i := by omega
      have hdp := hv (D - i) hk0
      have hcoeff := dpair_eq_coeff (S := S) (D := D) hDbound hk0 hkle v
      rw [hdp] at hcoeff
      -- `hcoeff : 0 = coeff₁ + coeff₂`.
      have hcoeff' : L.coeff i + R.coeff i = 0 := by
        have hsum :
            (polyOf T * reflect D (polyOf S)).coeff (D - (D - i)) +
              (reflect D (polyOf T) * polyOf S).coeff (D - (D - i)) = 0 :=
          hcoeff.symm
        rw [hk, hArevP, hpolyS] at hsum
        simpa [L, R, E] using hsum
      exact (CharTwo.add_eq_zero.mp hcoeff')
  have hRL : R = reflect (D + D) L := by
    dsimp [R, L]
    rw [Polynomial.reflect_mul E A.reverse hEdegD hrevdeg]
    have hrefrev : reflect D A.reverse = A := by
      rw [hArev, Polynomial.reflect_reflect]
    rw [hrefrev]
  have hLdeg : L.natDegree ≤ D + D := by
    dsimp [L]
    exact Polynomial.natDegree_mul_le_of_le hEdegD hrevdeg
  have hRdeg : R.natDegree ≤ D + D := by
    dsimp [R]
    have hreflDeg : (reflect D E).natDegree ≤ D := by
      have h := Polynomial.natDegree_reflect_le (N := D) (p := E)
      exact le_trans h (max_le le_rfl hEdegD)
    exact Polynomial.natDegree_mul_le_of_le hreflDeg (le_of_eq hAD)
  have hLR : L = R := by
    apply eq_of_eq_reflect_of_coeff_eq_low (N := D + D) hRL hLdeg hRdeg
    intro i h2i
    exact hlow i (by omega)
  have hker : E * A.reverse = reflect A.natDegree E * A := by
    have hLR' : E * A.reverse = reflect D E * A := hLR
    simpa [hAD] using hLR'
  have htriv := eq_zero_or_eq_of_kernelSupportRigid hAne hA0 hrigid
    (by simpa [hAD] using hEdegD) hker hsub
  rcases htriv with hE0 | hEA
  · refine ⟨0, ?_⟩
    intro p hp
    by_contra hne
    have hv1 : v p = 1 := F2_eq_one_of_ne_zero hne
    have hpT : p ∈ T := Finset.mem_filter.mpr ⟨hp, hv1⟩
    have hcoef : E.coeff p = 1 := by
      dsimp only [E]
      rw [polyOf_coeff]
      simp [hpT]
    rw [hE0] at hcoef
    simp at hcoef
  · refine ⟨1, ?_⟩
    intro p hp
    have hAp : A.coeff p = 1 := by
      rw [hAcoeff p, if_pos hp]
    have hEp : E.coeff p = 1 := by
      rw [hEA]
      exact hAp
    dsimp only [E] at hEp
    rw [polyOf_coeff] at hEp
    have hpT : p ∈ T := by
      by_contra hnot
      simp [hnot] at hEp
    exact (Finset.mem_filter.mp hpT).2

/--
**Equivalence of the two formulations of actual-prefix rigidity**, for
`m ≥ 9` (the range of the frozen AR20 statement).
-/
theorem rigid_iff_kernelSupportRigid {m : ℕ} (hm : 9 ≤ m) :
    Rigid m ↔ KernelSupportRigid (primePoly m) :=
  ⟨kernelSupportRigid_of_rigid hm, rigid_of_kernelSupportRigid (by omega)⟩

/-- A single `KernelSupportRigid` check at an actual prefix is literally a
`Rigid` check (and conversely). -/
theorem rigid_of_largecheck {m : ℕ} (hm : 9 ≤ m)
    (h : KernelSupportRigid (primePoly m)) : Rigid m :=
  (rigid_iff_kernelSupportRigid hm).mpr h

/-- `Rigid` at every actual prefix is equivalent to `KernelSupportRigid` at
every actual prefix. -/
theorem forall_rigid_iff_forall_kernelSupportRigid :
    (∀ m : ℕ, 9 ≤ m → Rigid m) ↔
      ∀ m : ℕ, 9 ≤ m → KernelSupportRigid (primePoly m) := by
  constructor
  · intro h m hm
    exact kernelSupportRigid_of_rigid hm (h m hm)
  · intro h m hm
    exact (rigid_iff_kernelSupportRigid hm).mpr (h m hm)

end Conjectures.TriangleLogSaving

#print axioms Conjectures.TriangleLogSaving.rigid_of_kernelSupportRigid
#print axioms Conjectures.TriangleLogSaving.rigid_iff_kernelSupportRigid
#print axioms Conjectures.TriangleLogSaving.forall_rigid_iff_forall_kernelSupportRigid
