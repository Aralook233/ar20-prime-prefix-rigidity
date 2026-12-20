# AR20 direction 17: describing the actual factor-order spectrum by T-periodic prime counts

Date 2026-12-19. Work directory:
`F:\GoldBach\markel-lean\ar20_work\dir17`.

This is a **description** direction (not a contradiction direction).  For fixed
odd `T`, the periodic count polynomial decides whether a primitive `T`-th root
is a root of `A_m`; the question here is what the actual realized orders
`T` of factors of `H = gcd(A,A^rev)` look like structurally.

## Executive verdict

The exact `T`-periodic criterion is clean and was implemented and validated.
It gives several genuine structural statements, but **no deterministic rule
that predicts the exact realized set of orders**.  It does not give a uniform
input to a proof of the low-window rank lemma; the remaining decision is still
the parity of prime counts in arithmetic progressions.

New/structural facts obtained:

1. **Exact orbit form.**  For `t=ord_T(2)`, `Phi_T` has
   `i_T = phi(T)/t` irreducible factors of degree `t` (Frobenius orbits of
   primitive `T`-th roots).  For a self-reciprocal orbit, one factor dividing
   `A` suffices for it to divide `H`; for a non-self-reciprocal reciprocal
   pair, both factors must divide `A`.  This is the correct "which orders are
   cheap for `H`" split.
2. **Forced residues.**  Exactly `T-phi(T)` of the `c_j` are forced:
   `c_j=0` if `gcd(2j+3,T)>1` unless `2j+3` is a prime divisor of `T`, in
   which case `c_j=1` once that prime is below `p_m`.  The other `phi(T)`
   positions are free parities of primes in APs mod `2T`.
3. **A parity selection theorem (new).**  Let `i_T=phi(T)/ord_T(2)`.
   If `i_T=1`, or if `i_T=2` and `T` is not self-reciprocal (and `T` is
   squarefree), then occurrence of order `T` forces a fixed parity of `m`.
   For primes (index 1 or index 2 non-self-reciprocal) `m` must be **even**;
   for squarefree composite index-2 non-self-reciprocal orders `m` must be
   **odd**.  In the range `t<=28` the forced set is
   `even: {3,5,7,11,13,19,23,29,47}`,
   `odd:  {15,21,35,39,55,69,87}`.
   All observed parity-forced orders obey the rule exactly
   (`3,5,7,11,13` occur only at even `m`; `15,21` only at odd `m`).
   Self-reciprocal index-2 orders (`17,33,41,57`) have no forced parity;
   for the observed ones (`17,33`) the data indeed split.
4. **Squarefree quotient parity lemma (computational).**  For odd squarefree
   `T`, if `Phi_T | C_T` then the quotient `Q=C_T/Phi_T` is uniquely
   determined by the forced residues and satisfies
   `C_T(1)=Q(1)=omega(T) mod 2` (`omega` = number of distinct prime
   divisors).  This is verified for all odd squarefree `T<=129` and for
   `143,155,165,195,231,385,455,1155,1365`; a general proof was not found.
   Together with `C_T(1)=m-1 mod 2` it gives statement 3.
5. **Saturation is recovered and no further simple forbidden family was
   found.**  The forced linear systems are inconsistent exactly (in the
   tested range `T<=129`) for
   `9,25,27,45,49,75,81,99,121,125`, the repeated-prime orders rejected by
   dir13's saturation theorem.  No new forbidden `T` appeared among the
   admissible orders.
6. **Quantitative random-orbit law.**  If each Frobenius orbit value
   `A_m(alpha)` were uniform in `F_{2^t}` (it is a random walk with nonzero
   increments), then for `m<=30000` the expected number of `m` with `T`
   occurring in `H` is
   `MM * (1-(1-2^{-t})^{phi(T)/t})` for self-reciprocal `T`, and
   `MM * (1-(1-2^{-2t})^{phi(T)/(2t)})` for non-self-reciprocal `T`.
   The observed counts match this closely (median observed/predicted 1.07);
   every admissible `T` with expected count `>1` did occur, and the only
   inconsistent order with large expected count is `T=9` (predicted 468.75,
   observed 0), exactly a saturation exclusion.
