# AR20 direction 6: cyclic-code / BCH viewpoint

Date: 2026-12-19. Work directory:
`F:\GoldBach\markel-lean\ar20_work\dir6`.

## Executive verdict

No proof of the AR20 support-exclusion statement was obtained. The
cyclic-code viewpoint gives an exact, useful reformulation and one rigorous
negative result, but standard BCH/Reed--Solomon-style arguments do not close
the problem.

Concrete results:

1. The composite-position zeros of `E` are linear parity-check equations on
   the period block `R`. They are **truncated prefix convolutions**, not
   shift-invariant cyclic checks. Only the residue-class sum
   `sum_j a_j rho_{n-j mod T}` is cyclic and it vanishes automatically.
2. The obvious cyclic code is `C_Q = <Q>` of length `T` and dimension `h`.
   For odd `T`, its BCH lower bound can be computed from the roots of `Q`.
   A weight contradiction is impossible: any such lower bound is at most the
   Singleton bound `T-h+1`, while a proper symmetric `G` of valuation
   `t >= 1` forces `wt(R) <= T-2t+1 >= T-h+1`.
3. Actual computations for `m <= 120` give BCH bounds far below the forced
   upper bounds; e.g. `m=24`: `delta_BCH=10`, proper minimum weight `10`,
   maximum weight `30`, `T=35,h=10`.
4. For even `T`, `X^T-1` is not squarefree and the standard simple-root BCH
   theorem does not apply. Using the odd part `T_0` and simple roots of `Q`
   gives mostly trivial bounds. Primitive-idempotent CRT also requires the
   squarefree/odd case.
5. Merely closing the checks for the necessary equations `e_3=0,e_6=0` under
   cyclic shifts makes the code zero for every `T>=1`:
   `gcd(X^T-1,V_3,V_6)=1`. Thus treating prefix checks as cyclic checks is
   unsound and would be vacuous.
6. The prefix/cyclic distinction has been formalized and compiled in Lean:
   `Dir6CyclicDistinction.lean`, exit 0. It proves that cyclic convolution
   agrees with prefix convolution only from degree `L` onward, and gives a
   witness where all cyclic checks vanish but a prefix check fails.

Work files:

* `cyclic_bch_probe.py`, `cyclic_bch_probe.out` --- roots, BCH runs and
  proper-`G` weight enumeration;
* `parity_check_rank.py`, `parity_check_rank.out` --- ranks of the
  composite-position parity checks on the proper `G`-space;
* `Dir6CyclicDistinction.lean`,
  `Dir6CyclicDistinction_compile.out` --- compiled Lean formalization.

## 1. Conventions

Let `S = {(p-3)/2 : p in primeSet m}`, `a_j = 1` iff `j in S`, `A = sum_j a_j X^j`,
`L = max S = deg A`, and over `F2`

```
H = gcd(A, A.reverse),       h = deg H,
A0 = A / H,                  D = deg A0 = L-h,
T = ord_H(X),                Q = (1+X^T)/H.
```

The target is: for symmetric `G` of degree at most `h`,
`supp(A0 G) subset S` implies `G=0` or `G=H`.

As in dir4, adding `H` toggles `G` by `A`, so a nonzero solution can be
normalized to `deg G<h`. Then `G` is symmetric about `h` and `g_0=g_h=0`.
If `t=ord_0(G)` (valuation), symmetry gives `deg G=h-t`, and `1<=t<=h/2`.
Set `E=A0 G`, `R=G Q`. Then `deg R<T`, `R` is `T`-symmetric in the sense
`r_i=r_{T-i}` (with indices outside `0..T-1` read as zero), and

```
R_0 = 0,       E (1+X^T) = A R.                    (1)
```

Conversely, a `T`-symmetric block `R` of degree `<T` with `Q|R` gives such
a proper symmetric `G=R/Q`.

## 2. Prefix convolution and the shift-invariant cyclic check

Extend `R` to the `T`-periodic sequence

```
rho_n = r_{n mod T}   (n >= 0).
```

Because `Q=(1+X^T)/H`, we have the formal identity
`R/(1+X^T)=G/H`. Comparing coefficients in `E=A G/H` gives

```
e_n = [X^n] E = sum_{j in S, j <= n} a_j rho_{n-j}.                (2)
```

Equivalently, for `0 <= n < L`, define the coefficient row

```
V_n(X) = sum_{j in S, j <= n} X^{(n-j) mod T}.
```

Then the composite-position condition is the linear equation

```
e_n = sum_{k=0}^{T-1} (V_n)_k r_k = 0        (2n+3 composite).     (3)
```

