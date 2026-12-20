# AR20 direction 3: density of forced zeros / internal recurrences

Date 2026-12-19. Read-only work on the archive; new scripts and outputs are in
`F:\GoldBach\markel-lean\ar20_work\dir3_*`.

## Verdict

A pure "forced zeros have positive/overwhelming density" argument does **not**
give the strict `forall m >= 9` theorem.  Density gives only a count of affine
linear equations over F2, not their rank; and even full coverage of the two
boundary intervals is not necessary (symmetry converts paired free offsets
into equations elsewhere; consistency of two triangular formulas, not one
zero per variable, is the relevant mechanism).  The density exploration did
give a sharper exact reduction and a new experimental statement, below.

## Exact internal recurrence reduction (proved)

Let `P` be the largest prime, `D=(P-3)/2`, `A=primePoly m`,
`A^v=A.reverse`, `H=gcd(A,A^v)`, `h=deg H`, `A0=A/H`.  Write
`a_i=[X^i]A0`, and `b_i=[X^i](A0.reverse)`; since `H` is palindromic,
`A0.reverse=A.reverse/H`.  Also `a_0=b_0=1`.

Assume a bad h-symmetric `G` has valuation `t>=1`, so `t<=h/2`.  (Valuation 0
is reduced to `t>=1` by replacing `G` with `G+H`, as in the general notes.)
Put

```
k = h - 2t >= 0,   q0 = 2t+3,   P = 2D+3,   Q = P-2t,
tildeG = X^{-t} G, g_j = [X^j] tildeG  (0<=j<=k).
```

Then `tildeG` is a palindromic polynomial of degree `k`:
`g_0=g_k=1` and `g_j=g_{k-j}` for all `j`.  Its independent variables are
`g_1,...,g_{k-1}` modulo the symmetry, i.e. at most `floor(k/2)` variables.
Moreover `G.reverse = tildeG`, hence `E.reverse=(A0.reverse)*tildeG`.

The only thing special about the initial prime prefix used here is
`a_i=1 <=> 2i+3 prime`, so `A_n=0` for every composite `2n+3`.  For
`0<=j<=k` the two ends of `E=A0 G` are exactly

```
[X^{t+j}]   E = sum_{i=0}^j a_i g_{j-i},        (L_j)
[X^{D-t-j}] E = sum_{i=0}^j b_i g_{j-i}.        (T_j)
```

The ranges are powers of `tildeG`: `[X^{t+j}](A0 X^t tildeG)`, and the top
one follows from `E.reverse=(A0.reverse)*tildeG`.

Consequently:

* if `q0+2j` is composite (`1<=j<=k`): `(L_j)` is forced to be `0`;
* if `Q-2j` is composite (`1<=j<=k`): `(T_j)` is forced to be `0`.

For `j<k` the coefficient of `g_j` in either equation is `a_0=b_0=1`, so
the equation uniquely computes `g_j` from `g_0,...,g_{j-1}`:

```
g_j = sum_{i=1}^j a_i g_{j-i}     if q0+2j is composite,
g_j = sum_{i=1}^j b_i g_{j-i}     if Q -2j is composite.
```

If both are composite the two triangular formulas must agree, giving a
linear consistency relation among earlier `g_i`'s.  At `j=k` either zero
gives a constraint with `g_k=1` already fixed.  Thus all forced zeros in the
two boundary intervals together with `g_0=g_k=1` and
`g_j=g_{k-j}` form one explicit affine F2-system in `g_1,...,g_{k-1}`.
All statements up to here are proved by the definitions and linear algebra;
no missing prime conjecture is used.

### Counting the equations

Let `Z_L=#{1<=j<=k: q0+2j composite}` and
`Z_D=#{1<=j<=k: Q-2j composite}`.  There are `Z_L` equations of type
`(L)`, `Z_D` of type `(T)`, plus symmetry relations, against
`floor(k/2)` symmetric unknowns.

Because `q0,Q` are primes `>3`:

* modulo 3, exactly the offsets `j == q0 (mod 3)` force `(L_j)=0`, and
  exactly those `j == -Q (mod 3)` force `(T_j)=0`;
* hence, rigorously, `Z_L >= floor(k/3)` and `Z_D >= floor(k/3)` for every
  admissible `(m,t)` with `k>=1` (the divisible-by-3 values are `>3`);
* so `Z_L+Z_D >= 2 floor(k/3)`, which is `>= floor(k/2)` for every `k>=3`
  (for `k=4,5,8` equality; larger `k` gives surplus).  For `k=1` both sides
  are 0; for `k=2` the mod-3 count alone gives `0<1`.

This is the rigorous content of the "density" count.  More primes give more
forced residue classes: for every odd prime `ell<q0`, all
`j == -q0/2 (mod ell)` in `1..k` force low zeros (the value is `>q0>ell`);
for the top, primes `ell<Q-2k` similarly force top zeros.  Union-over-CRT
gives fraction `1-prod(1-1/ell)` of the offsets.  It only strengthens a row
count.

### Why the count does not finish the proof

1. Row count `>=` unknowns does not imply full column rank or inconsistency
   of an affine system.  The rows here are special triangular recurrences,
   but their rank genuinely depends on the actual `a_i,b_i` (i.e. on the
   entire prime prefix), not just on which offsets are zero.
