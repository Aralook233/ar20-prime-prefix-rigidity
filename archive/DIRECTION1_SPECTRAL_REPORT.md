# Direction ① (spectral/Fourier criterion for the d_k matrix): report and archive

Date: 2026-12-19.  Work directory: `F:\GoldBach\markel-lean\ar20_work\spec\`.
All computations below are exact over `F_2` (no floating point, no random
heuristics for the stated counterexamples).  Scripts and their outputs are in
this directory.

## 0. Verdict

**Direction ① is archived / dead as a proof direction.**

* There is a **correct and exact** Fourier criterion for `Mv = 0`, but it is a
  tautological rewriting of the polynomial identity (degree bound `N > 2D` ).
  It does not give a rank formula.
* What is genuinely spectral, and correct, is a statement about the
  **unrestricted** Toeplitz+Hankel operator `L` on `F_2^{D+1}`:
  `nullity(L) = floor(h/2)+1`, where `h = deg gcd(A, A*)` (`A*` the reciprocal
  of `A`).  The `gcd` that matters is `gcd(A, A*)`, **not**
  `gcd(A, x^n-1)` and **not** `gcd(A, x^N-1)`.
  The support-restricted matrix `M` is different: `ker M = ker L ∩ F_2^S`.
* No formula that uses only the zero/nonzero pattern of the Fourier values of
  `A` on roots of unity (zeros of `A`, inverse pairs, cyclotomic cosets,
  `N > 2D`) can determine `nullity(M)`.  We give explicit counterexamples with
  **the same degree and the same zero set of `A` on all roots of unity** but
  different nullity.  Even `(D, gcd(A,A*))` does not determine it.  (Of course
  the actual nonzero values of `A` at all roots of unity determine `A`.)
  No criterion is known that turns the values into the support-restricted rank.
* The lead's concrete `N = 2^t-1`, `F_{2^t}^*` candidate is valid and exact
  (over `F_{2^t}` one equation per inverse pair, `ζ=1` trivial), and the
  computed rank equals the true nullity for every tested `m`.  But the
  `(N-1)/2` count cannot prove the rank: `m=8` and `m=10` have the same
  `t=5`, `N=31`, 15 pairs, and **no zero of `A` in `F_{32}^*`**, yet their
  nullities are `2` and `1`.  The candidate is only a Fourier rewrite.

No Lean file was added (there is no new theorem beyond the reformulations).

## 1. Setup, the explicit matrix, and small cases

For `m ≥ 8`, let `p_1=2<p_2=3<...<p_m` be the primes and
`S = {(p_i-3)/2 : i=2..m}`.  Then `|S| = n = m-1`, `0 ∈ S`, `D = max S`,
`a_j = 1_{j∈S}` for `0≤j≤D` (and `a_j=0` outside `[0,D]`),
`A(x) = Σ_{j=0}^D a_j x^j`, `V(x) = Σ_{p∈S} v_p x^p`.

The matrix is the `D × n` matrix (`k` is a **row label**, not a column index
in `S`):

```
M_{k,p} = a_{p-k} + a_{p+k}  (mod 2),   k = 1..D,  p ∈ S.
```

Rows `k>D` are zero.  For `v = 1_S` every row dot product is zero (all row
weights are even), so `1_S ∈ ker M`.
`M` is the submatrix (columns in `S`, rows `k=1..D`) of the
`(D+1)×(D+1)` **Toeplitz+Hankel matrix**

```
L_{k,p} = a_{p-k} + a_{p+k},   0 ≤ k,p ≤ D,   a_j = 0 outside [0,D].
```

`L = T + H` with `T_{k,p}=a_{p-k}` (Toeplitz) and `H_{k,p}=a_{p+k}` (Hankel).
Row `k=0` of `L` is zero.  `L` is not a symmetric matrix (it need not be);
what is used is the polynomial identity below.

Explicit `M` for `m=9` (`S=[0,1,2,4,5,7,8,10]`, `D=10`, `n=8`; columns in this
order; `.` = 0):

```
k= 1 : 1 . 1 1 1 1 1 .
k= 2 : 1 . . 1 1 1 1 1
k= 3 : . 1 1 . . . 1 1
k= 4 : 1 1 . . 1 . 1 .
k= 5 : 1 . 1 . . 1 . 1
k= 6 : . 1 1 1 . 1 1 1
k= 7 : 1 1 . . . 1 1 .
k= 8 : 1 . 1 . . . 1 1
k= 9 : . 1 . . . . . 1
k=10 : 1 . . . . . . 1
```

`rank_{F_2}(M) = 7`, `nullity = 1`, and the kernel is
`span{1_S} = span{A}`.  (Full matrices for `m=8,9,10,11` are in
`matrices.out`; `print_matrices.py` regenerates them.)

For the boundary case `m=8` (`S=[0,1,2,4,5,7,8]`, `D=8`, `n=7`):

```
rank_{F_2}(M) = 5,   nullity = 2,
ker M = span{ 1_S , 1_{ {1,5,7} } }.
```

The second vector is the shifted form of the original-prime set
`{5,13,17} = {(2s+3) : s∈{1,5,7}}` (the mod-4 class `1 mod 4`), the known
boundary counterexample; the first is `S` itself.  So at `m=8` the kernel is
not `span{A}`.

For `m = 8..20`, `nullity(M) = 1` for every `m ≥ 9` (verified) and `2` for
`m=8`.

Rank over `F_2` is what matters.  Over `Q` the same integer 0/1 matrix has
**rank `n`** (nullity 0) for all `m=8..20` (`probe_rankQ.out`): the condition
is parity (`d_k·v ≡ 0 mod 2`), not a real/complex linear identity.  In
particular a real/complex Fourier criterion (e.g. `Re(A(ζ) conj(V(ζ))) = 0`)
is not equivalent to the problem.

### Determinants (exact, small `m`)

`M` is not square.  The natural square matrices are the `D×D` core
`C_D = L[1..D,1..D]` and the `(D+1)`-square `L` (always singular, row 0=0).
We computed `det_{F_2} C_D`:

```
m   D   h=deg gcd(A,A*)   det C_D
 8   8      2               0
 9  10      1               1
