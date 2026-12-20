import Ar20Mod3
import Ar20Final

/-!
# AR20: the kernel/support conditional theorem

This file isolates the exact residual hypothesis left by
`Ar20Kernel.reciprocal_kernel_parameterization` and closes the architectural
implication to the frozen AR20 statement.

For `A = primePoly m`, put `H = gcd A A.reverse`, `h = natDegree H` and
`A0 = A / H`.  Every polynomial in the reciprocal kernel is `A0 * G` with
`reflect h G = G` and `natDegree G ≤ h`.  `KernelSupportRigid A` is the
statement that, in addition, support containment `supp (A0 * G) ⊆ supp A`
forces `G = 0` or `G = H`.

The main theorem `crossing_even_of_kernelSupportRigid` proves that this
support-exclusion statement for `primePoly m` implies the literal (finite
set) AR20 statement at `m`, for every `m ≥ 9`, using the already verified
chain `bridge_of_crossing_even` and `kernel_eq_of_bridge`.

`KernelWindowRigid A N` is the same support-exclusion statement restricted
to a finite window of exponents `e ≤ N`.  `kernelSupportRigid_of_window`
shows that a window which reaches `natDegree A` is enough.  Thus the literal
low-window rank lemma for the fixed prime prefix (at window `N`) gives
`KernelSupportRigid`, provided the window also covers the degree of `A`.
The unconditional content here is exactly the architectural implication,
not the open rank lemma itself.
-/

open scoped Classical BigOperators
open Polynomial

namespace Conjectures.TriangleLogSaving

/--
`KernelSupportRigid A` is the support-exclusion residual for the kernel of
the reciprocal symmetry equation of `A`:

if `H = gcd A A.reverse`, `A0 = A / H`, and `G` is symmetric about `h / 2`
(`h = natDegree H`) with `natDegree G ≤ h`, and every coefficient of `A0 * G`
which is nonzero is also a nonzero coefficient of `A`, then `G` is `0` or
`H`.
-/
def KernelSupportRigid (A : F2[X]) : Prop :=
  let H := gcd A A.reverse
  let A0 := A / H
  ∀ G : F2[X],
    reflect H.natDegree G = G →
    G.natDegree ≤ H.natDegree →
    (∀ e : ℕ, (A0 * G).coeff e = 1 → A.coeff e = 1) →
    G = 0 ∨ G = H

/--
Finite-window version of `KernelSupportRigid`: support containment is only
required at exponents `e ≤ N`.
-/
def KernelWindowRigid (A : F2[X]) (N : ℕ) : Prop :=
  let H := gcd A A.reverse
  let A0 := A / H
  ∀ G : F2[X],
    reflect H.natDegree G = G →
    G.natDegree ≤ H.natDegree →
    (∀ e : ℕ, e ≤ N → (A0 * G).coeff e = 1 → A.coeff e = 1) →
    G = 0 ∨ G = H

/--
Finite-window support exclusion implies full support exclusion: a candidate
with support contained in `A` automatically satisfies the window condition.
No coverage hypothesis on `N` is needed.
-/
theorem kernelSupportRigid_of_window
    {A : F2[X]} {N : ℕ} (_hA : A ≠ 0)
    (hw : KernelWindowRigid A N) :
    KernelSupportRigid A := by
  intro G hGsym hGdeg hsub
  exact hw G hGsym hGdeg (fun e _ hcoeff => hsub e hcoeff)

