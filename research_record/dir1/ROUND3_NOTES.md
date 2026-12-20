# Round 3: more bound-free evidence and structural reductions

Date 2026-12-19. Files in `F:\GoldBach\markel-lean\ar20_work\dir1\`.

## Exhaustive extension

`rankcheck2.exe 52` -> `rankcheck2_52.log`: all palindromic H deg h and
window N=max(56,2h), all composite-zero equations, **0 failures through
h=52**. Layers: h=46 8,388,608 H; h=47 8,388,608; h=48 16,777,216;
h=49 16,777,216; h=50 33,554,432; h=51 33,554,432; h=52 67,108,864.
Total elapsed 511.9 s, 12 threads.  No counterexample found.

Smooth-product search beyond 52 (`smooth_search.py`): 400 random products
of 2..5 small self-reciprocal irreducibles / reciprocal pairs with total
degree 49..120, N=2h: 0 failures.  (The extremal H's at h<=28 are all of
this smooth form.)

## Minimal-counterexample reductions (new, elementary)

Let (H,G) be a counterexample to the lemma at degree h, window N=max(56,2h):
G symmetric about h, G not in {0,H}, and E=A0G has zero coefficients at all
n<=N with a_n=0.

1. **Common palindromic factor can be removed.**  If K is a palindromic
   divisor of both H and G, then H'=H/K, G'=G/K are still palindromic
   (about h-deg K), deg G'<=deg H', and H'E? more precisely
   A/(H') * G' = A G/(K H/K) = A G/H = E.  Same E.  So H',G' is a
   counterexample at smaller degree.  Hence a minimal counterexample has
   **gcd(H,G)=1**.

2. **h must be even.**  For odd h every palindromic polynomial H of degree h
   has H(1)=0, so X+1 | H.  Every symmetric G about h/2 (reflect_h G=G)
   also has G(1)=0: coefficients pair i <-> h-i with no fixed index.
   Hence X+1 | gcd(H,G), contradicting minimality.  Thus **h even**.

3. **Lifting.**  Conversely, multiplying H and G by any palindromic K gives
   a pair at h+deg K with the SAME E.  Thus bad pairs for arbitrary H come
   in lifted families, and all N=2h failures at h<=18 are largely lifts of
   the primitive h=12 failures.  This also shows why the finite window must
   be compared with the fixed first violation index, not just h.

Primitive exceptions (gcd(H,G)=1) found among N=2h failures by
`classify_exceptions.py`:

* h=12: e.g. H=0x1249=(x^4+x+1)(x^4+x^3+1)Phi5,
  G=0x6ac = x^2 (x+1)^6 Phi3, gcd=1.  First violation N=26.
  Other primitive h=12 H: 0x1fbf, 0x1aeb, 0x19f3.
* h=16: H=0x1b39b = Phi3 * (deg7 reciprocal pair); extra G include a
  degree-16 self-reciprocal polynomial or (x+1)(x+1)^14.  First violation 36.
* h=18: H=0x7b26f=Phi3*Phi5*(deg12 self-reciprocal); extra G include a
  deg18 self-reciprocal polynomial.  First violation 37.
* h=28: the binding H=0x1169b2d1 has gcd(H,G)=1 with its extra vector
  G=0xaf9f3ea at N=55; first violation N=56=2h (so it is NOT a
  counterexample to the N=2h lemma, but shows primitive exceptions reach
  the boundary 2h).

No primitive exception with first violation >2h was found for h>=19
(exhaustive rank check through 52).  The h=12 primitive exception has
first violation 26=2h+2, h=16:36=2h+4, h=18:37=2h+1.  A proof would need to
show primitive exceptions cannot have first violation >2h for h>=19;
minimality alone does not do it.

## Window observations

Pivot rows vary with H; no fixed triangular subset was found.  Maximal
minimal windows per h are irregular (18,37,44,48,56 for h=8,12,22,26,28),
and the extremal H are smooth products.  A0124 toy: a=1+X+X^2+X^4 with
zeros only forced by mod 3,5,7,11 has 0 failures for all H h<=24
(`a0124_exhaustive.py`), but this is a different A and not a proof for the
prime-indicator A.  Q=11 zero set passes all H through h=46, but Q=7 fails
at h=34,35 because 121=11^2 is missing, so no fixed small-prime structural
proof is apparent.

## Lean: native_decide is forbidden; kernel-check attempt

`Ar20Finite28.lean` earlier used `native_decide` (now known to be forbidden by the
platform static guard).  The forbidden theorem has been removed from the active
file; the text record is `Ar20Finite28_compiler_record.txt`.  The active file
now only contains the computation definitions (`#eval` prints 49150); it is
not a proof.

Attempted replacements:

* `decide` / `decide +kernel` on `good 0 0 = true`: fails, "reduction got
  stuck at (computeRank 0 0).beq ..." (the tactic does not unfold the rank
  function).
* Marking buildH/computeRank/good `@[reducible]`, adding
  `set_option maxRecDepth 1000000`, `unfold ...`, or `rfl`: still fails.
* `#reduce good 0 0` works only after raising maxRecDepth to 1000000; the
  default depth gives "maximum recursion depth reached".  So even a single
  case needs special options.  Kernel reduction of all 49,150 cases with
  this representation is not practical.
* No kernel-checkable replacement certificate was produced.  The Lean file
  is a computation record only; the remaining bridge (rank algorithm
  correctness + equivalence with F2 linear algebra + AR20 reduction) is
  unformalized.

## Current honest state

The bound-free uniform low-window rank lemma is verified exhaustively
through h=52, on random H to h=300, and on 400 smooth products to h=120;
no counterexample.  No proof.  Minimal-counterexample reductions: gcd(H,G)=1,
h even.  Primitive exceptions exist up to h=28 but never with first
violation >2h; whether that persists for all h is the open core.

