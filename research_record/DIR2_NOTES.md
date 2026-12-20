# Direction 2: F2 linear systems from composite-offset zeros

Date 2026-12-19, subagent `ar20-dir2`.  All scripts are in this directory.
The linear-system evidence did not produce a uniform proof, but the round
also added a machine-checked new case, m=11: `../Ar20M11.lean` (see last
section).

## The system

`A = primePoly m`, `D = deg A`, `H = gcd(A, A.reverse)`, `h = deg H`,
`A0 = A / H`, `a_i = A0.coeff i`, `b_i = A0.reverse.coeff i`.

A bad multiplier can be taken with valuation `t >= 1` (use `G -> H + G`).
Then `G` is `h`-symmetric, `G.coeff t = 1`, `G.coeff j = 0` (`j < t`),
`deg G = h - t`, and therefore
`G.coeff s = G.coeff (h-s)`, `G.coeff s = 0` outside `[t, h-t]`.

Free unknowns: `x_s = G.coeff s` for `t < s <= floor(h/2)`, so
`nvar = floor(h/2) - t`.  (`G.coeff t = 1` is a fixed constant.)

For every `e` with `t <= e <= D-t` and `A.coeff e = 0`:
```
(A0*G).coeff e = sum_{i=0}^{e-t} a_i * G.coeff (e-i) = 0
```
(a term with `e-i < t` is zero; after substituting the symmetry relations
this is an affine F2-linear equation in the `x_s`).
We call small `e` (near the valuation end `t`) the **low side**: the row
uses only `a_0,...,a_{e-t}`.  The alternative **top side** row
`(A0*G).coeff (D-t-j) = sum_{i=0}^j b_i G.coeff(t+i)` (from
`E.reverse = A0.reverse * G.reverse`) uses the reversed coefficients `b_i`.
`2e+3` is composite at every imposed `e`.

## Exhaustive result for the actual prime prefix

`dir2_fastscan.py 9 6500` (incremental, uses the true first `m` primes):

* 788 pairs `(m,t)` tested (`t <= h/2` and both `2t+3`, `2(D-t)+3` prime;
  these are necessary by the two endpoints).  max `h = 22` in 501..1000,
  actual max `h = 24` at m=6330.
* **788 inconsistent, 0 consistent.**
* The first inconsistent exponent `e*` (smallest `e` such that the prefix
  system up to `e` has no solution) has histogram
  `{3:122, 6:105, 9:38, 11:463, 12:14, 15:11, 16:24, 18:8, 21:1, 23:1, 24:1}`,
  i.e. `2e*+3 = 9,15,21,25,27,33,35,39,45,49,51` only.
* `delta = e* - t` (largest index `a_delta` needed) histogram
  `{1:108, 2:41, 3:3, 4:87, 5:15, 6:4, 7:18, 8:9, 9:6, 10:454, 11:7,
  12:5, 14:23, 16:4, 17:2, 19:1, 20:1}`.
  Record `delta`: m=11 ->10, m=414 ->11, m=534 ->14, m=645 ->16,
  m=866 ->19, m=1372 ->20.  Max `e*` is 24 (m=866,t=10) and max `delta`
  is 20 (m=1372,t=1).

Extreme examples (m, h, t, nvar, e*, delta, rank-at-break):
```
m=414  h=18 t=4  nvar=5 e*=15 delta=11 rank=4
m=534  h=8  t=2  nvar=2 e*=16 delta=14 rank=2
m=645  h=10 t=2  nvar=3 e*=18 delta=16 rank=3
m=800  h=12 t=1  nvar=5 e*=15 delta=14 rank=4
m=866  h=22 t=4  nvar=7 e*=23 delta=19 rank=6
m=866  h=22 t=10 nvar=1 e*=24 delta=14 rank=1
m=1372 h=18 t=1  nvar=8 e*=21 delta=20 rank=7
m=6330 h=24 t=7  nvar=5 e*=16 delta=9  rank=4
```
m=1372,t=1: the obstruction is at `e=21` (2e+3=45=3^2*5) and uses only
`a_0..a_20`; the homogeneous rank is 7 < nvar 8, yet the affine system is
inconsistent (an extra equation reduces to `0=1`).

## Counting / rank: the naive hope fails

Every equation is affine-linear in `nvar = floor(h/2)-t` unknowns.  Hence
the rank of the homogeneous part can never exceed `nvar` (there are no
more columns).  At the first inconsistency point, distribution of
`(nvar, rank)` over the 788 cases was:
```
(0,0):480 (1,0):26 (1,1):140 (2,1):17 (2,2):52 (3,1):8 (3,2):6
(3,3):33 (4,1):1 (4,3):3 (4,4):7 (5,3):2 (5,4):6 (5,5):2
(6,3):1 (7,6):2 (8,5):1 (8,7):1
```
`rank == nvar`: 714 cases; `rank < nvar`: 74 cases; `rank > nvar`: 0.
The full homogeneous rank can stay strictly below `nvar` even when the
system is inconsistent.  So no pure dimension count / rank excess exists:
the obstruction is **inhomogeneous** (the RHS of the linear dependencies is
wrong) and needs both the `a_i` and `h,t`.

## Dependence on initial coefficients of A0

