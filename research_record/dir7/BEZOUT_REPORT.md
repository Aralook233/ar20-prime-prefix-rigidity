# AR20 direction 7: Bezout/resultant report

Date 2026-12-19.  Work directory:
`F:\GoldBach\markel-lean\ar20_work\dir7`.

## Verdict

The Bezout/resultant direction gives two clean, rigorous algebraic lemmas
(below), but it does **not** yield a proof of support exclusion.

The obstruction is not just a failure to find a proof.  The actual
`primePoly 8`, including its full prime support and all its composite zeros,
is a counterexample to support exclusion, while satisfying `gcd(A0,B)=1`,
the equal-degree/twisted Bezout identities, and the `h`-symmetry hypotheses.
Consequently no argument using only those algebraic hypotheses can work
uniformly; an `m >= 9` (or `m >= 10`) arithmetic input must be used
essentially.  Moreover, over `F_2` the resultant is only 1 and carries no
information, and the Bezout witnesses are dense with no useful pattern.

## 0. Setup

Let `A` be nonzero over `F_2`, `A(0)=1`, `L=deg A`.  Put
`H=gcd(A,A^rev)`, `h=deg H`, `A0=A/H`, `D=deg A0=L-h`, and
`B=rev_D(A0)`.  Since `H` is palindromic, `A^rev=H B`, hence
`gcd(A0,B)=1`.  Both `A0` and `B` are monic of degree `D` and have constant
coefficient 1.

Let `E=A0*G`, with `G` symmetric about `h`, `deg G <= h`.  Then

```
E^rev := rev_L(E) = B*G.                                      (1)
```

Choose the canonical Bezout witnesses `U,V` by

```
U*A0 + V*B = 1,       deg U < D, deg V < D.                    (2)
```

They are unique with these degree bounds.

## 1. Reciprocal Bezout duality

Let `delta=max(deg U,deg V)`, and define

```
U* = X^delta U(1/X),       V* = X^delta V(1/X).
```

Then:

**(a)** `delta > 0` and `deg U = deg V = delta`.

Proof: reversing (2) in degree `D+delta` gives

```
U* * B + V* * A0 = X^(D+delta).                                (3)
```

The constant coefficient of (3) is `0`; it is the sum of the coefficients
of `X^delta` in `U` and `V`.  Since `delta` is the maximum degree, both top
coefficients are nonzero and in `F_2` must both be 1.  Hence both degrees
equal `delta`.

**(b)** `U(0)+V(0)=1`.  Thus exactly one of `U*,V*` has degree `delta`;
the other has smaller degree.  In particular

```
Delta := U*U* + V*V* != 0.                                     (4)
```

Indeed, if `U(0)=1` then `deg U*=delta` and `deg V*<delta`, so `U U*` has
degree `2 delta` while `V V*` has smaller degree.  The other case is
symmetric.

**(c)** At roots of `A0` (with the evident divisibility interpretation),

```
U* == X^(D+delta) V   (mod A0),
V* == X^(D+delta) U   (mod B).
```

These are direct consequences of (3) and (2).  They are genuine reciprocity
relations for the Bezout witnesses, but they do not involve the support of
`E` yet.

## 2. Exact Bezout characterization of the kernel

For any `E` with `deg E <= L`, put
`E^rev=rev_L(E)` and define

```
T(E) := U*E + V*E^rev.                                         (5)
```

**Theorem.** `T(E)` has degree at most `h` and is symmetric about `h`
(i.e. `rev_h(T(E))=T(E)`) if and only if there is a polynomial `G`, of
degree at most `h` and symmetric about `h`, such that

```
E = A0*G,        E^rev = B*G.                                  (6)
```

In that case necessarily `G=T(E)`.

Proof.  If (6) and symmetry hold, then
`T(E)=(U A0+V B)G=G`, which has the required properties.

Conversely suppose `G:=T(E)` satisfies `deg G<=h` and `rev_h(G)=G`.
Use the Laurent identity

```
rev_h(U*E) = X^(-D-delta) * U* * E^rev,
rev_h(V*E^rev) = X^(-D-delta) * V* * E.
```

Therefore symmetry of `G` says

```
U E + V E^rev = G,
X^(D+delta) G = U* E^rev + V* E.                               (7)
```

The pair `(A0*G, B*G)` satisfies the same two linear equations in the two
unknowns: this follows from (2), (3), and (1).  The coefficient determinant
of the system is `Delta=U U* + V V*`, nonzero by (4).  Hence the solution
is unique, and `(E,E^rev)=(A0*G,B*G)`.  QED.

This is a positive exact reformulation: membership in the reciprocal
kernel is equivalent to `T(E)` being a low degree `h`-symmetric polynomial.
It does not strengthen the problem: the map `T` is an isomorphism onto its
image and the determinant is a unit in the relevant function field, not a
sparse or prime-support-sensitive certificate.

