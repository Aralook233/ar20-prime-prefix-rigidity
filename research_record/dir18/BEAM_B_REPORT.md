# Beam B report: sparse support × divisibility for `F_w` — no-go

Date: 2026-12-19. Work dir: `F:\GoldBach\markel-lean\ar20_work\dir18`.
Inputs: dir18 `REPORT.md`; dir19 `REPORT.md`; dir13 factor-order report;
dir17 spectrum report; lead message.

## 0. Verdict

**No proof was obtained, and the proposed pure "sparse support × divisibility"
route is not merely unproved but refuted in a strong sense.**  We give:

1. the exact algebraic reformulation (`H=L(V)`, `W_S(t)` the allowed sparse
   space, `P` = `L(U_S) ∩ W_S(t) = {0}`);
2. the required S44 falsification explicit in this language (g=x+1, H weight
   12, `T_w={17,18,20,21,47,53}`);
3. **stronger actual-prefix no-gos**, not just S44:
   * for actual `m=32` (`g=1`) the full operator `L` is an isomorphism onto all
     symmetric center-zero polynomials; the allowed sparse space has dimension
     28, and every nonzero allowed H is `L(V)` for some V of degree ≤D.  An
     explicit **weight-2** allowed H (`x^61+x^67`) is `L(V)` with V having 13
     coefficients outside S.  So no property of H alone (sparsity, divisibility,
     even being in the image of L) can prove `P_32`; the constraint
     `supp(V)⊆S` is the entire content;
   * for actual `m=35`, `g=(x+1)^2` (the universal factor of every symmetric
     center-zero H), and **all 33** weight-2 basis elements
     `x^{D-k}+x^{D+k}`, `k∈E`, are admissible and divisible by g.  Also
     weight-2 admissible g-divisible examples exist at m=30,34,50,60
     (11,3,12,7 of them);
   * for every actual `m=30..200`, the dimension of the g-divisible allowed
     sparse space is at least `|E|-deg g ≥ 20`, so it is never `{0}`.
4. A clean counterexample to any "sparsity ⇒ low linear complexity / low
   factor degree" idea: the S44 H has weight 12 and (after the shift x^45) has
   irreducible factors of degrees 1,2,8,8,25,25,34 (S44 is not an actual
   prefix, but it is the required falsification; and the actual-prefix
   weight-2 examples above already kill any purely sparsity/divisibility
   contradiction).

The only true statement left is `L(U_S)∩W_S(t)={0}`, which is literally `P`.

---

## 1. Exact linear algebra

Let `S⊂[0,D]`, `0,D∈S`, `A=∑_{p∈S}x^p`, `D=deg A`,
`A^*=x^D A(x^{-1})`, `g=gcd(A,A^*)`.
For `w:S→F2` let `V=∑w_p x^p∈U_S`, `U_S:={V:supp(V)⊆S}`, `dim U_S=n`.
Define the linear map (`rev_D(B)=x^D B(x^{-1})`)

```
L(V) := A·rev_D(V) + A^*·V  ∈ F2[x],   deg L(V) ≤ 2D.
```

Then `L(V)=H:=x^D F_w`, `H` is symmetric of degree 2D (`x^{2D}H(1/x)=H`),
`[x^D]H=0`, and `g | H` (both `A` and `A^*` are multiples of g).

For `t>D` put `E=E(S,t)={t-q:q∈S,1≤t-q≤D}` and

```
W := W_S(t) := span_F2 { x^{D-k}+x^{D+k} : k∈E }.
```

Then

```
P(S,t)  ⇔  L(U_S) ∩ W = {0}
          (⇔ no V∈U_S with L(V)∈W\{0}).
```

The forward direction: if `V∈U_S`, `V∉F2 A` (i.e. w nonconstant), and
`L(V)∈W`, then `supp(H)⊆{D±k:k∈E}` so `supp(F_w)⊆{±k:k∈E}`, hence
`P(S,t)` fails.  Conversely a P-failure gives such V.  Note `L(A)=0` because
`A A^*+A^* A=0`; this is the constant `w` kernel direction.  Also `dim W=|E|`
(the two exponents `D-k,D+k` are distinct for `k≥1` and lie in `[0,2D]`).