This is the exact parity-check description on `R`. It is a **prefix**
convolution: the upper limit depends on `n`, so `V_n` is not a cyclic shift
of one fixed parity-check row.

On the other hand, because `R=GQ`, equation (1) modulo `X^T-1` gives

```
c_n := sum_{j in S} a_j rho_{n-j} = 0        for every n,          (4)
```

where `n-j` is read modulo `T`. The vector `(c_n)` is the ordinary cyclic
convolution of the length-`T` vector with `A`; it is `T`-periodic and
shift-invariant. It is automatic for every `R in C_Q=<Q>`, including those
coming from `G` that violate the AR20 support condition. Indeed, for a
finite `E`,

```
c_n = e_n + e_{n+T} + e_{n+2T} + ... .                            (5)
```

Thus (4) only says that the sum of the coefficients of `E` in each residue
class modulo `T` is even. It does not say that individual coefficients
`e_n` vanish: the difference between (2) and (4) consists exactly of the
terms with `j>n` wrapped around modulo `T`. For `n >= L`, (2) and (4) do
agree (the missing terms are absent because `j<=L<=n`), but the condition
of interest concerns `n<L`, where they differ.

The exact formal statement is in `Dir6CyclicDistinction.lean`:

* `cyclicConv_add_T`: cyclic convolution is `T`-periodic;
* `prefixConv_eq_cyclicConv`: if `a` has support in `[0,L]`, `n>=L`, and
  `rho` is `T`-periodic, then the prefix convolution at `n` equals the
  cyclic convolution at `n`;
* `cyclic_checks_do_not_imply_prefix_check`: for `T=2`,`L=1`,
  `a_0=a_1=1` and `rho ==1`, all cyclic convolution coefficients are zero,
  but the prefix coefficient at `n=0` is `1`.

This last witness is a generic logical witness, not an actual AR20 `m`; it
formalizes why "cyclic checks vanish" cannot be substituted for the
truncated conditions below `L`.

## 3. The cyclic code and what BCH can bound

Let

```
C_Q = { R in F2[X]/(X^T-1) : Q | R } = <Q>,   dim C_Q = h.
```

The AR20 word `R` lies in `C_Q` and in the images of the symmetric
`G`-subspace. For a divisor `Q` of `X^T-1`, zeros of `Q` are the defining
zeros of the cyclic code `C_Q`.

### 3.1 Odd `T`

If `T` is odd, `X^T-1` is squarefree and `H,Q` are coprime. Let `zeta` be a
primitive `T`-th root of unity and let `Z_Q` be the exponent set
`{k in Z/T : Q(zeta^k)=0}`. Then `Z_Q` is the complement in `Z/T` of the
at most `h` root exponents of `H`. Let `delta_BCH = 1 +` the maximum length
of a cyclic run of consecutive exponents in `Z_Q`. The BCH theorem gives

```
wt(R) >= d(C_Q) >= delta_BCH        for nonzero R in C_Q.
```

(Here the product `Q*G` has degree `<T` for `deg G<h`, so there is no
wraparound ambiguity.)

On the other hand, for a nonzero proper symmetric `G`, let `t=ord_0(G)`.
Because `Q(0)=1`, `ord_0(R)=t`. The low zeros `r_0,...,r_{t-1}` together
with symmetry force

```
r_{T-t+1},...,r_{T-1} = 0.
```

These are `2t-1` distinct forced zeros of `R`, so

```
wt(R) <= T-(2t-1) = T-2t+1.                                      (6)
```

Also `2t<=h`. Since `C_Q` is a binary linear code of length `T` and
dimension `h`, the Singleton bound is

```
d(C_Q) <= T-h+1.                                                 (7)
```

Combining `2t<=h` with (6)--(7):

```
delta_BCH <= d(C_Q) <= T-h+1 <= T-2t+1.
```

Thus no lower bound on the minimum distance of `C_Q` alone can contradict
(6). This applies to the exact minimum distance as well as BCH, Hartmann--
Tzeng, Roos, or any other valid lower bound for the full code `C_Q`. The
extra prefix checks (3) are not coded by `C_Q`, so this is a no-go only for
arguments that use a distance bound on `C_Q` without the extra checks.

### 3.2 Actual odd-period computations

`cyclic_bch_probe.py` computes the root exponents using
`F_{2^r}` where `r=ord_T(2)`, and enumerates every proper symmetric `G` for
`h<=12` (`2^{floor(h/2)}-1` words). Subset of `cyclic_bch_probe.out`:

| m | h | T | run(Z_Q) | delta_BCH | min wt(R) | max wt(R) |
|---|---:|---:|---:|---:|---:|---:|
| 10 | 2 | 3 | 1 | 2 | 2 | 2 |
| 20 | 4 | 5 | 1 | 2 | 2 | 4 |
| 24 | 10 | 35 | 9 | 10 | 10 | 30 |
| 34 | 6 | 15 | 5 | 6 | 6 | 12 |
| 42 | 6 | 15 | 5 | 6 | 6 | 12 |
| 50 | 4 | 5 | 1 | 2 | 2 | 4 |
| 67 | 9 | 15 | 2 | 3 | 4 | 10 |
| 72 | 6 | 15 | 5 | 6 | 6 | 12 |
| 78 | 6 | 15 | 5 | 6 | 6 | 12 |
| 200 | 4 | 5 | 1 | 2 | 2 | 4 |

The last two columns are the exact minimum and maximum over the proper
symmetric `G`-subwords (not merely the lower bound). The BCH bound is often
the actual proper-subcode minimum (e.g. `m=24,34`) and sometimes not
(`m=67`, minimum 4 while the full-code BCH bound is 3). In no case does it
approach the upper bound (6).

Concrete minimum-weight codewords:

* `m=10`: `H=1+X+X^2`, `h=2`, `T=3`, `Q=1+X`.
  The only proper `G` is `G=X`, and `R=X+X^2`, `wt(R)=2`.
* `m=24`: `h=10`, `T=35`, `Q=X^0+X^2+X^5+X^9+X^10+X^15+X^16+X^20+X^23+X^25`.
  `G=X^5` is symmetric, and
  `R=X^5+X^7+X^10+X^14+X^15+X^20+X^21+X^25+X^28+X^30`,
  with `wt(R)=10=delta_BCH`.
* `m=34`: `G=X^3` gives
  `R=X^3+X^5+X^6+X^9+X^10+X^12`, `wt(R)=6=delta_BCH`.
* `m=67`: `G=X+X^3+X^6+X^8` gives
  `R=X+X^4+X^{11}+X^{14}`, `wt(R)=4>3=delta_BCH`.

Again, none of these proper words satisfies the support condition (if any
did, AR20 would fail); the point is only how far the cyclic-code weight
bound constrains them.

### 3.3 Even `T` and repeated roots

When `T` is even, `X^T-1` is not squarefree and `Q` may share roots with `H`;
there is no primitive `T`-th root of unity in characteristic two. The
ordinary BCH proof (Vandermonde over distinct powers of a root of order `T`)
does not apply. Writing `T=2^s T_0` with `T_0` odd, one may use the simple
`T_0`-th roots of `Q` to get a bound `delta<=T_0`; in the scan several cases
have `T_0=1` (e.g. `m=11,13,15,19,27,31,...`) and the bound is trivial.
For example `m=13,h=2,T=2` has `Q=1`, so `C_Q` is the entire length-2 space
and the cyclic constraint is vacuous; `m=15,h=4,T=4` likewise has `Q=1`.

A representative even case is `m=30,h=4,T=6,T_0=3`, where the simple roots
of `Q` give `delta=2`; the proper `G` weights run from 2 to 4. `m=60`,
`h=8,T=30,T_0=15`, gives simple-root `delta=10` and proper weights 10--24.
Repeated-root cyclic-code bounds (Castagnoli--Massey/van Lint) were
considered but only give weight statements about `C_Q`; the Singleton no-go
(7) already rules out a contradiction from such a bound alone.

### 3.4 Idempotents

For odd `T`, `gcd(H,Q)=1` and `X^T-1=HQ`. The Chinese remainder theorem
decomposes the cyclic ring into `F2[X]/H x F2[X]/Q`. The primitive idempotent
of the component supported at the `Q`-part is

```
e_Q = s(X) Q,       s Q == 1 (mod H),       s Q == 0 (mod Q),
```

and every `R in C_Q` is `e_Q R`. Symmetry `R(X)=X^T R(X^{-1})` (equivalently
`r_i=r_{T-i}`) translates into equality of the Fourier values at inverse
root exponents. The composite-position conditions (3) are not congruences
modulo `H` or `Q`; they involve the chosen coefficient representative /
truncation and do not descend to the CRT product. Therefore idempotents
provide no additional arithmetic constraint beyond the already exact
description `R in C_Q` plus the linear system (3). For even `T` the two
factors are not coprime and primitive idempotents for `C_Q` do not exist;
one would need primary decomposition and repeated-root theory.

## 4. A trap: cyclic closure of the local checks is zero

The first composite positions are universal and give the two necessary
checks `e_3=0`, `e_6=0`. In the `T`-cyclic description their row polynomials
are

```
V_3 = X + X^2 + X^3,          V_6 = X + X^2 + X^4 + X^5 + X^6
```

for `T>6`, reduced modulo `X^T-1` for smaller `T`. Direct calculation gives