10  13      2               0
11  14      3               0
12  17      2               0
13  19      2               0
14  20      0               1
15  22      4               0
16  25      0               1
17  28      1               1
18  29      2               0
19  32      4               0
20  34      4               0
21  35      1               1
22  38      0               1
23  40      1               1
```

(`probe_minors.out`.)  Empirically `det C_D = 1` iff `h ≤ 1`
(equivalently `nullity(L[1..D]) = floor(h/2)`).  The other natural submatrix,
with rows **and** columns in `S`, has determinant 0 for all tested
`m=8..23`; `L[S,S]` is not the right object.

For orientation, the **generic** symbolic determinant over
`F_2[a_0,...,a_D] `(`symbolic_det.py`, `symbolic_det.out`) is

```
D=2 : a0*a2 + a0^2
D=3 : a0*a3^2 + a0*a1*a3 + a0^2*a2 + a0^3
D=4 : 10 monomials;  D=5 : 26 monomials (see symbolic_det.out)
```

It is a complicated polynomial in the coefficients; it is not a product
formula in terms of roots, and specialising at the prime-set coefficients
gives exactly the 0/1 values above.

## 2. The polynomial identity and the full operator `L`

Let `A*(x) = x^D A(x^{-1})`, `V*(x) = x^D V(x^{-1})`.  Since `deg V ≤ D`,

```
F_v(x) := A(x) V(x^{-1}) + A(x^{-1}) V(x)
       = x^{-D} ( A(x) V*(x) + A*(x) V(x) ).