7. **No monotone periods / no further congruence rule.**  For a fixed
   irreducible orbit, `f|A_m` implies `f` does not divide `A_{m+1}` (adding
   `X^{n_m}` changes the value at a root by `alpha^{n_m} != 0`).  Hence one
   fixed factor cannot persist, and `H`-occurrence cannot persist through
   the same orbit.  In the whole scan only two adjacent `H` occurrences
   exist (one for `T=17`, one for `T=31`, via switching orbits).  Mod-`k`
   distributions for `k=2..20` show no exact residue restriction beyond the
   parity rules above, and no association with the next prime gap mod 2 or
   mod 3 was detected.

**Gate.**  The result is not only a finite table: there is the exact orbit /
gcd criterion, the parity-selection theorem and the random-orbit law.
But the exact realized set is still not predicted by a simple deterministic
rule: for orders outside the index-<=2 parity family, occurrence is a linear
condition on the parities of primes in APs mod `2T`, which is not controlled
unconditionally.  Hence this direction does **not** supply a proof of the
low-window rank lemma (and no Lean file is produced).

## 1. Definitions and the exact criterion

Put

```
S_m = {(q-3)/2 : q odd prime, 3 <= q <= p_m},
A_m(X) = sum_{n in S_m} X^n  in F2[X],   D_m = (p_m-3)/2.
```

For odd `T` let

```
c_j = #{n in S_m : n = j mod T} mod 2,   C_T(y)=sum_{j=0}^{T-1} c_j y^j.
```

Since `alpha^T=1` for a primitive `T`-th root `alpha`,

```
A_m(alpha) = C_T(alpha).
```

Let `t=ord_T(2)`, and let `f_alpha` be the minimal polynomial over `F2` of a
primitive `T`-th root `alpha` ( `deg f_alpha=t`; the `Frobenius` orbit of
`alpha` ).  Then

```
f_alpha | A_m  <=>  A_m(alpha)=0  <=>  C_T(alpha)=0  <=>  f_alpha | C_T.
```

Since `H=gcd(A_m,A_m^rev)`:

* if `T | 2^{t/2}+1` (equivalently `-1` is in the Frobenius orbit; only
  possible for even `t`), `f_alpha` is self-reciprocal and
  `f_alpha | H  <=>  f_alpha | A_m`;
* otherwise the orbit of `alpha^{-1}` is distinct and
  `f_alpha f_{alpha^{-1}} | H  <=>  f_alpha | A_m and f_{alpha^{-1}} | A_m`.

The number of irreducible factors of `Phi_T` is
`i_T = phi(T)/t`; in the second case they split into `i_T/2` reciprocal
pairs.  This is the only structural split needed for `H`.

For `i_T=1` (`Phi_T` irreducible), `H` occurrence and `A` occurrence
coincide.  For `i_T=2` and non-self-reciprocal, `H` occurrence means
`Phi_T | C_T`.  For `i_T>2` it is enough that one orbit (self-reciprocal
case) or one reciprocal pair vanish.

## 2. Explicit scan and validation

`scan_orbits.py` computes, for every `T | 2^t-1` with `ord_T(2)=t` and
`t<=TMAX`, every Frobenius orbit of primitive `T`-th roots in `F_{2^t}`
(using an explicit `exp/log` table of `F_{2^t}^*`) and maintains
`r_f(m)=A_m(alpha_f)` for all `m`.  The update for the next prime is
`r_f ^= alpha_f^{n_m}`.  `H` occurrence is tested by
`r_f(m)=0 and r_{f^*}(m)=0` (or just `r_f=0` for a self-reciprocal orbit).
This is exact, not a sampling.

Coverage of the delivered scan (`scan_t16.out`, `scan_t16.out.pkl`):

```
TMAX=16, m=2..30000 (29999 m values)
58 non-trivial candidate orders T (t<=16), 8798 Frobenius orbits.
```

Validation: for all `T` with `t<=16`, `bitsH[T]` intersected with the 362
rows of `dir13/factor_high12.txt` (`h>=12`) equals the set of those rows
which actually contain a factor of order `T` — **0 mismatches**.  The three
dir13 orders with `t>16`, namely `171 (t=18)`, `513 (t=18)`, `2049 (t=22)`,
are not in this scan but were already completely factored in dir13.

`T=1` is not in the orbit list; `X+1 | H` exactly when `m` is odd
(`X+1 | A_m <=> A_m(1)=m-1=0 mod 2`), and the scan reproduces this
(14999 odd `m` in the range).

