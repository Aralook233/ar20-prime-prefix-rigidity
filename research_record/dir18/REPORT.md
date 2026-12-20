# AR20 dir18: polynomial support form of P_m, the t-independent invariant V(S), and obstructions

Date: 2026-12-19. Work dir: `F:\GoldBach\markel-lean\ar20_work\dir18`.
Read: `ar20_archive/README.md`, `dir15/REPORT.md`, `dir15/Dir15Block.lean`,
`redteam/REDTEAM_NOTES.md`, plus dir12 §2 and dir16 REPORT (context only).

## 0. Summary (no proof of P_m; a sharper reduction and several obstructions)

* We restate `P(S,t)` exactly as a **syndrome support condition**:
  for `F_w(x)=A(x)V(x^{-1})+A(x^{-1})V(x)` (Laurent over F2),
  `P(S,t)` says `supp(F_w) ⊆ {0} ∪ {±(t-q) : q∈S}`, i.e. `supp_+(F_w) ⊆ t-S`,
  implies `w` is constant. Equivalently, for every nonconstant `w`,
  `T_w := supp_+(F_w)` is **not** contained in the reflected-translate `t-S`.
  Thus `P(S,t)` fails iff some nonzero codeword of the correlation code
  `C_S = { (<w,d_k>)_{k=1..D} : w∈F2^S }` (dimension `n-1` when S is rigid)
  has support inside `t-S`.
* The **t-independent stronger invariant**
  `V(S) := ∀ t>D, P(S,t)` (the "all-t robust spanning" property of dir15)
  is true for **every** actual prefix `S_m` with
  `31 ≤ m ≤ 33` or `35 ≤ m ≤ 191` (exhaustive in `t`), and for random
  `t` in `(D,2D]` at `m = 300,500,800,1000,1500,2000,3000`.
  It fails for `m=30` and `m=34` (only at the non-actual `h=t-D` values
  listed below).  For `t>2D`, `P(S,t)` is literally rigidity of `S`.
  Hence for every checked `m≥35`, `P_m` follows from `V(S_m)` alone:
  **the actual next prime is not needed for these m**, only for the
  verification range.
* We give a **new, sharper non-persistence counterexample**: even adding
  the *actual next prime exponent* to a V-good prime-exponent set can
  destroy V.  Let `E = (0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,
  34,35,38,40,43,47,49,50,52,53,...)` be the shifted-prime exponent list,
  `S = E[:24] ∪ {49,52} = E[:27] \ {50}`.  `V(S)` is true; `S' = S∪{53}`
  has `D=53`, `S' = E[:28]\{50}`, `V(S')` is **false** at `h=1` and `h=2`
  (`t=54,55`): rank 25 < 26.  (53 is the least prime exponent above
  `max S=52`, i.e. the true next one.)  So an induction
  `V(S) ∧ (next point is the least prime exponent) ⇒ V(S∪{next})`
  is false; the hypothesis that S is the **full** initial segment is essential.
* **The Euclidean/gcd route has essentially no content.**  From
  `H := x^D F_w = A·rev(V) + rev(A)·V` one gets `g | H`, where
  `g = gcd(A,rev(A))`, `deg g` is small.  But the space of symmetric
  H supported in `{D}∪{D±k:k∈E}` with H_D=0 and divisible by g has
  dimension `|E| - rank(rems)` which is still huge (e.g. m=100:
  `|E|=96`, `deg g=2`, one linear condition, dimension 95).  Also
  `g=1` occurs for actual prefixes where P fails (m=14, h=2; m=16 etc.).
  So divisibility alone cannot prove P; the constraint that
  `V` is supported on the specific set S (membership in the image of the
  operator V↦A V*+A*V) is indispensable.