```

`[x^k] F_v = Σ_{p∈S} v_p (a_{p-k}+a_{p+k}) = (Mv)_k` for `k≥1`; the
coefficient at `k=0` is `2Σ_p v_p a_p = 0`, and `F_v` is symmetric under
`x↦x^{-1}`, so

```
Mv = 0  <=>  F_v = 0  <=>  A V* = A* V   (in F_2[x]).
```

### Theorem (unrestricted kernel)

Let `H = gcd(A,A*)`, `h = deg H`, `A_0 = A/H`.  Then

```
ker L = { V ∈ F_2[x], deg V ≤ D : A V* = A* V }
      = { A_0 G : G = G*, deg G ≤ h },
dim_{F_2} ker L = floor(h/2) + 1.
```

Proof sketch.  `H*=H` (H is monic with constant term 1, same degree as
`H*`), `A=A_0H`, `A*=A_0*H`, `gcd(A_0,A_0*)=1`.  Cancelling `H` gives
`A_0 V* = A_0* V`.  Coprimality gives `A_0 | V`, say `V=A_0 G`.  Then
`V*=A_0* G*` (with `G* = x^h G(x^{-1})`), so `G*=G` and `deg G≤h`; conversely
every such `G` works.  The space of symmetric `G` of degree at most `h` has
basis `{x^i+x^{h-i} : i<h/2}` plus `x^{h/2}` if `h` is even, hence dimension
`floor(h/2)+1`.  This is the `Ar20Kernel` parameterization in operator form.

Numerically `nullity(L) = floor(h/2)+1` for all `m=8..30`
(`probe_fullL.out`), and also for random `A` (`probe_identity.py`).
Consequently

```
ker M = { V ∈ ker L : supp V ⊆ S }
      = A_0 · { G ∈ Sym_h : supp(A_0 G) ⊆ S },
```

which is exactly the known residual support-exclusion problem.  **All of the
AR20 difficulty is in the coordinate support condition `supp V ⊆ S`; it is
not visible in the spectral operator `L`.**

Note the two tempting wrong "spectral" statements:

* `nullity(L) = floor(h/2)+1` is **not** `nullity(M)`; for `m=10`, `h=2`
  gives 2 while `nullity(M)=1` (and `m=11,15,...` also fail).
* `deg gcd(A,x^n-1)` is irrelevant to `L`: for `m=10` literal degree 2 vs
  `h=2` happens to match, but for `m=15` literal degree 8 vs `h=4`, for
  `m=12` literal degree 0 vs `h=2`.

## 3. Exact Fourier criterion (correct, but equivalent)

Let `N` be **odd**, `N>2D`, and let `ζ` be a primitive `N`-th root of unity
(in some finite extension of `F_2`).  Then `x^N-1` is squarefree, and `F_v`
has Laurent support in `[-D,D]` of span `2D<N`.  Hence

```
Mv = 0  <=>  A(ζ^j) V(ζ^{-j}) + A(ζ^{-j}) V(ζ^j) = 0   for all j ∈ Z/N.   (F)
```

This is an exact `F_2`-Fourier criterion.  With the convention that a ratio
is only formed when the denominator is nonzero, it says:

* if `A(ζ^j), A(ζ^{-j}) ≠ 0`: the ratio `W(ζ^j) = V(ζ^j)/A(ζ^j)` satisfies
  `W(ζ^j) = W(ζ^{-j})` (inversion-symmetric on that pair);
* if exactly one of `A(ζ^j), A(ζ^{-j})` is zero: `V` vanishes at the zero
  point of `A` (`V(ζ^j)=0` when `A(ζ^j)=0≠A(ζ^{-j})`);
* if both are zero: no equation.

It is a rewriting of `F_v=0`, not a new handle: `F_v` has degree `<N` and
the criterion just says it vanishes at all `N`-th roots.

### The cyclic relaxation `W_N`, its coset formula, and `N=2D+1`

For odd `N` define the cyclic relaxation

```
W_N = { V ∈ F_2[x]/(x^N-1) : A(x)V(x^{-1}) + A(x^{-1})V(x) ≡ 0 (mod x^N-1) }
```

and let `P_D` = polynomials of degree ≤ D.  Then

```
ker M = W_N ∩ P_D ∩ F_2^S          (for every odd N>2D),
```

and for `N=2D+1` the two degree constraints meet exactly the polynomial
identity:

```
W_{2D+1} ∩ P_D = ker L.                                        (†)
```

Proof of (†): for `V∈P_D`, in `R_N` we have
`V(x^{-1}) ≡ x^{-D}V*(x) ≡ x^{D+1}V*(x)` (since `N=2D+1`) and similarly for
`A`.  Hence the congruence is equivalent to
`x^{D+1}(A V* + A* V) ≡ 0 (mod x^N-1)`; the bracket has degree ≤2D<N, so
it is zero as a polynomial.

`dim W_N` is given exactly by the **2-cyclotomic cosets and inverse pairs**.
Partition `Z/N` into cosets `C` of the map `j↦2j mod N`; let `K_C` be the
component `F_2[x]/(f_C)` and `a_C = A(ζ^j)` for `j∈C`.  Then

```
dim W_N = Σ_{C ≠ -C}  |C|·(1 + 1[a_C=0 and a_{-C}=0])
        + Σ_{C = -C, C≠{0}} |C|·( 1/2 + (1/2)·1[a_C=0] )
        + 1                               (the coset C={0} contributes 1).
