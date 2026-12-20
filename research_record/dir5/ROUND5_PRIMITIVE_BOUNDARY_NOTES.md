# Round 5 (dir5): primitive even-h boundary pairs, exact W(H) for h<=52, induction attempt

Date 2026-12-19.  Work in `F:\GoldBach\markel-lean\ar20_work\dir5\`.

## Target and definitions

`a_n = [2n+3 prime]`, `A = sum a_n X^n`, `A0 = A / H` (formal),
`h` even, `H` palindromic monic deg h, `G` symmetric about h
(`G_i = G_{h-i}`), `E = A0 * G`.

* `W(H)` = least N such that the equations `E_n = 0` for all n<=N with
  `a_n = 0` force `G in {0, H}` (kernel dimension = 1).
* primitive pair: `gcd(H,G)=1`.
* first violation `F = F(H,G) = min{n : a_n=0 and E_n=1}`.
* "boundary pair at degree h" = primitive pair with `F >= 2h`, i.e. bad
  through window `2h-1` (since `F=2h` is allowed by the target W<=2h).

Normalisation: if `G.coeff 0 = 1` then `G+H` is again a kernel vector,
symmetric about h, and `gcd(H,G+H)=gcd(H,G)`.  So each orbit `{G,G+H}`
of primitive kernel vectors has a unique representative with
`t := val(G) >= 1`; we list these representatives.  Then
`G = X^t U` with `U` palindromic of degree `k = h - 2t`, and
`W(H) = 2h` exactly when `F = 2h`.

## New exhaustive result: primitive boundary pairs for h<=52

`bscan.exe 52` (C#, all 2^(h/2) palindromic H, window N=2h-1, 12 threads;
`bscan_52.log`) plus Python enumeration of the WHOLE kernel (not only
echelon basis vectors; `all_boundary_orbits.py`, `all_boundary_orbits.out`,
`primitive_boundary_orbits.csv`).

Complete list of primitive orbits with `t>=1` and `F >= 2h` (h<=52) is
**19 orbits**, at h = 2,4,6,8,12,16,18,22,28 only:

```
 h   H            G          t  k=h-2t  F
 2   0x5          0x2        1   0     11
 2   0x7          0x2        1   0     11
 4   0x1b         0x4        2   0     15
 6   0x49         0x36       1   4     12
 6   0x6b         0x14       2   2     16
 8   0x145        0x7c       2   4     18
 8   0x1bb        0x54       2   4     16
 8   0x1ff        0x44       2   4     16