The first contradiction is always reached on the low side (no top-side
equation, no `b_i`, is used up to `e*`).  Up to `e*`, only
`a_0,...,a_{e*-t}` appear.  Thus for each concrete `(m,t)` the obstruction
depends only on an initial segment of `A0` (plus `h,t`).
But the length of that initial segment is **not uniformly bounded** by the
data: `delta` grows slowly with `h` (max 20 at h=18; at h=24 only 9).
There is no observed constant or linear bound in `h` (and in the abstract
tests below `e*` grows up to 83 for h=80).

## Abstract tests: the actual factor H is not used

Let `A_low[e] = 1` iff `2e+3` is prime, fixed up to `K`.  For `m` with
`p_m > 2K+3` this agrees with `primePoly m` through degree `K`.
Given an arbitrary symmetric `H` (`H_0=1`, `H_h=1`) we let
`a = A_low / H` as a formal power series and run the same low-side system.

* `dir2_abstract.py`: ALL symmetric `H` of degree `h=2..20`
  (`2^{floor(h/2)}` choices each, all `t<=h/2`, `K=60`): **26,628 cases,
  0 consistent**.
* `dir2_abstract_big.py`: random symmetric `H`, `h=21..80`, 60 samples per h,
  all `t`, `K=260`: **0 consistent**; max first witness `e* = 83` (h=78).
* `dir2_mod3only.py`: the same, but imposing ONLY the equations
  `e = 3,6,9,...`: exhaustive `h<=14`, random `h=15..20` (500 H each):
  **0 consistent**.

Interpretation: for the genuine low prime pattern, inconsistency does not
use that `H` actually divides `A` (nor that `H = gcd(A,A^rev)`); symmetry of
`H` and the low prime-prefix coefficients of `A` already suffice
empirically.  This is a clean finite-algebra statement, but it is not a
proof, and its witness length grows with `h`, so it cannot be checked by one
fixed finite computation for all `h`.

## Universality over arbitrary A is FALSE

`dir2_sparseA.py`: for arbitrary `A` supported only on prime positions
(`A_0=1`, `A_e=0` whenever `2e+3` composite) there ARE consistent cases.
They occur exactly at the known small exceptions:
* `A = primePoly 4` (`1+X+X^2`), `h=2, t=1, H=1+X+X^2, G=X`;
* `A = primePoly 8` (the known exceptional m=8), same `h,t,H,G`.
Adding one more prime coefficient (m=9,10,11) kills all of them again.
So a uniform contradiction must use more than "composite offsets are zero";
the actual (initial) prime pattern is essential.
Similarly, for arbitrary `A` with only the mod-3 zeros (`A_{3j}=0`), the
mod-3-only system is NOT universally inconsistent; e.g. `A=1`, `h=2`,
`H=1+X+X^2`, `G=X` gives `G/H = X(1+X)/(1+X^3)`, which has no positive
multiple-of-3 coefficient.

## Files

Main: `dir2_system.py` (naive system + solve), `dir2_fastscan.py`
(incremental scan 9..6500), `dir2_extremes.py`, `dir2_inspect.py`.
Abstract: `dir2_abstract.py`, `dir2_abstract_big.py`, `dir2_mod3only.py`.
Exploratory/counterexample: `dir2_sparseA.py`, `dir2_anyA.py`,
`dir2_randbits.py`, `dir2_mod3_anyA.py`, `dir2_cert.py`.

## Feasibility verdict

* The direction gives a very strong computational signal: for every actual
  `(m,t)` the affine F2 system is inconsistent already from a short
  beginning of the low-side recurrence, i.e. from a few coefficients
  `a_0..a_delta` of `A0`.
* It does NOT give a rank/counting contradiction, and the witness length is
  not a fixed constant (it grows with h).  No uniform contradiction was
  found and no Lean proof was produced.
* A concrete uniform target suggested by the data: prove that for every
  symmetric `H` (any h) and `t>=1`, with `A_low` the shifted-prime
  indicator series, `(A_low/H) G` cannot vanish at all composite offsets.
  Any proof must use the specific prime pattern (not just composite zeros)
  and would probably need an induction in h or a Hankel/Toeplitz rank
  argument; nothing of that kind is established.

## Bonus: machine-checked AR20 at m = 11

`../Ar20M11.lean` (Lean 4.36.0 + Mathlib; compile command as in README,
`lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false Ar20M11.lean`,
exit 0, log `../Ar20M11_compile.out`, no sorry/admit/axiom) proves:

* `primePoly_eleven_eq : primePoly 11 = A11` with
  `A11 = 1+X+X^2+X^4+X^5+X^7+X^8+X^10+X^13+X^14`;
* `gcd_A11_reverse : gcd A11 A11.reverse = H11 = 1+X+X^2+X^3`
  (via explicit Bezout `P11*A11+Q11*A11.reverse=H11`);
* `primePoly_eleven_div : primePoly 11 / gcd ... = A11_0`,
  `A11_0 = 1+X^3+X^6+X^9+X^11`;
* `mod3Hits_eleven : Mod3Hits (primePoly 11)`: all symmetric G of degree
  <=3 are `a(1+X^3)+b(X+X^2)`; the only two outside `{0,H11}` are `1+X^3`
  and `X+X^2`, and both give `(A11_0*G).coeff 12 = 1` (12 positive multiple
  of 3);
* `crossing_even_eleven`: the literal m=11 AR20 statement, by
  `crossing_even_of_mod3Hits`.

This is a concrete by-product, not the uniform Direction-2 contradiction.