### Candidate table for `h<=28`

If `h<=28`, every irreducible factor degree `t` is `<=28`, so
`T | 2^t-1` for some `t<=28`.  The number of non-trivial candidate orders
in the whole window is only **282** (the counts by `t` are
`1,1,1,2,1,3,1,4,2,5,3,16,1,5,5,8,1,24,1,38,9,11,3,68,6,5,4,54`).
This is the finite table that the direction can at best reduce to.
Dir13's observed degrees are
`1,2,3,4,5,6,7,8,9,10,12,14,16,18,22`; observed orders are the 26 listed in
dir13.

## 3. Forced residue data

For `j in {0,...,T-1}` put `q=2j+3`.  If `gcd(q,T)>1`, then every integer
`q' = 2(j+kT)+3 = q + 2kT` is congruent to `q mod ell` for every prime
`ell | gcd(q,T)`; hence `q'` is composite unless `q'=ell`.  Therefore, for
`m` large enough that all prime divisors `ell | T` satisfy `ell <= p_m`:

```
c_j = 0                    if gcd(2j+3,T)>1 and 2j+3 is not a prime divisor of T,
c_j = 1                    if 2j+3 is a prime divisor of T,
c_j = unknown (free)       if gcd(2j+3,T)=1.
```

The last case is exactly the unit residues modulo `T` (mapping
`j -> 2j+3` is a bijection on `Z/T`).  Thus there are exactly
`T-phi(T)` forced `c_j`, and `phi(T)` free ones.  This is the exact sense in
which occurrence of `T` is "parity of primes in APs mod `2T`" and nothing
more; for `T=3` one gets the familiar `c_0=1` and the condition that the
two parities of primes `=1,2 mod 3` are odd.

## 4. The parity selection theorem

Let `pi(T)` mean that some irreducible factor of `H_m` has root order `T`.
Let `i_T=phi(T)/ord_T(2)` and `omega(T)` be the number of distinct prime
divisors of `T`.

### 4.1 The simple cases

* **`i_T=1`.**  `Phi_T` is irreducible, so `pi(T) <=> Phi_T | C_T`.
  An odd `T` with `2` primitive modulo `T` is a prime power `ell^k`
  (a composite modulus with two odd prime factors has non-cyclic unit
  group, so no primitive root).  Dir13's saturation theorem excludes
  `k>=2` once `ell<=p_m`.  In the `t<=28` window the only candidates are
  `3,5,11,13,19,29` (and the excluded `9,25,27`).  If `T=p` is prime
  then `deg C_T<=p-1=deg Phi_T`, so `Phi_T|C_T` forces `C_T=Phi_T`
  (the zero polynomial is impossible because `c_{(p-3)/2}=1`).
  Hence `C_T(1)=p=1 mod 2`, i.e. `m-1=1 mod 2`, so **`m` is even**.
* **`i_T=2`, non-self-reciprocal.**  The two factors are a reciprocal
  pair, so `pi(T) <=> Phi_T | C_T`.  If `T=p` is prime, the same degree
  argument gives `C_T=Phi_T` and **`m` even**.  If `T` is a squarefree
  composite, use the quotient parity lemma below: `C_T=Phi_T Q` with
  `Q` fixed by the forced residues and `C_T(1)=omega(T)=0 mod 2` for
  every squarefree composite, so **`m` odd**.
* **`i_T=2`, self-reciprocal** (`17,33,41,57` for `t<=28`): two
  self-reciprocal factors; either one alone can divide `H`.  No parity
  is forced; the scan shows `T=17` (135 even, 122 odd) and `T=33`
  (43 even, 34 odd) are mixed, as expected.
* **`i_T>2`**: occurrence needs only one orbit or one pair; the parity
  is not fixed in general (e.g. `T=43,i=3` occurred twice, both odd;
  `T=31,i=6` mixed; `T=65,i=4` mixed).

### 4.2 Squarefree quotient parity lemma

Let `T` be odd squarefree.  Put `s=T-phi(T)`, so `Phi_T` has degree `T-s`.
The forced positions are the `s` non-units `j` (`gcd(2j+3,T)>1`).  If
`C_T=Phi_T Q` with `deg Q<s`, then the forced coefficients of `C_T`
determine the `s` coefficients of `Q` by an `s x s` linear system over `F2`.
Computation shows this system is nonsingular for every squarefree odd `T`
tested, and its unique solution satisfies

