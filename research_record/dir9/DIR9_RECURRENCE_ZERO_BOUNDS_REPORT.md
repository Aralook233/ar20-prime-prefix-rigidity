# AR20 direction 9: positive-characteristic linear-recurrence zero bounds

Date 2026-12-19.  Work directory:
`F:\GoldBach\markel-lean\ar20_work\dir9`.

## Executive verdict

No proof of the AR20 support-exclusion statement was obtained.  The
literature direction is a genuine no-go for the natural homogeneous
formulations, not merely an uncompleted calculation.

The main points are:

1. Derksen's positive-characteristic Skolem-Mahler-Lech theorem gives only
   that the zero set is `p`-normal (a finite union of arithmetic progressions,
   `p`-nested sets and finite sets).  Its quantitative corollary bounds the
   *upper Banach density of zeros only when the zero set contains no infinite
   arithmetic progression*.  Over a finite field, a nonzero recurrence with
   invertible transition is purely periodic.  Its zero set is either empty or
   already a union of infinite arithmetic progressions, so the quantitative
   hypothesis fails in exactly the nonempty case.
2. The sequence for which `H` is a homogeneous denominator is the inverse
   kernel `u = 1/H`, not `A0 = A/H` and not `E = A0 G`.  The latter two are
   finite polynomials; `H A0 = A` is inhomogeneous up to the prime endpoint,
   and `H E = A G` is inhomogeneous.  A nonzero finite-support sequence over
   `F2` cannot satisfy a homogeneous recurrence of positive order with
   invertible transition.  Thus the usual finite-field zero bounds do not
   govern the coefficients that AR20 constrains.
3. For `u = 1/H` there is a sharp elementary quantitative zero fact:
   every `h` consecutive coefficients contain a `1`, and the bound is
   attained (`h-1` consecutive zeros).  This is the only universal
   consecutive-zero bound available here.  The actual observed `H` attain
   it, and their zero sets are about half the period, so zero-count or
   zero-density bounds are nowhere near forcing a composite hit for `E`.
4. `p`-automaticity gives no lower bound on nonzeros and no upper bound on
   gaps: `p`-automatic zero sets may be extremely sparse, and every finite
   set is automatic.  Since every nonzero `E = A0 G` is finite, automaticity
   is vacuous for `E`.  For an infinite periodic `u`, every nonempty residue
   class modulo its period contains infinitely many composites, but this
   says nothing about the truncated polynomial `E`.
5. The failure is structural, not just a gap in the theorem statements:
   the actual `m = 8` exceptional prefix has the nonzero bad `G = X`, and
   the periodic relaxation from direction 4 has nonzero composite-avoiding
   tails.  Any proof must use everything specific to `m >= 9`; a general
   zero-set theorem for recurrences over `F2` would apply to `m = 8` too.

## 1. What the literature actually says

The relevant theorem is Derksen, *A Skolem-Mahler-Lech theorem in positive
characteristic and finite automata*, Invent. Math. 168 (2007), 175-224,
<https://arxiv.org/abs/math/0510583>, Theorem 1.8:

> If `K` has characteristic `p > 0` and `a` is a `K`-valued linear
> recurrence sequence of order `d`, then its zero set is `p`-normal of order
> at most `d - 2`.

Theorem 1.10 makes the description effective for finitely generated
`K/F_p`.  These statements describe the shape/size of the automaton.  They
do not give a bound saying that a nonzero sequence must be nonzero at a
specified position.

The quantitative statement is Corollary 1.11: if `Z(a)` contains no infinite
arithmetic progression, then

```
delta_{Z(a)}(n) = O(log(n)^(d-2)),
```

where `delta_S(n)` is the largest number of elements of `S` in an interval
of `n` consecutive integers.

Christol's theorem says that over a finite field the coefficient sequence of
an algebraic formal power series is `p`-automatic.  Rational series (the
linear-recurrence case here) are a very special case: their coefficient
sequences are eventually periodic.  Automatic zero sets as such can have
arbitrary sparse patterns (for example a zero set contained in the powers of
`p`), so Christol's theorem supplies no interval lower bound and no count
bound on the nonzero terms.

There is also a known Schuetzenberger-type obstruction: an infinite-support
`p`-automatic sequence over a finite alphabet cannot be supported only on
the primes.  This is about *infinite* support.  Every finite coefficient
sequence is `p`-automatic, so the obstruction does not apply to `E`.

## 2. Exact finite-field statements

### Lemma 1: inverse-kernel periodicity and sharp zero run

Let `H in F2[X]` have degree `h`, be palindromic, and satisfy `H(0) = 1`.
Let

```
T = ord_H(X),       Q = (1 + X^T) / H,       u_n = [X^n] 1/H.
```

Then `u` is purely `T`-periodic, and its period block is the coefficient
vector of `Q` padded to length `T`.  More precisely `deg Q = T - h`, so among the `T` coefficients of the period
block the final

```
T-h+1, ..., T-1
```

are exactly `h - 1` consecutive zeros.  Also `u` cannot vanish on `h`
consecutive indices: if

```
u_n = u_{n+1} = ... = u_{n+h-1} = 0,
```

the order-`h` homogeneous recurrence for `u` (its transition matrix is
invertible because `H(0) = H_h = 1`) propagates the zero block forwards
and backwards, contradicting `u_0 = 1`.

Consequently every `h` consecutive indices contain a `1`, the maximum zero
run is exactly `h - 1`, and the number of zeros in one period is at most

```
T - ceil(T/h).
```