/--
The kernel support-exclusion theorem for a general `A`: a nonzero reciprocal
kernel element whose support is contained in the support of `A` is `A`
itself.
-/
theorem eq_zero_or_eq_of_kernelSupportRigid
    {A E : F2[X]} (hA : A ≠ 0) (hA0 : A.coeff 0 = 1)
    (hrigid : KernelSupportRigid A)
    (hEdeg : E.natDegree ≤ A.natDegree)
    (hker : E * A.reverse = reflect A.natDegree E * A)
    (hsub : ∀ e : ℕ, E.coeff e = 1 → A.coeff e = 1) :
    E = 0 ∨ E = A := by
  by_cases hE0 : E = 0
  · exact Or.inl hE0
  · right
    let H := gcd A A.reverse
    let A0 := A / H
    have hHne : H ≠ 0 := by
      intro hH
      have hdvd : H ∣ A := gcd_dvd_left A A.reverse
      exact hA (by simpa [H, hH] using hdvd)
    obtain ⟨G, hEG, hGsym, hGne, hGdeg⟩ :=
      reciprocal_kernel_parameterization hA hA0 hE0 hEdeg hker
    have hsubG : ∀ e : ℕ, (A0 * G).coeff e = 1 → A.coeff e = 1 := by
      intro e he
      apply hsub e
      rw [hEG]
      exact he
    rcases hrigid G (by simpa [H] using hGsym) (by simpa [H] using hGdeg) hsubG with
      hG0 | hGH
    · exact (hGne hG0).elim
    · rw [hEG, hGH]
      simpa [A0, H, mul_comm] using
        (EuclideanDomain.mul_div_cancel' hHne (gcd_dvd_left A A.reverse))

/--
Conditional AR20 at a fixed `m`: the support-exclusion statement for the
actual prime polynomial `primePoly m` implies the literal frozen cut-count
statement at `m` (for every `m ≥ 9`).
-/
theorem crossing_even_of_kernelSupportRigid
    {m : ℕ} (hm : 9 ≤ m) (hrigid : KernelSupportRigid (primePoly m))
    (V : Finset ℕ) (hV : V ⊆ primeSet m)
    (hcross : ∀ k : ℕ, 0 < k →
      Even (((primeSet m).filter
        (fun p => p + k ∈ primeSet m ∧ ¬ (p ∈ V ↔ p + k ∈ V))).card)) :
    V = ∅ ∨ V = primeSet m := by
  by_cases hVempty : V = ∅
  · exact Or.inl hVempty
  · right
    let E := subsetPoly m V
    have hVne : V.Nonempty := Finset.nonempty_iff_ne_empty.mpr hVempty
    have hWne : (V.image (fun p => (p - 3) / 2)).Nonempty := by
      rcases hVne with ⟨v, hv⟩
      exact ⟨(v - 3) / 2, Finset.mem_image.mpr ⟨v, hv, rfl⟩⟩
    have hEne : E ≠ 0 := by
      simpa [E, subsetPoly] using polyOf_ne_zero_of_nonempty hWne
    have hAne : primePoly m ≠ 0 := by
      apply polyOf_ne_zero_of_nonempty
      rcases primeSet_nonempty_of_pos (m := m) (by omega) with ⟨p, hp⟩
      exact ⟨(p - 3) / 2, Finset.mem_image.mpr ⟨p, hp, rfl⟩⟩
    have hA0coeff : (primePoly m).coeff 0 = 1 := by
      rw [primePoly, polyOf_coeff]
      have hmem : 0 ∈ shiftedExponents m := by
        have h3 : 3 ∈ primeSet m := by
          simp only [primeSet, Finset.mem_image, Finset.mem_Ico]
          refine ⟨1, ⟨by norm_num, by omega⟩, ?_⟩
          exact Nat.nth_prime_one_eq_three
        exact Finset.mem_image.mpr ⟨3, h3, by norm_num⟩
      simp [hmem]
    have hsym := bridge_of_crossing_even hm hV hcross
    have hEdeg : E.natDegree ≤ (primePoly m).natDegree := by
      rw [Polynomial.natDegree_le_iff_coeff_eq_zero]
      intro n hn
      by_contra hne
      have hcoeff1 : E.coeff n = 1 := F2_eq_one_of_ne_zero hne
      have hEc : (polyOf (V.image (fun p => (p - 3) / 2))).coeff n = 1 := by
        simpa [E, subsetPoly] using hcoeff1
      rw [polyOf_coeff] at hEc
      have hmem : n ∈ V.image (fun p => (p - 3) / 2) := by
        by_contra hnot
        simp [hnot] at hEc
      have hmemS : n ∈ shiftedExponents m := by
        rcases Finset.mem_image.mp hmem with ⟨p, hpV, hpn⟩
        subst hpn
        exact Finset.mem_image.mpr ⟨p, hV hpV, rfl⟩
      have hcoeffA : (primePoly m).coeff n = 1 := by
        rw [primePoly, polyOf_coeff]
        simp [hmemS]
      have hzero : (primePoly m).coeff n = 0 :=
        Polynomial.coeff_eq_zero_of_natDegree_lt hn
      rw [hzero] at hcoeffA
      exact zero_ne_one hcoeffA
    have hker := kernel_eq_of_bridge hEdeg hsym
    have hsub : ∀ e : ℕ, E.coeff e = 1 → (primePoly m).coeff e = 1 := by
      intro e he
      have hEe : (polyOf (V.image (fun p => (p - 3) / 2))).coeff e = 1 := by
        simpa [E, subsetPoly] using he
      rw [polyOf_coeff] at hEe
      have hmem : e ∈ V.image (fun p => (p - 3) / 2) := by
        by_contra hnot
        simp [hnot] at hEe
      have hmemS : e ∈ shiftedExponents m := by
        rcases Finset.mem_image.mp hmem with ⟨p, hpV, hpe⟩
        subst hpe
        exact Finset.mem_image.mpr ⟨p, hV hpV, rfl⟩
      rw [primePoly, polyOf_coeff]
      simp [hmemS]
    have htriv := eq_zero_or_eq_of_kernelSupportRigid hAne hA0coeff hrigid
      hEdeg hker hsub
    rcases htriv with hE0 | hEA
    · exact (hEne hE0).elim
    · have hEA' : E = primePoly m := hEA
      apply Finset.Subset.antisymm hV
      intro p hp
      have hpodd : Odd p := mem_primeSet_odd hp
      have hp3 : 3 ≤ p := mem_primeSet_ge_three hp
      have hleft : (p - 3) / 2 ∈ shiftedExponents m ↔ p ∈ primeSet m :=
        halfShift_mem_shiftedExponents_iff hpodd hp3
      have hright : (p - 3) / 2 ∈ V.image (fun p => (p - 3) / 2) ↔ p ∈ V :=
        halfShift_mem_image_iff hV hpodd hp3
      have hco := congrArg (fun f : F2[X] => f.coeff ((p - 3) / 2)) (by simpa [E] using hEA')
      simp only [subsetPoly, primePoly, polyOf_coeff] at hco
      simp only [hright, hleft, hp, ite_true] at hco
      by_contra hpV
      simp [hpV] at hco

/--
Architectural conditional theorem: if the support-exclusion residual holds
for every actual prime polynomial `primePoly m` with `m ≥ 9`, then the
frozen AR20 statement holds for every `m ≥ 9`.
-/
theorem ar20_of_kernelSupportRigid
    (hrigid : ∀ m : ℕ, 9 ≤ m → KernelSupportRigid (primePoly m)) :
    ∀ m : ℕ, 9 ≤ m →
      let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
      ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
        Even ((S.filter fun p => p + k ∈ S ∧ ¬ (p ∈ V ↔ p + k ∈ V)).card)) →
      V = ∅ ∨ V = S := by
  intro m hm S V hVmem hcross
  have hV : V ⊆ primeSet m := Finset.mem_powerset.mp hVmem
  exact crossing_even_of_kernelSupportRigid hm (hrigid m hm) V hV hcross

/--
The conditional statement directly in terms of the finite-window predicate:
for each `m ≥ 9` it suffices that the low-window rank conclusion holds at
`N = max 56 (2 * h)`, where `h` is the degree of `gcd (primePoly m)
(primePoly m).reverse`.  No degree-coverage hypothesis is required.
-/
theorem ar20_of_lowWindowRigid
    (hwin : ∀ m : ℕ, 9 ≤ m →
      KernelWindowRigid (primePoly m)
        (max 56 (2 * (gcd (primePoly m) (primePoly m).reverse).natDegree))) :
    ∀ m : ℕ, 9 ≤ m →
      let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
      ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
        Even ((S.filter fun p => p + k ∈ S ∧ ¬ (p ∈ V ↔ p + k ∈ V)).card)) →
      V = ∅ ∨ V = S := by
  apply ar20_of_kernelSupportRigid
  intro m hm
  have hAne : primePoly m ≠ 0 := by
    apply polyOf_ne_zero_of_nonempty
    rcases primeSet_nonempty_of_pos (m := m) (by omega) with ⟨p, hp⟩
    exact ⟨(p - 3) / 2, Finset.mem_image.mpr ⟨p, hp, rfl⟩⟩
  exact kernelSupportRigid_of_window hAne (hwin m hm)

end Conjectures.TriangleLogSaving