```

Equivalently, an inverse pair `{C,-C}` with `C≠-C` contributes `|C|` if
`(a_C,a_{-C})≠(0,0)` and `2|C|` if both are zero; a self-reciprocal coset
`C=-C` with `|C|>1` contributes `|C|/2` if `a_C≠0` and `|C|` if `a_C=0`;
`C={0}` always contributes 1.  The formula follows by evaluating (F) in
each field component `K_C`: non-self pairs give one linear identification
(one free `K_C`), a self-reciprocal component gives a fixed field of the
involution (dimension `|C|/2`) when `a_C≠0`, and if `a_C=0` (then also
`a_{-C}=0`) the component is free (`|C|`).  It was verified against direct
`F_2` linear algebra for `N=7,9,11,13,15,21,25,27,33,35` and random `A`
(`cyc_analyze.py`, `cyc_analyze.out`).

In particular `dim W_N ≥ (N+1)/2`.  For `N=2D+1` this is `D+1`, whereas
`nullity(M) ≤ floor(h/2)+1`; for `m=9`, `dim W_{21}=11` but
`nullity(M)=1`.  The relaxation is far too big; `W_N ∩ P_D = ker L` is the
small subspace, and imposing `supp V ⊆ S` is a coordinate condition that no
coset formula sees.

### Numerical table (actual `m`)

```
 m  n  D   h | nullM | fl(h/2)+1 | degG_n | degG_2D+1 | dimCyc_2D+1 | zeroCosets_2D+1
 8  7  8   2 |     2 |         2 |      3 |         0 |           9 |                0
 9  8 10   1 |     1 |         1 |      1 |         1 |          11 |                1
