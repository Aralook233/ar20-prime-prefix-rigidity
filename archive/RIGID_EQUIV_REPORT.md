# AR20 actual-prefix Rigid: equivalence with KernelSupportRigid, direct all-row scan

Work directory: `F:\GoldBach\ar20_rigid_scan` (2026-12-20, Asia/Shanghai).

## 1. Rigid ⇔ KernelSupportRigid (machine-checked, fills the gap)

New Lean file `F:\GoldBach\markel-lean\Ar20RigidEquiv.lean` (copy also in
`F:\GoldBach\ar20_archive\Ar20RigidEquiv.lean`), importing `Ar20Endpoint`, same
namespace `Conjectures.TriangleLogSaving`.

Compile (direct Lean 4.36.0 with the lake-computed LEAN_PATH):
`Ar20RigidEquiv.lean` exit 0, 21.6 s (warm cache), no sorry/admit/axiom.
Compile log `ar20_archive\ar20rigidequiv_compile.out`; warnings only
`if_pos` deprecation (2). `#print axioms` gives exactly
`[propext, Classical.choice, Quot.sound]` for the main theorems.

Main declarations:

* `eq_of_eq_reflect_of_coeff_eq_low` — if `R = reflect N L`, both degrees ≤ N
  and `L.coeff i = R.coeff i` for all `2*i ≤ N`, then `L = R`.
* `rigid_of_kernelSupportRigid {m} (hm : 2 ≤ m) :
      KernelSupportRigid (primePoly m) → Rigid m` — the previously missing
  converse.
* `rigid_iff_kernelSupportRigid {m} (hm : 9 ≤ m) :
      Rigid m ↔ KernelSupportRigid (primePoly m)`.
* `forall_rigid_iff_forall_kernelSupportRigid`.

### Proof of the converse in one paragraph

Let `S = shiftedExponents m`, `D = topPoint m`, `A = primePoly m = polyOf S`,
`v` supported on `S`, `E = polyOf {p ∈ S | v p = 1}`.  `dpair_eq_coeff`
expresses `dpair S v k` (`1 ≤ k ≤ D`) as the coefficient at `D-k` of
`E * A.reverse` plus that of `reflect D E * A`.  So all-row orthogonality
says the two products have equal coefficients at `0,...,D-1`.  Put
`L = E * A.reverse`, `R = reflect D E * A`.  From `A.reverse = reflect D A`
and `reflect_mul`,
`reflect (D+D) L = reflect D E * reflect D A.reverse = reflect D E * A = R`.
Hence `R` is the degree-`2D` reflection of `L`; the lower-half coefficients
already agree, the middle coefficient `D` agrees automatically, and
reflection fixes the rest.  Thus `L = R`, i.e. `E` satisfies the
reciprocal-symmetry kernel equation.  `E` has degree ≤ D and support inside
`S`, so `eq_zero_or_eq_of_kernelSupportRigid` (using `KernelSupportRigid A`)
gives `E = 0` or `E = A`, which is exactly `v` constant on `S`.  No gap.

Consequence: the largecheck computation in `ar20_largecheck\REPORT.md`
(`KernelSupportRigid (primePoly m)` for every `9 ≤ m ≤ 100000`, 99992 values)
is now a machine-checked statement about the literal all-row distance matrix:
`rank M_{S_m} = |S_m|-1` for every `9 ≤ m ≤ 100000` (conditional only on that
finite computation being correct).  The previous note "converse not
formalized" is removed by `rigid_iff_kernelSupportRigid`.

## 2. Direct all-row scan beyond m = 1000

Script `scan_allrow.py` computes the GF(2) rank of the FULL matrix whose rows
are all `d_k`, `k=1..D`, and columns are indexed by `S_m`.  It does not use
the polynomial gcd/symmetric-G parametrization.  Rows are maintained
incrementally when the next actual exponent is adjoined (toggle the two
entries of row `d_{t-s}` for each old s); rank is ordinary sparse GF(2)
elimination with integer bitmasks and stops early when rank reaches `n-1`
(always an upper bound since all rows have even weight).  Validation for
`m=2..120`: incremental rows equal `rows_all(S_m)` and early-stop rank equals
full rank computed directly; the known non-rigid `m=8` is passed through the
same code.

Result: **m = 1001..5000 (4000 consecutive prefixes), every rank = n-1,
nullity = 1**, no counterexample; n runs 1000..4999, D runs 3962..24304
(max D at m=5000).  Data: `allrow_scan_1001_5000.tsv`, console log
`scan_1001_5000.out`.  Wall time 814 s with 8 worker processes; max nonzero
rows scanned before early stop 5001 (at m=5000); total elimination time
5138.8 s CPU.

Spot direct all-row checks at larger high-gcd-degree prefixes (from-scratch
`rows_all`, same elimination): m=6330 (h=24, n=6329, D=31562): rank 6328,
nullity 1; m=7541 (h=24, n=7540, D=38335): rank 7539, nullity 1; m=13720
(h=22, n=13719, D=74285): rank 13718, nullity 1.  See `spot_high_h.out`
for the full values (including wall times).

(Independently of this direct scan, via the equivalence above the largecheck
KSR computation covers 1001..100000.)

## 3. Direct proof attempt through ALL rows: obstruction

The all-row system is not a weaker/looser target than KSR: after adjoining
all `d_k` (`k=1..D`) the kernel is exactly
`{E : E*A.reverse = reflect D E*A}`; with `E = A0*G`, `A0=A/H`,
`H=gcd(A,A.reverse)`, this is exactly the symmetric-G space used by
`KernelSupportRigid`.  The formal equivalence above makes this precise.
So a direct proof "using all rows" must still prove the same support-exclusion
statement `supp(A0*G) ⊆ supp(A) ⇒ G=0 or H`; no new arithmetic information
appears at the polynomial level, and no unconditional proof or new spanning
certificate was obtained.

Numerical structural observations (not proofs):

* For increasing `k`, rank reaches n-1 quickly: in the direct scan at most
  5001 nonzero rows were processed (at n=4999), and the high-h spot checks
  reached rank n-1 by `lastk = n+2` (m=6330: k=6331; m=7541: k=7542).
* However the first n-1 full rows do NOT always span: a scan m=9..1000 finds
  678 values where the first time rank reaches n-1 is at k > n-1 (max excess
  10 at m<=1000; `first_rows_rank.py`).  So there is no simple triangular
  certificate using only d_1,...,d_{n-1}.
* The unique-difference-graph route remains dead as already reported; we did
  not use it.

No submission; status change is only the new machine-checked equivalence and
the finite direct scans.