### 1.1 The `g=1` case is an isomorphism

If `g=1`, then `L` is injective on `F2[x]_{≤D}` up to `span{A}`:
`L(V)=0 ⇒ A·rev_D(V)=A^*·V ⇒ A|V` (as gcd(A,A*)=1, `A*|rev(V)` and
deg V≤D), so `V=cA`.  Hence `dim im L = D`.  The target space
`{H:deg H≤2D, H symmetric, [x^D]H=0}` also has dimension `D`.  Therefore

```
g=1 ⇒ im L = {all symmetric center-zero H of degree≤2D}.
```

In this case divisibility by g imposes **no condition at all**, and every
H∈W has a unique (mod constant) preimage V of degree≤D.

### 1.2 S44 falsification in this language (dir19)

```
S44 = [0,1,2,4,5,7,8,13,14,17,19,20,22,25,28,29,32,34,35,38,40,47,49,50,52,53,
       55,62,64,67,68,73,74,77,80,82,83,85,88,89,94,95,97,98]
D=98, n=44, t=115, h=17, w=1_{49,50,52,53}.
```

`g = x+1` (deg 1), `H=x^D F_w` has weight **12** and

```
supp(H) = {45,51,77,78,80,81,115,116,118,119,145,151}
        = {D±17,D±18,D±20,D±21,D±47,D±53}
T_w = {17,18,20,21,47,53} ⊂ E(S44,115).
```

So this is a nonzero H in `W_S44(115)` (weight 12) with `g|H`, and it is
literally `L(V)` for `V=∑_{p∈{49,50,52,53}}x^p` supported on S44.  Any B-lemma
that concludes H=0 from "H symmetric center-zero, supp(H)⊆{D±k:k∈E},
g|H" is therefore **false**, and it must include either actual-initial-prefix
input or the constraint `supp(V)⊆S`.

`H` is also sparse with high factor degrees: after factoring out `x^45` the
nonzero polynomial has weight 12 and factors as
`(x+1)^4 · (x^2+x+1) ·` two irreducibles of degree 8, two of degree 25 and one
of degree 34 (total degree 106).  Hence support weight 12 does not force small
factor degree or low linear complexity.

---

## 2. Stronger no-gos valid for the actual prefixes themselves

The S44 example could be dismissed as non-actual.  The following tests use
only actual `S_m`.

### 2.1 Actual m=32: g=1, weight-2 allowed H, preimage violates support S

`S_32` has `D=64, n=31`, actual `h=3`, `t=67`, and `g=1`.  `|E|=28`.
By §1.1, `L` is onto the 64-dimensional symmetric center-zero space.  The
allowed space `W` has dimension 28, so every nonzero H∈W is `L(V)` for some V
of degree≤64.

Explicit: take the smallest allowed difference `k=3∈E`, so
`H=x^{61}+x^{67}` (weight 2, symmetric center-zero, admissible by construction,
g|H trivially).  Solving `L(V)=H` gives V with 27 coefficients: 14 inside S
and **13 outside S**:

```
outside support = {6,12,16,26,27,36,39,41,42,48,58,60,63}.
```

Thus even a weight-2 allowed H (the sparsest possible nonzero symmetric
center-zero object) with g|H has a preimage not supported on S.  The failure of
`P_32` is avoided only because the unique preimage violates the support-S
condition.  **No criterion using only H (sparsity, factor spectrum, g|H,
membership in im L) can distinguish this from a P-witness.**  The condition
`supp(V)⊆S` must be used explicitly.

### 2.2 Actual m=35 and weight-2 g-divisible examples

