# dir21: prime-complete counterexample to C_PC and the T_w residue-cover criterion

Date: 2026-12-19. Work dir: `F:\GoldBach\markel-lean\ar20_work\dir21`.

## 0. Result

**C_PC is FALSE.**  There is a finite `S` with `S_30 ⊆ S`, every element
`Allowed`, `PrimeComplete S`, `D = sup S = 2309 > 1155`, and an admissible
`t = 2330 > D` for which the B-rows have rank `859 < |S|-1 = 860` (1461
B-rows).  The same set and `t` also refute `C_PC_Fstar` (1358 F*-rows,
rank 859).

Consequently the proposed proof route is refuted in its strongest possible
form: there is a nonconstant `w` supported on `S` whose correlation support
`T_w` misses at least one nonzero residue modulo **every** `q ∈ {3,5,7,11}`.
The witness `w` can be taken to have weight only 12:

```
W0 = {47,49,50,52,53,55,2252,2254,2255,2257,2258,2260}.
```

Its correlation support is

```
T_w = {43,48,52,57,2248,2253,2257,2262}.
```

Missing nonzero residues:
`q=3: {2}`, `q=5: {1,4}`, `q=7: {2,4,5}`, `q=11: {1,3,5,6}`.
Every row in both `B(S,2330)` and `F*(S,2330)` is orthogonal to `w`.

## 1. Construction of the counterexample

Let

```
Q = {3,5,7,11}, r_q=(q-3)/2 = (0,1,2,4),
c = 2307.
```

The axis `c=2307` satisfies `c ≡ 2 r_q (mod q)` for all four `q`:
`2307 mod (3,5,7,11) = (0,2,4,8)`.

Take `D = 2309` (Allowed; in fact `2D+3 = 4621` is prime) and let

```
B = { r : 0 ≤ r ≤ D and 2r+3 is prime },       |B| = 623.

S = B ∪ { c-r : r∈B, 0 ≤ c-r ≤ D, Allowed(c-r) } ∪ {D}.
```

Here `D` already belongs to `B`, so the last union is redundant.  The set has

```
|S| = 861,   D = sup S = 2309,   S_30 ⊆ B ⊆ S.
```

All elements of `S` are Allowed, and `PrimeComplete S` holds by `B ⊆ S`
(the elements of `B` are exactly all `r ≤ D` with `2r+3` prime).  These
facts were checked directly against the Python incarnations of the Lean
definitions (`Allowed`, `Admissible`, `PrimeComplete`, `Fstar`, `Pcond`).

Structural description: reflection `p ↦ c-p` preserves Allowedness except
for the four exceptional small points `r_q` (whose images `c-r_q` are the
large disallowed values `2307,2306,2305,2303`).  Also `c` itself is
disallowed (it is `0 mod 3`), and `c-D = -2`.  Hence

```
S \ (c-S) = {0,1,2,4,2309},
(c-S) \ S = {-2,2303,2305,2306,2307}.
```

Thus `S` is a prime-complete, near-reflection-symmetric set with five
boundary defects.  The kernel vector below is supported on six complete
reflection pairs `{p,c-p}`.

## 2. Exact rank certificate

Let `t = 2330 = D+21`, so `g=21`.  `t` is Admissible:
`2330 mod (3,5,7,11) = (2,0,6,9)` differs from `(0,1,2,4)` at every
prime.  Define

```
B(S,t) = { 1 ≤ k ≤ D : k < g or t-k ∉ S },
F*(S,t) = { 1 ≤ k ≤ D : k < g or r_q < t-k and t-k ≡ r_q (mod q) for some q }.
```

Exact F2 bitmask ranks:

| row set | number of rows | rank | target `|S|-1` |
|---|---:|---:|---:|
| `{d_k : 1≤k≤D}` (all rows) | 2309 | 860 | 860 |
| `B(S,2330)` | 1461 | **859** | **860** |
| `F*(S,2330)` | 1358 | **859** | **860** |

Therefore `Pcond S 2330 D` fails, directly refuting `C_PC`; the F* rank
also directly refutes `C_PC_Fstar`.  The full-row rank being `860` shows
the failure is caused by the missing boundary row(s), not by a failure of
ordinary distance-row rigidity for this `S`.

