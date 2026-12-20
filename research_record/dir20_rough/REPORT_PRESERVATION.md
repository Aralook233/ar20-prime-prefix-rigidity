# dir20-rough round 3: N-preservation and the rank-increment lemma

Date: 2026-12-19. Work dir `F:\GoldBach\markel-lean\ar20_work\dir20_rough`.

## 0. Status

**No proof of N-preservation was completed.**  I isolated a sharper
linear-algebra statement (Lemma L below) which would imply N-preservation and
the prime-complete F*-target from the finite base S42.  Its truth is strongly
supported but unproved.  I also give explicit counterexamples showing that
L is false below a threshold (D=64 etc.), so any proof needs the D≥89
hypothesis.

Correct admissible residue classes: mod 1155 there are **480** admissible
residue classes, those with `a % q != r_q=(q-3)/2` for all q∈{3,5,7,11}.
(The earlier `admissible_t(a)` test accidentally included a=0,1,2,4 as
representatives; all N tests are unaffected because those have no
representative in the tested near intervals.  Finite-base counts below use
the correct 480 classes.)

## 1. Definitions

For admissible a mod 1155 put

```
Ka = { k ≥ 1 : exists q in {3,5,7,11}, k ≡ a - r_q (mod q) }.
```

`Ka` is periodic mod 1155.  If `a ≡ t (mod 1155)` is a residue class
realized by an actual admissible t, then `Res(t)=Ka∩[1,D]`.

For S⊆[0,D], let

```
rk_a(S) = rank { d_k|_S : k∈Ka, k≤D }.
```

The properties are:

* `R(S)`: `rk_a(S)=|S|-1` for all 480 admissible a.
* `N(S)`: `rk_a(S)=|S|-1` for all admissible a having a representative
  `t∈(D,2D]` (these are exactly the a that can occur as `t mod 1155` for an
  admissible `t≤2D`).
* `NFix(S)`: the original target, `rank{ d_k : k∈F*(S,t)}=|S|-1` for all
  admissible `t>D`.

For `g=t-D>4`, `F*(S,t) = [1,g-1] ∪ (Ka∩[g,D]) ⊇ Ka`, so `R(S)` or `N(S)`
(for the relevant `t`) implies F*-spanning.  For `g=1,2,3,4` up to four
boundary rows `k=t-r_q` are omitted; that small-g boundary is a separate
technical residual (covered numerically up to D=200).

## 2. Finite bases (verified)

`finite_base_check.py` / `finite_base_check.out` (correct 480 classes):

```
m=30 D=55 n=29   Rfail: 40 classes incl 14,32,35,53,68,...   Nfail: [68]
m=31 D=62 n=30   Rfail: 9 classes                            Nfail: []
m=32 D=64 n=31   Rfail: []                                   Nfail: []
m=33 D=67 n=32   Rfail: [64]                                 Nfail: []
m=34 D=68 n=33   Rfail: [893]                                Nfail: []
m=35..37         Rfail: []                                   Nfail: []
m=38 D=80 n=37   Rfail: [67,802]                             Nfail: []
m=39 D=82 n=38   Rfail: [487,802]                            Nfail: []
m=40 D=85 n=39   Rfail: []                                   Nfail: []
m=41 D=88 n=40   Rfail: [655]                                Nfail: []
m=42 D=89 n=41   Rfail: []                                   Nfail: []
m=43..50         Rfail: []                                   Nfail: []
```

So:

* **N-base**: N holds for S_m for every tested m≥31; it fails for S30 at
  the single near class a=68 (t=68,g=13).  Nevertheless S30 satisfies the
  F* target for all admissible t>D: 20 gaps in (55,2D] checked, and for
  t>2D F* is all rows with rank 28=n-1.  So `NFix(S30)` holds.
* **R-base**: R(S42) holds for all 480 admissible classes.
  (`S42 = S_of_m(42), D=89, n=41`; S42 F* all admissible gaps also checked:
  35 gaps, 0 failures.)
* R also holds for the actual prefixes m=42..700 checked; R fails at
  m=30,31,33,34,38,39,41.  This is why S42 is the natural R-base.

