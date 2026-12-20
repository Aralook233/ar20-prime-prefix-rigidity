import Ar20Endpoint

/-!
# The finite base `9 ≤ m < 30` for the AR20 endpoint

For each of the 21 prime-prefix sets `S_m = shiftedExponents m` we give a
finite certificate that the distance rows span the even-weight subspace.
The certificate is a list of pairs `(p, ks)`: the F₂-sum of the rows `k ∈ ks`
is the indicator of `{0,p}` on `S_m`.  `kerConst_of_certOK` turns these
finite identities into `KerConst S_m`, and `FINITE_BASE` supplies all cases
needed by `Ar20Endpoint.FiniteBase`.

Every certificate is checked by kernel reduction (`decide`), with no
compiler-trusted evaluation and no new assumptions.
-/

namespace Conjectures.TriangleLogSaving

set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxRecDepth 20000


/-- The primes with indices 1 through 28. -/
def primePrefix : List ℕ := [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109]

/-- The corresponding exponents `(p - 3)/2`. -/
def expPrefix : List ℕ := primePrefix.map (fun p => (p - 3) / 2)


theorem nth_prime_fb_1 : Nat.nth Nat.Prime 1 = 3 := by
  rw [show 1 = Nat.count Nat.Prime 3 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_2 : Nat.nth Nat.Prime 2 = 5 := by
  rw [show 2 = Nat.count Nat.Prime 5 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_3 : Nat.nth Nat.Prime 3 = 7 := by
  rw [show 3 = Nat.count Nat.Prime 7 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_4 : Nat.nth Nat.Prime 4 = 11 := by
  rw [show 4 = Nat.count Nat.Prime 11 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_5 : Nat.nth Nat.Prime 5 = 13 := by
  rw [show 5 = Nat.count Nat.Prime 13 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_6 : Nat.nth Nat.Prime 6 = 17 := by
  rw [show 6 = Nat.count Nat.Prime 17 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_7 : Nat.nth Nat.Prime 7 = 19 := by
  rw [show 7 = Nat.count Nat.Prime 19 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_8 : Nat.nth Nat.Prime 8 = 23 := by
  rw [show 8 = Nat.count Nat.Prime 23 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_9 : Nat.nth Nat.Prime 9 = 29 := by
  rw [show 9 = Nat.count Nat.Prime 29 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_10 : Nat.nth Nat.Prime 10 = 31 := by
  rw [show 10 = Nat.count Nat.Prime 31 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_11 : Nat.nth Nat.Prime 11 = 37 := by
  rw [show 11 = Nat.count Nat.Prime 37 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_12 : Nat.nth Nat.Prime 12 = 41 := by
  rw [show 12 = Nat.count Nat.Prime 41 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_13 : Nat.nth Nat.Prime 13 = 43 := by
  rw [show 13 = Nat.count Nat.Prime 43 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_14 : Nat.nth Nat.Prime 14 = 47 := by
  rw [show 14 = Nat.count Nat.Prime 47 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_15 : Nat.nth Nat.Prime 15 = 53 := by
  rw [show 15 = Nat.count Nat.Prime 53 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_16 : Nat.nth Nat.Prime 16 = 59 := by
  rw [show 16 = Nat.count Nat.Prime 59 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_17 : Nat.nth Nat.Prime 17 = 61 := by
  rw [show 17 = Nat.count Nat.Prime 61 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_18 : Nat.nth Nat.Prime 18 = 67 := by
  rw [show 18 = Nat.count Nat.Prime 67 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_19 : Nat.nth Nat.Prime 19 = 71 := by
  rw [show 19 = Nat.count Nat.Prime 71 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_20 : Nat.nth Nat.Prime 20 = 73 := by
  rw [show 20 = Nat.count Nat.Prime 73 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_21 : Nat.nth Nat.Prime 21 = 79 := by
  rw [show 21 = Nat.count Nat.Prime 79 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_22 : Nat.nth Nat.Prime 22 = 83 := by
  rw [show 22 = Nat.count Nat.Prime 83 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_23 : Nat.nth Nat.Prime 23 = 89 := by
  rw [show 23 = Nat.count Nat.Prime 89 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_24 : Nat.nth Nat.Prime 24 = 97 := by
  rw [show 24 = Nat.count Nat.Prime 97 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_25 : Nat.nth Nat.Prime 25 = 101 := by
  rw [show 25 = Nat.count Nat.Prime 101 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_26 : Nat.nth Nat.Prime 26 = 103 := by
  rw [show 26 = Nat.count Nat.Prime 103 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_27 : Nat.nth Nat.Prime 27 = 107 := by
  rw [show 27 = Nat.count Nat.Prime 107 by decide]
  exact Nat.nth_count (by norm_num)
theorem nth_prime_fb_28 : Nat.nth Nat.Prime 28 = 109 := by
  rw [show 28 = Nat.count Nat.Prime 109 by decide]
  exact Nat.nth_count (by norm_num)

attribute [simp] nth_prime_fb_1 nth_prime_fb_2 nth_prime_fb_3 nth_prime_fb_4 nth_prime_fb_5 nth_prime_fb_6 nth_prime_fb_7 nth_prime_fb_8 nth_prime_fb_9 nth_prime_fb_10 nth_prime_fb_11 nth_prime_fb_12 nth_prime_fb_13 nth_prime_fb_14 nth_prime_fb_15 nth_prime_fb_16 nth_prime_fb_17 nth_prime_fb_18 nth_prime_fb_19 nth_prime_fb_20 nth_prime_fb_21 nth_prime_fb_22 nth_prime_fb_23 nth_prime_fb_24 nth_prime_fb_25 nth_prime_fb_26 nth_prime_fb_27 nth_prime_fb_28

lemma nth_prime_fb {i : ℕ} (h1 : 1 ≤ i) (h2 : i ≤ 28) :
    Nat.nth Nat.Prime i = primePrefix.getD (i - 1) 0 := by
  interval_cases i <;> simp [primePrefix]

lemma shiftedExponents_eq_prefix {m : ℕ} (hm1 : 1 ≤ m) (hm29 : m ≤ 29) :
    shiftedExponents m = (expPrefix.take (m - 1)).toFinset := by
  ext n
  simp only [shiftedExponents, primeSet, Finset.mem_image, Finset.mem_Ico,
    List.mem_toFinset, List.mem_take_iff_getElem]
  constructor
  · rintro ⟨p, ⟨i, hi, rfl⟩, rfl⟩
    have hpi : i ≤ 28 := by omega
    have hval := nth_prime_fb hi.1 hpi
    refine ⟨i - 1, ?_, ?_⟩
    · simp [expPrefix, primePrefix]
      omega
    · simp only [expPrefix, List.getElem_map, hval]
      have hget : primePrefix.getD (i - 1) 0 = primePrefix[i - 1]'(by simp [primePrefix]; omega) := by
        rw [List.getD_eq_getElem _ _ (by simp [primePrefix]; omega)]
      rw [hget]
  · rintro ⟨j, hj, rfl⟩
    refine ⟨Nat.nth Nat.Prime (j + 1), ?_, ?_⟩
    · exact ⟨j + 1, ⟨by omega, by omega⟩, rfl⟩
    · have h := nth_prime_fb (i := j + 1) (by omega) (by omega)
      have hlt : j < 28 := by simp [expPrefix, primePrefix] at hj; omega
      have hget : primePrefix.getD (j + 1 - 1) 0 = primePrefix[j]'(by simp [primePrefix]; omega) := by
        rw [List.getD_eq_getElem _ _ (by simp [primePrefix]; omega)]
        simp
      rw [h, hget]
      simp [expPrefix]


noncomputable def rowComb (S : Finset ℕ) (ks : List ℕ) (q : ℕ) : F2 :=
  (ks.map (fun k => drow S k q)).sum

noncomputable def CertOK (S : Finset ℕ) (b : ℕ) (cert : List (ℕ × List ℕ)) : Prop :=
  (∀ z ∈ cert, z.1 ∈ S ∧ z.1 ≠ b ∧ (∀ k ∈ z.2, 0 < k) ∧
     ∀ q ∈ S, rowComb S z.2 q = if q = z.1 ∨ q = b then (1 : F2) else 0) ∧
  (∀ p ∈ S, p ≠ b → p ∈ cert.map Prod.fst)

noncomputable instance (S : Finset ℕ) (b : ℕ) (cert : List (ℕ × List ℕ)) : Decidable (CertOK S b cert) := by
  unfold CertOK
  infer_instance

lemma kerConst_of_certOK {S : Finset ℕ} {b : ℕ} {cert : List (ℕ × List ℕ)}
    (hb : b ∈ S) (hcert : CertOK S b cert) : KerConst S := by
  intro v hsupp hker
  let w : ℕ → F2 := fun p => v p + v b
  have hwb : w b = 0 := by
    change v b + v b = (0 : F2)
    exact CharTwo.add_self_eq_zero _
  have hwker : ∀ k : ℕ, 0 < k → dpair S w k = 0 := by
    intro k hk
    have hsum : dpair S w k = dpair S v k + v b * ∑ p ∈ S, drow S k p := by
      unfold dpair w
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro p hp
      ring
    rw [hsum, hker k hk, sum_drow_eq_zero S hk]
    simp
  have hexch : ∀ ks : List ℕ,
      (ks.map (fun k => dpair S w k)).sum =
        ∑ q ∈ S, w q * rowComb S ks q := by
    intro ks
    induction ks with
    | nil => simp [rowComb]
    | cons k t ih =>
        simp only [List.map_cons, List.sum_cons]
        rw [ih]
        unfold dpair rowComb
        simp only [List.map_cons, List.sum_cons]
        rw [← Finset.sum_add_distrib]
        apply Finset.sum_congr rfl
        intro q hq
        ring
  have hzero : ∀ (l : List ℕ), (∀ k ∈ l, 0 < k) →
      (l.map (fun k => dpair S w k)).sum = 0 := by
    intro l hl
    induction l with
    | nil => simp
    | cons k t ih =>
        simp only [List.map_cons, List.sum_cons]
        rw [hwker k (hl k (by simp)),
          ih (fun k' hk' => hl k' (by simp [hk']))]
        simp
  have hw0 : ∀ p ∈ S, w p = 0 := by
    intro p hp
    by_cases hpb : p = b
    · subst hpb
      exact hwb
    · have hmem : p ∈ cert.map Prod.fst := hcert.2 p hp hpb
      rw [List.mem_map] at hmem
      rcases hmem with ⟨z, hz, hzp⟩
      have hz' := hcert.1 z hz
      have hkspos : ∀ k ∈ z.2, 0 < k := hz'.2.2.1
      have hrow : ∀ q ∈ S, rowComb S z.2 q =
          if q = z.1 ∨ q = b then (1 : F2) else 0 := hz'.2.2.2
      have hz1 : z.1 = p := hzp
      have hzero' : (z.2.map (fun k => dpair S w k)).sum = 0 := hzero z.2 hkspos
      rw [hexch z.2] at hzero'
      have hrows : (∑ q ∈ S, w q * rowComb S z.2 q) = w p := by
        have hcongr : (∑ q ∈ S, w q * rowComb S z.2 q) =
            ∑ q ∈ S, w q * (if q = p ∨ q = b then (1 : F2) else 0) := by
          apply Finset.sum_congr rfl
          intro q hq
          rw [hrow q hq, hz1]
        rw [hcongr]
        have hsplit : (∑ q ∈ S, w q * (if q = p ∨ q = b then (1 : F2) else 0))
            = (∑ q ∈ S, if q = p then w q else 0) +
              (∑ q ∈ S, if q = b then w q else 0) := by
          rw [← Finset.sum_add_distrib]
          apply Finset.sum_congr rfl
          intro q hq
          by_cases hqp : q = p
          · subst hqp
            simp [hpb]
          · by_cases hqb : q = b
            · subst hqb
              simp [hqp]
            · simp [hqp, hqb]
        rw [hsplit, Finset.sum_ite_eq', Finset.sum_ite_eq' S b, ite_eq_left hp,
          ite_eq_left hb, hwb, add_zero]
      rw [hrows] at hzero'
      exact hzero'
  refine ⟨v b, ?_⟩
  intro p hp
  have hwp := hw0 p hp
  have hvb : v p + v b = 0 := by simpa [w] using hwp
  have h := congrArg (fun x : F2 => x + v b) hvb
  have hbb : v b + v b = (0 : F2) := CharTwo.add_self_eq_zero _
  rw [add_assoc, hbb, add_zero, zero_add] at h
  exact h


/-! ### Turning the finite certificates into `Rigid` -/

def cert9 : List (ℕ × List ℕ) :=
  [(1, [3, 8]),
   (2, [1, 4, 6, 8]),
   (4, [1, 2, 3, 5, 6]),
   (5, [1, 2, 3, 4]),
   (7, [1, 2, 5]),
   (8, [1, 2, 8]),
   (10, [2, 4, 6, 8])]

def cert10 : List (ℕ × List ℕ) :=
  [(1, [2, 4, 6, 7, 11]),
   (2, [1, 4, 5, 6]),
   (4, [2, 3, 4, 5]),
   (5, [3, 4, 11]),
   (7, [3, 7, 11]),
   (8, [2, 3, 4, 6, 7]),
   (10, [2, 4, 5, 6]),
   (13, [1, 4, 5, 6, 11])]

def cert11 : List (ℕ × List ℕ) :=
  [(1, [3, 4, 7, 8]),
   (2, [1, 2, 3, 4, 6, 9]),
   (4, [1, 2, 3, 4, 6, 7, 8]),
   (5, [1, 2, 3, 4]),
   (7, [1, 2, 3, 4, 5, 8]),
   (8, [2, 4, 5, 6]),
   (10, [1, 2, 3, 7]),
   (13, [1, 3, 4, 5, 7, 8, 9]),
   (14, [2, 3, 5, 6, 8])]

def cert12 : List (ℕ × List ℕ) :=
  [(1, [1, 2, 4, 6, 9]),
   (2, [2, 5, 7, 9]),
   (4, [4, 9]),
   (5, [2, 4, 5, 9, 11]),
   (7, [2, 4, 8, 9, 11]),
   (8, [2, 3, 4, 5, 7, 8, 9, 11]),
   (10, [3, 7, 11]),
   (13, [2, 5, 7, 9, 11]),
   (14, [1, 2, 3, 7]),
   (17, [2, 3, 5, 6, 8])]

def cert13 : List (ℕ × List ℕ) :=
  [(1, [1, 2, 7, 11]),
   (2, [2, 6, 11, 12]),
   (4, [1, 5, 8, 11]),
   (5, [1, 4, 5, 9]),
   (7, [2, 3, 4, 6, 7]),
   (8, [1, 3, 4, 5, 7, 8, 9]),
   (10, [1, 2, 3, 5, 6, 9, 11, 12]),
   (13, [1, 5, 7, 9]),
   (14, [1, 4, 7, 9, 12]),
   (17, [6, 8, 9]),
   (19, [2, 3, 4, 6, 8, 12])]

def cert14 : List (ℕ × List ℕ) :=
  [(1, [4, 8, 9, 10, 12]),
   (2, [3, 5, 8, 9, 10]),
   (4, [3, 5, 6, 7, 8, 11, 12]),
   (5, [3, 4, 5, 6, 7, 9, 12]),
   (7, [3, 5, 7, 9, 10, 11, 12]),
   (8, [1, 2, 3, 4, 5, 7, 12]),
   (10, [1, 3, 4, 6, 8, 11, 12]),
   (13, [2, 4, 5, 8, 10, 11, 12]),
   (14, [1, 4, 6, 7, 8, 9, 10, 11]),
   (17, [1, 3, 4, 5, 6, 7, 9, 10, 11, 12]),
   (19, [1, 5, 7, 9]),
   (20, [3, 5, 6, 9, 12])]

def cert15 : List (ℕ × List ℕ) :=
  [(1, [4, 5, 7, 12]),
   (2, [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14]),
   (4, [2, 3, 5, 6, 7, 9, 11]),
   (5, [1, 2, 3, 4, 6, 10, 12, 14]),
   (7, [1, 2, 3, 11, 12, 14]),
   (8, [2, 8, 10, 11]),
   (10, [2, 10, 14]),
   (13, [1, 4, 6, 7, 8, 9, 10, 11]),
   (14, [4, 5, 6, 9, 11, 12, 14]),
   (17, [2, 3, 4, 6, 11, 12, 14]),
   (19, [2, 3, 5, 8, 10, 12, 14]),
   (20, [1, 2, 3, 6, 7, 10, 12, 14]),
   (22, [1, 2, 9, 10, 12])]

def cert16 : List (ℕ × List ℕ) :=
  [(1, [3, 4, 5, 7, 10, 11, 12, 13]),
   (2, [1, 2, 4, 8, 9, 12, 13]),
   (4, [4, 10, 12, 13, 18]),
   (5, [5, 10, 12, 13]),
   (7, [3, 4, 5, 6, 7, 9, 10, 11, 13]),
   (8, [2, 3, 4, 6, 8, 9, 10, 13, 18]),
   (10, [2, 4, 5, 8, 10, 11, 12]),
   (13, [3, 4, 5, 7, 11, 12]),
   (14, [6, 7, 8, 11, 12, 13]),
   (17, [3, 4, 7, 8, 9, 12, 18]),
   (19, [3, 6, 8, 9, 10, 11, 13]),
   (20, [4, 5, 7, 10, 12, 13]),
   (22, [2, 6, 7, 10, 11, 12, 18]),
   (25, [1, 3, 4, 5, 6, 9, 12, 18])]

def cert17 : List (ℕ × List ℕ) :=
  [(1, [1, 3, 4, 8, 11, 13, 14]),
   (2, [3, 7, 10, 11, 14, 15]),
   (4, [1, 2, 3, 4, 8, 9, 13, 15]),
   (5, [5, 10, 12, 13]),
   (7, [2, 7, 12, 14, 15]),
   (8, [2, 4, 6, 8, 12, 13, 14, 15]),
   (10, [1, 2, 3, 6, 9, 13, 15]),
   (13, [1, 3, 4, 8, 10, 11, 14]),
   (14, [5, 6, 7, 11, 14, 15]),
   (17, [1, 3, 6, 7, 8, 9, 11, 15]),
   (19, [1, 2, 3, 5, 8, 9, 11, 14, 15]),
   (20, [4, 5, 7, 10, 12, 13]),
   (22, [4, 5, 6, 7, 13, 14]),
   (25, [3, 5, 6, 9, 10, 11, 12, 14, 15]),
   (28, [1, 3, 5, 7, 9, 10, 11, 13])]

def cert18 : List (ℕ × List ℕ) :=
  [(1, [1, 2, 3, 6, 8, 9, 10, 15, 17]),
   (2, [1, 2, 3, 4, 5, 7, 10, 12, 14, 15]),
   (4, [1, 2, 3, 5, 9, 11, 12, 13, 14, 15]),
   (5, [2, 3, 4, 6, 7, 8, 10, 11, 12, 13, 17]),
   (7, [1, 2, 3, 6, 8, 14, 15, 17]),
   (8, [1, 2, 3, 7, 11, 14, 17]),
   (10, [1, 2, 4, 5, 6, 9, 11, 12, 17]),
   (13, [5, 7, 8, 12, 14, 17]),
   (14, [3, 4, 5, 9, 13]),
   (17, [1, 3, 5, 6, 7, 9, 11, 12, 13, 14]),
   (19, [1, 2, 4, 8, 9, 12, 13, 14, 17]),
   (20, [2, 3, 4, 6, 8, 10, 12, 15, 17]),
   (22, [5, 6, 7, 11, 14, 15]),
   (25, [4, 5, 6, 7, 13, 14]),
   (28, [2, 5, 7, 9, 10, 11, 15, 17]),
   (29, [3, 4, 5, 6, 7, 8, 15, 17])]

def cert19 : List (ℕ × List ℕ) :=
  [(1, [4, 6, 7, 8, 9, 15, 18]),
   (2, [3, 4, 5, 6, 7, 8, 14, 15]),
   (4, [1, 3, 9, 13, 14, 15, 18]),
   (5, [1, 3, 4, 6, 7, 10, 11, 12, 13, 14, 17]),
   (7, [2, 3, 7, 9, 11, 14, 15, 18]),
   (8, [1, 2, 4, 5, 6, 8, 9, 12, 14, 17]),
   (10, [1, 2, 5, 6, 7, 9, 10, 11, 12, 13, 15, 17, 18]),
   (13, [2, 3, 4, 5, 9, 10, 17, 18]),
   (14, [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 18]),
   (17, [2, 4, 5, 6, 7, 9, 12, 13, 14, 17]),
   (19, [2, 4, 5, 7, 9, 10, 13, 17]),
   (20, [1, 4, 6, 8, 10, 12, 13]),
   (22, [1, 3, 4, 6, 7, 11, 12, 14, 15, 17, 18]),
   (25, [1, 2, 3, 6, 7, 9, 13, 14, 18]),
   (28, [1, 6, 7, 8, 12, 15, 18]),
   (29, [1, 2, 4, 5, 8, 11, 12, 13, 14, 18]),
   (32, [1, 2, 7, 8, 9, 10, 12, 14, 15, 17, 18])]

def cert20 : List (ℕ × List ℕ) :=
  [(1, [3, 5, 6, 9, 13, 16, 17]),
   (2, [1, 3, 6, 9, 12, 14, 15, 16, 17, 18]),
   (4, [1, 3, 4, 5, 6, 9, 11, 12, 13, 14, 15, 16, 18]),
   (5, [1, 6, 7, 8, 10, 12, 13]),
   (7, [2, 3, 4, 6, 7, 9, 10, 12, 13, 18]),
   (8, [3, 6, 7, 8, 10, 11, 12, 14, 17]),
   (10, [2, 3, 7, 10, 11, 12, 13, 15, 16, 17, 18]),
   (13, [1, 2, 4, 5, 6, 7, 9, 16, 18]),
   (14, [5, 7, 8, 9, 10, 13, 14, 17, 18]),
   (17, [1, 3, 6, 10, 11, 12, 13, 14, 17]),
   (19, [1, 2, 3, 4, 5, 6, 9, 13, 16]),
   (20, [1, 3, 5, 7, 9, 10, 11, 13]),
   (22, [1, 3, 4, 7, 10, 11, 15, 17, 18]),
   (25, [1, 7, 8, 9, 11, 13, 16, 17]),
   (28, [1, 5, 6, 8, 9, 10, 12, 15, 17, 18]),
   (29, [2, 11, 15]),
   (32, [1, 2, 8, 9, 11, 12, 14, 15, 17]),
   (34, [1, 2, 5, 8, 9, 10, 11, 12, 13, 16, 17])]

def cert21 : List (ℕ × List ℕ) :=
  [(1, [3, 4, 5, 9, 10, 11, 12, 14, 15, 16, 17]),
   (2, [1, 2, 5, 6, 9, 10, 11, 12, 13, 17, 20]),
   (4, [2, 3, 4, 5, 7, 8, 11, 14, 15, 17, 21]),
   (5, [1, 3, 4, 6, 8, 9, 11, 15, 17, 20]),
   (7, [1, 4, 6, 8, 10, 13, 15, 17, 20, 21]),
   (8, [2, 3, 4, 7, 8, 9, 12, 13, 15]),
   (10, [3, 4, 5, 9, 10, 11, 13, 14, 15]),
   (13, [1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 15, 16, 17, 21]),
   (14, [2, 3, 4, 5, 12, 13, 17]),
   (17, [4, 6, 8, 11, 12, 14, 17, 20, 21]),
   (19, [1, 2, 3, 4, 5, 8, 11, 14, 16, 20, 21]),
   (20, [5, 10, 12, 14, 21]),
   (22, [2, 3, 4, 5, 6, 8, 12, 13, 14, 16, 17]),
   (25, [2, 5, 6, 8, 9, 10, 16, 20, 21]),
   (28, [1, 5, 8, 10, 11, 13, 16]),
   (29, [1, 4, 5, 7, 9, 12, 13, 14, 16, 20]),
   (32, [5, 7, 9, 10, 12, 13, 15, 16, 17, 21]),
   (34, [1, 2, 7, 8, 11, 12, 13, 16]),
   (35, [1, 2, 4, 7, 9, 10, 11, 13, 15, 16, 20, 21])]

def cert22 : List (ℕ × List ℕ) :=
  [(1, [1, 3, 8, 10, 18, 21]),
   (2, [1, 2, 5, 6, 9, 13, 15, 16, 18, 19]),
   (4, [1, 2, 6, 11, 18, 19, 21]),
   (5, [1, 3, 9, 11, 12, 13, 14, 16, 18, 21, 27]),
   (7, [1, 2, 3, 7, 9, 13, 16, 18, 19, 27]),
   (8, [1, 2, 6, 8, 10, 11, 13, 18, 27]),
   (10, [1, 2, 3, 9, 11, 13, 14, 16, 18, 19]),
   (13, [7, 9, 12, 14, 15, 19]),
   (14, [4, 5, 6, 8, 10, 11, 12, 13, 15, 16, 21]),
   (17, [3, 6, 7, 9, 10, 11, 13, 14, 18, 19, 21]),
   (19, [2, 3, 4, 6, 9, 10, 12, 13, 16, 18, 19, 21]),
   (20, [1, 4, 6, 7, 11, 13, 15, 18, 19, 21, 27]),
   (22, [1, 3, 7, 8, 9, 10, 15, 16, 19, 21]),
   (25, [1, 2, 3, 4, 5, 6, 9, 13, 16]),
   (28, [1, 3, 4, 5, 9, 12, 15, 21, 27]),
   (29, [4, 5, 7, 8, 13, 14, 18, 19, 27]),
   (32, [4, 5, 10, 11, 12, 13, 14, 15, 21]),
   (34, [1, 4, 5, 6, 10, 11, 12, 15, 16, 19, 21]),
   (35, [1, 2, 5, 6, 8, 14, 21]),
   (38, [1, 2, 4, 6, 7, 11, 15, 16, 19, 21])]

def cert23 : List (ℕ × List ℕ) :=
  [(1, [2, 4, 6, 7, 11, 12, 17, 19]),
   (2, [1, 4, 7, 8, 9, 12, 20, 26]),
   (4, [1, 2, 3, 6, 7, 8, 9, 15, 16, 17, 18, 26]),
   (5, [1, 2, 3, 4, 6, 7, 8, 11, 16, 17, 19]),
   (7, [1, 6, 7, 8, 9, 10, 13, 14, 16, 17, 19, 20, 26]),
   (8, [1, 3, 4, 5, 6, 7, 8, 11, 12, 13, 15, 16, 18, 20]),
   (10, [1, 5, 9, 11, 14, 15, 17, 18, 20, 26]),
   (13, [1, 3, 4, 6, 7, 9, 10, 11, 13, 14, 15, 20]),
   (14, [1, 4, 5, 6, 7, 10, 15, 17, 19, 26]),
   (17, [1, 2, 5, 6, 7, 9, 13, 15, 16, 18, 26]),
   (19, [1, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 18, 19, 20, 26]),
   (20, [3, 6, 7, 8, 9, 10, 11, 13, 14, 17, 19, 26]),
   (22, [1, 3, 7, 8, 9, 12, 15, 18, 19, 20, 26]),
   (25, [2, 4, 6, 9, 11, 12, 15, 16, 17, 18]),
   (28, [1, 2, 3, 9, 10, 13, 15, 16, 17, 18, 19, 20]),
   (29, [10, 12, 13, 14, 16, 18]),
   (32, [2, 5, 6, 8, 10, 11, 13, 17, 20]),
   (34, [1, 4, 5, 7, 8, 10, 14, 15, 16, 17, 19, 26]),
   (35, [1, 2, 3, 4, 5, 9, 11, 12, 13, 16, 17, 18, 19, 26]),
   (38, [7, 9, 11, 16, 19, 20]),
   (40, [1, 2, 5, 8, 10, 11, 14, 16, 17, 19, 20])]

def cert24 : List (ℕ × List ℕ) :=
  [(1, [1, 2, 3, 4, 6, 9, 14, 19, 23]),
   (2, [1, 2, 3, 8, 9, 12, 14, 15, 16, 17, 19, 20, 24]),
   (4, [1, 7, 8, 10, 13, 17, 18, 20, 23, 24]),
   (5, [2, 4, 5, 10, 11, 12, 13, 14, 15, 17, 19, 20]),
   (7, [3, 7, 10, 13, 14, 18, 19, 24]),
   (8, [3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 24]),
   (10, [2, 5, 6, 8, 9, 10, 12, 13, 14, 17, 18, 19, 20, 23]),
   (13, [1, 3, 5, 6, 11, 12, 17, 18, 19, 20, 23, 24]),
   (14, [2, 4, 6, 7, 8, 11, 13, 15, 17, 18, 20, 23, 24]),
   (17, [2, 3, 4, 5, 6, 7, 9, 10, 15, 16, 17, 20]),
   (19, [3, 5, 8, 10, 11, 13, 14, 15, 16, 19, 20]),
   (20, [1, 2, 4, 8, 9, 10, 11, 14, 15, 19, 24]),
   (22, [1, 2, 6, 7, 8, 10, 12, 13, 16, 18, 19, 23, 24]),
   (25, [10, 12, 13, 14, 16, 18]),
   (28, [1, 2, 3, 6, 7, 8, 9, 11, 13, 14, 15, 19]),
   (29, [1, 3, 4, 5, 6, 7, 8, 10, 12, 15, 17, 18, 19, 20, 24]),
   (32, [1, 2, 5, 7, 10, 11, 23, 24]),
   (34, [2, 3, 4, 5, 8, 10, 11, 12, 13, 14, 16, 17, 18, 19, 23, 24]),
   (35, [1, 4, 6, 17, 18, 24]),
   (38, [1, 3, 4, 8, 9, 11, 12, 13, 14, 17, 18, 20]),
   (40, [1, 4, 5, 8, 9, 10, 11, 13, 15, 16, 18, 20, 23, 24]),
   (43, [2, 3, 5, 9, 10, 12, 14, 17, 24])]

def cert25 : List (ℕ × List ℕ) :=
  [(1, [2, 3, 6, 8, 13, 14, 15, 16, 20, 21, 23]),
   (2, [5, 10, 13, 14, 15, 17, 18, 20, 22]),
   (4, [2, 3, 4, 5, 6, 7, 9, 11, 16, 18, 19, 20, 22]),
   (5, [1, 2, 3, 5, 9, 10, 11, 13, 14, 16, 17, 18, 20, 21, 22, 23]),
   (7, [3, 4, 7, 9, 10, 12, 13, 17, 18, 19, 22]),
   (8, [1, 2, 6, 9, 11, 13, 17, 20, 21, 23]),
   (10, [2, 3, 5, 7, 8, 10, 11, 14, 16, 18, 20]),
   (13, [1, 3, 6, 7, 8, 10, 14, 15, 16, 18, 19, 20, 23]),
   (14, [1, 2, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21]),
   (17, [3, 4, 9, 11, 12, 13, 14, 17, 18, 19, 21, 23]),
   (19, [8, 9, 11, 12, 15, 16, 17, 21, 22, 23]),
   (20, [1, 3, 10, 11, 12, 17, 20, 22]),
   (22, [3, 4, 5, 7, 8, 14, 15, 20, 21, 22, 23]),
   (25, [1, 2, 7, 8, 9, 10, 11, 13, 15, 16, 17, 18, 19, 20, 23]),
   (28, [1, 2, 3, 5, 7, 8, 9, 10, 11, 12, 15, 16, 18, 19, 21]),
   (29, [1, 2, 3, 4, 7, 11, 13, 19, 20, 21]),
   (32, [4, 5, 9, 10, 11, 12, 14, 17, 18, 19, 21, 22, 23]),
   (34, [1, 2, 4, 5, 6, 8, 10, 12, 14, 16, 18, 19, 20, 23]),
   (35, [1, 2, 3, 5, 7, 10, 14, 16, 17, 19, 20, 23]),
   (38, [5, 6, 7, 9, 10, 11, 12, 13, 14, 18, 19, 20, 21]),
   (40, [3, 5, 7, 10, 11, 12, 13, 14, 16, 17, 21, 22, 23]),
   (43, [2, 3, 4, 7, 13, 15, 18, 19, 23]),
   (47, [6, 7, 9, 13, 14, 15, 18, 21, 23])]

def cert26 : List (ℕ × List ℕ) :=
  [(1, [1, 3, 4, 5, 6, 7, 8, 9, 12, 14, 17, 19, 23, 25]),
   (2, [4, 6, 7, 9, 10, 15, 19, 21, 23, 25]),
   (4, [2, 3, 5, 6, 10, 11, 12, 17, 18, 23, 25]),
   (5, [4, 5, 7, 10, 12, 13, 14, 17, 23]),
   (7, [1, 2, 5, 6, 7, 9, 10, 11, 12, 13, 15, 17, 18, 19, 20, 21, 22, 23, 25]),
   (8, [1, 3, 4, 9, 10, 12, 13, 15, 17, 18, 19, 21, 25]),
   (10, [3, 4, 8, 9, 10, 12, 13, 14, 17, 19, 20, 23, 25]),
   (13, [1, 2, 3, 7, 8, 9, 14, 19, 20, 22, 25]),
   (14, [1, 2, 3, 4, 5, 6, 11, 14, 15, 16, 17, 18, 20, 21, 22, 23, 25]),
   (17, [2, 5, 8, 11, 14, 16, 21, 23, 25]),
   (19, [4, 6, 8, 10, 11, 12, 14, 16, 20, 22, 23, 25]),
   (20, [1, 2, 3, 5, 6, 11, 12, 14, 15, 16, 17, 19, 20, 21, 23]),
   (22, [2, 7, 8, 11, 13, 16, 19, 22, 25]),
   (25, [5, 11, 13, 14, 15, 16, 18, 19, 20, 23]),
   (28, [6, 7, 8, 9, 10, 13, 14, 15, 17, 18, 21, 23, 25]),
   (29, [4, 7, 9, 11, 12, 13, 14, 15, 17, 21]),
   (32, [2, 3, 8, 10, 11, 13, 14, 16, 21, 22, 23, 25]),
   (34, [1, 2, 4, 9, 11, 12, 13, 14, 15, 17, 18, 19]),
   (35, [1, 3, 4, 5, 6, 8, 9, 10, 11, 16, 17, 20, 21]),
   (38, [2, 3, 5, 6, 10, 11, 12, 17, 18, 22, 23]),
   (40, [1, 4, 5, 6, 8, 10, 13, 14, 15, 16, 20, 22]),
   (43, [3, 4, 5, 7, 8, 11, 15, 17, 19, 20, 22, 23, 25]),
   (47, [1, 4, 5, 8, 9, 12, 14, 15, 19, 20, 22, 25]),
   (49, [2, 4, 7, 8, 9, 10, 11, 14, 18, 19, 21, 22, 23, 25])]

def cert27 : List (ℕ × List ℕ) :=
  [(1, [1, 4, 7, 10, 12, 13, 15, 17, 24, 25]),
   (2, [1, 2, 3, 5, 8, 10, 11, 13, 14, 15, 17, 19, 20, 21, 22, 23]),
   (4, [1, 2, 4, 6, 7, 11, 15, 17, 18, 19, 20, 22, 23, 24, 25]),
   (5, [1, 2, 6, 10, 11, 15, 16, 18, 19, 20, 21, 22, 24, 25]),
   (7, [2, 3, 8, 10, 11, 16, 17, 18, 21, 23, 25]),
   (8, [1, 2, 3, 4, 7, 8, 9, 13, 15, 19, 22, 25]),
   (10, [2, 3, 9, 12, 13, 16, 17, 18, 19, 21, 22]),
   (13, [2, 3, 5, 9, 11, 13, 14, 17, 21]),
   (14, [2, 5, 6, 13, 14, 16, 17, 18, 19, 20, 23, 24]),
   (17, [2, 6, 11, 12, 13, 17, 18, 23]),
   (19, [1, 4, 5, 6, 11, 13, 15, 17, 18, 19, 22, 23, 24]),
   (20, [2, 3, 5, 7, 8, 9, 10, 13, 16, 18, 19, 20, 23, 24, 25]),
   (22, [4, 6, 10, 13, 16, 19, 21, 23, 25]),
   (25, [2, 3, 4, 9, 10, 14, 18, 19, 21, 22, 25]),
   (28, [4, 7, 8, 10, 11, 12, 14, 16, 19, 20, 22, 24, 25]),
   (29, [1, 3, 6, 7, 8, 9, 10, 13, 16, 19, 24, 25]),
   (32, [1, 2, 3, 8, 9, 10, 11, 12, 14, 15, 20, 22, 23, 24]),
   (34, [1, 2, 4, 9, 10, 11, 12, 16, 17, 18, 19, 20, 21, 24]),
   (35, [2, 7, 8, 13, 14, 16, 17, 21, 22]),
   (38, [1, 3, 4, 6, 8, 9, 12, 15, 16, 17, 19, 21, 23]),
   (40, [1, 6, 8, 10, 11, 13, 14, 16, 17, 22, 23, 24]),
   (43, [1, 2, 3, 6, 11, 17, 19, 21, 22, 23]),
   (47, [4, 8, 10, 11, 12, 13, 14, 15, 16, 20, 21, 22, 23, 24]),
   (49, [4, 6, 7, 8, 11, 14, 15, 16, 19, 21]),
   (50, [5, 7, 9, 10, 11, 16, 18, 19, 20, 21, 22, 25])]

def cert28 : List (ℕ × List ℕ) :=
  [(1, [2, 7, 8, 10, 12, 14, 15, 17, 19, 21, 23, 27]),
   (2, [1, 3, 6, 8, 10, 15, 17, 19, 23, 26, 27]),
   (4, [3, 4, 6, 7, 13, 14, 16, 20, 21, 24, 26]),
   (5, [4, 5, 9, 14, 17, 18, 22, 27]),
   (7, [3, 6, 7, 8, 9, 12, 13, 15, 17, 18, 22, 24, 26]),
   (8, [1, 2, 3, 4, 7, 8, 12, 14, 15, 16, 18, 20, 24, 27]),
   (10, [1, 2, 3, 9, 10, 12, 17, 22, 26, 27]),
   (13, [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 13, 17, 18, 20, 21, 27]),
   (14, [2, 5, 7, 10, 11, 12, 16, 17, 18, 19, 21, 22, 23, 24, 26, 27]),
   (17, [1, 2, 4, 7, 8, 9, 17, 18, 19, 20, 21, 22, 23, 24, 26, 27]),
   (19, [1, 2, 7, 8, 9, 11, 12, 15, 16, 17, 18, 19, 22, 23]),
   (20, [1, 4, 7, 10, 12, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 27]),
   (22, [2, 5, 6, 9, 14, 15, 16, 17, 20, 21, 26]),
   (25, [1, 5, 7, 9, 12, 13, 15, 18, 19, 20, 22, 23, 24, 27]),
   (28, [1, 3, 6, 7, 8, 9, 11, 12, 14, 18, 22, 23]),
   (29, [1, 9, 11, 12, 13, 15, 16, 19, 20, 21, 22, 23]),
   (32, [4, 5, 7, 9, 10, 11, 13, 17, 20, 24, 26, 27]),
   (34, [1, 2, 3, 4, 6, 7, 10, 11, 13, 14, 18, 19, 20, 26, 27]),
   (35, [1, 3, 4, 5, 6, 10, 11, 12, 15, 16, 18, 19, 21, 24, 26, 27]),
   (38, [5, 6, 9, 11, 13, 14, 15, 16, 20, 21, 22, 23, 26, 27]),
   (40, [4, 7, 9, 11, 12, 13, 14, 15, 17, 21]),
   (43, [1, 5, 6, 9, 10, 15, 18, 20, 21, 22, 24, 26, 27]),
   (47, [1, 2, 3, 4, 5, 6, 8, 10, 11, 12, 17, 18, 20, 21, 22, 23, 26]),
   (49, [1, 2, 4, 6, 10, 11, 12, 16, 17, 21, 27]),
   (50, [1, 10, 12, 13, 15, 16, 19, 21, 22, 27]),
   (52, [1, 2, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 19, 20, 21, 22, 23, 26])]

def cert29 : List (ℕ × List ℕ) :=
  [(1, [2, 3, 4, 5, 8, 9, 10, 12, 14, 15, 23, 26, 27, 29]),
   (2, [3, 5, 8, 9, 11, 12, 14, 15, 17, 20, 27]),
   (4, [1, 4, 6, 14, 15, 18, 20, 21, 26, 29]),
   (5, [1, 2, 5, 7, 8, 9, 10, 11, 12, 13, 16, 19, 20, 21, 22, 23, 24, 26, 29]),
   (7, [1, 3, 5, 6, 7, 8, 11, 12, 13, 15, 18, 19, 20, 22, 23, 24, 26, 29]),
   (8, [1, 2, 4, 10, 11, 12, 13, 18, 21, 23, 27]),
   (10, [2, 3, 4, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 19, 20, 21, 23, 29]),
   (13, [1, 3, 4, 7, 9, 13, 14, 15, 18, 19, 20, 23, 24]),
   (14, [2, 3, 5, 6, 8, 10, 11, 13, 14, 15, 18, 20, 21, 22, 23, 24, 26, 29]),
   (17, [1, 3, 5, 6, 7, 8, 9, 10, 12, 13, 16, 17, 18, 19, 21, 22, 23, 26]),
   (19, [1, 2, 5, 6, 7, 8, 9, 11, 12, 16, 18, 19, 20, 21, 22, 23, 24, 27, 29]),
   (20, [1, 2, 3, 5, 6, 10, 13, 14, 18, 26, 29]),
   (22, [2, 3, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16, 18, 20, 23, 26, 27, 29]),
   (25, [1, 5, 6, 9, 13, 14, 16, 18, 20, 21, 24, 27]),
   (28, [1, 4, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 26, 29]),
   (29, [2, 3, 7, 9, 10, 11, 14, 16, 29]),
   (32, [1, 3, 4, 5, 8, 13, 15, 17, 18, 20, 21, 23, 24, 26]),
   (34, [1, 8, 9, 10, 13, 16, 17, 18, 20, 21, 22, 24, 26]),
   (35, [3, 4, 5, 12, 14, 16, 18, 19, 20, 21, 23, 24]),
   (38, [2, 9, 10, 12, 13, 14, 17, 18, 20, 23, 24, 27, 29]),
   (40, [2, 3, 5, 9, 10, 11, 12, 17, 19, 20, 22, 23, 24, 27]),
   (43, [2, 7, 9, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 24, 26, 27]),
   (47, [1, 2, 4, 5, 6, 8, 10, 12, 14, 16, 18, 19, 20, 23]),
   (49, [1, 2, 3, 5, 7, 8, 10, 11, 13, 17, 26, 27, 29]),
   (50, [3, 6, 7, 8, 11, 13, 16, 17, 18, 20, 21, 22, 23, 24, 29]),
   (52, [1, 2, 3, 4, 6, 8, 15, 17, 18, 19, 21, 22, 26]),
   (53, [6, 7, 8, 9, 11, 12, 15, 16, 17, 19, 20, 26])]


lemma certOK_9 : CertOK (expPrefix.take 8).toFinset 0 cert9 := by decide

lemma certOK_10 : CertOK (expPrefix.take 9).toFinset 0 cert10 := by decide

lemma certOK_11 : CertOK (expPrefix.take 10).toFinset 0 cert11 := by decide

lemma certOK_12 : CertOK (expPrefix.take 11).toFinset 0 cert12 := by decide

lemma certOK_13 : CertOK (expPrefix.take 12).toFinset 0 cert13 := by decide

lemma certOK_14 : CertOK (expPrefix.take 13).toFinset 0 cert14 := by decide

lemma certOK_15 : CertOK (expPrefix.take 14).toFinset 0 cert15 := by decide

lemma certOK_16 : CertOK (expPrefix.take 15).toFinset 0 cert16 := by decide

lemma certOK_17 : CertOK (expPrefix.take 16).toFinset 0 cert17 := by decide

lemma certOK_18 : CertOK (expPrefix.take 17).toFinset 0 cert18 := by decide

lemma certOK_19 : CertOK (expPrefix.take 18).toFinset 0 cert19 := by decide

lemma certOK_20 : CertOK (expPrefix.take 19).toFinset 0 cert20 := by decide

lemma certOK_21 : CertOK (expPrefix.take 20).toFinset 0 cert21 := by decide

lemma certOK_22 : CertOK (expPrefix.take 21).toFinset 0 cert22 := by decide

lemma certOK_23 : CertOK (expPrefix.take 22).toFinset 0 cert23 := by decide

lemma certOK_24 : CertOK (expPrefix.take 23).toFinset 0 cert24 := by decide

lemma certOK_25 : CertOK (expPrefix.take 24).toFinset 0 cert25 := by decide

lemma certOK_26 : CertOK (expPrefix.take 25).toFinset 0 cert26 := by decide

lemma certOK_27 : CertOK (expPrefix.take 26).toFinset 0 cert27 := by decide

lemma certOK_28 : CertOK (expPrefix.take 27).toFinset 0 cert28 := by decide

lemma certOK_29 : CertOK (expPrefix.take 28).toFinset 0 cert29 := by decide

lemma rigid_9 : Rigid 9 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_9

lemma rigid_10 : Rigid 10 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_10

lemma rigid_11 : Rigid 11 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_11

lemma rigid_12 : Rigid 12 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_12

lemma rigid_13 : Rigid 13 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_13

lemma rigid_14 : Rigid 14 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_14

lemma rigid_15 : Rigid 15 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_15

lemma rigid_16 : Rigid 16 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_16

lemma rigid_17 : Rigid 17 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_17

lemma rigid_18 : Rigid 18 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_18

lemma rigid_19 : Rigid 19 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_19

lemma rigid_20 : Rigid 20 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_20

lemma rigid_21 : Rigid 21 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_21

lemma rigid_22 : Rigid 22 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_22

lemma rigid_23 : Rigid 23 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_23

lemma rigid_24 : Rigid 24 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_24

lemma rigid_25 : Rigid 25 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_25

lemma rigid_26 : Rigid 26 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_26

lemma rigid_27 : Rigid 27 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_27

lemma rigid_28 : Rigid 28 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_28

lemma rigid_29 : Rigid 29 := by
  unfold Rigid
  rw [shiftedExponents_eq_prefix (by norm_num) (by norm_num)]
  exact kerConst_of_certOK (by decide) certOK_29

/-- The finite base `Rigid m` for all `9 ≤ m < 30`. -/
theorem FINITE_BASE : FiniteBase := by
  intro m hm hm30
  interval_cases m <;> first | exact rigid_9 | exact rigid_10 | exact rigid_11 | exact rigid_12 | exact rigid_13 | exact rigid_14 | exact rigid_15 | exact rigid_16 | exact rigid_17 | exact rigid_18 | exact rigid_19 | exact rigid_20 | exact rigid_21 | exact rigid_22 | exact rigid_23 | exact rigid_24 | exact rigid_25 | exact rigid_26 | exact rigid_27 | exact rigid_28 | exact rigid_29

end Conjectures.TriangleLogSaving

#print axioms Conjectures.TriangleLogSaving.FINITE_BASE