```
Q(1) = C_T(1) = omega(T)  (mod 2),        omega(T)=# distinct prime divisors of T.
```

Equivalently, `C_T` has odd weight iff `T` is prime (in the squarefree
range), and even weight iff `T` has an even positive number of prime
factors.  Verified for all odd squarefree `T<=129` and
`143,155,165,195,231,385,455,1155,1365`; see
`full_cyclotomic_forcing.out`.  For non-squarefree `T` the matrix is
rank-deficient or inconsistent, consistent with saturation.

### 4.3 Resulting `m`-parity list for `t<=28`

```
forced m even : 3,5,7,11,13,19,23,29,47
forced m odd  : 15,21,35,39,55,69,87
```

(The first line combines the index-1 primes `3,5,11,13,19,29` and the
index-2 non-self-reciprocal primes `7,23,47`; the second line is the
squarefree composite index-2 non-self-reciprocal orders.)
Observed in `m<=30000`: `3,5,7,11,13` all even, `15,21` all odd;
`35,39` have no `H` occurrence in the range; higher-`t` listed orders
were not scanned (their probability is tiny, see below).  All observed
occurrences of the parity-forced orders obey the rule.

## 5. Saturation recovered, no extra forbidden simple family

`parity_forcing.py` solves, for every irreducible factor group (or
reciprocal pair) of `Phi_T`, the affine system for the free `c_j` with the
forced values of Section 3.  For odd `T<=129`, the only `T` for which the
system is inconsistent are

```
9,25,27,45,49,75,81,99,121,125,
```

exactly the repeated-prime orders that fail dir13's saturation condition
`ord_T(2)=ord_{T/ell^{v_ell(T)-1}}(2)` (for the relevant `ell`).  No
squarefree or saturation-admissible `T` was excluded by this linear test
in the range.  Thus the forced-residue linear algebra recovers the known
saturation theorem and adds no new forbidden family of orders.

## 6. Quantitative random-orbit law (heuristic, matches the data)

For a fixed orbit, `r_f(m+1)=r_f(m)+alpha^{n_m}` with `alpha^{n_m} != 0`.
If `r_f(m)` were uniform in `F_{2^t}`, its zero rate would be `2^{-t}`, and
the events for different orbits behave as independent.  Therefore, over
`MM=29999` values of `m`,

```
E[#m : T occurs in H]  ~  MM * (1-(1-2^{-t})^{i_T})          if T is self-reciprocal,
                          MM * (1-(1-2^{-2t})^{i_T/2})        otherwise (i_T even).
```

Selected comparisons (`scan_t16.out`, `model_compare_t16.out`);
`obs` is the count of `m` in `[2,30000]` with `T` in `H_m`:

| T | t | orbits / pairs | obs | predicted |
|---:|---:|---:|---:|---:|
| 3 | 2 | 1 / 0 | 7459 | 7500.0 |
| 5 | 4 | 1 / 0 | 1968 | 1875.0 |
| 7 | 3 | 2 / 1 | 461 | 468.8 |
| 15 | 4 | 2 / 1 | 123 | 117.2 |
| 31 | 5 | 6 / 3 | 92 | 87.8 |
| 17 | 8 | 2 / 0 | 257 | 233.9 |
| 21 | 6 | 2 / 1 | 8 | 7.3 |
| 63 | 6 | 6 / 3 | 22 | 22.0 |
| 33 | 10 | 2 / 0 | 77 | 58.6 |
| 65 | 12 | 4 / 0 | 38 | 29.3 |
| 43 | 14 | 3 / 0 | 2 | 5.5 |
| 129 | 14 | 6 / 0 | 12 | 11.0 |
| 257 | 16 | 16 / 0 | 2 | 7.3 |
| **9** | 6 | 1 / 0 | **0** | **468.8** (saturation-excluded) |

Over the 22 orders with `obs>0` in the `t<=16` scan, the median
`obs/pred` is 1.07 and the mean is 1.07; the scatter is consistent with
the large correlations of the deterministic random walk through `m` (the
table has mild outliers `T=33` z~+2.4, `T=257` z~-2.0; `T=9` is the only
large deterministic miss).  Admissible `T` with predicted count `>1` are **all observed** in
the `t<=16` scan; missing admissible orders (`73,89,93,...`) have predicted
counts `<<1`.  This is a statistical law, not an implication.

