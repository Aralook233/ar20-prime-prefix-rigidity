# Fresh-eyes attack on actual-prefix Pm

Date: 2026-12-19. Work directory: `ar20_work/fresh_attack`.

## Result

No proof of `Pm` and no counterexample for an actual prefix were found.
The new work consists of (i) an exact defect-polynomial reformulation of
`Pm`, (ii) two concrete obstructions to natural proof routes through
autocorrelation support/reflection symmetry, and (iii) four new passing
samples up to `m=10000`.

## 1. Exact defect-polynomial form of Pm

Let `S=S_m`, `|S|=n`, `D=max S`, `t=D_{m+1}>D`, `g=t-D`, and
`U=S cap [t-D,D]`, `E=t-U`.
For `b:S->F2`, put `W(x)=sum_{p in S} b(p)x^p`,
`A(x)=sum_{p in S}x^p`, and `A^R=x^D A(x^{-1})`, `W^R=x^D W(x^{-1})`.
Then

```
<x,d_k> = [x^{D+k}] (W A^R + W^R A)     (k>0).
```

For a Pm failure (a nonconstant `b` with `<b,d_k>=0` for every `k in B`),
all positive coefficients can occur only for `k in E`.  Define
`C(x)=sum_{k in E}<b,d_k> x^{t-k}` (supported in U). Then, in F2[x],

```
W A^R + W^R A = x^t C^R + x^{D-t} C,       C^R=x^D C(x^{-1}).
```

Conversely, a nonconstant W supported on S satisfying this identity with C
supported on U is a Pm counterexample.  This is an inhomogeneous
reciprocal/Padé equation: it is the homogeneous `C=0` full-kernel equation
from the earlier kernel report, with an error term supported on the
reflected window U.

This exact certificate was checked explicitly in
`defect_check.py`:

* for the audit's D=2309 counterexample `W0`, with `C` supported on
  `{68,73,77,82,2273,2278,2282,2287}`;
* for a nonconstant dual vector of the actual small failing case m=29
  (`W={0,1,2,7,14,17,25,28,34,35,47,49,52,53}`), with C supported on
  `{5,7,8,13,25,29,32,34,38,47,49,53}`.

Thus the actual-prefix problem is precisely to exclude a sparse reciprocal
defect supported on the reflected next-step window, not merely to recompute
the same rank matrix.

## 2. Small autocorrelation support does not force reflection symmetry

Two natural attempted proof routes are false.

### 2.1 Weight bound on |T_b| cannot suffice

For b with support W, define `T_b={1<=k<=D:<b,d_k>=1}`.  At the actual
prefix m=30 (`n=29,D=55,t=62,|E|=24`):

```
T({7,50})       = {7,13,16,27,30,37,49,50}                 (weight 8)
T({10,13,19})   = {5,6,10,14,17,27,30,31,43,45}           (weight 10)
T({2,22,35,55}) = {9,11,12,15,18,32,34,42,54,55}          (weight 10)
```

All have weight `<= n` and `< |E|=24`, but none is contained in E; e.g.
`5,6` are outside E for the second, and `7` is outside E for the first.
Thus no bound of the form `|T_b|>n` or `|T_b|>|E|` can prove Pm.
(The examples are not dual kernel vectors; they refute the proposed
intermediate inequality, not Pm.)

### 2.2 Small autocorrelation support does not force symmetry either

The witnesses `{10,13,19}` and `{2,22,35,55}` are not reflection-symmetric
and have different centers from the D=2309 witness.  Hence a proof cannot
assert "small T_b => W is paired about some centre" and then invoke a
Goldbach-pair count for primes.  We also checked all actual failing small
prefixes m=9..29: their nonconstant kernel spaces are generally not spanned
by reflection-symmetric vectors (only m=9,10,11,17 have any symmetric
nonconstant kernel vector; most have none).

The D=2309 construction works because S itself is almost symmetric about
c=2307 (five boundary defects), not merely because its witness is paired.
Actual prefixes are not close to such a symmetry: maximum reflection
overlaps `max_c |S cap(c-S)|` are `24/29` at m=30, `64/99` at m=100,
`308/499` at m=500, and `536/999` at m=1000.  This is only numerical
support for a sieve/inverse-theorem route, not a proof; Section 2.2 shows
that the simplest inverse theorem is false.

## 3. New computational checks at larger actual prefixes

Using exact GF(2) bitmask elimination, all four new sampled actual-prefix
cases pass `rank B = n-1`:

| m | n | D | t | |B| | rank B |
|---:|---:|---:|---:|---:|---:|
| 4000 | 3999 | 18905 | 18914 | 14913 | 3998 |
| 5000 | 4999 | 24304 | 24308 | 19308 | 4998 |
| 7500 | 7499 | 38102 | 38105 | 30606 | 7498 |
| 10000 | 9999 | 52363 | 52370 | 42369 | 9998 |

This extends the previously archived exhaustive m=30..500 and sampled
checks up to m=3000.  It is evidence only, not an all-m theorem.

## 4. Precise remaining obstruction

A proof of Pm must rule out nonzero solutions of the defect equation in
Section 1 with support constraints `supp W subset S` and `supp C subset U`,
for the actual shifted-prime set.  Generic linear algebra cannot do this:
ordinary full-row rigidity holds and the small counterexamples show that
the row space and extension type alone do not distinguish P-true from
P-false cases.  Pure autocorrelation weight or reflection-symmetry of W is
also insufficient by Section 2.  What remains unproved is an arithmetic
statement controlling the support of the reciprocal defect for the exact
initial segment of primes; no new argument for that statement was found.