At `m=35`: `D=73, |E|=33`, `g=(x+1)^2=x^2+1` (deg 2).  Every symmetric
center-zero H over F2 is divisible by `(x+1)^2` (each pair
`x^{D-k}+x^{D+k}=x^{D-k}(1+x^{2k})` is `x^{D-k}(1+x^k)^2`), so `g|H` is
automatic here.  Consequently all 33 weight-2 basis elements
`x^{D-k}+x^{D+k}`, `k∈E`, are admissible and divisible by g.  Explicit
`beamB_02_space.py` found an admissible g-divisible H of weight 10 at m=35
(not in im L); `beamB_03_inverse.py` found an admissible H in im L of weight 36
whose preimage V has 22 coefficients outside S.

More counts of weight-2 admissible g-divisible basis elements:

```
m=30: 11 of |E|=24   (deg g=4)
m=34:  3 of |E|=29   (deg g=6)
m=35: 33 of |E|=33   (deg g=2)
m=50: 12 of |E|=47   (deg g=4)
m=60:  7 of |E|=58   (deg g=8)
```

So sparsity + g-divisibility has many solutions at actual prefixes with
nontrivial g, not only at m=32.

### 2.3 Every actual m=30..200 has a nonzero g-divisible admissible H

The allowed basis vectors are `H_k=x^{D-k}+x^{D+k}`, `k∈E`.  Divisible ones are
the kernel of the linear map `c∈F2^E ↦ ∑ c_k H_k mod g`, whose rank is at most
`deg g`.  Therefore

```
dim { H∈W : g|H } = |E| - rank ≥ |E| - deg g.
```

Computed for actual `m=30..200` (`beamB_04_nogo.py`):
`min_{30≤m≤200} (|E|-deg g) = 20` (attained at m=30); in particular it is
always >0.  So the implication "g|H and allowed support ⇒ H=0" is false for
every actual prefix in this range.  Also `g=1` occurs for 37 of the 171 actual
prefixes `m∈[30,200]`:

```
32,36,38,40,44,52,58,66,68,76,80,84,88,94,102,104,108,114,118,120,122,124,
128,130,142,150,154,158,164,166,168,172,176,190,194,196,198.
```

At all these g is trivial, so factor-spectrum-of-g arguments have no input at
all.  (m=32 is one of them.)

---

## 3. What about "sparse ⇒ linear complexity" / Massey / Euclid-degree?

* The S44 H (weight 12) has a degree-34 irreducible factor and degree-25
  factors; so any bound "small weight ⇒ small factor degree / low linear
  complexity" is false.  (Even `x^T+1` of weight 2 has all T-th roots when
  T<degree; the lead's warning is exactly right.)
* A `g|H` divisibility argument only sees the common divisor `g`.  At m=32
  `g=1`; at m=35 `g=(x+1)^2` is the universal square; in the 37 `g=1` actual
  prefixes it sees nothing.  For general m the divisibility space has
  dimension at least `|E|-deg g ≥ 20` (actual m 30..200).
* A degree/Euclidean argument on the equation `A·rev(V)+A^*·V=H` with
  `deg V≤D`: when g=1 it just inverts a bijection between the 65-dimensional
  V-space (mod constants, 64) and the 64-dimensional symmetric center-zero
  H-space.  The only remaining condition is `supp(V)⊆S`; the map is a dense
  linear isomorphism, so no degree/sparsity property of H alone can encode it.

## 4. Exact remaining statement / files

The remaining statement is exactly

```
for actual S_m, L(U_{S_m}) ∩ W_{S_m}(D_{m+1}) = {0},
```

i.e. `P_m`.  All experiments confirm it; no new equivalent or sufficient
condition beyond this tautology was found.

Files (all in dir18):
`beamB_01_s44.py/.out` (S44 in H/F language), `beamB_02_space.py/.out`
(dimensions and low-weight g-divisible admissible H),
`beamB_03_inverse.py/.out` (invert admissible H; V outside S at m=35,60),
`beamB_04_nogo.py/.out` (actual g=1 list, dimension lower bound, weight-2
counts), `beamB_05_m32.py/.out` (explicit weight-2 m=32 example).