## 7. What is absent: monotone periods, residue classes, prime gaps

* **No fixed factor survives one step.**  If `alpha` is a primitive `T`-th
  root and `A_m(alpha)=0`, then `A_{m+1}(alpha)=alpha^{n_m} != 0`.
  Hence the same irreducible factor `f` cannot divide both `A_m` and
  `A_{m+1}` (and `H` factors cannot persist).  Runs of consecutive `H`
  occurrences are possible only by switching to a different orbit/pair.
  In the whole `t<=16, m<=30000` scan there are only **two** adjacent
  pairs (`T=17`: 1, `T=31`: 1).  So there is no monotone interval of `m`
  for any order.
* **No congruence condition on `m` beyond the parity rules.**  We tested
  the distribution of H-occurrence `m` modulo `k=2,...,20` for all orders
  with at least 20 occurrences.  Only `k=2` has exact support restrictions
  (the parity theorem above); for `k=3,...,20` no all-or-none residue
  class appeared (the few chi-square flags are the parity-constrained
  orders and small-sample `T=11`).  In particular there is no `m mod 3,4,5,7`
  restriction.
* **No prime-gap rule detected.**  For the same orders, occurrence at `m`
  is not associated with the next gap `(p_{m+1}-p_m)/2` modulo 2 or 3
  (chi-square test, no T with >=20 occurrences flagged).  The natural
  invariant is the residue class of the prime itself mod `2T`, not its gap.

## 8. Assessment for the low-window rank lemma

The periodic count data gives the exact statement

```
T occurs in H_m  <=>  (one of the Frobenius orbits of primitive T-th roots
                      satisfies C_T(alpha)=0, or a reciprocal pair both do).
```

For `i_T=1`, and for `i_T=2` non-self-reciprocal, this collapses to
`Phi_T|C_T`, and then the forced residues give the new parity selection of
`m`.  This is a genuinely structural description of *which `m`* can carry
such an order.  It is still not a description of *whether the required
parity vector of primes occurs*: for the remaining cases (and for the many
`i_T<=2` orders whose expected count is tiny) this is a linear condition on
`hat c_T(alpha)=sum_j c_j alpha^j`, i.e. on the parity of primes in APs mod
`2T`.  No unconditional theorem controls those parities.  The data are
consistent with every admissible order having positive probability: all
admissible orders with large enough expected count do occur in the actual
data, so no simple exclusion rule is visible.

Therefore this direction stops at the gate: exact characterization +
forced-residue parity selection + saturation + a quantitative random-walk
law, but **no uniform deterministic prediction of the realized spectrum**.
It does not yield a proof of `KernelWindowRigid` or of the low-window rank
lemma.  The only unconditional input it offers to a finite check is that
for `h<=28` only 282 non-trivial candidate orders exist, and the
index-`<=2` list above has a forced `m`-parity; any further use would still
need the prime-parity input.

## 9. Files in this directory

* `scan_orbits.py` — exact Frobenius-orbit scan (`T | 2^t-1`, `m<=MM`),
  outputs `scan_t12.out`, `scan_t14.out`, `scan_t16.out` (+ `.pkl`
  occurrence bitsets).  `scan_t16.out.pkl` is the full data used here.
* `validate_t12.py` — validation against `dir13/factor_high12.txt`
  (0 mismatches for `t<=16`; command-line argument selects the scan).
* `spectrum_data.py/.out` — order spectrum by degree, `phi(T)`,
  self-reciprocity, occurrence counts.
* `analyze_bits.py` — per-`T` occurrence counts, consecutive pairs, parity,
  mod-`k` distributions.
* `model_compare.py` — random-orbit prediction table
  (`model_compare_t14.out`, `model_compare_t16.out`).
* `parity_forcing.py` — forced-residue linear algebra for each Frobenius
  group/pair; `parity_forcing_small.out` for odd `T<=129`.
* `full_cyclotomic_forcing.py/.out` — squarefree quotient parity lemma
  computations (`T<=129` plus larger squarefree checks).
* `gate_summary.py/.out` — compact reproduction of the headline numbers
  in this report (validation, parity list, expected-count gate).
* `index_le2_T_t28.out` — list of all 26 candidate orders with
  `i_T<=2` in the `t<=28` window.
