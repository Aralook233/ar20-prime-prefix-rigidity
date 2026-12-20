# AR20 Direction 1 feasibility: boundedness of h = deg gcd(A, A^rev)

Date 2026-12-19. Scope: read-only on platform; all new files are in
`F:\GoldBach\markel-lean\ar20_work\dir1\`.

## Executive verdict

* No proof of a uniform bound on h was found.
* Random-polynomial theory does **not** predict boundedness. In the correct
  null models h has a limiting O(1) distribution with an exponential tail:
  h = O(1) in probability, but sup_{m<=N} h grows like c log N. The observed
  record 28 at N=17000 is exactly what such a model gives.
* The actual sequence is consistent with these structured random models
  (mean 2.252 through m=30000; heavy tail explained by small factors with
  high multiplicity and by mod-3 support).
* Continuing the h-only gcd scan to m=30000 found **no h>28**. h=28 occurs
  twice (m=15398 and m=18866), h=26 once (m=24281). No new record after 15398.
* Conversely, the *finite-check* part of the plan is completely feasible:
  if h<=C is known, checking all m reduces to finitely many F2-linear systems
  whose data is just (a_0,...,a_N) and H. For C=28 we verified this
  explicitly: **N=56 suffices and is minimal; the threshold is m>=31**.
  So `(forall m, h(m)<=28) => AR20` is proved by a finite computation
  (plus the already-done explicit checks for small m).
* Structural facts found: Phi_{3^k}=X^{2*3^{k-1}}+X^{3^{k-1}}+1 is a
  self-reciprocal irreducible which **never** divides any A_m (k>=2).
  This deletes a sparse family of possible factors but does not bound h.
  All other tested self-reciprocal irreducible powers have exactly the
  uniform random divisibility probability.

## (a) Random polynomial heuristic

Let A be uniform random monic of degree D over F2 with A(0)=1, and
H=gcd(A, A^rev). By unique factorization

  H = prod_{f self-reciprocal} f^{v_f(A)}
      * prod_{{f,f^rev}, f != f^rev} (f f^rev)^{min(v_f(A), v_{f^rev}(A))}.

As D -> infinity the v_f are independent geometric with
P(v_f=j) = (1-2^{-d}) 2^{-jd}, d=deg f. With S_d the number of monic
self-reciprocal irreducibles of degree d (S_1=1,
S_{2m}=(1/(2m)) sum_{e|m,e odd} mu(e) 2^{m/e}, S_odd(d>1)=0) and
P_d=(I_d-S_d)/2 pairs (I_d=(1/d)sum_{e|d}mu(e)2^{d/e}), the limiting pgf is

  F(z) = prod_d [ (1-2^{-d})/(1-z^d 2^{-d}) ]^{S_d}
              [ (1-2^{-2d})/(1-z^{2d} 2^{-2d}) ]^{P_d}.

Computed exactly (float coefficients, `random_model.py`):

* E[h] = 2.214353
* P(h>=18)=5.96e-4, P(h>=22)=8.72e-5, P(h>=24)=3.27e-5,
  P(h>=26)=1.21e-5, P(h>=28)=4.43e-6, P(h>=38)=2.55e-8
* tail is exponential, about 0.6^h (so max over N samples grows like
  log_{1/0.6} N = 2.0 log_2 N; 2 log_2 17000 = 28.1).

Monte Carlo check of the uniform model: D=192, 3000 samples had tail>=18
count 2 (model expectation 1.79). So the pgf is right.

The actual A is NOT uniform: A=1+XU(X^3)+X^2V(X^3), so a_{3k}=0 for k>=1,
and it is much sparser (m-1 ones among D ~ P/2 coefficients, density
~2/log(2n)). Relevant structured null models:

* random bits on positions n not divisible by 3 (D=193, 50000 samples):
  mean 2.2513, max 28; counts h>=18:84, >=20:38, >=22:19, >=24:10,
  >=26:5, >=28:3, >=29:0 (scaled to N=29992: 50,23,11,6,3,2,0).
  Actual m<=30000: 58,22,12,6,3,2,0. Very close.
* random bits only on shifted-prime positions (D=193, p=0.4, 20000
  samples): mean 2.202, saw h=29,30, max31; again exponential tail.
* Uniform-coefficient model is wrong in the tail: predicted 18 counts of
  h>=18 among 29992, actual 58.

Conclusion: under any plausible random model h is unbounded (P(h>=H)>0
for every H) but its record grows extremely slowly, roughly c log N with
c in 2..5. A uniform finite constant is a non-random arithmetic coincidence,
not something random-polynomial theory supports. (A and A^rev are not
independent; the relevant object is the self-reciprocal part of A, which is
what the pgf above models.)

## (b) h scan through m=30000

`hscan.cs` (C# compiled with the .NET Framework csc, /unsafe /optimize+)
is an h-only scanner using word-parallel GF(2) Euclidean gcd. It was
validated against all previously known records.

Records (strict new h maxima) for m=9..30000:

  (9,1) (10,2) (11,3) (15,4) (24,10) (189,13) (352,14) (414,18)
  (866,22) (6330,24) (15398,28)

After m=15398 no new record through m=30000. Full histogram
(h=0..30) for m=9..30000 (29992 values):

  [6219,7321,8259,1831,2943,469,1348,135,545,155,331,74,144,26,76,17,
   34,7,31,5,10,0,5,1,3,0,1,0,2,0,0]

Mean 2.2522. Counts h>=18:58, h>=20:22, h>=22:12, h>=24:6, h>=26:3,
h>=28:2, h>=29:0. h=28 occurs at m=15398 and m=18866. h=26 at m=24281.
All h>=20 cases: (28,18866),(28,15398),(26,24281),(24,18244),(24,7541),
(24,6330),(23,29949),(22,21546),(22,16170),(22,13720),(22,6524),(22,866),
plus h=20 at 28684,23303,14682,13528,13014,12958,11806,7618,4370,3848.

Large h is produced by small factors with high multiplicities, not by a
single rigid structure. Factorizations over F2:

* m=15398 (h=28, H=0x1ae6eceb):
  (X^2+X+1)^3 * (X^3+X+1)*(X^3+X^2+1) * (X^16+X^15+X^8+X+1).
  contributions 6 + 6 + 16.
* m=18866 (h=28, H=0x1e53594f):
  (X^2+X+1)^2 * (X^4+X^3+X^2+X+1) * (deg10)*(deg10 reciprocal pair).
  contributions 4 + 4 + 20.
* m=24281 (h=26, H=0x5a0882d): (X+1)^10 * (irreducible self-reciprocal deg16).
* m=18244 (h=24): (X^3+X+1)^2 (X^3+X^2+1)^2 * (self-reciprocal deg12).
* m=6330 (h=24): Phi3 * (deg3 reciprocal pair) * Phi5 * (self-rec deg12).
* m=7541 (h=24): (X+1)^6 * (deg5 reciprocal pair) * (self-rec deg8).
* m=5047: H=(X+1)^15 (h=15); m=10287: H=(X+1)^14;
  m=6244: H=(X^2+X+1)^8 (h=16).

Thus v_{X+1}(A) already reaches 15 and v_{Phi3}(A) reaches 8 at small m;
these high multiplicities are the main source of the tail exactly as in
the random model. It gives no indication that h has stabilized.

Reproduce: `hscan.exe 30000 11 250 hvals_30000.txt`
(runtime 914 s on 11 threads; `hscan.exe 17000 12 200 hvals_17000.txt`
took 162 s). `hvals_17000.txt`, `hvals_30000.txt` hold all values.

## (c) If h<=C is known: finite reduction, explicit C=28

Let a_n=1 iff 2n+3 prime (the infinite prime-indicator prefix), and let
N be a window. For every candidate palindromic monic H of degree h<=C
(H(0)=1), define the formal power series quotient A0=A/H mod X^{N+1}
(H(0)=1 makes division valid). For G symmetric about h/2
(g_i=g_{h-i}, i<=h) the support condition on indices <=N is

  for every n<=N with a_n=0:
      sum_{j=0}^{min(n,h)} [X^{n-j}]A0 * g_{min(j,h-j)} = 0.

This is an F2-linear system in the floor(h/2)+1 independent g's. H itself
is always a solution (G=H gives A0*G=A). If for every palindromic H with
deg H<=C the solution space is exactly span{H}, then no bad G survives
the first N coefficients. Consequently, for every m with p_m>=2N+3
(so first N+1 coefficients of A_m equal the infinite prefix) the residual
statement holds. m below that threshold is a fixed finite brute-force check.

Explicit C=28 run (`finite_linear_check.py`, `minimal_window.py`,
`rankcheck2.cs`):

* number of palindromic H with 0<=h<=28:
  sum_{h=0}^{28} 2^{floor(h/2)} = 49150.
* N=56 works for all of them: solution dimension is always 1.
* N=56 is minimal for a uniform N: one H (0x1169b2d1, h=28) first reaches
  dimension 1 at n=56. (N=100 also works; a smaller N can fail for some H.)
* threshold: 2N+3=115, p_31=127, p_30=113, so m>=31. m=9..30 are already
  covered by the earlier exhaustive candidate checks.

So: **(h(m)<=28 for all m) => AR20**, with the rest a finite computation.
The finite data that determines the equations is only
A0 mod X^{57} = (a_0,...,a_56) * H^{-1} mod X^{57}, i.e. the first 57
prime-prefix bits and the coefficients of H. For general C the same
construction works; one only needs a finite window N(C) that works.

Stronger computational observation (maybe a route that avoids bounding h):
`rankcheck.exe` enumerates ALL palindromic H and finds, with window
N=max(56,2h), zero failures for all h<=36; for h=29..40 even N=2h alone
has zero failures (exhaustive). Random H up to h=200 also pass N=2h
(`randomH_rank.py`). Note N=2h alone FAILS for many small h (58 H's with
h<=28, e.g. H=0x1b45b which is the actual gcd at m=4183, need >2h);
N=56 repairs all h<=28. So a possibly true uniform lemma is: for every
palindromic H of degree h, the window N=max(56,2h) forces G in {0,H}.
If that could be proved (it is a purely linear-algebra statement about the
fixed prime-prefix sequence), AR20 would follow without any bound on h.
No proof was found; the failure of the mod-3 zeros alone (below) shows
that using only A's mod-3 structure is insufficient.

## (d) Structural routes tried; what did not work

* Mod-3 form: A=1+XU(X^3)+X^2V(X^3) over F2. The mod-3 zeros alone
  do NOT force the rank/rigidity: random H at h=20,30 gives kernel
  dimension 2 in some cases using only n divisible by 3
  (`mod3_rank.py`). All composite-index zeros are needed.
* New structural lemma: for k>=2, f_k=Phi_{3^k}=X^{2*3^{k-1}}+
  X^{3^{k-1}}+1 is self-reciprocal and irreducible over F2, and
  f_k does not divide A_m for any m. Proof sketch: modulo f_k,
  T=X^{3^{k-1}} satisfies T^2+T+1=0 and T!=1; the residue of A is
  1 + X*U(T)+X^2*V(T) with U,V in the 2-dim space F2[T]; this affine
  subspace does not contain 0 (rank of the allowed-position span is
  < deg f_k). Verified exhaustively for all self-reciprocal irreducibles
  of degree <=24 (`selfrec_bias.py`): the only anomalies (probability 0)
  are 0x49=Phi9 and 0x40201=Phi27; all others have probability exactly
  2^{-d}. Powers of X+1, Phi3, Phi5, and of allowed small factors also
  have exactly the uniform probabilities (checking g=f^e via span rank).
  So the mod-3 support only deletes the sparse family Phi_{3^k}; it does
  not constrain h.
* Other structural facts: H is palindromic, and every non-X+1
  self-reciprocal irreducible has even degree; H's X+1 multiplicity is
  v_{X+1}(A) (large at m=5047:15, m=10287:14), so any uniform bound must
  in particular bound these binomial-coefficient parities of the prime
  sequence. Nothing known bounds them; random heuristics say they grow
  like log m. No Mason/ABC/sparsity argument found (A has growing number
  of terms, ~D/log D).
* The old boundary/mod-3 recurrences already showed the first two
  constraints alone are not contradictory. Since the finite rank check
  over all H<=28 succeeds only with the full composite-zero set, the
  omitted primes (or the full prime-prefix pattern) are essential.

## Verdict for lead

Direction 1 splits into two very different halves.

1. Proving h<=C: **not feasible by the heuristics or by the structural
   arguments tried.** The random model says a uniform C is unlikely; the
   evidence (max 28 through m=30000, twice; h=26 once; tail unchanged)
   is fully consistent with slow logarithmic growth. I would not spend
   more time trying to prove boundedness from the mod-3 form alone.
2. Finishing AR20 from a bound: **fully feasible and reduced to an explicit
   finite computation.** For C=28, window N=56, 49150 candidate H's,
   F2 rank computations, and threshold m>=31. If someone supplies any
   bound C (even one larger than 28), the same script pattern applies;
   at worst the enumeration grows like 2^{C/2}.

The more promising byproduct is the rank phenomenon: a proof of the
uniform low-window lemma (N=max(56,2h) suffices for every palindromic H)
would bypass boundedness completely. We verified it exhaustively for all
H of degree<=36 (and N=2h for 29<=h<=40) and randomly up to h=200, but
have no proof.

## Files (all under ar20_work/dir1)

hscan.cs, hscan.exe, hvals_17000.txt, hvals_30000.txt, hscan30000.log
random_model.py (Euler product), mc_model*.py (Monte Carlo)
divbias.py, selfrec_bias.py, mod3_rank.py, randomH_rank.py,
finite_linear_check.py, minimal_window.py, minimal_window.py output,
rankcheck.cs/rankcheck.exe, rankcheck2.cs/rankcheck2.exe, logs,
factor_high.py, high_factorizations.txt.

## Follow-up round (bound-free rank lemma)

See `ROUND2_BOUNDFREE_NOTES.md` and `Ar20Finite28.lean`.  In short:
exhaustive verification of the low-window rank lemma now reaches h=48
(0 failures; h=48 layer 16,777,216 H's); structured searches beyond h=46
also found none.  Window 56 is just the C=28 maximum (driven by a smooth
composite H and the zero 115=5*23), not a universal threshold.  Small-prime
zero sets: Q=7 fails at exactly h=34,35 (missing 121=11^2); Q=11 passes
through h=46.  A Lean-checked certificate `certificate_C28 : allGood = true`
was completed for the 49,150-case rank computation (core Lean, exit 0).
