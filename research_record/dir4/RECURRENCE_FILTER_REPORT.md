# AR20 direction 4: recurrence-filter report

Date 2026-12-19. Work directory:
`F:\GoldBach\markel-lean\ar20_work\dir4`.

## Executive verdict

No proof of the AR20 support-exclusion statement was obtained.  The
recurrence-filter direction can, however, be made completely rigorous and
gives a clean exact reformulation plus two useful normalization lemmas.  The
main negative conclusions are:

1. For an **actual** divisor `H | A_m`, the quotient sequence `c` is finite
   and is **not** a non-zero periodic sequence.  The periodic object is the
   inverse kernel `u=1/H` (period `T=ord_H(x)`), and in the formal-quotient
   (non-divisor) setting only the tail of `c` is `T`-periodic.
2. After evenness, periodicity and finite support are all imposed, the
   periodic-filter problem is **equivalent** to the original symmetric
   kernel problem (`G` is recovered from the even period block).  It is not
   a relaxation.
3. If finite support is dropped, the even-periodic relaxation has explicit
   non-zero solutions, even though the finite prime prefix vanishes at all
   composite positions.  Thus no theorem using only periodic evenness and
   the low composite zeros can work.
4. The first-coefficient recursion is a valid efficient normalization.  In
   the actual `m` range it eliminates all candidates after at most a few
   steps beyond the half-degree symmetry boundary, but this is just an
   ordered Gaussian elimination; no uniform coefficient lemma emerged.

The detailed rigorous statements and experimental evidence follow.

## 0. Conventions

`primeSet m = (Finset.Ico 1 m).image (Nat.nth Nat.Prime)` contains the
first `m-1` odd primes.  Put

```
S = { (p-3)/2 : p in primeSet m },       a_j = 1 iff j in S,
A = sum_{j in S} X^j,   L = max S = (p-3)/2,
p = max(primeSet m).
```

Thus `A(0)=A_L=1`, and `a_j=1` exactly when `2j+3` is one of the selected
primes.  For a composite position `2n+3`, `a_n=0`.  The support-exclusion
statement is `supp(E) subset S` for `E=A0*G`.

All polynomial arithmetic below is over `F2`, and all degrees are ordinary
degrees in `F2[X]`.

## 1. The inverse kernel is periodic; the finite quotient is not

Let `H` be palindromic, monic, degree `h`, with `H(0)=1`.  Put

```
T = ord_H(x) = least t>0 with X^t = 1 mod H,
Q = (1+X^T)/H          (degree T-h, palindromic).
```

`T` exists because `H(0)=1`, so `X` is invertible modulo `H`.

**Lemma 1 (inverse-kernel periodicity).**  In `F2[[X]]`,

```
1/H = Q/(1+X^T) = sum_{r>=0} Q X^{rT}.
```

Consequently, if `u_n=[X^n]1/H`, then `u_{n+T}=u_n` for every `n>=0`, and
the period block is the coefficient vector of `Q` (padded with zeros to
length `T`).  Its period divides `T` and is exactly the order of the
coefficient state.

This is the precise correct form of "period divides the order of `X` mod
`H`".

Now let `C=A/H` be the formal power series quotient (not yet assuming
divisibility), with coefficients `c_n`.  Then

```
c_n = [X^n](A/H) = sum_{j=0}^{min(n,L)} a_j u_{n-j}.                    (1)
```

**Lemma 2 (tail periodicity).**
For every `n>=L`, the whole finite sum `sum_{j=0}^L a_j u_{n-j}` is present,
so

```
c_{n+T}=c_n                    for all n>=L.                            (2)
```

Thus the **tail** of `c` is `T`-periodic.  It need not be periodic from
`n=0`, since the forcing terms `a_j` arrive only up to `j=L`.

**Divisibility case (the actual AR20 setting).**
Here `H=gcd(A,A^rev)`, so `H | A`.  Let `A0=A/H`, `D=deg A0=L-h`.  Then
`c_n=[X^n]A0` is a finite sequence and `c_n=0` for every `n>D`.
Moreover `c_0=1`.  Since a periodic sequence which is eventually zero is
zero everywhere, `c` is **not** a non-zero `T`-periodic sequence.

There is also a useful exact **backward formula**.  Since `AQ=A0(1+X^T)`,
the cyclic sum in every residue class modulo `T` is zero:

```
sum_{j=0}^L a_j u_{(n-j) mod T} = 0                 for every n.        (3)
```

Comparing with (1) gives, for `0<=n<=D` (and trivially also for `n>D`
where both sides are zero),