10  9 13   2 |     1 |         2 |      2 |         2 |          15 |                1
11 10 14   3 |     1 |         2 |      2 |         1 |          15 |                1
12 11 17   2 |     1 |         2 |      0 |         0 |          18 |                0
13 12 19   2 |     1 |         2 |      2 |         1 |          20 |                1
14 13 20   0 |     1 |         1 |      0 |         0 |          21 |                0
15 14 22   4 |     1 |         3 |      8 |         1 |          23 |                1
16 15 25   0 |     1 |         1 |      0 |         0 |          26 |                0
17 16 28   1 |     1 |         1 |      1 |         1 |          29 |                1
18 17 29   2 |     1 |         2 |      0 |         0 |          30 |                0
19 18 32   4 |     1 |         3 |      2 |         1 |          33 |                1
20 19 34   4 |     1 |         3 |      0 |         0 |          35 |                0
```

Columns: `degG_n = deg gcd(A, x^{m-1}-1)`;
`degG_2D+1 = deg gcd(A, x^{2D+1}-1)`; `dimCyc_2D+1 = dim W_{2D+1}` from the
coset formula; `zeroCosets_2D+1` = number of 2-cyclotomic cosets mod `2D+1`
on which `A` vanishes.  Source: `make_table.py`, `make_table.out`.

## 4. Candidate criteria that are FALSE (explicit counterexamples)

| # | candidate | counterexample (all exact) |
|---|---|---|
| C1 | `nullity(M) = deg gcd(A, x^{n}-1)` (`n=m-1`), the literal circulant idea | `m=10`: LHS 1, RHS 2 (`gcd = X^2+X+1`); `m=11`: LHS 1, RHS 2 (`gcd = X^2+1`); `m=12`: LHS 1, RHS 0 (`gcd=1`); `m=15`: LHS 1, RHS 8; `m=8`: LHS 2, RHS 3 |
| C2 | `nullity(M) = floor(deg gcd(A,A*)/2)+1` (the `L` formula) | `m=10`: LHS 1, RHS 2; `m=11`: 1 vs 2; `m=15`: 1 vs 3 (passes `m=8`: 2 vs 2) |
| C3 | `nullity(M) = deg gcd(A, x^{2D+1}-1)` | `m=10`: 1 vs 2; `m=12`: 1 vs 0; `m=8`: 2 vs 0 |
| C4 | `nullity(M) = dim W_{2D+1}` (cyclotomic coset relaxation) | `m=9`: 1 vs 11; `m=10`: 1 vs 15; `m=8`: 2 vs 9 |
| C5 | `nullity(M) =` number of self-reciprocal zero cosets mod `2D+1` | `m=12`: 1 vs 0; `m=8`: 2 vs 0 (it equals 1 for `m=9,10,11`, then fails) |
| C6 | any counting-only criterion from the `F_{2^t}^*` pair system | `m=8` and `m=10` have the same `t=5,N=31`, 15 pairs, 0 zeros of `A` in `F_{32}^*`, but nullity 2 vs 1 |
| C7 | `nullity(M)` determined by `(D, gcd(A,A*))` | `D=7`, same `H=X^2+X+1`: `A_1=X^7+X^2+1` (support `{0,2,7}`, nullity 1) vs `A_2=X^7+X^6+X^4+X^3+X^2+X+1` (support `{0,1,2,3,4,6,7}`, nullity 2) |

The literal circulant gcd values for `m=9,10,11` are
`X+1`, `X^2+X+1`, `X^2+1`; the true nullities are `1,1,1`, so the literal
`gcd(A,X^{m-1}-1)` criterion fails exactly as reported.

A scan for a "magic `N`" (`scan_N_gcd.py`): for odd `N` in `[2D+1,4D+1]`,
`deg gcd(A,x^N-1)=nullity(M)` has **no** solution at all for
`m=10,12,14,16,18,20`; for odd `m≥9` many `N` work (e.g. `m=9`: all odd
`N≥21`; `m=11`: all odd `N≥29`).  So no uniform `N=N(D)` of that type
exists on the tested range either.

## 5. Stronger no-go: roots-of-unity data cannot determine `nullity(M)`

The spectral data "which roots of unity are roots of `A`" is exactly
`gcd(A, x^n-1)` for all odd `n` with `ord_n(2)≤D` (a degree-`D` polynomial
over `F_2` can only have roots of unity of these orders).  This data does
**not** determine `nullity(M)`.

Example (`D=8`, `search_same_rootsunity_all_diffnull.out`):

```
A_1 = X^8+X^6+X^2+1,              support {0,2,6,8},  nullity 2,
      kernel basis (S-coordinates):  {0,8}, {2,6}