## 3. Compact dual witness and refutation of the T_w cover criterion

For `w:S→F2` define

```
T_w = { 1 ≤ k ≤ D : <w,d_k> = 1 }.
```

Take `w` to be the indicator of

```
W0 = {47,49,50,52,53,55,2252,2254,2255,2257,2258,2260}
   = {47,c-47; 49,c-49; 50,c-50; 52,c-52; 53,c-53; 55,c-55}.
```

This is a nonconstant vector supported on `S` (weight 12 out of 861).
Direct computation gives:

```
T_w = {43,48,52,57,2248,2253,2257,2262}.
```

Residues hit modulo each `q` and missing nonzero residues:

| q | residues hit by `T_w` | missing nonzero residues |
|---:|---|---|
| 3 | {0,1} | {2} |
| 5 | {2,3} | {1,4} |
| 7 | {1,3,6} | {2,4,5} |
| 11 | {2,4,7,8,9,10} | {1,3,5,6} |

Thus every `q∈Q` has a nonzero missing residue.  Direct check:
`<w,d_k>=0` for all 1461 `k∈B(S,2330)` and all 1358 `k∈F*(S,2330)`.
Since for `D>1155` the all-residue criterion is equivalent to the
`T_w` cover condition (finstate REPORT section 1), this is a counterexample
to that cover condition itself, not merely to a proposed proof strategy.

The published rank calculation used `t=2330` and found 20 B-row failures at
`t = 2330,2339,2342,2348,2372,2378,2423,2444,2453,2474,2483,2504,2528,
2549,2558,2579,2654,2663,2684,2693` before stopping.  The earlier all-residue
scan on the same set found 96 bad admissible residue classes modulo 1155,
with deficiency up to 15 at `a=164` (rank 845); the `t=2330` witness above
is the cleaner direct C_PC certificate.

## 4. Files

All paths are under `F:\GoldBach\markel-lean\ar20_work\dir21`.

* `sym_construction.py` — builds the quasi-reflection `S` and scans all
  admissible residue classes mod 1155 (D=2309 has 96 bad classes; D=2320
  has none).
* `verify_small_witness.py` — quick exact verification of the weight-12
  witness (`B_violations = F_violations = []`, `T_w`, missing residues).
* `make_certificate.py` / `counterexample_certificate.json` — compact JSON
  certificate containing `S`, `W0`, `T_w`, missing residues, row counts,
  ranks, and zero violation lists.
* `extract_B_witness.py` / `counterexample_D2309_t2330_witness.txt` —
  independent nullspace extraction (first nonconstant null vector had weight
  849; its complement is the weight-12 `W0`).
* `scan_B_counterexample.py` — scans B-row ranks for admissible `t∈(D,2D]`.
* `inspect_structure.py` — reflection-defect check.
* `analyze_counterexample.py` — direct rank/nullspace checks at selected
  bad residue classes (e.g. `a=164`, rank 845, nullity 16).
* `explore_seed.py`, `fixed_w_feas.py` — earlier tests showing that simply
  extending the `S_30` bad vector by zero, or using the same fixed seed `w`
  with optional rough choices, does not work; the reflection construction
  produces a genuinely new vector.

Reproduce quickly:

```
py -3 F:\GoldBach\markel-lean\ar20_work\dir21\verify_small_witness.py
py -3 F:\GoldBach\markel-lean\ar20_work\dir21\make_certificate.py
```

## 5. Consequence for the workstream

`C_PC` and `C_PC_Fstar` cannot prove the frozen AR20 statement; both are
false on the prime-complete, residue-allowed, `S_30`-superset class.  Any
future proof must exclude the quasi-reflection construction by additional
arithmetic hypotheses (the actual prime prefixes do not contain the full
reflected set, but the current `PrimeComplete` definition does allow it).
No claim of minimality of `D=2309` is made; it is the first quasi-reflection
axis available (`c=2307`, the unique `c≡2r_q` class modulo 1155), and
choosing `D` just past it yields the counterexample.