```
c_n = sum_{j=n+1}^L a_j u_{(n-j) mod T}.                              (4)
```

So the low quotient coefficients are determined by the primes **above**
the coefficient.  This is a purely algebraic tail formula, not yet a
nonexistence proof.

### Numerical illustration

`summarize.py` computes actual `H,A0,c` using integer-bit GF(2) arithmetic.
Selected rows (`wt` = number of ones of `c`, `c@comp1` = number of composite
`n` with `c_n=1`, `c@prime1` = number of prime positions with `c_n=1`):

```
m   p     L    h    D    T    wt(c)  c@comp1  c@prime1
10  29    13   2    11   3      5       2         3
15  47    22   4    18   4     13       6         7
24  89    43  10    33  35     21      10        11
30 113    55   4    51   6     27      16        11
34 139    68   6    62  15     31      14        17
60 281   139   8   131  30     71      40        31
70 349   173   2   171   3     85      52        33
```

Thus `c` itself has many ones at composite positions (e.g. `m=70`: 52 of
the 171 tested composite positions), and `c` is visibly not symmetric or
prime-supported.  The support-exclusion conditions have to come from the
convolution with `G`, not from zeros of `c`.

## 2. Proper normalization and coefficient recursion

Suppose `E=A0*G` satisfies `supp(E) subset S`, where `G` is symmetric about
`h`, i.e. `g_i=g_{h-i}` for `0<=i<=h`.

### 2.1 Adding `H` toggles `G` by `A`

If `H` denotes a non-zero solution, then for `e in {0,1}`,

```
E(G + e H) = E(G) + e A.
```

Both `E(G)` and `A` are supported on `S`, so support-exclusion is invariant
under adding `H`.  In particular, every non-zero solution class has a
representative with

```
deg G < h.
```

Assume from now on `0 != G`, `deg G<h`, `G` symmetric about `h`.

### 2.2 Proper symmetric G starts with `X`

Since `deg G<h`, `g_h=0`; symmetry gives `g_0=g_h=0`, so `X | G`.
Write `G=X G1`.  Then `deg G1<=h-2` and `G1` is symmetric about `h-2`.
More generally, if `t=ord_0(G)` is the valuation of `G`, then

```
G = X^t G0,       d := h-2t >=0,
G0(0)=1, G0(d)=1, and G0 is symmetric about d (self-reciprocal).
```

Here `1<=t<=h/2`.  Put

```
E = X^t F,        F = A0 G0.
```

Then `supp(E) subset S` is equivalent to

```
supp(F) subset S_t := { k>=0 : 2(k+t)+3 is prime }.                       (5)
```

Also `deg F = D+d = L-2t`, `F(0)=F_{L-2t}=1`.  Consequently a necessary
condition for any proper non-zero solution is

```
2t+3 prime and p-2t prime.                                               (6)
```

These are the two endpoint-prime tests.  For `t=1..h/2`, they already
exclude most actual even-`h` cases: among the 13,732 actual `m<=30000` with
`h>0` even, 11,275 are excluded by (6) alone; 2,457 survive
(`endpoint_test.py`).

### 2.3 Recursive coefficient equations

For `k=0,...,D+d`, write

```
F_k = sum_{i=0}^{d} g_i c_{k-i}     (c_r=0 outside 0<=r<=D).
```

`g_0=g_d=1`; symmetry identifies `g_i` with `g_{d-i}`.  The independent
variables are `g_1,...,g_{floor(d/2)}`.  For every `k>=1` with
`2(k+t)+3` composite, (5) gives

```
F_k = 0.                                                                 (7)
```

For `k<=d/2` the coefficient of the new variable `g_k` in (7) is
`c_0=1`.  Thus at a shifted composite position the equation solves for
the next `g_k`; at a shifted prime position no equation is imposed and
`g_k` remains free.  Once `k>d/2`, `g_k` is already identified by symmetry
with `g_{d-k}`, and (7) becomes a consistency condition.  This is exactly
the concrete "coefficient-level induction on the recurrence coefficients"
the user asked about.

The algorithm is implemented in `coef_propagation.py`.  For actual exact
`H` with even `h` and `m<=600`, after endpoint filtering there are 49
candidate pairs `(m,t)`.
Adding equations (7) in increasing `k` makes all of them inconsistent; the
first bad `k` distribution is

```
first bad k : 10 11 12 13
count       : 45  1  2  1
```