* **Naive leading-term triangular certificates fail.**  For
  `k∈[1,D]` let `ℓ(k)=max{p∈S : p-k∈S}`; the leading term of `d_k` is
  at column ℓ(k), so rows with distinct ℓ are independent.  But for
  `B=B(S_m,D_{m+1})` the image `{ℓ(k):k∈B}` has size only
  5,6,6,5,8,7,10,9,13,14 at m=30,34,35,40,50,60,80,100,150,200
  (vs. `n-1 = 28,32,33,38,48,58,78,98,148,198`).  A proof needs full
  Gaussian combinations, not a leading-term injection.
* A small bug in `dir15/gf2.py::nullspace` was found and fixed here
  (the RREF elimination was run in the wrong direction and produced
  non-orthogonal "nullspace" vectors).  All dir15 rank-based results are
  unaffected; any code that calls that nullspace routine should be rechecked.

---

## 1. Polynomial support form (exact, no loss)

Let `S⊂[0,D]`, `0,D∈S`, `A(x)=∑_{p∈S}x^p`, `w:S→F2`, `V(x)=∑_{p∈S}w_p x^p`,
and define over F2 (Laurent)

```
F_w(x) = A(x) V(x^{-1}) + A(x^{-1}) V(x).
```

Then for every `k∈Z`,

```
[x^k] F_w = ∑_{p∈S} w_p ( [p-k∈S] + [p+k∈S] ) = <w,d_k>   (k>0),
[x^0] F_w = 0,      [x^{-k}]F_w = [x^k]F_w.
```

Hence `F_w` is a symmetric Laurent polynomial of degree ≤ D in the sense
`supp(F_w)⊂[-D,D]`, and

```
P(S,t)  ⇔  ( ∀w,  supp(F_w) ⊆ {±(t-q):q∈S}  ⇒  w constant ).
```

For `w` nonconstant, write `T_w = supp(F_w)∩[1,D]>0`. Then
`T_w = {k : <w,d_k>=1}`, `T_w⊆t-S` is exactly `P(S,t)` failure, i.e.
`T_w` is contained in the **excluded** reflection set
`E(S,t)={t-q:q∈S, 1≤t-q≤D}`.  Thus

```
P(S,t) fails ⇔ ∃ nonconstant w with T_w ⊆ E(S,t)
             ⇔ C_S has a nonzero codeword supported in E(S,t),
```

where `C_S = im(φ_S)`, `φ_S(w)_k=<w,d_k>` (`1≤k≤D`) has dimension
`n-1` whenever `S` is rigid (for actual prefixes this is known numerically).

Clearing denominators: with `rev_D(B)=x^D B(x^{-1})` for `deg B≤D`,

```
H := x^D F_w = A·rev_D(V) + rev_D(A)·V,
```

`H` is symmetric of degree ≤2D (`H=x^{2D}H(1/x)`), `[x^D]H=0`,
`supp(H)⊆{D}∪{D±k:k∈E(S,t)}`, and `g | H` with `g=gcd(A,rev_D A)`.

## 2. `V(S)` and exhaustive/random checks

Define `P(S,t)` as in dir15 (`span{d_k:k∈B(S,t)}=E_S`, equivalently
`span d_k = even-weight subspace`), and
`V(S) := ∀ t>D, P(S,t)`.

`V(S)` splits into:
* `h=t-D ∈ [1,D]`: the reflected-translate deletion tests;
* `t>2D`: `E(S,t)=∅`, `B=[1,D]`, so `P(S,t)` is just `rank M_S=n-1`
  (rigidity of S).

### 2.1 Exhaustive scan over h for actual prefixes

For fixed `m`, `S_m` has `D=D_m`, and for every `h=1..D` we formed
`B={k≤D : D+h-k∉S_m}` and computed its rank.  Files `exp2.py/.out`
(m=9..65) and `exp5.py/.out` (m=66..191).

Result:

```
m=30: bad h = {1,2,3}
m=31: none
m=32: none
m=33: none
m=34: bad h = {7}
m=35..191: none   (all h=1..D)
```

