# AR20 long-run attack on actual-prefix `Pm`: exact chain identity and an 832-step P-true obstruction

Date: 2026-12-19. Agent: `ar20-longrun`.
Work dir: `F:\GoldBach\markel-lean\ar20_work\longrun`.

Inputs read: archive `README.md`, `AUDIT_REPORT.md`; `minactual/REPORT.md`;
`fresh_attack/REPORT.md`; dir15 reports (`README`-archived report,
`DIR15A_REPORT.md`, `MINIMAL_N_REPORT.md`, `ABSORB_REPORT.md`,
`CROSSPARAM_REPORT.md`, and the persistence/retraction notices in archive README).

## 0. Bottom line

1. **No proof of actual-prefix `Pm` or `Rigid` was obtained.** The whole-chain
   restriction/defect analysis is exact, but it does not contradict the
   premises of a minimal failure.
2. **A strong obstruction was found.** Starting from the actual `S_30`, take
   the sorted elements of the audit's D=2309 `C_PC/C_B` counterexample set and
   add them one at a time. Every one of the **832** transitions satisfies the
   `Pcond` invariant (`rank B = n-1`). After the last addition the set has
   `|S|=861`, `D=2309`, and at `t=2330` one has `rank B=859<860`, so `Pcond`
   fails. Thus **832 consecutive P-truths**, beginning with the genuine
   `P_30`, do not by themselves force the next P-truth.
3. This is **not** a counterexample to actual-prefix `Pm`. The final/chain sets
   contain allowed values `x` with `2x+3` composite (238 such values were
   inserted; first divergence from the actual prefix is adding `83` after the
   actual `S_39`, where the actual next exponent is `85`). Every actual prefix
   contains only prime exponents `x` with `2x+3` prime. This absence of
   non-prime-exponent values is therefore the precise extra actual-prefix fact
   that any successful proof must use.
4. The obstruction is stronger than a mere generic-superset illustration: all
   intermediate sets contain `S_30`, are residue-Allowed, PrimeComplete, and
   every target is Admissible. The final set is full-row Rigid, and adding the
   failing target `2330` still gives a full-row Rigid set. A single fixed
   witness `W0` (the audit witness) already has a nonconstant restriction to
   `S_30` and witnesses *every* one of the 832 preceding P-truths. It ends
   non-tight (`T != t-W0`), with the audit's 8-element `T subset E`.
5. The actual small failure `m=26` remains a genuine model for every local
   one-step condition (`P_25` true, `P_26` false, unique normalized witness,
   nonconstant restriction, nonempty inherited defect). It is not a model for
   a long P-run, because only `P_25` is true before the failure. The 832-step
   chain supplies the missing long-run model at the structural level.

## 1. Exact full-chain defect identity

Let `S_1 ⊂ S_2 ⊂ ... ⊂ S_m` be any nested finite sets of nonnegative
integers, with `D_j = max S_j` and `x_j := D_{j+1}` the new element. Let
`w:S_m -> F2`, and write `w` also for its restrictions. For `1 <= j <= m`
and `k >= 1`, define
```
T_j(w) := { 1 <= k <= D_j : <w|S_j, d_k^{S_j}> = 1 }.
```
Equivalently, `k in T_j(w)` iff the number of unordered pairs `{p,q} subset S_j`
with `|p-q|=k` and `w(p) != w(q)` is odd. In particular, adding a constant to
`w` on `S_j` does not change `T_j(w)` (rows `d_k` have even weight).

When `x_j` is added, all old pairs keep their contribution and only pairs
incident to `x_j` can toggle. Hence the exact insertion identity is
```
T_{j+1}(w) = T_j(w)  Delta  { x_j - p : p in S_j, w(p) + w(x_j) = 1 }.   (1)
```
Equivalently, with `W_j={p in S_j:w(p)=1}` and `c_j=w(x_j)`,
```
T_{j+1}(w) = T_j(w) Delta ( x_j - (W_j Delta c_j S_j) ),
```
where `Delta` in `W_j Delta c_j S_j` means complement in `S_j` when `c_j=1`.
For zero extension (`w(x_j)=0`) this reduces to
`T_{j+1}=T_j Delta (x_j-W_j)`.  Iterating (1) gives
```
T_m(w) = T_j(w) Delta  XOR_{r=j}^{m-1}
             { D_{r+1}-p : p in S_r, w(p)+w(D_{r+1})=1 }.          (2)
```
The `w(D_{r+1})` term is essential; it is the coordinate correction in
`dpair_insert`. (For a row index `k in B(S_j,D_{j+1})`, `D_{j+1}-k notin S_j`,
so the toggled set in (1) never contains `k`; this is why the one-step
statements in `minactual` are unaffected by the correction.)