---

## 5. Core-strengthened follow-up: `S ⊇ S_30` (plus residue-allowed t)

Requested: assume `S⊇S_30` and `S` residue-allowed, and try to prove from
`g|H`, `supp(F_w)⊆E(S,t)` that w is constant.  (`S_30` is the actual m=30
prefix `= [0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,
49,50,52,53,55]`, 29 elements, D=55 = all 11-admissible numbers ≤55.)

### 5.1 The core does not give the divisibility lemma any usable strength

Every actual prefix S_m with m≥30 contains S_30.  All actual-prefix no-gos of
§2 therefore already satisfy the core hypothesis:

* m=32 (`g=1`, `S_32⊇S_30`, 31 elements): the weight-2 admissible H
  `x^61+x^67` is in `im L` and its unique preimage V has 13 coefficients
  outside S (`beamB_05_m32.out`);
* m=35 (`S_35⊇S_30`): all 33 weight-2 basis H are admissible and g-divisible
  (`g=(x+1)^2`), and **17 of them are in im L**; their preimages have
  14–24 coefficients outside S (`beamB_07_weight2_image.out`).  Also m=30
  (all 11), m=34 (all 3), m=50 (all 12), m=60 (all 7) weight-2 admissible
  g-divisible H are in im L, with preimages violating support on S.
* for every actual m=30..200, the g-divisible admissible H-space has
  dimension ≥20 (never zero), and 37 of them have `g=1`, where the factor
  spectrum of g is empty.

Hence the core hypothesis does not make the weak statement
"`g|H` & sparse ⇒ H=0" true: it is false already for `S_30` itself and for
its supersets in the strongest possible form (weight 2, in im L, g|H).  The
core is not visible to the g-divisibility condition: `g` and `W` are the same
objects whether or not `S_30⊆S`.

The missing lemma is precise:

> (ML) For every actual-core (`S⊇S_30`, residue-allowed) S and admissible t,
> the inverse image `L^{-1}(W_S(t))∩U_S` equals `span{A}`.
> Equivalently, the unique (mod constants) preimage of every nonzero H∈W
> with g|H has at least one coefficient outside S.

(ML) is exactly P plus the `g=1` linear algebra of §1.1; no reduction of it
was obtained.  `g|H` gives no bound on `L^{-1}`: at m=32 it is an isomorphism
onto all symmetric center-zero H; at m=35 the symmetric center-zero ambient
space has dimension `D=73`, `im L` has dimension `D+1−2=72` (kernel dimension
2 for `deg g=2`), the g-divisible ambient space has dimension 73, and `W` is a
33-dimensional subspace.  Its intersection with `L(U_S)` is zero only because
of the support condition on V, not because of sparsity.

### 5.2 Core-superset counterexample search (found none)

We tested `P(S,t)` (which is exactly the core-strengthened statement, since
`g|H` is automatic for H=L(V)) on random core supersets:

* `S = S_30 ∪` random subset of allowed numbers in `(55,D]`, random
  `D∈[56,1500]`, densities 0.1..1.0;
* t admissible, including `D+1,D+2,D+3`, the least admissible t above D,
  and random admissible t up to `D+D/2`;
* 5002 (S,t) tests, **0 failures** (`beamB_06_core.py/.out`).

Boundary check: `S=S_30` alone fails P at t=56,57,58 (ranks 26,27,26 vs target
28) but all three t are **not** 11-admissible (`2t+3=115=5·23`, `117=3·39`,
`119=7·17`); at t=59..62 (59,60,61 non-admissible, 62 admissible) P holds.
This is consistent with the need for the residue-admissibility condition on t
and matches dir19 Conjecture C.

No counterexample with `S⊇S_30` and admissible t was found, so (ML) remains
numerically true; only an attempted proof via g-divisibility/sparsity was
refuted as a proof route.