(no survivor).  The largest example in this range is `m=316,h=22,t=10,d=2`
with first bad `k=13`; another is `m=520,h=12,t=4,d=4` with first bad
`k=11`.  For the larger `d` cases the failure occurs near the symmetry
boundary `d/2`; for small `d` it can be later because the early shifted
positions happen to be prime.  The observed absolute values are only
`10..13` in this `m<=600` range, but that is data for `h<=22`, not a
uniform bound.  This is an efficient ordered-elimination certificate, but its length
grows with `h` and it gives no uniform proof.  It does use actual prime values through
the shifted positions `2(k+t)+3` and the high endpoint `p-2t`.

## 3. Reverse coprimality and the gcd characterization

Let `A0` have degree `D`.  Define

```
B := reverse_D(A0) = X^D A0(1/X)        (ordinary reverse in degree D).
```

Since `H` is palindromic of degree `h`,

```
A^rev = H B,       deg A^rev=L,                                        (8)
```

because reversing `A=H A0` in degree `L=h+D` gives
`reverse_h(H)*reverse_D(A0)=H B`.  Since `H=gcd(A,A^rev)` (monic), (8)
immediately gives

```
gcd(A0,B)=1.                                                            (9)
```

For every `G` symmetric about `h` (including `deg G<=h`), reversing
`E=A0G` in degree `L` gives

```
E^rev = B G,        hence       gcd(E,E^rev) = G.                      (10)
```

(Use `G^rev_h=G`; `gcd(A0,B)=1`; the gcd is monic.)  This is a clean
structural fact: in the actual setting, a candidate `G` is forced to be
the whole self-reciprocal part of a prime-supported polynomial `E`, not
merely a divisor of it.  It did not lead to a proof, since sparse
prime-supported polynomials can in principle have gcd with their reverse
of degree up to `h`.

## 4. Exact periodic-filter reformulation

Let `T=ord_H(x)` and `Q=(1+X^T)/H` as in Section 1.

Let `G` be a proper symmetric candidate (`deg G<h`, symmetric about `h`),
and put

```
R := G Q.
```

Then:

* `deg R < T`, `r_0=0`;
* `R` is `T`-symmetric in the sense `r_i=r_{T-i}` for `0<=i<=T`
  (with coefficients outside `0..T-1` read as zero);
* writing `E=A0G`,

```
E (1+X^T) = A R.                                                        (11)
```

Indeed `G(1+X^T)=H R`, multiply by `A0`, and use `A=H A0`.  Equivalently,
the coefficients of `E` are given by the periodic convolution

```
e_n = sum_{j=0}^{min(n,L)} a_j r_{(n-j) mod T}.                         (12)
```

Because `G` is proper, `deg E = D+degG < L` and `supp(E) subset S`.

**Theorem (periodic-filter equivalence).**  Let `T=ord_H(x)` and
`Q=(1+X^T)/H`.  For any nonzero `T`-periodic block `R` with
`r_i=r_{T-i}`, `r_0=0`, `deg R<T`, the
following are equivalent:

(a) `E := A R/(1+X^T)` is a polynomial of degree `< L` whose support is
contained in `S`;

(b) there is a nonzero `G` with `deg G<h`, `G` symmetric about `h`, such
that `R=G Q` and `supp(A0G) subset S`.

Sketch of the non-trivial implication (a)=>(b).  Expand (11), reverse in
degree `L+T`, and use `T`-symmetry of `R`:

```
E^rev (1+X^T) = A^rev R,     E(1+X^T)=A R.
```

Multiplying and cancelling `1+X^T` gives

```
E A^rev = E^rev A.                                                     (13)
```

Write `A=H A0`, `A^rev=H B`.  Cancelling `H` in (13) and using (9) shows
`A0 | E`; write `E=A0G`.  Degree `<L` gives `deg G<h`.  Reversing
`E=A0G` in degree `L` gives `E^rev=B * reverse_h(G)`.  Substituting
into (13) and cancelling `A0B` gives `G=reverse_h(G)`, i.e. `G` is
symmetric about `h`.  Finally (11) gives `H R=G(1+X^T)`, so
`R=G(1+X^T)/H=G Q`.  QED.

The same reverse/coprimality calculation for an arbitrary `T` gives
`E=A0G` and `R=G(1+X^T)/H`, provided only that `E=A R/(1+X^T)` is a
polynomial of degree `<L`; it does not force `T` to be the order.
Thus the periodic-filter viewpoint is exact, but it does **not** relax the
problem: the even period block determines `G` uniquely and the
polynomial/finite-support condition is essential.

## 5. Why periodicity plus low composite zeros alone is insufficient

If one drops the tail/finiteness requirement in (a), there are explicit
non-zero counterexamples.  For `m=10` (`S={0,1,2,4,5,7,8,10,13}`,
`L=13`), take `T=6` and