### Coefficient and support form

From (5), `G=T(E)`.  If `supp(E) subset S := supp(A)`, then

```
supp(G) subset (supp U + S) union (supp V + (L-S)).             (8)
```

Also, from (7) and `deg G<=h`,

```
[X^n](U* E^rev + V* E) = 0     for 0 <= n < D+delta.            (9)
```

These are valid exact coefficient constraints, equivalent to the original
kernel equations after `E=A0*G`.  In computations (8) is nearly vacuous:
for all tested `m=10..100` the right side of (8) covers every index in
`[0,h]`, except `m=24` where only index 1 is left uncovered.  The full
equations (9) are dense pseudorandom-looking linear equations, not a
uniform arithmetic lemma.

## 3. Resultants and subresultants

Over `F_2`, if `gcd(A0,B)=1`, then `Res(A0,B)` is a nonzero element of
`F_2`, so it is necessarily `1`.  It contains no further information.
There is also no canonical integral lift of `A0` (it came from division in
`F_2[X]`), so integral resultants are not intrinsic to the problem.

Since `A0` and `B` are monic and `F_2` has only the unit 1, the
subresultant sequence is just the monic Euclidean remainder chain; no
scalar factor survives.  Its final nonzero entry is `1`, which is exactly
`gcd(A0,B)=1`.  Thus neither the resultant nor the subresultant scalars
provide an extra invariant to combine with prime support.

## 4. Experimental evidence for the witnesses

Scripts in this directory use bit-packed `F_2` polynomial arithmetic.
For every `m=10..500` tested, `deg U=deg V` held with no exception,
confirming (a).  The endpoint pair `(U(0),V(0))` was always one of
`(1,0),(0,1)`, confirming (b).  The twisted identity (3) was checked on
the first 100 cases with no failure.

The witnesses are dense:

```
m   D    degU=degV   wt(U)  wt(V)
10  11      7          5      6
24  33     32         17     16
120 328   327        173    154
140 401   399        200    201
```

More extensive scans can be run in small chunks with
`scan_bezout_degrees.py <lo> <hi>`.

For `m=10` an exhaustive enumeration of all `2^14` possible `E` of degree
at most 13 gives exactly `4 = 2^(floor(h/2)+1)` solutions of the
low/symmetric condition for `T(E)`, matching the kernel dimension
`floor(h/2)+1`.  Restricting to the 9 prime-support positions leaves
exactly `{0,A}` (`A=0x25b7`).  This confirms the theorem computationally at
the smallest target instance.

## 5. Decisive obstruction: the actual m=8 case

For `m=8` (`primePoly 8`, not an arbitrary support):

```
A  = 0x1b7 = 1+X+X^2+X^4+X^5+X^7+X^8,   L=8,
H  = 0x7   = 1+X+X^2,                   h=2,
A0 = 0x51  = 1+X^4+X^6,                 D=6,
B  = 0x45  = 1+X^2+X^6 = rev_6(A0).
```

One checks `gcd(A0,B)=1`.  The canonical Bezout witnesses are

```
U = 0x5 = 1+X^2,       V = 0x4 = X^2,
U*A0 + V*B = 1,        deg U = deg V = 2 = delta.
```

Now take `G=X`.  It is symmetric about `h=2` and has degree 1 <= h, but
`G != 0,H`.  Its product is

```
E = A0*G = X+X^5+X^7 = 0xa2,
supp(E)={1,5,7} subset {0,1,2,4,5,7,8}=supp(A).
```

Thus support exclusion fails for the actual `primePoly 8`, even though all
the coprimality, Bezout, reciprocity and symmetry hypotheses hold.  It also
satisfies the mod-3 composite-zero pattern because it is a real prime
polynomial.  This is the known `m=8` exceptional case, but its relevance
here is categorical: any proof from the Bezout/resultant package alone
would also incorrectly prove `m=8`.  An essential `m>=9` arithmetic input
(not merely mod-3 zeros) is unavoidable.

## 6. Bottom line

* Rigorous and reusable: reciprocal Bezout duality (a),(b); the exact
  characterization theorem; coefficient/support constraints (8),(9).
* Vacuous for a uniform proof: `F_2` resultant = 1; subresultants are only
  EEA; witnesses are dense and generic; support-set bound covers almost
  everything.
* Decisive no-go for pure Bezout reasoning: the actual `primePoly 8` is a
  counterexample satisfying all algebraic hypotheses.
* Recommendation: do not pursue Bezout/resultant as a standalone proof of
  AR20.  It may be retained only as a dual linear-algebra reformulation or
  as a way to organize finite rank computations.