A_2 = X^8+X^7+X^5+X^3+X+1,        support {0,1,3,5,7,8}, nullity 3,
      kernel basis: {0,8}, {1,7}, {3,5}.
```

For `D=8` the admissible orders are
`{1,3,5,7,9,15,17,21,31,51,63,85,127,255}`, and
`gcd(A_1,x^n-1)=gcd(A_2,x^n-1)` for every one of them (both are
`X+1` for some `n`, `X^3+1` for others; they have precisely the same roots
of unity `{1} ∪ {primitive cube roots}`).  So **even the complete
root-of-unity zero pattern of `A`** (all `N`, all inverse pairs) does not
determine `nullity(M)`.  The search was exhaustive over all
`2^{D-1}` polynomials of degree `D` with constant term 1 for `D=8..11`
(`search_same_rootsunity_all_diffnull.py`); it also found examples for each
`D`.  The difference is created by the support `S`, i.e. by the coordinate
condition, not by the spectrum of `A`.

## 6. The lead's concrete candidate: `N=2^t-1`, `F_{2^t}^*`

Let `t` be such that `N=2^t-1>2D`.  Every nonzero element of `F_{2^t}` is an
`N`-th root of unity, so (F) becomes

```
A(ζ)V(ζ^{-1}) = A(ζ^{-1})V(ζ)   for all ζ ∈ F_{2^t}^*.                  (F_t)
```

This is **exactly equivalent** to `Mv=0` (degree `<N` vanishing argument).
`ζ=1` is the unique fixed point of inversion in characteristic 2, and the
equation there is `A(1)V(1)+A(1)V(1)=0`, tautological.  The other `(N-1)/2`
elements split into inverse pairs `{a,a^{-1}}`, and (F_t) at `a` and at
`a^{-1}` is the same equation, one `F_{2^t}`-equation per pair.  If
`A(a),A(a^{-1})≠0` this says `W=V/A` is inversion-invariant; if exactly one
is zero it forces `V` to vanish at the zero point of `A`; if both
are zero it is vacuous.

We expanded each `F_{2^t}`-equation into `t` `F_2`-linear equations in the
`n` unknowns `v_p` (`probe_field_pairs.py`).  Result (for the minimal `t`
with `N>2D`):

```
 m   n   D  nullM | t_min  N=2^t-1  #pairs  F2rank  nullity(pairs) | #zeros(A in F*)  #bothzero pairs
 8   7   8     2 |     5       31      15       5             2 |              0                0
 9   8  10     1 |     5       31      15       7             1 |              1                0
