# AR20 m >= 10 attack notes

Date: 2026-12-19.  Read-only on the platform.

## Verified Lean additions

File `../Ar20Kernel.lean` compiles with Lean 4.36.0 / Mathlib, exit 0, no
sorry/admit/axiom.  Compile log is `ar20kernel_compile.out`.

It proves:

* `gcd_reverse_palindromic`: if `A != 0` and `A.coeff 0 = 1`, then
  `(gcd A A.reverse).reverse = gcd A A.reverse`.
* `reciprocal_kernel_parameterization`: for nonzero `E` with
  `E.natDegree <= A.natDegree` and
  `E * A.reverse = reflect A.natDegree E * A`, writing
  `H = gcd A A.reverse`, `h = H.natDegree`, `A0 = A / H`, there is a
  nonzero `G` with `E = A0 * G`, `reflect h G = G`, and `G.natDegree <= h`.
* `reciprocal_kernel_parameterization_iff`: the complete iff version
  (including E = 0).

Thus the remaining prime-specific statement is exactly

```
support (A0 * G) subset support A  ==>  G = 0 or G = H
```

for every `h`-reflection-symmetric `G` of degree <= h.

## Computational checks

`searchbig10k.py` enumerates EVERY `h`-reflection-symmetric `G` for every
m = 1001..10000.  No nontrivial subset solution was found.  Earlier scans
verified m <= 1000.

Observed maxima:

* m <= 1000: max h = 22 at m=866; max kernel dimension floor(h/2)+1 = 12.
* m <= 10000: max h = 24 at m=6330; max kernel dimension = 13.
* m=800: h=12, kernel dimension 7 (matches earlier independent finding).

`endpoint_counts.py` checks a necessary condition.  If `G != 0` has
valuation t, then `E = A0 G` has valuation t and degree D-t (A0 has constant
1).  Since E is a subset of A, both t and D-t must be in support(A), i.e.
2t+3 and P-2t (P last prime) must be prime.  For m=9..1000, of the 1000
cases 831 have no t in 1..floor(h/2) satisfying endpoints, 155 have one,
6 have two.  So endpoints alone kill 83%, but not all.  Examples of t
values that survive are 1,2,4,5,7,10 (no larger up to m=1000).

## False routes / cautions

* Prefix-only rigidity is false (25 of 256 arbitrary tails after the fixed
  prime prefix {0,1,2,4,5,7,8,10} are non-rigid), so a proof needs actual
  prime-tail constraints.
* Fixing finitely many low coordinates cannot work uniformly: kernel
  dimension floor(h/2)+1 grows (13 by m=6330), and at m=800 a unique
  nonzero kernel vector vanishes at {0,3,6,9,11,16}.
* The endpoint Goldbach-type condition is only necessary, not sufficient.

## New structural work (second attack)

If a bad `G` has valuation `0`, then `H+G` has valuation at least 1 and
`A0(H+G)=A+E` is also a subset of `A`; it is nonzero unless `G=H`.
Hence one may assume a bad `G` has valuation `t >= 1`.

Then `q0=2t+3` and `Q=P-2t` are primes greater than 3.  Modulo 3 this forces
the first guaranteed composite on the two sides:

* if `q0 == 1 (mod 3)`, then `A_{t+1}=0` and `A_{D-t-2}=0`;
* if `q0 == 2 (mod 3)`, then `A_{t+2}=0` and `A_{D-t-1}=0`.

Writing `a_i=[X^i]A0`, `b_i=[X^(D-h-i)]A0`, the forced zeros give the first
linear recurrence constraints on `g_{t+j}`, e.g. when `q0==2 (mod 3)`:
`g_{t+1}=b1` and `g_{t+2}+a1*g_{t+1}+a2=0`; when `q0==1 (mod 3)`:
`g_{t+1}=a1` and `g_{t+2}+b1*g_{t+1}+b2=0`.
Generally every prime ell < min(q0,Q) forces a zero at the unique offset
`d` with `q0+2d == 0 mod ell` (low side), or `e` with `Q-2e == 0 mod ell`
(top side).

`val_distance.py`: all bad `G` for m<=500, classified by valuation, violate
support only at a composite exponent; observed distances firstbad-t were
1,2,4,5,7,8,9,10,11 depending on t.  `mod3_zeros.py`: imposing only the two
forced mod-3 boundary zeros leaves 140 candidates up to m=1000.
`sieve_spf.py`: all those survivors first fail at a composite index whose
smallest prime divisor is 3 (75 cases), 5 (63 cases), or 7 (2 cases).
This is evidence for a small-prime sieve route, not yet a proof.

Large-m sampling of h (gcd degree) completed: m=15000 h=2, 20000 h=0,
30000 h=4, 50000 h=6, 75000 h=2, 100000 h=6.  Thus no evidence of growth
of h; the maximum remains 24 at m=6330 among exhaustively scanned m.

Exhaustive continuation completed: every symmetric candidate was checked for
all 10001 <= m <= 15000, with no nontrivial subset solution.  The maximum h
in this interval was 22 (at m=13720) and the global discovered maximum remains
h=24 at m=6330.  Script is `searchbig_resume.py` (runs 11101..15000) plus the
earlier completed part 10001..11100.

## Machine-checked boundary recurrences (third round)

`Ar20Kernel.lean` now imports `Ar20Bridge` and additionally proves (all
compiled, exit 0):

* `coeff_mul_eq_sum_range`, `sum_range_eq_prefix_of_zero`;
* `coeff_mul_at_t_of_coeff_lt_zero`,
  `coeff_mul_at_t_add_one_of_coeff_lt_zero`,
  `coeff_mul_at_t_add_two_of_coeff_lt_zero`;
* `coeff_eq_coeff_sub_of_reflect_eq` and
  `natDegree_eq_sub_of_reflect_eq` (an h-symmetric G of valuation t and
  degree <= h has degree exactly h-t);
* `reverse_coeff_eq_shift_of_reflect_eq`,
  `coeff_mul_at_top_one`, `coeff_mul_at_top_two` (the corresponding
  top-end coefficient formulas);
* `mod3_boundary_recurrences`: the exact two-case coefficient recurrence
  constraints.  In case 2t+3 == 1 mod 3, the zeros at t+1 and D-t-2 give
  `g_{t+1}+a1=0` and `g_{t+2}+b1*g_{t+1}+b2=0`.  In case
  2t+3 == 2 mod 3, the zeros at D-t-1 and t+2 give
  `g_{t+1}+b1=0` and `g_{t+2}+a1*g_{t+1}+a2=0`, where
  `a_i=A0.coeff i`, `b_i=A0.reverse.coeff i`;
* `primePoly_coeff_eq_one_iff`, `prime_of_primePoly_coeff_one`,
  `primePoly_coeff_eq_zero_of_mod3`, and
  `primePoly_mod3_boundary_zeros`: the prime-polynomial support version of
  the mod-3 forced zeros.

Compile log: `ar20boundary_compile.out`.

The remaining gap is precise: the first two boundary recurrences (and all
forced-zero relations forced by primes ell<min(2t+3,2(D-t)+3)) must be shown
incompatible with the actual factor A0=A/H for all m>=9.  No such global
contradiction was found; the abstract recurrence system alone is not
inconsistent.