For a target `t>D`, put
```
B(S,t)={1<=k<=D : t-k notin S},    E(S,t)={1<=k<=D : t-k in S}.
```
By definition of `Pcond` (dual form), `Pcond(S,t,D)` is true iff every
`w` supported on `S` with `T_w^S ∩ B(S,t)=empty` is constant. Thus, for
normalized `w(0)=0` and `w` nonconstant,
```
Pcond(S,t,D) fails   <=>   T_w^S subset E(S,t).                 (3)
```
Consequently, for a minimal actual-prefix failure at `m` and a normalized
nonconstant witness `w` on `S_m`, all prior true `P_j` imply
```
T_j(w) not subset E(S_j,D_{j+1})
       for every 30 <= j < m with w|S_j nonconstant.            (4)
```
This is the exact whole-run constraint on the restrictions: once the support
of `w` meets `S_j`, `w|S_j` is nonconstant (since `w(0)=0`) and has at least
one "P_j-visible" defect outside the reflected window `E(S_j,D_{j+1})`.
The final failure says `T_m(w) subset E(S_m,D_{m+1})`.

Equation (2) shows why (4) gives no straightforward descent: a defect of
`T_j` outside `E(S_j,D_{j+1})` need not survive to `T_m`. It can be toggled by
a later addition `D_{r+1}` whenever `D_{r+1}-k in S_r` and
`w(k?)+w(D_{r+1})=1` — i.e. by a later pair at distance `k` whose endpoints
have different `w`-values. The following explicit chain realizes such
toggles at every scale and extinguishes all outside-`E` defects at the end.

## 2. The 832-step P-true chain ending in the audit P-failure

Reconstruct the audit D=2309 `C_PC` counterexample exactly:
```
c=2307, D=2309, t=2330,
B = { r : 0<=r<=D and 2r+3 is prime },       |B|=623,
S = B union { c-r : r in B, 0<=c-r<=D, Allowed(c-r) } union {D}.
```
This is the audit's `|S|=861`, `D=2309` set with `rank B(S,t)=859<860`
and witness
```
W0 = {47,49,50,52,53,55,2252,2254,2255,2257,2258,2260}.
```

Now start with the actual `S_30` (29 elements, max 55), and add the elements
of `S\ S_30` in increasing order. Script `chain_cpc.py` computes the exact
GF(2) rank at every transition; output is `chain_cpc.out`.

Results:
* There are 832 additions, so `|S|=29+832=861`.
* **All 832 transitions are P-true**: for the current set `Q` and next added
  element `x`, `rank{d_k^Q : x-k notin Q, 1<=k<=max Q}=|Q|-1`. The output
  contains 832 `P True` lines.
* After the last addition (`x=2309`), at target `2330`,
  `rank B=859<860=n-1`; the output's final line is
  `final P False rankB 859 n-1 860`.
* Additions begin
  `62,64,67,68,73,74,77,80,82,83,85,88,...`.
  The first nine equal the actual `S_31\S_30,...,S_39\S_38`; after the ninth,
  the chain set is exactly the actual `S_39` (`max=82`). The next actual
  exponent is `85`; the chain instead first adds the composite-residue
  exponent `83`. Thus the actual `P_30,...,P_38` truths are literally the
  first nine links, and the first departure is at addition 10.
* Overall: 594 added elements satisfy `2x+3` prime; 238 are allowed values with
  `2x+3` composite (first: `83,122,160,179,...`).
* By construction every intermediate set contains `S_30`, consists of
  Allowed elements, is PrimeComplete, and each target is Allowed = Admissible.
  (The set `S` and all its initial value-segments contain every exponent `r`
  with `2r+3` prime below their maximum.)

### 2.1 One fixed witness already active at `S_30`

`W0 ∩ S_30 = {47,49,50,52,53,55}`.  Hence with normalized `w0=1_{W0}`
(`w0(0)=0`), the restriction to `S_30` is already nonconstant, and it remains
nonconstant at every later stage. Script `analyze_chain.py` propagates the
exact defect sets with correction (1). It finds:

* For all 832 transitions, the fixed restriction `w0|S_j` has
  `T_j(w0) not subset E(S_j,x_j)`. So this **same final witness restriction**
  supplies a P_j-visible defect for every one of the 832 P-truths.
* The number of outside-`E` defects is always positive but highly nonmonotone:
  minimum 4, maximum 786. First 20 values:
  `[13,16,17,11,17,16,16,14,16,11,15,16,9,13,13,12,11,9,13,19]`;
  last 20:
  `[26,23,25,26,15,26,23,19,16,13,17,10,17,16,9,13,13,12,9,4]`.
  At the final stage every one of these outside-`E` defects has been
  extinguished.
* At the final set `S_861` and target `t=2330`,
  `T_final = {43,48,52,57,2248,2253,2257,2262}`, which is exactly the audit's
  8-element defect set, has weight 8, and is a subset of `E(S_861,2330)`
  (whose size is 848). Thus `Pcond(S_861,2330,2309)` fails.
* It is **non-tight**:
  `t-W0 = {70,72,73,75,76,78,2275,2277,2278,2280,2281,2283}` differs from
  `T_final`. (In particular the final defects correspond to non-support
  points `t-k`; none is paired to a member of `W0`.)