10   9  13     1 |     5       31      15       8             1 |              0                0
11  10  14     1 |     5       31      15       9             1 |              1                0
12  11  17     1 |     6       63      31      10             1 |              2                1
13  12  19     1 |     6       63      31      11             1 |              1                0
14  13  20     1 |     6       63      31      12             1 |              0                0
15  14  22     1 |     6       63      31      13             1 |              4                0
16  15  25     1 |     6       63      31      14             1 |              6                0
17  16  28     1 |     6       63      31      15             1 |              1                0
18  17  29     1 |     6       63      31      16             1 |              2                1
19  18  32     1 |     7      127      63      17             1 |              1                0
20  19  34     1 |     7      127      63      18             1 |              0                0
21  20  35     1 |     7      127      63      19             1 |              1                0
22  21  38     1 |     7      127      63      20             1 |              0                0
```

(The `F2rank` is computed on the `n` columns `p∈S`, after scalarising; the
`nullity(pairs)` agrees with `nullity(M)`.)  The result is independent of `t`:
for `m=8..14` we also tested `t=t_min+1,t_min+2`; ranks stay
`5,7,8,9,10,11,12` (`probe_field_pairs.py` extension, reproduced in
`probe_field_pairs_tt.out`).  So (F_t) is a correct equivalent criterion.

**But the pair count cannot prove the rank.**  Over the full space
`V∈F_2^N` the scalarised pair equations have `F_2`-rank `(N-1)/2` (checked
for `N=31`, `m=8,9,10`: rank 15, solution dimension 16 = `(N+1)/2`, when
there are no two-zero pairs), because the `t` equations per pair are
Frobenius conjugates and only one `F_2`-independent direction is gained per
pair.  Restricting to the `n`-dimensional coordinate subspace `F_2^S` is
what drops the dimension to 1.  The naive dimension bound is empty:
`dim(W_N ∩ F_2^S) ≥ dim W_N − (N−n) = 16−23 < 0` for `m=9, t=5`.

Concretely, `m=8` and `m=10` both have `t=5, N=31`, `15` pairs, **zero**
zeros of `A` in `F_{32}^*`, the same full-space rank 15, but restricted
ranks `5` and `8` and nullities `2` and `1`.  Thus no argument that only
counts the pairs, or uses the `A(a)≠0` case structure, the number of zeros,
or `t,N`, can work: the `m=8` boundary is already a counterexample to every
such "structural" statement.  Anything that excludes `m=8` has to use the
specific arithmetic of the prime set `S`, which is the original problem.

## 7. Bottom line and archive

1. The correct spectral operator statement is
   `nullity(L) = floor(deg gcd(A,A*)/2)+1`, with kernel `A_0 · Sym_h`.
   The correct Fourier statement is (F) (equivalently (F_t)); the correct
   cyclotomic-coset statement is the formula for `dim W_N`.  None of these
   sees the coordinate support condition `supp V⊆S`.
2. For `M` (the matrix the AR20 condition actually needs),
   `nullity(M) = dim(ker L ∩ F_2^S)`, and **no** criterion determined by the
   zero/nonzero pattern of the Fourier values (equivalently by
   `gcd(A,x^n-1)` for all `n`, cyclotomic cosets, inverse pairs), or by
   `(D, gcd(A,A*))`, can give it: explicit same-degree,
   same-full-root-of-unity-spectrum pairs with different nullity exist
   (Section 5); same `(D,H)` too (C7).
3. The literal circulant mismatch is confirmed: `deg gcd(A,x^{m-1}-1)` is
   1,2,2 for `m=9,10,11` whereas nullity is 1,1,1.
4. Therefore direction ① is **archived as dead**.  Any further progress must
   attack the support-exclusion/arithmetic statement
   `supp(A_0 G)⊆S ⇒ G∈{0,H}` (the `Ar20Kernel` residual), not the spectrum.

### Files

```
SPECTRAL_REPORT.md                 this report
gf2.py                             F2 arithmetic, matrix M, nullspace
print_matrices.py, matrices.out    explicit M for m=8,9,10,11 + kernels
probe_basic.py/.out                h, nullity(M), gcd with x^n-1, W_N, ...
probe_fullL.py/.out                full L: nullity(L)=floor(h/2)+1
probe_rankQ.py/.out                rank over Q is n (mod-2 phenomenon)
probe_minors.py/.out               det C_D table
symbolic_det.py/.out               generic symbolic det of C_D, D=2..5
cyc_analyze.py/.out                coset-nullity formula + random verification
probe_cosets.py/.out               coset data at N=2D+1
make_table.py/.out                 main table above
probe_identity.py/.out             random verification of the L / W_N identities
probe_field_pairs.py/.out, probe_field_pairs_tt.py/.out   F_{2^t}^* candidate
probe_fullspace_rank.py/.out       F2 rank of scalarised pair system on full F2^N
scan_N_gcd.py/.out                 scan for a magic N
search_sameH_sameD.py/.out         same D, same H, different nullity (C7)
search_same_rootsunity_all_diffnull.py/.out
                                   same full root-of-unity spectrum, different nullity
```

No platform/Lean state was changed.  All numbers are reproducible with
`C:\Program Files\python\python.exe <script>` from this directory.