## 3. The rank-increment lemma L

> **Lemma L.** Let `S ⊇ S30` be residue-allowed with `D=max S ≥ 89`, let
> `x>D` be allowed, and let a be any admissible class mod 1155. Then
>
> ```
> rk_a(S∪{x}) ≥ rk_a(S) + 1.
> ```

If L holds, then `R(S)` is preserved under every allowed addition
`x>D`: `rk_a(S)=n-1` implies `rk_a(S∪{x}) ≥ n = |S∪{x}|-1`, hence R
(and in particular N) holds for all allowed supersets of S42.  Every
prime-complete S with D≥89 is an allowed superset of S42, so L plus R(S42)
and the finite small-D check gives the prime-complete F*-target (mod the
discussed g≤4 boundary residual).

Evidence for L:

* For 30 random arbitrary `S⊇S30`, D∈[89,220], random allowed x>D, every
  one of the 480 classes had `rk_a(S')-rk_a(S)=1` (no zero, no drop).
* Same for 80 random sets with densities 0.05..1.0, D∈[89,160], sampled
  allowed x: no class with delta ≤0.
* Sparse `S=S30∪{D}`, D=89..149, adding allowed x: all 480 classes have
  delta ≥1 (some delta=2).  No zero below D=89 in the examined sparse
  family either except the explicit cases above.

### Explicit failures of L below the threshold

L is false without D≥89:

* Actual prefix `S32=D64`, add `x=67` (next shifted-prime exponent):
  `rk_64(S32)=30=n-1`, `rk_64(S33)=30 < 31=n'−1`; delta=0 at a=64.
  The new nonconstant dual has support
  `{0,5,14,20,22,29,35,43,49,52,55,64,67}` (weight 13), while the old
  dual is only constants.  Thus the naive `w'|S` restriction cannot give
  an old dual.
* `S33=D67` add 68: a=893 has delta 0.  `S37=D77` add 80: a=67,802 delta 0.
  `S38=D80` add 82: a=487 delta 0. `S40=D85` add88: a=655 delta0.
* Sparse `S30∪{62}` add 67 gives delta 0 at a=350,497,602,707,770; etc.
* Sparse `S30∪{104}` add 109 has one class with delta=2 (so still ≥1).

This threshold phenomenon also shows a proof of L must use D≥89 in a real
way.

## 4. Obstruction to the natural dual proof of L

Let `S'=S∪{x}`.  Write `Ka_D=Ka∩[1,D]`.  The rows for k∈Ka_D change by

```
d'_k = d_k + [x-k∈S] e_{x-k}  on the old coordinates,
        with new coordinate [x-k∈S].
```

For a dual vector v on S', write λ=v(x), w=v+λ·1_S (so w is v normalized
to zero at x).  Then `v∈Ka(S')^⊥` is equivalent to

```
<w,d_k> + [x-k∈S] w_{x-k} = 0   for all k∈Ka∩[1,D],
w_{x-k} = 0                     for all k∈Ka∩(D,x] with x-k∈S.
```

The second line comes from the new tail rows `(e_{x-k},1)`.  The first line
is **not** the old kernel equation: the modified rows contribute
`w_{x-k}`.  The old kernel equation would require `w_{x-k}=0` for all
`x-k∈S, k∈Ka∩[1,D]`; these points cannot be obtained from the tail rows
(which only cover `x-k<x-D`).  In the explicit S32→S33 defect the new dual
support meets the modified positions, confirming that restriction of a new
dual is not an old dual (old kernel is only constants).

Thus the obvious injective restriction `K_a(S')→K_a(S)` is false.  Any proof
of L needs an additional argument showing dimension does not increase in the
range D≥89 (e.g. a corrected elimination using the structure of `Ka` and the
S30 core).  I did not find that argument.

## 5. Files this round

* `finite_base_check.py`, `finite_base_check.out` — correct 480-class R/N
  finite-base table and S30/S42 gap checks.
* Random increment searches were run inline (transcripts); the key test
  scenarios are described above.