The bound on a run is sharp independently of the arithmetic of `H`; it is
attained by the actual examples in Section 3.

### Lemma 2: why the finite polynomials do not satisfy the needed
### homogeneous recurrence

We have `H A0 = A` and `H E = A G`.

* `A != 0` has nonzero coefficients at prime positions up to its top degree,
  so `H A0 = A` is not homogeneous on the required range.  There is no
  order-`h` homogeneous recurrence with invertible transition satisfied by
  the finite sequence `(A0_n)_{n>=0}`.  Indeed, such a sequence would be
  purely periodic and could not be nonzero with finite support.
* The same argument applies to `E = A0 G`: it is a polynomial, so its
  infinite coefficient sequence is eventually zero.  A nonzero finite-support
  sequence cannot have a homogeneous recurrence with nonzero trailing
  coefficient for all indices.  Its minimal recurrence as an infinite
  sequence has trailing coefficient zero (a factor `X^N`).
* The relation `H E = A G` is inhomogeneous.  At a composite position `n`
  we know `A_n = 0`, but `(A G)_n` is a sum over prime positions and is not
  known to vanish.  Therefore the zero-run lemma for homogeneous `u` cannot
  be applied to `E`.

Thus substituting `u` for `A0`, `A0 G`, or `A/H` would be a fatal error.
This is the exact place where the proposed zero-bound route breaks.

### Lemma 3: Derksen's quantitative hypothesis over `F2`

For a nonzero recurrence over `F2` whose transition is invertible, the zero
set is a finite union of residue classes modulo the period (if nonempty, it
contains an infinite arithmetic progression).  Hence Corollary 1.11 is empty
unless the zero set is empty.  In the finite-support case the zero set
contains all sufficiently large integers, so it contains arithmetic
progressions and the hypothesis also fails.  Derksen's theorem itself only
returns the tautological `p`-normal description of an eventually zero
sequence (or a periodic one).

## 3. Application to the observed small-degree `H`

The following uses the first `m` having each observed `h` in
`dir1/hvals_17000.txt`; `H = gcd(A, A.reverse)` was recomputed from the
prime prefix.  `T = ord_H(X)`, `wt(u)` is the number of ones in the `T`
coefficients of `1/H`, and `max_run` is the largest circular run of zeros.

```
 h   m(rep)       T    wt(u)   #zeros  max_run
 1        9       1        1        0        0
 2       10       3        2        1        1
 3       11       4        2        2        2
 4       15       4        1        3        3
 5       61       8        4        4        4
 6       34      15        6        9        5
 7       89       8        2        6        6
 8       60      30       14       16        7
 9       67      15        5       10        8
10       24      35       10       25        9
11      779      31       15       16       10
12      800      84       42       42       11
13      189      16        4       12       12
14      352      42       20       22       13
15      899     127       65       62       14
16     1199      86       43       43       15
17     7693     520      260      260       16
18      414     645      330      315       17
19     4023     511      241      270       18
20     3848     645      282      363       19
22      866    1155      582      573       21
24     6330    1365      678      687       23
28    15398   21588    10794    10794       27
```

All rows have `max_run = h - 1`, confirming that the only universal
consecutive-zero bound is sharp on the actual recurrence.  The zero count is
roughly half the period, so zero-density information about `u` cannot be
used as a lower bound on zeros of the convolution `E`.

The script is `zero_bounds.py`; it also asserts every reported `max_run`.

## 4. Concrete counterexamples to over-broad use of zero bounds

* `m = 8` (the known exceptional actual prime prefix):
  `A = 1 + X + X^2 + X^4 + X^5 + X^7 + X^8`,
  `H = 1 + X + X^2`, `A0 = 1 + X^4 + X^6`, `h = 2`,
  `G = X` is `2`-symmetric, and
  `A0 G = X + X^5 + X^7` has support `{1,5,7}` contained in
  `supp(A) = {0,1,2,4,5,7,8}`.  So any general finite-field or automatic-set
  theorem that does not use `m >= 9` (equivalently, enough actual prime
  prefix) is false.  This matches the previously recorded exception.
* Direction 4 gives, for `m = 10`, a nonzero `T = 6` periodic even block
  `R = X^2 + X^3 + X^4` with zero response at every composite position
  `n <= L` but nonzero later.  Thus periodicity plus the low composite zeros
  alone cannot force a nonzero convolution to be supported on the finite
  prime set; finiteness/tail cancellation is essential.

## 5. Honest feasibility

* Could Derksen/Christol/automatic zero-set bounds prove AR20 directly?
  No, for the reasons above: the constrained objects are finite
  polynomials, not the inverse recurrence `u`; finite support makes
  automaticity and zero-density statements vacuous; and Derksen's
  quantitative alternative is incompatible with finite-field periodicity
  (or with eventual zero).
* Is there a useful new unconditional quantitative lemma?  Yes, only the
  sharp zero-run statement for `u` in Lemma 1.  It applies to the observed
  `H`, but it is about `1/H` and does not transfer to `A0 G`.
* What would be needed for a proof?  A bound on zeros of the *inhomogeneous*
  convolution `E = A0 G` that uses the actual prime prefix and the symmetry
  of `G`, not a theorem about homogeneous recurrences over `F2`.  No such
  theorem was found in the literature searched.

No Lean file was added: the rigorous content here is the elementary
finite-field/periodicity argument above and does not prove AR20.

## Files

* `zero_bounds.py` -- recomputes the table and checks `max_run = h - 1`.
* This report.