(For m=9..29 the bad h lists are in `exp2.out`; e.g. m=25 {1},
m=26 {1,2}, m=27 {1,2,7}, m=28 {1,2,4}, m=29 {1,2,7}.)
The actual next-exponent values `h=D_{m+1}-D_m` for m=25,30,34 are
2,7,5, none of which is a bad h, explaining why `P_m` holds there while
`V` fails.  All of `m=9..1000` are rigid per dir15/README; we rechecked
rigidity for m=30..191 (no failures).

### 2.2 Random h at large m

Using fresh random `h∈[1,D]` (30 samples each) plus `h=1,2,3`:
m=300,500,800,1000,1500,2000,3000: **no bad h**.  (`exp5b`-style script
output archived in `exp_random_large.out`.)

### 2.3 Consequence

For every checked actual prefix `m≥31` except `m=34`,
`V(S_m)` holds, and therefore `P_m` (which is just `t=D_{m+1}`) holds
without using any arithmetic about that particular t.  Since `V(S_m)`
includes rigidity (which is the desired AR20 statement at size m) it is
not an "easier" statement in isolation; but in a step from m to m+1,
where rigidity of `S_m` has already been obtained from `P_{m-1}`, the
new content is exactly the finite-h window above.

## 3. Bad h and reflected translates; what a proof must rule out

For actual prefixes the excluded set is the reflected translate

```
E(S_m,D_{m+1}) = h + (D_m - S_m) ∩ [1, D_m],     h = D_{m+1}-D_m.
```

Its full (untruncated) version evolves exactly by translation:
putting `E_m^* = D_{m+1}-S_m`, `h'=D_{m+2}-D_{m+1}`,

```
E_{m+1}^* = (E_m^* + h') ∪ {h'}.
```

So the deletion patterns are nested up to translation by the successive
half-gaps.  This is the only clean exact structure of the actual
`E`-sets that we found; nevertheless `V` is not preserved by this
evolution for arbitrary prime-exponent subsets (see §4).

A failure at `(S,t)` is a nonconstant `w` with
`T_w⊆E(S,t)`.  Equivalently `t ∈ ⋂_{k∈T_w}(S+k)` (and `t>D`).
For actual `S_m` (`m≥35`) this intersection is contained in `[0,D]`
for every nonconstant `w` — this is the assertion to prove.

## 4. Non-persistence of the strengthened invariant: two counterexamples

### 4.1 The dir15 example (skipped primes)

`S_12 = {0,1,2,4,5,7,8,10,13,14,17}`; `S=S_12∪{20,25}` has `V(S)` true.
`S∪{28}` is rigid (`rank=n-1`) but `V(S∪{28})` fails at `t=30`
(`h=2`).  Nullity 2; a witness codeword is
`T_w={2,10,13,23,26}` with `w` supported on `{2,10,14}` (weight 3).
(The skipped exponents 19,22 etc. are essential here.)

### 4.2 New: adding the true next prime exponent can still break V

Take the actual exponent list above and remove only `50` from the
prefix through 53:

```
S  = E[:27] \ {50} = {0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,
                     32,34,35,38,40,43,47,49,52},      |S|=26, D=52.
```

* `V(S)` is **true** (all h=1..52).
* `53` is the least prime exponent above `D=52` (the actual next one).
* `S' = S∪{53} = E[:28]\{50}`, `|S'|=27`, `D'=53`:
  `V(S')` is **false**: at `t=54` (`h=1`) and `t=55` (`h=2`),
  `rank = 25 < 26 = |S'|-1`.  A witness for `t=54` has nullity 2 and
  `T_w={1,11,14,16,25,26,32,37,40,44,49,53}` with a weight-10 support
  `w` on `{1,8,13,20,22,25,35,40,43,53}`.

Hence not even "V(S) + next point is the least prime exponent above D"
is sufficient.  The induction must use the fact that **all** exponents in
between were already inserted (the full initial-segment property), not
just the minimality of the next one.  (This is the same phenomenon the
lead warned about in the round-4 R_inf propagation claim.)

