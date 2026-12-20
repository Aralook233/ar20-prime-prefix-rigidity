# Round 2: bound-free low-window rank lemma

Date 2026-12-19, after the lead's follow-up. All files under
`F:\GoldBach\markel-lean\ar20_work\dir1\`.

## Statement being tested

Let a_n = 1 iff 2n+3 is prime, N = max(56, 2h).  For every palindromic monic
H of degree h (H(0)=1) let A0 = A/H in F2[[X]] mod X^{N+1}.  Let G range
over symmetric polynomials about h/2.  Claim:

  support(A0 G) subset support(A) at indices <= N  ==>  G in {0, H}.

The rank computation is the same as in the C=28 check: the equations are
linear in the free coefficients g_i=g_{h-i}; H always is in the kernel.

## Exhaustive evidence beyond h=40

`rankcheck2.exe` enumerates ALL palindromic H and all free G-coefficient
equations at N=max(56,2h).

* h <= 48: **0 failures**.  `rankcheck2_48.log`: h=46 layer 8,388,608 H's,
  h=47 layer 8,388,608 H's, h=48 layer 16,777,216 H's; total run 106.9 s.
  h=44 has 4,194,304, h=45 4,194,304.
* For h=29..40, N=2h alone already has 0 failures (`rankcheck40.log`,
  `rankcheck.exe 40`).  For h<=28, N=2h alone leaves 58 H's with kernel
  dimension 2 (`rankcheck36.log`); N=56 repairs all.
* Structured search beyond h=46 (`structured_search.py`): H of the forms
  (x+1)^e * (irreducible f * f^rev), reciprocal pairs of degree d=18..30,
  e=0..4, and (x+1)^e * (self-reciprocal irreducible of degree d=18..30),
  12 samples for each valid (d,e) with h>46: **0 failures**.
* Random H up to h=300 (30 samples each, actual full zero set and Q=7/Q=11
  subsets): 0 failures.

So no counterexample was found; the lemma looks true but remains unproved.

## Window 56: not a structural constant

Per-degree maximum of the minimal N at which kernel becomes span{H}
(`need_per_h.py`, h=8..28):

  h= 8: maxneed 18 (2h=16)
  h= 9..11: maxneed 18
  h=12: maxneed 37 (2h=24)
  h=13..21: maxneed 37
  h=22: maxneed 44 (=2h)
  h=23..25: maxneed 44
  h=26: maxneed 48 (2h=52)
  h=27: 48
  h=28: 56 (=2h)

The maximum over h<=28 is 56, attained only at h=28.  So 56 is simply the
C=28 cutoff, not a universal structural threshold.  The H attaining the
maxima (`argmax_need.py`) are all "smooth" products of small self-reciprocal
factors/pairs:

  h=8  H=0x145    = (x+1)^4 (x^2+x+1)^2
  h=12 H=0x1fbf   = (x+1)^2 (x^2+x+1)^2 (deg3 pair)
  h=22 H=0x405d01 = Phi5^2 * (deg14 self-reciprocal)
  h=26 H=0x5cdfd9d= (deg3 pair)^3 * Phi5^2
  h=28 H=0x1169b2d1 = (x+1)^2 * (deg5 irreducible pair) * (deg16 self-rec)

For the binding h=28 H, the last required equation is n=56, i.e.
2*56+3=115=5*23 is composite (a_55=1 since 113 prime, so no equation at 55).
At N=55 the kernel is dim 2: basis H and
G=0xaf9f3ea = X * Phi3 * (deg5 pair) * (deg14 self-reciprocal).
The n=56 equation kills this extra direction.  Thus "56 works" is just the
specific prime pattern near 113/115 plus the critical smooth H; no reason
to expect a clean structural explanation isolated at n<=56.

## Small-prime sieve attempts (why the prime pattern matters)

Tested the linear system using only zeros n with a small prime q <= Q
dividing 2n+3 (so 2n+3 composite):

* Q=3: failures, e.g. critical H at h=28 still dim2.
* Q=5: 38 failures through h<=32 (`rankcheck_q5_32.log`).
* Q=7: exactly 2 failures through h<=46: h=34 H=0x5cbe8be9d and h=35
  H=0xe5c39c3a7.  Both factor as (x+1)^e * (reciprocal pair of two deg16
  irreducibles), e=2,3.  The missing equations are the single zero
  n=59 (121=11^2) for h=34 and additionally n=70 (143=11*13) for h=35.
* Q=11: **0 failures through h=46** (`rankcheck_Q11_46.log`).
* Random H up to h=300 with Q=7 or Q=11 passed, but Q=7 already failed at
  h=34,35, so random testing alone is not enough.
* Randomizing all coefficients outside the mod-3/5/7/11 zero set still
  passed random H tests; however this is not value-independent: adversarial
  a=1 (only a_0=1) or a=1+X+X^2+X^4 gave kernel dim 2 for some h=20 cases.
  So no pure zero-pattern proof; some actual a-values are needed.
* Q=7's two failures show the needed primes keep increasing with h
  (121=11^2 at h34).  No fixed-Q proof is apparent; Q=11 is only evidence.

## SAT counterexample search

`sat_counterexample.py` encodes a counterexample as Boolean equations:
variables H (palindromic), G (symmetric), E_n for a_n=1; constraints
E*H = A*G truncated to N=max(56,2h), E_n=0 at composite positions,
H_0=H_h=1, plus G != 0 and G != H.  Uses python-sat.

* h=12,20 UNSAT quickly (validates encoding against the finite checks).
* h=24 UNSAT in 21.4s with cadical153.
* Scaling is too poor for a full proof to h=47; a SAT answer would be an
  immediate counterexample, but no SAT answer was found in calibration.
  This remains a counterexample finder, not a proof engine.

## Lean certificate for the C=28 finite conditional

`Ar20Finite28.lean` (core Lean, no Mathlib import) defines the computation (the theorem using the now-forbidden compiler tactic was removed; the text record is `Ar20Finite28_compiler_record.txt`):

* aPref = the 57-bit constant 0xb6894d325a65b7 (a_n for n<=56);
* buildH h mask : the palindromic H;
* computeRank h mask : F2 Gaussian elimination on the equations, returning
  the rank (bitmask arithmetic, `Array Nat`);
* good h mask := computeRank h mask == h/2;
* allGood := all h=0..28, all 2^{floor(h/2)} masks, good h mask;
* theorem certificate_C28 : allGood = true := by native_decide.

Compiled with Lean 4.36.0 from markel-lean (exit 0, no sorry; `#eval` prints
49150).  Log: `Ar20Finite28_compile.out`.

This certifies the arithmetic rank computation.  NOT formalized yet:
(i) correctness of the Gaussian-elimination rank routine, (ii) equivalence
of the rank condition with the polynomial support statement, (iii) the
reduction from an actual AR20 counterexample with h<=28 to this system, and
(iv) the small cases m<31 where the low 57 coefficients of A_m are not the
infinite prefix.  It is a start, not a finished Lean proof of the C=28
conditional.

## Conclusion of round 2

No counterexample to the bound-free lemma; exhaustive verification reached
h=48 (h=48 layer: 16,777,216 H's, 0 failures).  The phenomenon is real but
no proof was found.  The
most concrete structural facts are: (a) window 56 is just the C=28 maximum
and is driven by a smooth composite H and the composite 115=5*23;
(b) small-prime zero sets Q=11 already suffice through h=46, but Q=7 fails
at h=34,35 due to the missing zero 121=11^2, so no fixed small sieve proof
emerges.  A Lean-checked certificate for the C=28 rank computation was
completed (`Ar20Finite28.lean`).