```
R = X^2+X^3+X^4,        v=(0,0,1,1,1,0) repeated with period 6.
```

Then `v_{-n}=v_n`, `v_0=0`, and `R` is `T`-symmetric.  For
`e_n=sum_{j in S, j<=n} v_{n-j}`, one gets

```
e_0 e_1 ... e_12 = 0 0 1 0 1 0 0 0 1 0 1 0 0
```

and `e_n=0` at every composite `n<=L` (`n=3,6,9,11,12`).  But
`e_13=1` and `e` is not eventually zero; in particular it is not the
finite polynomial `A0G` of any proper `G`.  The verification is in the
short script/command recorded below.  Without the tail condition the
linear systems have null vectors for many small periods (e.g. for `m=10`,
all `T` from 6 upward in the tested range, then eventually by
underdetermination).

With the tail equations included, the exhaustive test (`T` up to
`min(2L+1,180)` for the selected `m` values) found no nonzero vector.
That is expected from the equivalence theorem: it is just re-testing the
original absence of a proper counterexample, not independent evidence for
a new lemma.

## 6. What is true/false about "zero distribution of c*g"

* `c` is eventually zero in the divisibility case (and then is a nonzero
  finite sequence, so it has no nonzero period).  In the non-divisor
  formal-quotient case it has a nonzero `T`-periodic tail from `n>=L`
  onward.  A proof may not say "`c_n` repeats with period `T`" without
  restricting to the formal quotient tail or to the inverse kernel `u`.
* The convolution `e_n=(c*g)_n=A0G` is the polynomial `E`; its zero set
  outside `S` is exactly the support-exclusion hypothesis.  No
  structural theorem was found saying a nonzero such filtered sequence
  must hit a composite position.
* Even the relaxed problem (even `T`-periodic `v`, zero composite
  responses below `L`) has nonzero solutions when finiteness is omitted
  (Section 5).  Hence any proof using only periodicity and the low zero
  pattern is impossible.
* In the exact setting, the periodic block `R` is `GQ`, so `R` lies in
  the specific `(T-h)`-multiple `Q`-code.  Recovering that divisibility
  from the zero pattern is equivalent to recovering `G`, i.e. to the
  original problem.

## 7. Assessment of the proposed 113/115 "positive jump" use

The 113/115 jump is visible in actual small-`m` data: `m=30` has
`p=113, L=55`, and the endpoint test allows `t=2` (`2t+3=7`,
`p-2t=109`); its coefficient system first fails at `k=10`.  The next
prime, `m=31`, has `p=127`, for which the endpoint test already eliminates
all proper `t` (`127-2t` is composite for `t=1,2`).  This is a genuine use
of actual prime values and of the jump in the coefficient-induction
normalization.  However, the contradictions in the table above occur at
small shifted coefficient indices `k<=13` and do not single out the
`113/115` position `n=55/56`; the critical `h=28,N=56` rank window from
direction 1 is a window for a general (not necessarily divisor) `H`, while
the proper-divisor normalization here has `deg E<L`.  We found no way to
promote this local observation to a uniform positive proof.

## 8. Feasibility verdict and files

* A rigorous recurrence-filter framework is established (Sections 1-4).
* No new proof of AR20 or of the low-window rank lemma was obtained.
* The coefficient induction is a valid, efficient computation and explains
  many eliminations; it is not visibly a route to a uniform theorem.
* The most useful reusable new lemmas are:
  (i) inverse-kernel periodicity and tail-periodicity of the formal
      quotient, with the exact distinction from the finite divisor case;
  (ii) support invariance under `G -> G+H`, giving the proper normalization
      and valuation/shift decomposition with endpoint tests (6);
  (iii) reverse coprimality `gcd(A0,A0^rev)=1` and
      `G=gcd(E,E^rev)` (10);
  (iv) the exact periodic-filter equivalence of Section 4, which shows
      the direction is not a relaxation and pins down why the naive
      periodic-zero argument fails.

Scripts in this directory:

* `gf2_util.py` -- GF(2) polynomial, gcd, reverse, primality utilities.
* `summarize.py` -- actual `m` table of `h,D,T,wt(c),` zero distribution.
* `endpoint_test.py` -- endpoint-prime filtering on `m<=30000` from
  `dir1/hvals_30000.txt`.
* `coef_propagation.py` -- coefficient equations (7), ordered elimination.
* `periodic_filter_test.py`, `periodic_filter_scan.py`,
  `periodic_filter_tail_test.py` -- even-periodic relaxation experiments
  with and without the tail.