12   0x1fbf       0xdf6      1   10    37
12   0x1249       0x6ac      2   8     26
12   0x1aeb       0xe4e      1   10    36
12   0x19f3       0xa0       5   2     26
16   0x1b39b      0xaaaa     1   14    36
18   0x7b26f      0x6fb0     4   10    36
18   0x7b26f      0x35dd6    1   16    37
18   0x4cd99      0x1dadc    2   14    36
22   0x405d01     0x2a9caa   1   20    44
22   0x527f25     0x3988ce   1   20    44
28   0x1169b2d1   0xaf9f3ea  1   26    56
```

Consequences / corrections to ROUND3:

* **h=22 is a new boundary case**: two primitive orbits, both with
  `F=44=2h`.  Thus W(H)=2h is attained at h=22 as well as h=28 (in
  h<=52).  ROUND3 knew only h=28.
* h=18 has THREE primitive orbits at the boundary (t=4 and t=1 for
  H=0x7b26f, t=2 for H=0x4cd99), not two.
* Primitive orbits with **F>2h**: h=12 (4 orbits: F=37,36,26,26),
  h=16 (1: F=36), h=18 (1: F=37), plus the small h=2,4,6,8.
  For h>=19 none exists.  (h=12: 2h=24<26; h=16: 32<36; h=18:36<37.)
* Boundary-H counts (kernel dim>1 at 2h-1) were nonzero only at
  h=2,3,4,5,6,7,8,9,12,13,14,15,16,17,18,22,28 (no others <=52).
  Primitive boundary orbits occur only at the 9 even h above.
* For h=29..52 no primitive boundary pair; also none at 23..27,29..52.
* Random smooth H beyond 52 found no boundary pair:
  `boundary_smooth_search.py` (800 samples h in [20,120]),
  `boundary_smooth_search2.py` (1240 samples h in [54,200]) - 0 hits.
  (Search only, not exhaustive.)

### Primality near the window end

For h=22: 4h+1=89 prime (no equation at 43), 4h+3=91=7*13 composite
(equation at 44 kills the candidate).  For h=28: 4h+1=113 prime,
4h+3=115=5*23 composite.  h=18: 73 prime, 75=3*5^2 composite.
So the boundary hits at 22,28,18 are precisely "endpoint jump" cases:
the equation at 2h-1 is absent while an equation at 2h is present.
h=16: 4h+1=65=5*13 composite, 4h+3=67 prime; the first violation is
36=2h+4 (75=3*5^2).  h=12: 4h+1=49=7^2, 4h+3=51=3*17 composite;
violations at 26,36,37.  This is the concrete "113/115-type" data; any
induction in h must branch on primality of 4h+1,4h+3 etc.

## Exact minimal windows W(H) for ALL H, even h<=52

`wscan2.exe 52` (`wscan2_52.log`): for every palindromic H and every even
h, the minimal N with kernel dim 1, early exit.  All 2^(h/2) H processed,
`never=0` for every h.  For even h>=19:

```
h : 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50 52
max W:37 44 44 48 56 58 61 63 65 71 78 78 78 81 92 92 92
2h   :40 44 48 52 56 60 64 68 72 76 80 84 88 92 96 100 104
gap  : 3  0  4  4  0  2  3  5  7  5  2  6 10 11  4  8  12
```

* max W <= 2h for every even h>=19 <=52 (re-confirms exhaustive check).
* equality W=2h only at **h=22 and h=28** in that range (h=22 new).
* h=18: max W=37>36 (known).
* argmax H at h=48,52 is not smooth-looking; e.g. h=52 argmax
  0x1145f24049f451, h=48 argmax 0x1dc172389d077 (factor data not needed).
* Earlier `minimal_window.py` values for h=22..28 (44,44,48,48,56) agree.

## Small-prime zero set: Q=11 now verified through 52

`rankcheck_Q.cs` filters to composite n whose 2n+3 has a factor <= Q.
ROUND2 had Q=11 passing h<=46.  `qscan.exe 47 52 11`:
`qscan_Q11_52.log` gives bad=0 for h=47,48,49,50,51,52 (0.0% failures).
So the fixed zero set {n : 2n+3 divisible by 3,5,7 or 11} alone forces
W(H)<=2h for **every** H with even h<=52.  (Still only a finite
verification; Q=7 fails at h=34,35 due to 121=11^2, so the needed Q
grows in principle.)

## Structural observations / induction attempt (negative)

1. **No workable induction measure found.**  Tested the natural data:
   h, k=h-2t (where G=X^t U, U pal deg k), t, the folded numerator/
   denominator (P,Q), factor degrees/multiplicities of H and U, and
   the excess F-2h.  None is recursively forced:
   * boundary hits occur at h=12,16,18,22,28 with excess 12,4,1,0,0
     (non-monotone; h=22 and h=28 both exactly 0; no hit 23..27);
   * the same h=12 values are 24..37, and W depends on the actual H
     (SMOOTH_HYPOTHESIS_REPORT: same block type -> different W);
   * the "next" boundary hit (22 or 28) is decided by whether 4h+1 is
     prime and 4h+3 composite and by the actual G, not by any simple
     function of h,k.  An induction h->h+1 would have to branch on
     arbitrary primality of 4h+1,4h+3 and cannot close from the
     finitely verified range.
   * For h<=52 the only base boundary cases are at h=2..18 and
     22,28; after that there is a gap with positive margin (gap
     >=2 for even h>=30), but we found no transformation producing a
     smaller bad pair from a bad pair (Euclid remainders of H,U,
     folding P,Q, complements were all tried; remainders are not
     palindromic in general).
   * Candidate "descent" via first Euclidean remainder: when the
     quotient is palindromic the remainder's palindromic part P is a
     smaller palindrome (e.g. h=28: P=0x1e6acf deg 20), but P is NOT
     a boundary-bad H at its degree, so this does not give descent.
2. **Folded reformulation** (cleanest coefficient-level restatement):
   for even h=2m put y = X + X^{-1}.  Then
   `H = X^m P(y)`, `G = X^m Q(y)` with coprime P,Q in F2[y],
   deg P=m, deg Q=m-t.  Explicit folded pairs were computed
   (`folded.py`): e.g. h=28: P=0x41ce, Q=0x2349;
   h=12 H=0x1fbf: P=0x72,Q=0x3d; h=22: P=0xa23,Q=0x513 and
   P=0x8c1,Q=0x7dd.  This halves the unknown count (m=h/2) and is a
   natural place to look for an induction in m, but no proof was
   found.
3. **Elementary lemmas (provable, some drafted in Lean)**:
   * complement: `G -> G+H` preserves kernel and gcd(H,G), and turns
     coeff 0 from 1 to 0, so primitive counterexamples may assume
     `t=val(G)>=1`;
   * `t <= h/2` for nonzero h-symmetric G (degree = h-t);
   * `G = X^t U`, U palindromic of degree k=h-2t; gcd(H,G)=gcd(H,U);
   * `E_t=1`, hence `2t+3` prime; in particular `t != 0 (mod 3)`;
   * at `t` with `g_t=1`, the first coefficients of the recurrence are
     the ones formalised in `Ar20Kernel.mod3_boundary_recurrences`;
   * common palindromic factor cancellation lowers h and keeps E:
     if H=K H', G=K G' then `(A/H')G' = (A/H)G`.  (Minimal
     counterexample has gcd(H,G)=1 and h even - already in ROUND3.)
   * boundary orbits have k<=26, t in {1,2,4,5}; t=1 for all h>=22.

## Lean lemmas (compile-verified, exit 0)

`Dir5Primitive.lean` (imports Ar20Kernel) was written with:
`GoodWindow`; `goodWindow_add_H`, `goodWindow_common_factor`,
`isCoprime_add_H`, `reflect_add_H`, `valuation_le_half_of_reflect_eq`,
`coeff_zero_add_H`.

It was verified with direct `lean.exe` (NOT via `lake env`, because lake
was rebuilding/changing mathlib oleans concurrently):

```
cd F:\GoldBach\markel-lean
$paths = @('F:\GoldBach\markel-lean\.lake\build\lib\lean') +
  (Get-ChildItem .lake\packages -Directory | % { "$($_.FullName)\.lake\build\lib\lean" } |
     ? { Test-Path $_ })
$env:LEAN_PATH = $paths -join ';'
lean.exe -DautoImplicit=false -DrelaxedAutoImplicit=false ar20_work/dir5/Dir5Primitive.lean
```

Result: **exit 0**, only unused-variable warnings (`hH`, `hA`).  The
valuation lemma was made self-contained (local symmetry-coefficient
lemma using `Polynomial.coeff_reflect`) because the installed
`Ar20Kernel.olean` is stale (12:51) relative to the source file (12:59)
and lacks `natDegree_eq_sub_of_reflect_eq`.

Note: the file `Dir5Primitive_compile.out` is an empty leftover from a
later log-capture attempt that was interrupted by a concurrent mathlib
olean rebuild (transient "failed to read ... .olean"); the verified run
itself printed `EXIT:0` (tool output above).  The Lean results are only
the elementary reductions listed, not the uniform W<=2h statement.

## Honest feasibility verdict

The primitive even-h statement `for even h>=19, primitive H => W(H)<=2h`
is verified for h<=52 (all H, all primitive orbits) and looks true,
but no workable induction measure or coefficient-level proof was
found.  The new boundary data (h=22; equality at 22 and 28; exact
excesses) makes a purely structural h-only induction still less likely:
the boundary is governed by the specific prime values at 4h+1,4h+3.
The most concrete by-products are the complete boundary-orbit list
(19 orbits), exact W-histograms for h<=52, the Q=11 extension to 52,
and the folded P,Q reformulation.
