# Direction ④ one-shot gate: Combinatorial Nullstellensatz / Alon–Füredi on the distance rows

Date: 2026-12-19.  Work directory:
`F:\GoldBach\markel-lean\ar20_work\dir14`.

## 0. Verdict

**Archived dead as a proof direction.**  For a linear hyperplane arrangement
over `F_2`, the linear-polynomial form of Combinatorial Nullstellensatz /
Alon–Füredi is exactly linear algebra.  Applied to `d_k` it yields only the
sharp cover bound `m >= codim K`, not an upper bound for `dim K`.  For the
natural family `k=1..D`, this is `dim K >= n-D <= 1`; the last inequality
uses only `D >= n-1`, and the resulting lower bound is already implied by
the forced vector `1_S in K`.  It can never prove the required `dim K = 1`.
The exact small tests below confirm this, including cases where the bound is
sharp.

There is one quantifier correction.  For every nonempty `S`,
`1_S` is nonzero and is orthogonal to every `d_k`.  Thus
`forall v in F_2^S \ {0}, exists k, <v,d_k> = 1` is **false** at
`v = 1_S`.  The correct constructive statement excludes both `0` and `1_S`
(equivalently, `K = span{1_S}`).

## 1. Setup

Let `S subset N` be finite, `n = |S|`, `D = max S`, and work over `F_2`.
For `k >= 1` define the distance row `d_k in F_2^S` by

```
d_k(p) = 1[p+k in S] + 1[k <= p and p-k in S]   (mod 2),   p in S.
```

Let `ell_k(v) = <v,d_k> = sum_p v_p d_k(p)`, let

```
K = {v in F_2^S : ell_k(v) = 0 for every k >= 1}
  = (span{d_k : k >= 1})^perp,
```

and put `r = dim(span{d_k})`.  Then rank-nullity gives

```
dim K = n - r.
```

The cut-parity condition says exactly `v in K`; hence AR20 rigidity is
`K = {0,1_S} = span{1_S}`, or equivalently `dim K = 1`, or `r = n-1`.

For every `k > 0`, summing `d_k` over `p in S` counts each unordered pair
`{p,q} subset S` with `|p-q|=k` twice.  Thus

```
sum_p d_k(p) = 0,   i.e.   <1_S,d_k> = 0.
```

Consequently `1_S in K`, `dim K >= 1`, and `r <= n-1`.

## 2. What the linear CN / Alon–Füredi bound says

Consider any `m` linear forms `ell_i` on `V = F_2^n`, and let
`K = intersection_i ker ell_i` with codimension `r`.  The sets
`{v : ell_i(v)=1}` cover `V \ K`.

### Cover bound (the linear specialization)

If `m` such complements cover `V \ K`, then `m >= r`.

One proof is the Nullstellensatz product.  Choose a complement `C` of `K`
(`dim C = r`).  The restrictions of the forms to `C` give

```
P(y) = product_{i=1}^m (1 + ell_i(y)).
```

This is `1` at `y=0` and `0` at every nonzero `y in C`; hence it is the
indicator of the origin in `F_2^r`.  Its reduced multilinear polynomial has
degree `r` (in coordinates it is `product_{j=1}^r (1+y_j)`).  The product
above has degree at most `m`, and reduction modulo `y_j^2-y_j` cannot raise
degree.  Therefore `m >= r`.  This is the `q=2` linear-form specialization
of Alon–Füredi/Jamison; Chevalley–Warning only gives the same threshold
`m<n => dim K >=1`.

### The bound is exact and only sees codimension

Conversely, a basis of the row space consists of `r` forms.  Their map
`v |-> (ell_1(v),...,ell_r(v))` is onto `F_2^r` with kernel `K`, and every
nonzero image has at least one coordinate equal to `1`.  Thus `r` of the
complements already cover `V \ K`.  So the minimum possible number is
exactly `r`.

Equivalently, the reduced Boolean polynomial

```
product_{i=1}^m (1 + ell_i)
```

is always the indicator of `K`; its degree is `r`, irrespective of how many
redundant forms were used.  CN/Alon–Füredi couples `r` with `m` only through
the **lower** bound `r <= m`, or `dim K >= n-m`.  It gives no lower bound
for `r` and no upper bound for `dim K`.  Repeated or dependent rows
collapse in the Boolean reduction.  Deriving `r=n-1` from this
would require knowing already that no smaller subcover exists, which is the
rank statement itself.

## 3. Plugging in the distance rows

Let `t` be the number of distinct nonzero rows among `d_1,...,d_D`; then
`r <= t <= D`.  The sharp bound above gives

```
dim K >= n - t >= n - D.
```

Every `n`-element subset of `{0,1,...}` has `D >= n-1`.  Therefore
`n-D <= 1`, and `n-t <= n-D`.  Since `1_S in K` already supplies
`dim K >= 1`, the first bound adds nothing beyond the forced vector; when
`D >= n` its right side is nonpositive.  For the actual initial
prime-exponent segments, the computation below has `D >= n` and `t >= n`
for every `m >= 6`.

