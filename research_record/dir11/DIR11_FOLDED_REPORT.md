# Direction 11: folded form of the primitive boundary problem

Date: 2026-12-19.  Work directory:
`F:\GoldBach\markel-lean\ar20_work\dir11\`.

## Verdict

No proof of `W(H) <= 2h` for primitive pairs with even `h >= 19`, and no
new implication toward `KernelSupportRigid`, was obtained.  The folded
coordinates do give a clean, rigorous reformulation and a new
coefficient-level criterion, recorded below.  They do not by themselves
give a contradiction, and there is a concrete obstruction to the most
natural strengthened statement.

The useful positive results are:

1. the exact fold map, degree and valuation formulas, and the equivalence
   `gcd(H,G)=1 <=> gcd(P,Q)=1`;
2. an exact one-sided power-series criterion for all the composite-zero
   equations, in folded coefficients;
3. the translation of Bezout/resultant in the folded ring, including the
   reason that it gives no extra arithmetic information;
4. a concrete no-go: the primitive boundary pairs at `h=22,28` satisfy all
   composite-zero equations through `2h-1` in folded form.  Thus no proof
   of the strengthened statement "primitive + zeros through `2h-1` imply
   `G in {0,H}`" is possible.  The target must use the equation at `n=2h`
   (or additional arithmetic at the endpoint), not just primitivity.

The scripts verify every assertion on the available boundary pairs and on
small exhaustive/random tests.

## 1. Exact fold map, degrees, valuation

All polynomials are over `F2`.  Put `y = X + X^-1` in the Laurent field
`F2(X)`.  The fixed Laurent polynomials under `X -> X^-1` form `F2[y]`.

Let `h=2m` and write, for `P in F2[y]`,

```
phi_m(P) := X^m P(X + X^-1) in F2[X].
```

For `deg P <= m`, this has the explicit ordinary-polynomial expression

```
phi_m(P) = sum_j P_j (1 + X^2)^j X^(m-j),
```

because `y^j = (1+X^2)^j X^(-j)`.  The term of largest exponent in
`X^m y^j` is `m+j`, and its smallest exponent is `m-j`.

Facts:

* `phi_m` is an injective `F2`-linear map from polynomials of degree at
  most `m` (dimension `m+1`) onto polynomials symmetric about `h` and of
  degree at most `h` (also dimension `m+1`).
* A monic degree-`2m` `H` symmetric about `h` is exactly `phi_m(P)` with
  `P` monic of degree `m`.  (If `deg P<m`, `phi_m(P)` has degree `<2m`.)
* If `G != 0` has valuation `t = ord_0(G)`, then `G=phi_m(Q)` has
  `deg Q = m-t`.  Indeed the least exponent in `phi_m(y^j)` is `m-j`, so
  the top nonzero coefficient `Q_j` produces valuation `m-j`.  In
  particular

```
H = phi_m(P),  deg P=m, P monic;
G = phi_m(Q),  deg Q=m-t, Q != 0.
```

The normalisation by adding `H` finds a representative with `t>=1`, so a
primitive non-boundary orbit can be taken with `1 <= deg Q <= m-1`;
`deg Q=m` is the `t=0` representative.

This is the exact degree statement suggested in the round-5 notes.  The
old note's `deg Q=m-t` was correct.  The map is bijective onto the
`h`-symmetric subspace, so it halves the displayed degree but not the
number of free coefficients: an `h`-symmetric polynomial already has
`m+1` independent coefficients.

## 2. Primitivity under the fold

**Lemma (folded gcd equivalence).** For even `h=2m`,
`H=phi_m(P)` monic and `G=phi_m(Q)`,

```
gcd_{F2[X]}(H,G)=1  <=>  gcd_{F2[y]}(P,Q)=1.
```

Proof sketch, including the one subtle point (the odd palindromic factor
`X+1`):

* If a nonconstant `D(y)` divides both `P` and `Q`, of degree `d`, then
  `X^d D(X+X^-1)` is an ordinary polynomial (lowest exponent 0, highest
  exponent `2d`), and it divides both
  `H=(X^d D(y)) (X^(m-d) P_1(y))` and
  `G=(X^d D(y)) (X^(m-d) Q_1(y))`.
* Conversely let `K=gcd(H,G)` be nonconstant, monic.  Reversing shows
  `K` is palindromic: `K.reverse` is again a common divisor and has the
  same degree, hence equals `K`.  (For `G`, reverse in its actual degree
  `2m-t`; its reverse is `X^{-t}G`, so the unit `X^t` is irrelevant.)
  * If `deg K` is even, `2d`, then `K=phi_d(R)` for some `R in F2[y]`
    with `deg R=d`.  Both quotients `H/K` and `G/K` are symmetric about
    degree `2(m-d)` (after the evident zero extension), so normalizing
    by `X^(m-d)` gives polynomials `P_1,Q_1 in F2[y]` and
    `P=R P_1`, `Q=R Q_1` in `F2[y]`.
  * If `deg K` is odd, every odd-degree palindromic polynomial over `F2`
    has `K(1)=0`, hence `X+1 | K`.  Then `y | P` because
    `P(0)=H(1)=0`, and `y | Q` because `Q(0)=G(1)=0`.  Here the
    ramification `X y = X^2+1=(X+1)^2` explains why the conclusion is
    divisibility by `y`, not by a linear polynomial corresponding to
    `X+1`.

Thus the folded gcd has exactly the same coprimality content as the
unfolded one; it removes no primitive solutions.

The scripts check this equivalence:

```
python check_fold_gcd.py
```

on all pairs for `m=1,2,3,4` (`8,32,128,512` pairs respectively) and on
500 random pairs for every `m=1,...,12`: no mismatches.

## 3. Exact coefficient criterion in folded variables

Define the symmetric Laurent coefficients

```
p_j := [X^j] P(X+X^-1),     q_j := [X^j] Q(X+X^-1),   -m <= j <= m.
```

Equivalently, with ordinary binomial coefficients modulo 2,

```
p_j = sum_{l >= |j|, l == j (mod 2)} P_l * binom(l, (l+j)/2),
q_j = sum_{l >= |j|, l == j (mod 2)} Q_l * binom(l, (l+j)/2).
```

In particular `p_{-j}=p_j`, `q_{-j}=q_j`, and `p_{-m}=1` because `P` is
monic of degree `m`.

Let

```
R(X) := G(X)/H(X) = sum_{n>=0} r_n X^n in F2[[X]],
r_n := [X^n] G/H  (with r_n=0 for n<0).
```

The coefficient sequence is equivalently defined by `H R=G`, i.e.

```
r_n = g_n + sum_{i=1}^{min(n,2m)} H_i r_{n-i},
```

where `g_n=[X^n]G` (equivalently `r_0=G_0`; for `t>0`,
`r_0=...=r_(t-1)=0` and `r_t=1`).

In folded terms it satisfies, in `F2((X))`,

```
sum_{s=-m}^m p_s r_{j-s} = q_j                 for every j in Z,
```

with the convention `r_k=0` for `k<0`.  Conversely this system together
with `deg Q <= m` and `p_{-m}=1` determines the one-sided sequence `r`.

**Important correction to a tempting argument.** The rational function
`R=Q(y)/P(y)` is invariant under `X -> X^-1`, but this does **not** imply
`r_{-n}=r_n` for its Taylor coefficients at 0.  The coefficients at
negative indices are zero.  Symmetry relates the expansion at infinity
to the expansion at zero; it is not a two-sided symmetry of the
one-sided Taylor series.  Using `r_{-n}=r_n` was tested and immediately
fails `P R=Q` for the boundary pairs (the corrected one-sided
calculation has zero mismatches).

Now for `n>=0`

```
E(X)=A(X)R(X),          e_n := [X^n] E = sum_{i=0}^n a_i r_{n-i}.
```

The full low-window condition is exactly

```
(C_N)   for every 0<=n<=N with a_n=0:   sum_{i=0}^n a_i r_{n-i}=0.
```

Hence a primitive boundary pair is exactly a pair `(P,Q)` such that:

```
deg P=m, P monic, deg Q=m-t (t>=1), gcd(P,Q)=1,
and (C_(2h-1)) holds for the one-sided sequence r determined by P,Q.
```

`W(H)=2h` for primitive pairs with first violation `F=2h`; the statement
`W(H)<=2h` needs `(C_(2h))`, not merely `(C_(2h-1))`.

The script `probe_criterion.py` verifies the folded convolution and the
`e_n` formula for the three primitive boundary pairs at `h=22,28` and for
the `m=1` exception below.  The direct ordinary quotient and folded
convolution agree at every tested coefficient.

## 4. Bezout/resultant in the folded ring

For primitive pairs `gcd(P,Q)=1` in `F2[y]`, write the canonical-ish
Bezout identity

```
P U + Q V = 1,           U,V in F2[y].
```

Replacing `Q=P R` in the rational function field gives

```
U + R V = 1/P = X^m/H.
```

Coefficientwise, with `w_nX^n := X^m/H` and `r_k=0` for `k<0`,

```
u_n + sum_s v_s r_{n-s} = w_n          for all n in Z.
```

This is an exact folded Bezout transducer for the coefficients, but it
is only a rearrangement of `R=Q/P`: it introduces the same generic
witnesses and no arithmetic.  For example, on the boundary pairs:

```
h   P       Q       deg(U),wt(U)   deg(V),wt(V)
22  0xa23   0x513   9,4            10,3
22  0x8c1   0x7dd   8,4            9,5
28  0x41ce  0x2349  10,7           11,9
```

and `P U + Q V=1` was checked exactly.  Over `F2`, any resultant of
coprime `P,Q` is the sole nonzero element `1`, so it contains no
additional information.  The folded Bezout package therefore has the
same limitation as the unfurled one recorded in direction 7.

## 5. The concrete non-folded exception and a boundary no-go

For the actual `m=8` prime polynomial, `h=2=2m` with `m=1`:

```
H = 1+X+X^2 = 0x7,       G = X = 0x2,
P = 1+y = 0x3,            Q = 1 = 0x1,
gcd(P,Q)=1.
```

The folded criterion `(C_4)` holds and `G=X` is not `0` or `H`.  Thus
the entire folded gcd/Bezout criterion plus primitivity is still false
at `m=1`; any claimed uniform theorem from those algebraic hypotheses
alone is false.  The `h>=19` hypothesis must be used through the actual
prime prefix.

There is also a no-go specific to h>=19.  The three primitive boundary
pairs at `h=22` and `h=28` have folded data

```
h   H            G            P       Q       degQ   first bad n
22  0x405d01     0x2a9caa     0xa23   0x513   10     44=2h
22  0x527f25     0x3988ce     0x8c1   0x7dd   10     44=2h
28  0x1169b2d1   0xaf9f3ea     0x41ce  0x2349  13     56=2h
```

For each, `gcd(P,Q)=1`, `gcd(H,G)=1`, and `(C_(2h-1))` holds.  Hence no
argument using only primitivity and composite-zero equations strictly
before `2h` can prove the target for all `h>=19`.  They are not
counterexamples to `W<=2h`: at `n=2h` the values `4h+3` are respectively
`91` and `115`, both composite, and the first violation at `n=2h` is
exactly what raises the kernel rank at the final equation.  This is the
folded translation of the `4h+1` prime / `4h+3` composite pattern:

```
n=2h-2 -> 2n+3=4h-1,
n=2h-1 -> 2n+3=4h+1,
n=2h   -> 2n+3=4h+3.
```

Any proof of `(C_(2h) & primitive) => G in {0,H}` must use enough
arithmetic at the final window (or a genuine uniform determinantal
identity).  In the branch where `4h+3` is prime there is no equation at
`n=2h` at all, so the last endpoint cannot be used directly there; an
earlier composite zero or a different argument must do the work.

## 6. Feasibility assessment

The folded reformulation is exact and useful for computation: the
unknowns are `m+1` coefficients of `Q` and the denominator is a monic
degree-`m` polynomial in `y`.  But it is a bijective change of
coordinates on the symmetric subspace, not a relaxation.  The folded
system has the same number of variables and the same `C_N` information as
the unfurled system.  The `gcd` condition is equivalent exactly; the
resultant is `1`; the Bezout witnesses are generic; and the `m=1`
primePoly8 exception survives in folded form.  Thus there is no evident
pure folded-algebra proof, and the `h=22,28` boundary pairs rule out the
natural stronger coefficient lemma.

I found no induction measure in `m`, no descent from primitive plane
curves to smaller bad pairs, and no uniform fixed set of composite rows.
The target remains open.  A plausible proof would need a genuinely new
uniform arithmetic/determinantal statement about the actual prime prefix
of length `4m`, not merely the fold or Bezout identities.

## Files

* `folded_core.py` -- GF(2) arithmetic, exact fold, prime prefix.
* `probe_folded.py` -- folds all 19 recorded primitive boundary orbits;
  prints `P,Q`, degrees, weights, gcds and checks expansion.
* `check_fold_gcd.py` -- exhaustive/random test of the folded gcd lemma.
* `probe_support.py` -- direct ordinary-power-series support patterns.
* `probe_criterion.py` -- verifies the one-sided folded coefficient
  criterion and the `e_n` formula.
* `factor_probe.py` -- optional factor output for the boundary `P,Q`.
* `probe_bezout_fold.py` -- folded Bezout witnesses for h=22,28.
