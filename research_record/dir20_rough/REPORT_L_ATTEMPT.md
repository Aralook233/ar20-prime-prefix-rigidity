# dir20-rough round 4: attempted proof of Lemma L at D≥89

Date: 2026-12-19. Work dir `F:\GoldBach\markel-lean\ar20_work\dir20_rough`.

## 0. Outcome

**No proof of L was obtained.**  The D≥89 threshold was confirmed again, a
dual-defect normal form was written down, and the natural proof routes were
shown to fail on the known D<89 defects.  No new counterexample at D≥89 was
found.

## 1. Lemma L and its dual-defect form

Let a admissible mod 1155, `K_a={k: ∃q, k≡a-r_q mod q}`,
`rk_a(S)=rank{d_k|_S:k∈K_a,k≤D}`, `δ_a(S)=|S|-rk_a(S)`.

L: `S⊇S30` allowed, `D=max S ≥89`, `x>D` allowed:
`rk_a(S∪{x}) ≥ rk_a(S)+1` for every admissible a.

Defect means `rk_a(S')≤rk_a(S)`, i.e.
`δ_a(S') ≥ δ_a(S)+1`.  Writing `v∈K_a(S')^⊥`, normalizing `v_x=0`, and
letting `w=v|_S`, the defect equations are exactly

```
<w,d_k> + [x-k∈S] w_{x-k} = 0     for k∈K_a∩[1,D]              (M1)
w_{x-k} = 0                       for k∈K_a∩(D,x], x-k∈S      (M2)
```

and `v` is nonconstant iff `w≠0`.  (M1) is NOT the old kernel equation: the
modified rows contribute `w_{x-k}`.  The tail (M2) only forces `w_p=0` for
`p<x-D`, so it does not kill these terms.

## 2. Why the natural D≥89 proof attempts fail

* **Restriction/old-dual map.**  A new dual `w` does not restrict to an old
  dual.  In the known defect `S32=D64 → S33` (add `x=67`) at `a=64`, the old
  kernel is only constants while the new nonconstant dual has support
  `{0,5,14,20,22,29,35,43,49,52,55,64,67}`; its support meets the modified
  positions `x-k∈S`.  Hence any injection `K_a(S')→K_a(S)` must be a genuine
  corrected elimination, not restriction.
* **Support/“high cardinality” bound.**  The defect equations allow a new
  dual to include the new point x and the old max D; no small-support or
  pairwise-distance bound excludes D≥89 from the equations alone.  The
  threshold is not visible in the local system (M1)-(M2); it only appears
  after using the full S30 core and the interval length.
* **Rank monotonicity alone is insufficient.**  The known defects have
  `rk_a(S')=rk_a(S)` (e.g. S32→S33, a=64: 30→30), while nondefect
  transitions usually increase by 1 or more.  Proving only
  `rk_a(S')≥rk_a(S)` would not give L; one also needs to exclude the
  plateau.  The plateau examples below show plateau is attainable when the
  threshold hypothesis is dropped, so an argument must use D≥89 explicitly.

## 3. Threshold data (defects below 89)

* `S32=D64 → S33` add `x=67`: `a=64`, ranks 30→30 (delta 0).
* `S33 D67 → 68`: `a=893` delta 0.
* `S37 D77 → 80`: `a=67,802` delta 0.
* `S38 D80 → 82`: `a=487` delta 0.
* `S40 D85 → 88`: `a=655` delta 0.
* Sparse `S30∪{62}→+67`: zero delta at `a=350,497,602,707,...`.
  Sparse `S30∪{64}→+73`: zeros at `a=19,229,649,880`.
  The minimal sparse defects occur only at D<89 in the scans.

At D≥89: earlier 30+80 random transitions (all 480 classes) and sparse
`S30∪{D}`, D=89..149 had delta≥1.  A new anneal (`anneal_L.py`, 60 restarts,
D∈[89,200], toggling arbitrary allowed tail elements, objective
`rk_a(S')-rk_a(S)`) kept minimum delta =1; no zero or drop.

## 4. Finite bases (recap, correct 480 classes)

`finite_base_check.py/.out`:

* S30: N fails only at a=68; F* target holds (20 admissible gaps in
  (55,110], and all-rows rank 28 for t>2D).
* S31: N holds.
* S42 (D=89,n=41): R holds for all 480 admissible classes (this is the
  proposed finite base); S42 F* 35 admissible gaps pass.
* R fails at S33 a64, S34 a893, S38 a67/802, S39 a487/802, S41 a655.

## 5. Files

* `anneal_L.py` — defect search for L at D≥89.
* `finite_base_check.py`, `finite_base_check.out` — finite bases.
* `REPORT_PRESERVATION.md` — previous round's full statement and data.