### 2.2 Rigidity and uniqueness still hold

Script `check_final_rigid.py` (exact GF(2)):
```
final S:      n=861, rank all rows=860=n-1             (Rigid)
S union {2330}: n=862, rank all rows=861=n-1           (Rigid)
at target 2330: rank B-rows=859 < 860=n_old-1          (Pcond false)
```
Since `rank B=859` on `n=861` columns, the total kernel of the B-rows has
dimension 2; constants are one dimension, so there is a **unique** normalized
nonconstant witness up to constants. It is `W0`. Hence within this final
object there is no second/smaller witness to combine with.

These facts rule out several natural strong-induction hopes:
* Long P-truths plus full-row rigidity (even rigidity after adding the failing
  target) do not force tightness `T_m = t-W`.
* They do not make the fixed final witness disappear on earlier restrictions:
  its `S_30` restriction already witnesses all earlier `P_j`.
* They do not prevent every outside-`E` defect from eventually being toggled
  away (defect counts go from positive/nonmonotone up to 786 down to 0).
* They do not leave room for a "smaller combination": the normalized kernel is
  one-dimensional at the failure.

## 3. Tests against the actual small failure `m=26` and calibration

The actual `m=26` failure (from `minactual`, independently exact F2 data) is:
```
S_26: n=25, D=49, true target D_27=50,
P_25 true: rank B(S_25,50)=23=n_old-1,
P_26 false: rank B(S_26,50)=23 < 24=n-1,
unique normalized nonconstant witness
W = {1,2,4,7,8,13,19,20,22,29,35,38,47}, |W|=13,
T = {1,16,18,21,31,36,37,42,45,48}, |T|=10,
D_27-W = {3,12,15,21,28,30,31,37,42,43,46,48,49}, so T != D_27-W (non-tight),
K = T_{w|S25}^{S25} intersect B(S25,D26=50) = {1,16,18,31,37} nonempty,
K subset E(S26,50).
```
This confirms that the one-step structural consequences of a minimal `Pm`
failure are genuinely realized by an actual prefix below the threshold:
nonconstant restriction, nonempty prior-visible defect, non-tightness. What is
missing at `m=26` is a long prior P-run; only `P_25` is true immediately
before it. The 832-step chain supplies the long-run model, though not with
prime-exponent-only sets.

Earlier non-actual calibration `S0={0,1,2,4}`, additions `13,22,25`
(`minactual/search_chain.py`) already showed two consecutive P-truths then a
non-tight failure. The present chain is far stronger: 832 truths beginning at
the real `S_30` and ending at the actual audit P-failure.

I also ran a limited random search (`random_prime_chain.py`) for a chain with
all targets restricted to genuine shifted prime exponents (so only skipping
prime exponents can depart from the actual prefix): 200 trials, targets up to
320. No P-false target occurred. This is only negative numerical evidence,
not a proof and not needed for the obstruction above.

## 4. Obstruction statement and what remains

**Precise obstruction.** Let `P_run` be the conjunction of the P-truths at a
finite nested chain of sets, together with the generic arithmetic predicates
`S_30 subset S`, all elements Allowed, PrimeComplete, targets Allowed/
Admissible, and full-row rigidity at the stages. `P_run` does **not** imply the
next P-truth. The 861-element, 832-link chain above is an explicit exact
finite model of `P_run` whose next `Pcond(S_861,2330,2309)` is false. Therefore
any proposed proof of actual `Pm` that uses only these chain-level or generic
predicates is invalid; it must use a property special to the actual prime
prefix, most notably that its elements are **only** shifted prime exponents
(no allowed values with `2x+3` composite). The chain has 238 such values; its
failure witness also uses `2254`, with `2*2254+3=4511` composite (the only
non-prime-exponent point among the 12 support points of `W0`). Actual `S_m`
contains neither.
Whether "prime-exponent-only" plus the P-run suffices to rule out failure is
exactly the remaining arithmetic question; no proof was found here.

**What is proved at paper level:** identities (1)-(3) (exact, elementary F2
row algebra), and the exact finite obstruction data above (machine-checked by
the scripts listed below). **What is not proved:** actual-prefix `Pm` or
`Rigid` for `m>=30`. There is no new Lean formalization, and no archive Lean
file was modified.

## 5. Files

All under `F:\GoldBach\markel-lean\ar20_work\longrun\`:

* `chain_cpc.py`, `chain_cpc.out` — constructs the D=2309 set from S30,
  tests all 832 P-true additions and the final P-failure (about 100 s).
* `analyze_chain.py`, `analyze_chain.out` — fixed-witness restriction defects;
  counts, first departure, W0 data, non-tightness.
* `check_final_rigid.py` — final and extended full-row ranks, final B-rank.
* `random_prime_chain.py`, `random_prime_chain.out` — limited prime-only
  target search (negative; peripheral).
* `REPORT.md` — this report.