In particular, assuming the desired contradiction `dim K = s >= 2` would
give `r = n-s <= n-2`, and `D >= n-1 >= r` is perfectly consistent with the
cover bound.  There is no contradiction to extract.  The same obstruction
applies to any subfamily: a family of fewer than `r` forms cannot cover, but
finding such a subfamily would already be a rank computation.

## 4. Exact small tests

Script and full output: `cn_linear_probe.py`, `cn_linear_probe.out` in the
work directory.  All ranks are exact Gaussian elimination over `F_2`.

### Initial shifted-prime segments

Selected rows (`nullity` is `dim K`, `t` is the number of distinct nonzero
rows; the full `m=6..30` output is in the file):

| m | n | D | rank | nullity | t | n-D |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 7 | 8 | 5 | 2 | 7 | -1 |
| 9 | 8 | 10 | 7 | 1 | 10 | -2 |
| 10 | 9 | 13 | 8 | 1 | 13 | -4 |
| 11 | 10 | 14 | 9 | 1 | 14 | -4 |
| 12 | 11 | 17 | 10 | 1 | 17 | -6 |
| 20 | 19 | 34 | 18 | 1 | 34 | -15 |
| 30 | 29 | 55 | 28 | 1 | 55 | -26 |

The known exceptional `m=8` has nullity `2`; all `m=9..30` have
nullity `1`.  For all `m=6..30`, `D >= n` and `t >= n`, so both CN lower
bounds `n-D`, `n-t` are at most zero and are weaker than the trivial
`1_S in K`.

### Intervals: the only case `D=n-1`

For `S={0,...,n-1}`, `D=n-1`; the distinct-row cover bound is sharp and
equals the true nullity:

| n | D | rank | nullity | t | n-t |
|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 1 | 2 | 1 | 2 |
| 4 | 3 | 2 | 2 | 2 | 2 |
| 5 | 4 | 2 | 3 | 3 | 3 |
| 6 | 5 | 3 | 3 | 3 | 3 |
| 7 | 6 | 3 | 4 | 4 | 4 |
| 8 | 7 | 4 | 4 | 4 | 4 |
| 9 | 8 | 4 | 5 | 5 | 5 |
| 10 | 9 | 5 | 5 | 5 | 5 |

Thus the polynomial/cover bound can be perfectly tight, but it is still
only a lower bound on nullity; it does not certify rigidity.

### Exhaustive small supports

Over all `512` sets `S subset {0,...,9}` containing `0`:

```
n      1  2   3   4    5    6    7   8  9 10
count  1  9  36  84  126  126   84  36  9  1
min K  1  1   1   1    1    1    1   1  1  5
max K  1  1   2   2    3    3    4   4  5  5
#K=1   1  9  32  68  120  112   68  26  6  0
```

Nullity `1` occurs frequently but is far from forced by the additive
ambient problem.  For example the interval `S={0,...,9}` has `31` nonzero
common-kernel vectors; in particular the originally written all-nonzero
statement fails on its all-ones vector.

## 5. Machine-checked equivalence

`Ar20LinearCoverNoGo.lean` (Lean 4.36.0, Mathlib; compile log
`ar20linearcover_compile.out`, exit 0, no `sorry`/`admit`/`axiom`) defines
`distanceRow`, `distancePairing`, `distanceKernel`, `onesVec`, and proves:

* `sum_distanceRow_eq_zero`: every positive-distance row has even weight;
* `onesVec_mem_distanceKernel`: `1_S` is always in the common kernel;
* `onesVec_ne_zero` (for nonempty `S`);
* `linearWitnessStatement_iff_kernel_eq_span`:
  `(forall v != 0,1_S, exists k>0, <v,d_k>=1)`
  iff `K = span{1_S}`;
* `linearWitnessStatement_iff_finrank_kernel_eq_one`:
  the same corrected constructive statement iff `dim K = 1` (for nonempty
  `S`).

This is an equivalence/interface formalization only.  It records no claim
that the prime-specific `dim K = 1` is true; its truth is the open AR20
content.  No platform state was changed and no new prime-specific bound was
obtained.

## 6. Archive conclusion

Direction ④ is **dead**.  CN/Alon–Füredi over `F_2` on these linear forms
reduces to ordinary linear algebra; its only nontrivial output is the sharp
codimension inequality, which is vacuous or merely the forced all-ones
vector here and cannot improve the rank statement.

Scope: this is a no-go for the linear CN/Alon–Füredi arrangement bound and
for the Boolean product of the forms.  A different, genuinely nonlinear
polynomial encoding using the arithmetic of the prime set is not ruled out,
but it would be a new arithmetic direction rather than a consequence of CN
for this linear arrangement; none was found here.
