# D-template diagnostics: the unique-difference graph on actual prefixes S_m

**Verdict: `D_DEAD` as a proof route. It is a valid diagnostic only.**

Work dir: `F:\GoldBach\markel-lean\ar20_work\dtemplate`.
Range: **m = 9..2000** (1992 values), plus an m=8 reference.
Main program: `dtemplate.cs` (C#, deterministic; full run 17.2 s). Derived tables: `make_derived.py`,
`template_intersections.py`.

## 0. Definitions used (checked against the archive / dir15)

* `S_m = { (p-3)/2 : p prime, 3 <= p <= p_m }`, so `|S_m| = n = m-1`, `D_m = max S_m`, `0 in S_m`.
  This is the definition of `primeSet`/shifted exponents used in the project; e.g. m=30 gives the
  archive's `S30`, m=624 has `D_624 = 2309`, m=2000 has n=1999, D=8693.
* `d_k in F2^{S_m}`, `d_k(p) = [p-k in S_m] + [p+k in S_m] (mod 2)`;
  `<w,d_k> = sum_p w_p d_k(p)` = parity of the number of pairs `{x,y} subset S_m` with
  `|x-y| = k` and exactly one endpoint in `supp(w)`.
* `c_d = #{ {x,y} subset S_m : |x-y| = d }`.
  `G_uniq` (= GU): vertices S_m, edge `{x,y}` iff `c_{|x-y|} = 1`.
  `H_m` (= HB): the subgraph of G_uniq keeping only edges with `d in B_m`,
  `B_m = { 1<=k<=D_m : D_{m+1}-k not in S_m }` (the P_m row set of dir15).
* `T_w = { 1<=k<=D_m : <w,d_k> = 1 }` is the differential-colour crossing-parity syndrome.
  `T_w ∩ B_m` is the P_m-relevant part. `|T_w|` is its syndrome size.

**Validation of the definitions.** The B-row ranks produced here reproduce dir15 exactly:
`P_m` holds for every 30<=m<=500 and for the sampled m=600,700,...,2000, fails at
m = 9..24 and 26..29, and holds at m=25 (all 21 values below 30 included). The full-row
rigidity rank also holds on all 507 checked m. See `out/rank_check.csv`.

## 1. Component size distribution / connectivity: disconnection is trivial and extreme

`G_uniq` has **never** been connected for any m in 9..2000. `H_m` is even less connected.
The reason is not a hidden symmetry: G_uniq has only **1..21 edges** (one edge per unique
difference) on n=m-1 up to 1999 vertices. Typical numbers (all 1992 values):

| quantity | min | median | mean | max |
|---|---:|---:|---:|---:|
| `uniq` = #unique differences (= #GU edges) | 1 | 8 | 8.36 | 21 (m=709, 1894) |
| `gu_comps` = #components GU | 5 | 994.5 | 995.48 | 1995 |
| `gu_largest` | 2 | 8 | 8.11 | 19 (m=784, 1894) |
| `gu_rank_unique = n - gu_comps` | 1 | 8 | 8.02 | 18 |
| `gu_rank_fraction = (n-r_gu)/(n-1)` | 0.00059 | 0.00816 | 0.01617 | 0.5 (m=10, 12) |

(`rank_unique = n - gu_comps` never exceeds `uniq`; cycles in the few-edge graph only reduce it.
`gu_largest` for m>=30 is at most 25% of n, and median 0.82% of n.)

Other exact counts over all 1992 values:

* total GU components = 1,982,994: **1,979,671 singletons** and only **3,323 nontrivial components**;
  total vertices in nontrivial components = 9.69 per m on average (median 9, max 21).
* total HB components = 1,991,003: 1,986,937 singletons, 4,066 nontrivial components;
  `hb_edges = gu_edges_inB` has mean 4.0, median 4, max 13 (m=623, 1758, 1759),
  and is **0 for 36 values of m** (all components singletons; e.g. m=30).
* HB largest component: max 14 (m=623), otherwise <=12. GU largest component support always
  includes the smallest exponent(s) (typically 0,1,2,4,5...) and top-of-range exponents.

Selected rows (full columns in [selected_m.csv](selected_m.csv), all rows in
[out/summary.csv](out/summary.csv)):

| m | n | D | t=D_{m+1} | nB | uniq | HB edges | GU comps | GU largest | GU rank frac | HB comps | HB largest |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 8 | 10 | 13 | 5 | 2 | 1 | 6 | 3 | 0.2857 | 7 | 2 |
| 10 | 9 | 13 | 14 | 5 | 4 | 1 | 5 | 5 | 0.5000 | 8 | 2 |
| 11 | 10 | 14 | 17 | 7 | 2 | 2 | 8 | 2 | 0.2222 | 8 | 2 |
| 12 | 11 | 17 | 19 | 8 | 5 | 1 | 6 | 6 | 0.5000 | 10 | 2 |
| 14 | 13 | 20 | 22 | 9 | 1 | 0 | 12 | 2 | 0.0833 | 13 | 1 |
| 25 | 24 | 47 | 49 | 25 | 4 | 1 | 20 | 5 | 0.1739 | 23 | 2 |
| 30 | 29 | 55 | 62 | 31 | 2 | 0 | 27 | 3 | 0.0714 | 29 | 1 |
| 100 | 99 | 269 | 272 | 173 | 10 | 5 | 90 | 10 | 0.0918 | 94 | 4 |
| 200 | 199 | 610 | 613 | 414 | 8 | 5 | 191 | 8 | 0.0404 | 194 | 3 |
| 500 | 499 | 1784 | 1789 | 1289 | 8 | 4 | 491 | 9 | 0.0161 | 495 | 3 |
| 623 | 622 | 2300 | 2309 | 1685 | 14 | 13 | 608 | 15 | 0.0225 | 609 | 14 |
| 624 | 623 | 2309 | 2317 | 1692 | 20 | 8 | 606 | 18 | 0.0273 | 615 | 5 |
| 1000 | 999 | 3958 | 3962 | 2962 | 9 | 3 | 990 | 9 | 0.0090 | 996 | 3 |
| 1500 | 1499 | 6275 | 6283 | 4782 | 8 | 2 | 1491 | 9 | 0.0053 | 1497 | 2 |
| 2000 | 1999 | 8693 | 8695 | 6696 | 4 | 1 | 1995 | 4 | 0.0020 | 1998 | 2 |

Component-size distributions (nontrivial components, aggregated over all m):

* GU: sizes 2..19; counts `2:1065, 3:330, 4:218, 5:220, 6:215, 7:206, 8:217, 9:183, 10:167,
  11:139, 12:120, 13:95, 14:72, 15:33, 16:26, 17:7, 18:8, 19:2`.
* HB: sizes 2..14; `2:2260, 3:838, 4:443, 5:234, 6:127, 7:79, 8:48, 9:21, 10:9, 11:5, 12:1, 14:1`.
* Per-m size histograms are the `gu_size_hist` / `hb_size_hist` columns of `out/summary.csv`.

The unique differences sit near the top of the range (e.g. m=2000: `uniq=[8666,8675,8684,8693]`,
D=8693; m=1000: `[3901,3940,3949,3952,3953,3954,3956,3957,3958]`).  That is why only
small exponents and top exponents occur in the few nontrivial components; no residue-class or
reflection structure is visible in their supports.

## 2. Difference-colour crossing parity: component indicators are never in the kernel

For every connected component `C` of GU (or HB) let `w=1_C`.  Computed for all m and all
components (nontrivial: `out/components_nontriv.csv`; singleton aggregates:
`out/singleton_profile.csv`; full syndrome-support examples for m=9,10,11,12,14,30,60,100,
200,500,1000,2000: `out/syndrome_examples.txt`).

* **No nonconstant component indicator is in the full-row kernel** (for any m=9..2000, GU or HB):
  `in_full_kernel` is 0 for all 3,323 nontrivial GU and 4,066 nontrivial HB rows, and
  `full_kernel_zero_count = 0` for all singleton profiles. This is exactly full-row rigidity,
  which we re-verified on 507 m (9..500 plus samples).
* **No component indicator is in the B-row kernel for m>=30.** The only in-B-kernel nontrivial
  components are three small-m exceptions (where P_m is known false): m=10 HB comp {2,13}
  (syndrome size 4, in-B 0), and m=11 GU and HB comp {2,13} (syndrome size 2, in-B 0).
  All singletons have `|T_w ∩ B_m| > 0`, all m.
* Syndrome sizes are **large / random-looking**, not sparse kernel candidates:
  * GU nontrivial: `|T_w|` median 1616, mean 1736, max 4398; density `|T_w|/D` median 0.477,
    quartiles 0.33..0.50.  HB nontrivial: median `|T_w|` 1477.5; `|T_w ∩ B|` median 1124.
  * singletons: pooled mean `|T_w|` 1230.3 (GU), 1229.6 (HB).  All are nonzero.
* Largest-component cut at selected m (from [largest_cut_checks.csv](largest_cut_checks.csv)):

| m | largest GU comp | size | span | `|T_w|` | `|T_w∩B|` | cut pairs | crossed colours | odd colours |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 9 | 0;1;10 | 3 | 10 | 1 | 1 | 15 | 10 | 1 |
| 10 | 0;1;2;10;13 | 5 | 13 | 2 | 1 | 20 | 13 | 2 |
| 30 | 0;1;55 | 3 | 55 | 24 | 14 | 78 | 53 | 24 |
| 100 | 0;1;2;4;5;7;8;259;260;269 | 10 | 269 | 138 | 89 | 890 | 265 | 138 |
| 500 | 0;1;2;4;5;1768;1777;1778;1784 | 9 | 1784 | 896 | 668 | 4410 | 1693 | 896 |
| 623 | 0;1;2;5;8;14;29;2257;2260;2272;2279;2290;2294;2297;2300 | 15 | 2300 | 1105 | 804 | 9105 | 2267 | 1105 |
| 1000 | 0;1;2;4;5;3940;3949;3952;3958 | 9 | 3958 | 1988 | 1507 | 8910 | 3610 | 1988 |
| 2000 | 8;17;8674;8692 | 4 | 8684 | 2846 | 1891 | 7980 | 4754 | 2846 |

  For a cut `C` of size `s` the number of crossing pairs is `s(n-s)`; `cut_colours` is the
  number of difference colours `k` with at least one crossing pair; the odd-colour count
  equals `|T_w|`.  All these cuts have syndrome density of order 1/2 (not small).

## 3. Template checks

### 3.1 m=8 mod-4 even-cut template

At m=8, `S_8={0,1,2,4,5,7,8}`, `w_mod4 = 1_{p == 1 mod 4}` = exponents `{1,5,7}` (primes 5,13,17)
has **empty syndrome** (`T_w=[]`) and is a genuine full-row kernel vector; its complement
`{0,2,4,8}` has the same syndrome. `rank B_8 = 3 < 6 = n-1` (m=8 is before the verified base).
See [m8_reference.json](m8_reference.json).

For **m>=9** the mod-4 vector is never in the full-row kernel (all 1992 m), and is in the B-row
kernel only at m=9 (where P_m fails; irrelevant to the verified base). Its syndrome is large:
`|T|` median 994.5 (mean 1021.6), density median 0.2504.  It is constant on GU components
(i.e. a union of components) at only 12 m: 14,27,46,61,90,114,213,324,409,461,1170,1708 —
exactly the m for which all unique differences are even. At these m its syndrome is still
nonempty, e.g. m=14: |T|=4, m=114: 72, m=1708: 1790. So even "mod-4 compatibility" does not
make it a kernel vector.  No nontrivial component equals the mod-4 set or its complement (0 of
3323 GU / 0 of 4066 HB).

### 3.2 Reflection axis c=2307

Let `w2307(a)=1` iff `2307-a in S_m`.  It is nonzero only from m=344 on (2307 pairs without
both primes in S), weight grows to a constant 380 (all 380 pairs eventually present), and then
its syndrome keeps growing with m (median 2342, min 544, max 4362; median `|T∩B|` 1759).
For nonzero weight it is **never** in the full-row kernel and **never** in the B-row kernel
(1657 m with positive weight). It is constant on GU components for 433/1657 m, but again never
a kernel vector.

No nontrivial component is closed under reflection `a -> 2307-a` (0 GU, 0 HB). The maximum
overlap of a nontrivial component with its reflected image is 1/9 (GU, one instance) and 0
(HB). No nontrivial component is symmetric about its own axis either (0 of size>=3; size-2
components are trivially symmetric and are ignored).

The template-intersection computation (`template_intersections.csv`) finds a nonzero
`W ∩ V_refl2307` for 1654 (GU) / 1655 (HB) m (max dimension 190), but this is an artifact of
isolated vertices: the intersection is generated by reflection pairs whose two endpoints are
singleton components.  (At the maximum rows m=1998 and 1966, all 380 w2307 points are
singletons and dim=190; at m=623, 364 of the 380 points form 182 singleton pairs and
dim=182; at m=1000, 378/2=189=dim.)  It says nothing about the nontrivial components, and
the vector is never in the kernel.

### 3.3 Periodic q

For q=2..16, check whether `1_C` depends only on `a mod q`, i.e. is a union of residue classes:

* Only **10 of 3323 GU** and **10 of 4066 HB** nontrivial components are q-periodic for any
  q<=16, and all of them have **m<=21** (m=9..21); there are **zero for m>=22**.
  Lists: `aggregates.json`, `nontrivial_components.*.least_period_q_positive_rows`.
* Among singletons, q-periodicity is common only for very small m (all m<=15) and is a trivial
  "residue class contains exactly one point of S_m" accident; for m>=101 it is
  2065/1,975,259 GU (0.105%) and 5527/1,982,257 HB (0.279%). q-periodic singletons are never
  kernel vectors (all singleton syndromes are nonzero).
* Let W = component-constant functions (dim = #components).  For the template subspace V_q
  of q-periodic functions, dim(W∩V_q)>1 occurs for q=2 at 12 GU (exactly the mod-4 list) and
  231 HB m; for q=3 at 18 GU / 1011 HB. For q>=8 almost all m intersect because
  dim W = n-|uniq| and dim V_q <= q, so dim(W∩V_q) >= q-|uniq| > 0: pure dimension counting,
  not structure. (`template_intersections_summary.json`.)
* "All unique differences divisible by q": GU only for 13 sparse m (q=2 only at the 12 mod-4
  m; also isolated q such as m=21 with q=5,7), HB only for 5 m. This is the same sparse
  arithmetic coincidence.

### 3.4 Small-weight, complement, other simple shapes

* The smallest nonconstant component-union cut has weight **1 for every m** (an isolated vertex
  exists everywhere; also `gu_min_cut_weight = hb_min_cut_weight = 1` for all m). Thus W
  contains weight-1 vectors trivially, but none is in the kernel and their syndromes are full
  star-syndromes of size ~n, not small.
* Complement: `T_{S\C} = T_C` because every row has even weight (`<1_S,d_k>=0`). Hence passing
  to complements adds no information and no new candidate kernel vector.
* No nontrivial component is an interval in Z, an initial segment of S_m, an arithmetic
  progression of size>=3, or reflection-symmetric (0 counts for both GU and HB; size-2 sets
  are trivially AP/symmetric).

## 4. Why D cannot imply P_m: the quotient test is the original statement

Let `A_m` be the full row matrix `{d_k: 1<=k<=D_m}` and `A_m^B` the B-row submatrix.  Any
`w in ker A_m^B` (or `ker A_m`) satisfies `<w,d_k>=0` for every unique difference `k` that is
in B (all k for A_m), so `w` is constant on every component of `H_m` (resp. `G_uniq`). Therefore

```
ker A_m^B  subset  W_HB,     ker A_m  subset  W_GU,
```

where `W_GU`/`W_HB` are the spaces of component-constant functions.  Consequently

```
rank{ T_C : C component of G_uniq }        = dim W_GU - dim ker A_m,
rank{ T_C ∩ B_m : C component of H_m }     = dim W_HB - dim ker A_m^B.
```

So the "component-syndrome rank" test is **not** a relaxation: it is exactly the original
rigidity/P_m rank after a basis change.  Checking it gave
(507 m: 9..500 and samples 600,700,...,2000):

* GU: rank = r_gu - 1 for **all 507 m** (`gu_full_rigid=1` always), i.e. full-row rigidity.
* HB: rank = r_hb - 1 for 487 m, exactly m=25 and all m in 30..500 plus the 15 samples;
  fails only m=9..24,26..29 (20 values) with deficiency equal to `dim ker A_m^B`
  (values 2,3,4), matching the known dir15 P_m pattern.

Because `W_GU` has codimension `|uniq| ≈ 8` (out of n-1 ≈ 1000), it is almost all of F2^{S};
an arbitrary kernel candidate is essentially unconstrained by the D route.  The unique-difference
rows provide only `rank_unique = n-r_gu` independent equations; their fraction of the required
`n-1` is median 0.82% and never more than 50% (m=10,12).  A proof of P_m from D would thus
have to supply the remaining ~99% of the rank from non-unique difference rows plus arithmetic,
i.e. the original problem.

## 5. Conclusion

* `G_uniq` is disconnected for every 9<=m<=2000 — not because of mod-4, reflection, periodicity,
  or a low-complexity tangent template, but because it has only ~8 edges and almost every
  vertex is isolated.  The few nontrivial components are tiny (largest at most 19) and sit
  between low exponents and the top of the range.
* Component indicators have large, non-sparse syndromes and are never in the full-row kernel;
  the only B-row kernel component indicators occur at m=10 (HB) and m=11 (GU,HB), exactly where
  P_m already fails below the verified base.  The quotient rank test is equivalent to, not
  weaker than, full rigidity / P_m.
* Therefore the unique-difference graph route has **no chance to imply P_m from its
  disconnection**.  Recommend archiving it as **D_DEAD (diagnostic only)**.  Do not use any
  previously disproved supremum/prime-complete route; none is needed here.

## 6. Files (all under this directory)

Machine-readable tables:

* `out/summary.csv` — one row per m: n,D,t,nB,|uniq|, component counts/sizes/histograms,
  unique-row rank/fraction, HB the same, q-divisibility flags, mod-4 edge violation counts.
* `out/components_nontriv.csv` — every nontrivial component (GU and HB): size, min, max, span,
  `|T_w|`, `|T_w∩B|`, cut pairs, crossed colours, odd colours, density, kernel flags,
  periodicity, interval/AP/self-reflection/reflection-2307 overlap, mod-4 equality, support.
* `out/singleton_profile.csv` — per m/graph singleton syndrome/cut-colour aggregates.
* `out/templates.csv` — per m template syndrome sizes/counts for mod-4 and c=2307 vectors.
* `out/rank_check.csv` — F2 ranks of component-syndrome matrices (full and B-restricted).
* `out/largest_component.csv` — largest GU/HB component vertices per m.
* `out/syndrome_examples.txt` — explicit supports and T_w for selected m.
* `selected_m.csv`, `largest_cut_checks.csv`, `template_intersections.csv`,
  `template_intersections_summary.json`, `aggregates.json`, `m8_reference.json`.

Code: `dtemplate.cs`, `dtemplate.exe`, `make_derived.py`, `template_intersections.py`,
`explore_small.py`, `explore_detail.py`, `probe_unique_counts.py`, `analyze1.py`.
