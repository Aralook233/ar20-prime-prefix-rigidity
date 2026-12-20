# Padé / reciprocal / valuation attack on the defect equation

Date: 2026-12-19, continuation of `REPORT.md`.

## 0. Correct statement

Literally "no nonzero W" is false: W=A (the all-ones vector), C=0 always
solves the homogeneous equation.  The target is: no nonconstant W
(i.e. W not in {0,A}) with C supported on U.

Put g=t-D and B=C/x^g.  Since U subset [g,D], B is a polynomial supported
on V=(S cap [g,D])-g subset [0,D-g], and the defect equation becomes

```
W A^R + W^R A = B + x^(2D) B(x^-1).                         (E)
```

This form was checked on the D=2309 and m=29 solutions.

## 1. Homogeneous C=0: what reciprocal gcd proves

Let H=gcd(A,A^R), h=deg H.  If C=0 then
W A^R = W^R A.  Standard reciprocal factorization gives

```
W = (A/H) G,       G^R = G,       deg G <= h.
```

If h=0, this forces W=cA, hence only the trivial constant solutions.  Thus
C=0 is rigorously excluded whenever gcd(A,A^R)=1.  For actual prefixes
30<=m<=500 this happens for 98 of the 471 values (first: m=32,36,38,40,...).
It does NOT treat C!=0; and for h>0 the remaining support exclusion in
W=(A/H)G is the old open homogeneous problem.

## 2. Valuation at x=1: an exact parity lemma

Let v(f) be the order of vanishing of f at x=1 (the (x+1)-adic
valuation), with the convention v(0)=infinity.  Put

```
a=v(A)=v(A^R),  p=v(W)=v(W^R),  r=v(B).
```

Then for P=W A^R+W^R A and R=B+x^(2D)B(x^-1):

* v(P) is always even;
* v(P)=a+p+1 if a+p is odd, and v(P)>=a+p+2 if a+p is even;
* v(R) is always even;
* v(R)=r+1 if r is odd, and v(R)>=r+2 if r is even.

The proof is the local expansion at x=1.  If f=(x+1)^s u with u(1)=1 and
deg <=D, then f^R=(x+1)^s x^(D-s) u(x^-1).  In char 2, the derivative at
x=1 of u(x)+x^k u(x^-1) is (k mod 2), so the first two terms cancel and
the next (first Hasse) derivative is k mod 2.  For P the two exponents add
to a+p; for R the exponent is 2D-r and its parity is r.

Consequences are only necessary parity/lower-bound conditions.  On the two
known nonconstant solutions:

| solution | a | p | r | v(P)=v(R) |
|---|---:|---:|---:|---:|
| D=2309 W0 | 0 | 3 | 3 | 4 |
| actual m=29 W | 1 | 3 | 4 | 6 |
| actual m=29 complement W' | 1 | 1 | 4 | 6 |

The last row shows that equality does not generally force r=a+p: the
a+p=2 bound for v(P) is 4 while both sides are actually 6 due to further
cancellation.  Thus the valuation identity leaves many admissible tuples
for every actual A and does not contradict the equation by itself.

## 3. Padé/rational viewpoint

For gcd(A,A^R)=1, multiplication by A^R is invertible mod A, so for every B
there is a unique W of degree <D modulo A satisfying (E):

```
W = (B + x^(2D)B(x^-1)) * (A^R)^(-1)  mod A.
```

Thus there is no algebraic existence obstruction in the Padé equation: E
always has a unique W for every B when h=0.  The entire content of Pm is
that this W has zero coefficients outside S (unless B=0 and W constant).
Equivalently, a rational approximant with specified support must satisfy
D-n linear incidence conditions.  This is just the original hard rank
problem in rational form.

The D=2309 example has h=0 and a nonconstant solution, so no argument that
uses only coprimality/gcd or the generic Padé existence theorem can exclude
actual prefixes.  The m=29 actual solution also satisfies the same identity.
Actual-prefix exclusion must use the specific positions of S_m.

## 4. Mason-Stothers

Writing (E) as the four-term relation
W A^R + W^R A + B + x^(2D)B^- =0 does not give a useful Mason bound.
After removing any common factor, Mason gives
deg <= deg rad(product)-1 <= deg(product), which is only O(D) and trivial;
bounding distinct roots by the number of nonzero terms is false (x^n+1 has
two terms and arbitrarily many roots).  D=2309 gives a solution with h=0
and no apparent gcd reduction, so any claimed Mason-type no-solution theorem
from these hypotheses would be false.  A new lacunary/prime-specific
argument would be required.

## 5. Conclusion

No proof for actual prefixes was obtained.  The algebra identifies exactly
where the difficulty is: for h=0 (many actual prefixes) B is in bijection
with a unique W via Padé, and the obstruction is purely the support
condition supp(W) subset S on that solution.  Reciprocal structure excludes
only C=0; valuation gives even-order parity constraints but no contradiction;
Mason-Stothers does not exploit the sparse support strongly enough.

A possible future route is an inverse theorem: any low-density
(non-reflection-symmetric) S for which a nonconstant solution of (E) exists
must either have high density or a large approximate reciprocal symmetry.
The D=2309 solution falls in the symmetry branch, m=29 in the dense branch.
No such dichotomy is proved in the present work.