```
gcd(X^T-1, V_3, V_6) = 1          for every T>=1.
```

Reason: `V_3=X(1+X+X^2)` is coprime to `X^T-1` if `3` does not divide `T`.
If `3 | T`, then modulo the factor `1+X+X^2` one has `V_6 == 1` (for
`T>6`, and direct reduction handles `T=3,6`); a common factor with
`X+1` is also absent since `V_6(1)=1`. Small `T=1,2,4,5` are immediate.

Consequently, the cyclic code orthogonal to every cyclic shift of both
`V_3` and `V_6` is the zero code. If one treats the two prefix checks as
cyclic parity checks and closes them under shifts, one proves the vacuous
statement `R=0` for every word, not the desired AR20 statement. This is a
second, formal reason that the valid prefix checks cannot be replaced by
their cyclic closure. (The ordinary unshifted system (3) has only the two
scalar equations at `n=3,6`, so it is much weaker and is not the zero
system.)

## 5. Direct rank check on small actual `m`

`parity_check_rank.py` builds the matrix whose columns are
`A0*(X^i+X^{h-i})` for the independent symmetric `G` variables and whose
rows are the composite-position equations of (3). For every actual `m` in
`10..119` with `2<=h<=12`, its rank equals the number of variables
`floor(h/2)`; hence the nullity is zero. The output is in
`parity_check_rank.out`. Examples:

```
m=10  h=2  k=1  rank=1  nullity=0
m=24  h=10 k=5  rank=5  nullity=0
m=34  h=6  k=3  rank=3  nullity=0
m=67  h=9  k=4  rank=4  nullity=0
m=110 h=6  k=3  rank=3  nullity=0
```

This is an exhaustive finite verification for that range, not a uniform
proof. It agrees with dir4's nullity-one (including the trivial `G=H`
solution) conclusion.

## 6. Feasibility assessment and literature

The cyclic-code reformulation is exact but not a relaxation: `C_Q` is
automatic from `R=GQ`, and its BCH minimum-distance constraints cannot
contradict the forced weight upper bound. The genuinely strong conditions
are the prefix/coordinate checks (3), which are not shift-invariant. A
future proof would need a theorem using the non-cyclic coordinate pattern
of the primes (or the recurrence/rank mechanisms of dir4), not merely the
cyclic code `C_Q`.

Standard references for the tools are MacWilliams--Sloane, *The Theory of
Error-Correcting Codes*, Ch. 7--8 (BCH, idempotents, repeated roots),
Hartmann--Tzeng and Roos bounds, and the repeated-root cyclic-code literature
(e.g. Castagnoli--Massey/van Lint; see the survey note
<https://scholarworks.sjsu.edu/ee_pub/3/>). A web search found no
AR20-specific or prime-support/sparse-polynomial result that supplies the
missing non-cyclic argument. The BCH/uncertainty-principle bounds only bound
weights of multiples of a fixed divisor, exactly the `C_Q` obstruction
above.

## 7. Lean formalization

File: `Dir6CyclicDistinction.lean` (same directory). Compile command from
`F:\GoldBach\markel-lean`:

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false ar20_work\dir6\Dir6CyclicDistinction.lean
```

Compiled exit 0; log `Dir6CyclicDistinction_compile.out`. The file uses only
narrow Mathlib imports (`Mathlib.Data.ZMod.Basic`,
`Mathlib.Data.Finset.Basic`,
`Mathlib.Algebra.BigOperators.Group.Finset.Basic`) because the full `import
Mathlib` path had a missing private `.olean` after the harness crash.
Theorems (namespace `AR20Dir6`):

```
IsTPeriodic.add_mul
cyclicConv_add_T
prefixConv_eq_cyclicConv
cyclic_checks_do_not_imply_prefix_check
```

`Dir6CyclicDistinction.lean` checks no `AR20` statement; it formalizes the
logical distinction needed to rule out the cyclic-code shortcut. It has no
`sorry`, `admit`, or axiom beyond the standard Lean/Mathlib foundations.

## 8. Bottom line for lead

* Rigorous exact reformulation: (2)--(3) are the parity checks on `R`; (4)
  is only the residue-class (cyclic) consequence.
* Rigorous no-go: BCH/distance lower bounds on `C_Q` cannot exclude proper
  symmetric `R` because `d(C_Q) <= T-h+1 <= T-2t+1`; any bound stronger than
  this would contradict Singleton, not prove AR20.
* Computations: no BCH contradiction for small actual `m`; BCH bounds are at
  most 10 in the tested range and proper weights achieve them.
* Lean: distinction formalized and compiled.
* No AR20 proof obtained; full `m>=10` remains open.
