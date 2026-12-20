# AR20 direction 13: which root orders T can occur? (factor-level arithmetic)

Date 2026-12-19. Work directory:
`F:\GoldBach\markel-lean\ar20_work\dir13\`.

## Executive verdict

One genuine new arithmetic constraint was found and proved (a strict
generalization of the `Phi_{3^k}` observation in dir1):

> **Prime-power saturation theorem.**  Let
> `A = primePoly m`, `f in F2[X]` irreducible, `f | A`, `t = deg f`, and let
> `alpha` be a root of `f` with multiplicative order `T = ord(alpha)`.
> Then for every prime `ell` with `k = v_ell(T) >= 2` and `ell <= p_m`, one must have
> `ord_T(2) = ord_{T / ell^{k-1}}(2)`.  Equivalently
> `ord_{ell^k}(2) | ord_{T / ell^{k-1}}(2)`.
> In particular **T is never a proper prime power** `ell^k`, `k >= 2`.

This is a real restriction on the possible orders and it was verified on all
actual factors that we factored.  But it does **not** bound `h`, `deg f`, or
the number of possible `T`: all prime `T` are untouched, and many allowed
composite orders do not occur.  The remaining condition for a fixed `T` is
literally the parity of prime counts in residue classes mod `T`
(see section 6).  No route to a contradiction for `h >= 19` was obtained.

## 1. Notation and the root-order dictionary

`p_m` is the `m`-th prime and `p = p_m`.  `A = sum_{n in S_m} X^n` with
`S_m = {(q-3)/2 : q prime, 3 <= q <= p}`; `D = (p-3)/2 = deg A`.

For an irreducible `f | A` let `alpha` be a root in `F_{2^t}`, `t = deg f`.
Then

* `t = ord_T(2)`, where `T = ord(alpha)` is the multiplicative order;
* if `f != f^*` then `f^* | H` too, hence `f f^* | A`;
* `f` self-reciprocal  <=>  `2^{t/2} = -1 (mod T)`  <=>  `T | 2^{t/2}+1`
  (and `t` even for `T>1`);
* in general `T | 2^t - 1` and `T > t`; if `f != f^*`, `T > 2t`
  (because the degree-`<T` residue `A mod (X^T-1)` is nonzero and is divisible
  by the two distinct polynomials `f, f^*`).

## 2. The new theorem

**Theorem (prime-power saturation).**
Let `f | A = primePoly m` be irreducible, `t = deg f`, root `alpha` of order
`T`, `p = p_m`.  Let `ell` be a prime, `k = v_ell(T) >= 2`, and suppose
`ell <= p`.  Put `d = ord_{T / ell^{k-1}}(2)`.  Then `d = t`; equivalently
`ord_T(2) = ord_{T/ell^{k-1}}(2)`.

**Proof.**  Write `T = ell^k m`, `ell \nmid m`, `M = ell^{k-1}`,
`T' = T/M = ell m`, and `d = ord_{T'}(2)`.  The element `alpha^M` has
order `T'`, hence lies in the subfield `F = F_{2^d}` (indeed `T' | 2^d-1`).
Also `d | t`.

Let `e = t/d = [F(alpha):F]`.  Since `alpha^M in F^×`, we have
`alpha^{M(2^d-1)} = 1`, so `T | M(2^d-1)`.  Since `m | 2^d-1` and
`T = ell^k m`, this gives

```
e = T / gcd(T, 2^d - 1) = ell^{k - min(k, v)},   v = v_ell(2^d - 1),
```

a power of `ell`; it is also the order of `alpha^{2^d-1}`, i.e. the orbit
length of `alpha` under `x -> x^{2^d}`, hence `e = [F(alpha):F]`.

Suppose `e > 1`.  Then `e >= ell`.  Since `(alpha^{2^d-1})^e = 1`, we get
`alpha^{e 2^d} = alpha^e`, so `alpha^e in F`.  The minimal polynomial of
`alpha` over `F` has degree `e`; therefore `1, alpha, ..., alpha^{e-1}` are
`F`-linearly independent.  Group the exponents of `A` modulo `e`:

```
A(alpha) = sum_{j=0}^{e-1} alpha^j c_j,
c_j = sum_{i>=0, j+i e <= D} a_{j+i e} (alpha^e)^i  in F.
```

Since `A(alpha)=0`, all `c_j = 0`.

Now take `j = j_0 = (ell-3)/2`.  Because `ell <= p`, the integer `j_0`
satisfies `0 <= j_0 <= D`, and `2 j_0 + 3 = ell` is one of the selected
primes, so `a_{j_0} = 1`.  For `i >= 1`,

```
2 (j_0 + i e) + 3 = ell + 2 i e
```

is divisible by `ell` (because `ell | e`) and is larger than `ell`, hence
composite, so `a_{j_0 + i e} = 0`.  Also `j_0 < ell <= e`, so `j_0` is the
residue `j` in the range.  Therefore `c_{j_0} = 1`, contradiction.  Thus
`e = 1`, i.e. `t = d`.  QED.

### Corollaries

* (dir1) `T = ell^k` (`k >= 2`) is impossible: then `d = ord_ell(2) < t`
  (unless `ell` is a base-2 Wieferich prime; even then `e = ell^{...} > 1`).
  For `ell=3` this recovers `Phi_{3^k} \nmid A`; the proof above works for
  every `ell` at once.
* More generally, if `T = ell^k m` and
  `ord_{ell^k}(2) \nmid ord_{ell m}(2)` (equivalently
  `ord_T(2) != ord_{T/ell^{k-1}}(2)`), then **no irreducible factor of `A`
  (and hence no factor of `H`) has a root of order `T`**, provided
  `ell <= p`.
* The condition depends only on `T` (and the cutoff `ell <= p_m`), not on `f`.
* It is only a necessary condition: for squarefree `T` it is vacuous.

## 3. Direct computational verification of excluded orders

`verify_excluded.py` ran through all `m <= 30000` (`p = 350377`,
`D = 175187`).  For each `T` below it factored `Phi_T` mod 2 and updated
`A_m mod f` incrementally for every irreducible factor `f` of `Phi_T`;
no residue was ever zero for `m >= 9`:

```
T   : 9 25 27 45 49 75 81 99 121 125 135 147 153 169 175 189 207 225 243
hits: 0 0  0  0  0  0  0  0   0   0   0   0   0   0   0   0   0   0   0
```

(all factors, up to degree 162 for `T=243`; script/log in
`verify_excluded.py`, `verify_excluded.log`).  This is consistent with the
theorem and extends the dir1 `Phi_{3^k}` checks far beyond.

## 4. What the actual factors look like (m <= 30000)

Earlier dir1 `high_factorizations.txt` covered only `h >= 14` for
`m <= 17000` (112 rows, max h 28, max factor degree 18).  I factored `H`
completely for all `m <= 30000` with `h(m) >= 12`:

* 362 values of `m`, 925 irreducible factor occurrences, 83 distinct
  `(deg, order, self-reciprocal, trace)` factor types;
* factor degrees occurring: `1,2,3,4,5,6,7,8,9,10,12,14,16,18,22`;
* 26 distinct orders `T`:
  `1,3,5,7,11,13,15,17,21,31,33,43,51,63,65,85,127,129,171,255,257,341,
  511,513,1023,2049`;
* `T = 2^t-1` ("primitive" root) for 52 of the 83 types; the rest are proper
  divisors of `2^t-1` (never of `2^{t/2}+1` for self-reciprocal ones);
* orders containing a repeated prime factor: only `63 = 3^2*7` (t=6),
  `171 = 3^2*19` (t=18), `513 = 3^3*19` (t=18).  All satisfy
  `ord_T(2) = ord_{T/ell^{v-1}}(2)` (`ord_63=ord_21=6`,
  `ord_171=ord_57=18`, `ord_513=ord_57=18`);
* no pure prime power `ell^k`, `k>=2`, occurred (as the theorem predicts);
* max factor degree 22: at `m=29949`, `h=23`, a self-reciprocal irreducible
  of order `T=2049`; max order 2049.

So all observed repeated-prime orders obey saturation, but the criterion is
not sufficient.  Examples of allowed but unobserved orders for the same
degrees: `T=73` (t=9), `T=93` (t=10), `T=35` (t=12), `T=8191` (t=13), etc.
Data files: `factor_high12.txt`, `analyze12.out`, `tab.out`,
`check_saturation.py`, `admissible.out`.

## 5. Why the remaining conditions are only T-periodic counting

Fix an irreducible `f` of degree `t` with root `alpha` of order `T`, and let
`c_r = sum_{n = r (mod T)} a_n mod 2` for `0 <= r < T`; let
`C_T(X) = sum_{r<T} c_r X^r = A mod (X^T-1)`.

Then (for `T <= D`, otherwise `a_r` is just `A` itself)

```
A(alpha) = 0  <=>  f | C_T  <=>  C_T(alpha) = 0.
```

The only coefficients `c_r` that the primality of `2n+3` determines
unconditionally are the "forced-composite" residue classes: if a prime
`ell | T` and `r` is such that `2n+3` is always divisible by `ell` for
`n = r mod T`, then all terms except possibly the single prime
`2r+3 = ell` (or the smallest multiple) are composite.  The theorem above
exploits exactly such a class at modulus `e` dividing `T`.  All other `c_r`
are parities of prime counts in arithmetic progressions (e.g. for `T=3`,
`c_0=1` is forced and `A(alpha)=0` is exactly "the two parities of
primes =1,2 mod 3 are both odd").  No unconditional arithmetic theorem
controls these parities for arbitrary finite ranges; results like PNT in
AP or Chebyshev bias do not fix parity.  Thus beyond the saturation theorem
the condition is genuine T-periodic counting, not a new arithmetic
obstruction.

Trace and norm give nothing extra: for self-reciprocal `f` any root has
`alpha^{2^{t/2}+1}=1`, so its norm to the subfield is already 1; the trace
is the free coefficient of `f` (observed both 0 and 1).  Resultants
`Res(A, Phi_T)` vanish mod 2 exactly when `gcd(A mod 2, Phi_T mod 2) != 1`,
i.e. a restatement of `C_T(alpha)=0`; no arithmetic formula for the
resultant gives a contradiction.

## 6. Honest feasibility

* Proved: a new necessary condition on root orders (prime-power
  saturation), generalizing `Phi_{3^k}` to every prime `ell` and to all
  `T = ell^k m` with `ell <= p_m`, with a complete elementary proof.
  Verified numerically against 362 full factorizations and by direct
  residue computation for excluded `T` up to `m=30000`.
* Not obtained: any bound on `h` or `deg f`; any contradiction for
  `h >= 19`; any classification (allowed non-observed orders exist).
* Neutral: the root-order data contain no "magic" special orders beyond
  the necessary saturation condition; observed `T` are exactly the natural
  divisors of `2^t-1` (plus the automatic reciprocity condition).
* Lean: no new Lean file.  A formalization would need finite-field
  subfield/degree bookkeeping (the proof uses `[F_{2^d}(alpha):F_{2^d}]=e`,
  `alpha^e in F_{2^d}`, and `F_{2^d}`-linear independence); the algebraic
  core is the short proof in section 2.  Given the outcome does not close
  the problem, this was not attempted.

**Recommendation for lead:** this direction does not close AR20 and should
not be pursued further for a bound on `h`.  The saturation theorem is a
clean reusable constraint (and a possible Lean lemma if desired), but the
remaining gap is exactly the parity of primes in residue classes mod `T`,
the same analytic hard core as before.

Files (all in `ar20_work/dir13`):
`orders_observed.py/.out`, `factor12.py/.log`, `factor_high12.txt`,
`analyze12.py/.out`, `tab.py/.out`, `check_saturation.py`,
`admissible.py/.out`, `verify_excluded.py/.log`.