## 5. Why the gcd / Euclidean route is vacuous

From `H=x^D F_w=A·rev(V)+rev(A)·V` we have `g|H`, `g=gcd(A,rev A)`
(self-reciprocal, `g(0)=1`).  But the condition `g|H` alone is very weak.
We computed the F2-dimension of

```
{ H symmetric, supp(H)⊆{D}∪{D±k:k∈E}, [x^D]H=0,  g|H }
```

by taking the remainders modulo g of the basis elements
`x^{D-k}+x^{D+k}` for `k∈E`.  `exp7.py`:

```
m    D    h  |E|  deg g  rank(rems)  dim
30   55   7   24    4        2        22
31   62   2   28    4        1        27
34   68   5   29    6        3        26
35   73   1   33    2        0        33
50  113   2   47    4        2        45
60  139   1   58    8        4        54
100 269   3   96    2        1        95
150 430   7  144    0        0       144
200 610   3  196    4        2       194
```

So `g|H` leaves essentially all `|E|` dimensions free.  In particular,
at actual m where P is true this test cannot rule out a nonexistent
`H`.  Conversely, P fails already with `g=1` at actual m=14 (`D=20`,
`h=2`, `deg g=0`) and m=16 (`D=25`, `h=3`, `deg g=0`), so gcd
divisibility is not even a necessary dividing line for failure.
The missing input is the much stronger condition that `V` has support
on the **specific** `S` (the equation is solvable in V, not only in H).

## 6. Other obstructions to "simple certificate" approaches

* **Leading-column injection** (as above): `|{ℓ(k):k∈B}|` is
  5,6,6,5,8,7,10,9,13,14 for m=30,34,35,40,50,60,80,100,150,200,
  far below n−1.  So the obvious echelon/injection certificate does not
  exist.  (Many rows combine to give the needed pivots.)
* **Rows in residue classes.**  For actual m in 30..100,
  the rows `d_k` with `k∈B∩3Z` were always linearly independent
  (rank = number of such rows), and the rows with `k∈B, 3∤k` alone
  span `E_S` exactly for `m≥46` in [30,100]; they fail for
  m = 30,31,32,33,35,36,37,38,39,40,41,45.  This is a numerical
  curiosity; no proof that these restricted rows always suffice.
  (A has no positive coefficients at multiples of 3 only for actual
  prime prefixes, so this restriction is not a general combinatorial
  theorem either.)

## 7. Files

* `gf2.py` (corrected nullspace), `lib18.py` (poly gcd/rev, P test)
* `exp1.py/.out`: D,t,h, deg gcd(A,rev A), P_m truth and prime gaps.
* `exp2.py/.out`: all bad h for m=9..65.
* `exp3.py`, `exp4.py`: witness analysis for failing P.
* `exp5.py/.out`: exhaustive V scan for m=66..191 (stopped at m=192;
  no bad h through 191).
* `exp6.py`: dir15 non-persistence counterexample; witness support.
* `exp7.py`: dimension of `g|H`-space (gcd vacuity table).
* `exp8.py`: search for V-preservation counterexamples with larger cores;
  found the one-deletion example of §4.2.
* `exp_random_large.out`: random-h V samples at m up to 3000.

## 8. Bottom line for the lead

No proof of `P_m` found.  The strongest exact reduction obtained:
`P(S,t)` is precisely the statement that no nonzero syndrome codeword
`T_w` of the correlation code lies in the reflected translate `t-S`.
The actual prefixes satisfy this for **all** t>D (V) throughout the
checked range `m=35..191` and random t up to m=3000, so for these m the
next-prime arithmetic is not what is missing.  But V is not preserved
by adding even the true next prime exponent when one earlier exponent is
missing (§4.2), and gcd/Euclidean divisibility gives essentially no
information (§5).  Any successful proof must use the full initial-segment
prime structure (not only V, not only `g`, not only leading terms).