2. A free offset exists exactly when both `q0+2j` and `Q-2j` are prime
   (`1<=j<=k-1`), equivalently `P+3` is a sum of two primes
   `q0+2j` and `Q-2j` with `q0+2j` in the short interval
   `[q0+2,q0+2k-2]`.  Density of primes makes such offsets sparse
   (heuristically `O(k/(log q0 log P))`), but cannot prove there are none:
   that is a Goldbach-type statement.  Nor is "none" necessary, because
   symmetry and double-composite consistency equations can still kill a
   candidate.
3. Even if every boundary offset were zero, this only computes one candidate
   `g` from `g_0=1`; it does not by itself contradict support.  Empirically
   the surviving candidates fail in the **gap**
   `(h-t, D-h+t)` between the two boundary intervals, not inside them.
4. A universal quantitative prime-density theorem cannot be applied
   uniformly over all `m`: the interval lengths are `2k=2h-4t`, and no
   theorem bounds `h`.  A "density 1" asymptotic would in any case only
   handle large `h`, leaving all bounded-`h` cases, and prime gaps (and the
   known irregularity of primes in short intervals) rule out literal full
   coverage arguments.
5. Mod-3 zeros alone cannot be a purely algebraic lemma: the 35 arbitrary
   prime-set counterexamples in `AR20_MOD3_NOTES.md` (e.g.
   `S={3,5,7,11,13,17,23,29,31}`, `h=8`, `G=0b11101110`) have
   `(A0 G)_e=0` at every positive multiple of 3, so they pass even stronger
   mod-3 conditions than the boundary system, yet are not subset-supported.
   Thus any proof using only the mod-3 density must use special information
   about the initial prime prefix (already encoded in `a_i,b_i`).

## Numerical tests

Scripts (all use the full integer polynomial for the actual initial prefix):

* `dir3_density.py MMAX MSTART`: for each `m,t`, Gaussian elimination over
  F2 for the internal forced-zero system plus symmetry;
* `dir3_stats.py MMAX`: offset counts, rank and free-offset statistics;
* `dir3_reconstruct.py MMAX MSTART`: reconstructs every unique internally
  consistent candidate and computes `E=(A G)/H` sequentially from
  `H E = A G` to find the first support violation.

### Results for `9 <= m <= 1000` (all admissible `t`)

`167` admissible `(m,t)` cases (endpoints `q0,Q` both prime).

* `Z_L+Z_D >= floor(k/2)` held in all `167` cases.
* Internal forced-zero system: `81` **inconsistent**, `86` consistent with
  **unique** solution (nullity `0` after symmetry), **no** case with a free
  variable.
* Of the `86` unique cases, `83` have `k=0`: then `tildeG=1`,
  `G=X^t`, and there are no internal equations at all.  The only `k>0`
  unique cases are
  `(m,h,t,k)=(544,10,2,6), (585,9,4,1), (899,15,7,1)`.
* Free both-prime offsets (`f = #{1<=j<k: q0+2j and Q-2j both prime}`):
  `f>0` in `14` cases (`f=1` in 13, `f=2` in one: `m=899,t=4`).  **All 14
  cases with a free offset are still internally inconsistent.**  No case
  had a free variable after all internal equations and symmetry.
* Mod-3-only internal system (retain only offsets where `q0+2j` or `Q-2j`
  is divisible by 3): for the `84` cases with `k>=1`, `68` inconsistent,
  `16` unique, `0` with a free variable.  Thus in this range the internal
  kill already comes from mod-3 zeros alone; the `k=0` cases are the
  unconstrained ones.
* Every one of the `86` internal-consistent unique candidates violates full
  support, and its **first violation is in the gap** between
  `[t,h-t]` and `[D-h+t,D-t]`.  First-failure exponents: `33` divisible by
  3, `53` not.  Examples: `(m=15,h=4,t=2,k=0,G=X^2)` first violates at
  exponent `3` (`2*3+3=9`); `(m=544,h=10,t=2,k=6)` unique `G` has weight `5`
  and first violates at exponent `11` (offset `9` past the low internal
  interval); `(m=585,9,4,1)` first violation at `9`; `(m=899,15,7,1)` at
  `11`.

Interpretation: density is more than enough for a **count**, and in fact
mod-3 zeros already overdetermine the internal recurrences numerically;
but the strict statement needs actual rank/consistency and, for `k=0`
(and for the unique candidates), the **gap/full-support** zeros.  Neither
is supplied by a density estimate.

### Results for `9 <= m <= 5000` (all admissible `t`)

`dir3_reconstruct.py 5000 9` found `624` admissible `(m,t)` cases:
`289` internally inconsistent, `335` internally consistent and unique (no
free variable), and again **all `335` first fail in the gap**.  Of these,
`318` have `k=0`; only `17` have `k>0` (the list in
`dir3_reconstruct_5000.out`, e.g. `(m,h,t,k)=(544,10,2,6)`,
`(1018,6,2,2)`, `(1170,8,1,6)`, `(4866,4,1,2)`).  First failure exponent is
divisible by 3 in `115` cases and not in `220`.

## Files

`dir3_density.py`, `dir3_stats.py`, `dir3_reconstruct.py` in this directory;
outputs `dir3_stats_1000.out`, `dir3_reconstruct_1000.out`,
`dir3_reconstruct_5000.out`.  `dir3_density_1001_17000.out` is only a
partial exploratory run (stopped at `m=10000`; its final exception summary
was not produced, so no claim is based on it).
