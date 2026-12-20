# AR20 TC monotonicity attack (`ar20-tcmono`)

Date: 2026-12-20.  Work dir: `F:\GoldBach\markel-lean\ar20_work\tcmono`.

> Round-2 continuation (new short-gap counterexamples, near-complete
> robustness, further L_x tests) is in `REPORT2.md` in this directory.
Inputs: `ar20_work/wild/REPORT.md`, `ar20_archive/AUDIT_REPORT.md`,
`ar20_archive/Ar20Endpoint.lean` (`Pcond`, `drow`, `Pcond_iff_rank_B`).
Everything below is exact GF(2) linear algebra on Python integers
(`monolib.py`); all computations are reproducible from this directory.

## 0. Bottom line

The deletion-monotonicity lemma, as a statement about **t-complete** sets,
is **not proved and not refuted**.  It is equivalent to a clean
witness-extension statement (Section 3), and its only observed failures
occur **outside** the t-complete class, where t-completeness is essential:

* For true prime-exponent targets `t` and `Allowed` sets `S ⊆ A_t` (no
  `B_t ⊆ S`) monotonicity is **FALSE**, both for max-deletion and for
  non-max deletion.  Explicit tiny certificates:
  - `t=88` (2t+3=179 prime), `S={14,38,62,83}`, `x=83` (max):
    `rank B(S,88)=3=|S|-1` (Pcond true) but
    `rank B(S\{83},88)=1<2=|S\x|-1` (Pcond false).
  - `t=145` (2t+3=293 prime), `S={38,52,119,122,133}`, `x=122`
    (`x<max S=133`): `rank B(S,145)=4=|S|-1` but
    `rank B(S\x,145)=2<3=|S\x|-1`.
  In both, `x` is a composite exponent (`2x+3=169=13^2`, resp.
  `247=13*19`), every element of `S` is Allowed, but `S` is far from
  t-complete (it misses 36 resp. 56 true prime exponents below t).
  Adding the missing true primes (`S ∪ B_t`) makes both S and S\x pass.
* Inside the t-complete class no counterexample was found: exhaustive
  enumeration of all t-complete sets to `t=300` (wild/tc combined), our
  own enumeration to `t=150`, random t-complete sets including the
  previously unsampled top-optional window, and audit-regime probes all
  pass; hence monotonicity holds there vacuously in the tested range.
* The D=2309 audit counterexample does **not** refute t-complete
  monotonicity: it is not 2330-complete, is not a counterexample to the
  claim at its immediate next true target 2317, and all single composite
  deletions from the two passing sets `S\{2254}`, `S\{83}` still pass
  (all 237 each, 474 tests).
* The natural extension proof fails for a concrete reason: the unique
  linear-algebra obstruction is injectivity of an explicit map
  `L_x: C_{S'} → F^{B(S,t)}`, and it is exactly injective (rank = dim)
  in the two counterexamples.  Without assuming something like TC/dense
  endpoint there is no reason for it to be non-injective.

## 1. Definitions / matrices (identical to the wild report and Lean)

True prime exponent: `x` with `2x+3` prime.  `B_t = {x<t: 2x+3 prime}`,
`A_t = {x<t: Allowed(x)}`, `Allowed(x)` = no `q∈{3,5,7,11}` with
`r_q<x` and `x≡r_q (mod q)`, `r_q=(q-3)/2`.
`S` is **t-complete** iff `B_t ⊆ S ⊆ A_t` (then `t>max S`).
`Pcond(S,t,D)` is the Lean `Pcond` with `D=max S`; equivalently the
`B(S,t)`-row matrix has rank `|S|-1`, where

```
B(S,t) = { 1<=k<=D : t-k ∉ S },
r_k^S(p) = [p+k∈S] + [p-k∈S],   p∈S,
```

and rows are summed over the pairs at distance k.  `Pcond` is exactly the
statement `ker = constants`; equivalently `rank = |S|-1`
(`Pcond_iff_rank_B`).  All ranks below computed as exact F2 ranks.

Note `t-completeness` forces `t` to be the least true prime exponent
`> D = max S` (if `D<t` and no true prime exponent is missing, none can
lie in `(D,t)`).

## 2. What was tested and what the tests say

### 2.1 Exhaustive t-complete enumeration

`tcomplete_enum.py` (all `S=B_t∪X`, `X⊆A_t\B_t`) for every true prime
exponent `62<=t<=150`: 129 sets, 160 single composite deletions, **0 TC
failures, 0 monotonicity failures**.  For `t<85`, `A_t=B_t` (no optional
elements), so the statement is vacuous there.  First non-vacuous target is
`t=85` (`A_85=B_85∪{83}`, both sets pass).
Sibling `tc` extended the exhaustive TC check to all true targets
`t<=300` (3.2M sets, 0 failures, `tc/REPORT.md`), so all
monotonicity instances in that range pass vacuously.
`all_t_enum.py` additionally enumerated t-complete sets at **every integer
t<=150** (not only true targets): only failures are `t=56,57,58` (the known
`S_30` small exceptions); every `t>=59` t-complete set passes.

### 2.2 Top-optional window, random sets, deletions

`topcomposite_probe.py`: all sets `B_t ∪ (subset of Allowed composites
> max B_t)` for true `t` up to 2330 pass (e.g. `t=2330`:
`B_2330∪{2329}` passes, rank 629 of 630; `A_2330` passes, 971 of 971).
`random_mono.py`: random t-complete `S` with optional inclusion
probabilities `.02..1`, including forced top optional points, at
`t=85..2330` (`monolib` exact ranks): 0 TC failures, 0 deletion failures.
`tcdense/REPORT.md`/`tc/REPORT.md` report dense endpoint to `t=7000`,
random t-complete sets at `t=1000..8002`, single additions, etc., all pass.

### 2.3 The D=2309 audit example (not t-complete at 2330)

`audit_mono_probe.py` reproduces: audit `S` n=861, D=2309,
`rank B(S,2330)=859<860` (fails), and at immediate next target
`t=2317`: `rank=860=861-1` passes (so `S` *is* 2317-complete and is not a
counterexample there).  Deleting the composite 2254 or 83 from the failing
set gives a **passing** set (`rank=859, n-1=859`); the reverse direction
(add a composite -> pass becomes fail) is the allowed direction of the
monotonicity statement.  From each of these two passing sets, deleting any
of the other 237 composite elements still passes (237+237 tests, 0 fails).
So the audit example is nowhere near a counterexample to monotonicity.

### 2.4 Counterexamples when t-completeness is dropped

`certificates.py`, log `certificates.out`:

```
t=88, 2t+3=179 prime, S={14,38,62,83}, D=83,
x=83 (composite exponent: 2x+3=169=13^2), all S Allowed.
  rankB(S,88)=3=|S|-1  -> Pcond true
  S\x={14,38,62}: rankB=1 < 2=|S\x|-1 -> Pcond false
  S is not 88-complete (missing 36 true prime exponents).
  S∪B_88 passes (n=40, rank 39), and so does (S∪B_88)\x.

t=145, 2t+3=293 prime, S={38,52,119,122,133}, D=133,
x=122 (composite: 2x+3=247=13*19), x<D, all S Allowed.
  rankB(S,145)=4=|S|-1 -> Pcond true
  S\x={38,52,119,133}: rankB=2 < 3 -> Pcond false
  S is not 145-complete (missing 56 true prime exponents).
  S∪B_145 passes (n=61, rank 60), (S∪B_145)\x passes.
```

So **both max-deletion and non-max-deletion** versions of monotonicity
fail without the completeness hypothesis; the "max issue" is not the only
obstruction.  Search scripts `rankjump_search.py`, `jump_hunt.py`,
`nonmax_search.py` found these (plus the max example `{14,38,62,83}` at
t=88 and a non-max one at t=203 `S={50,83,122,127,160}`, `x=83`).
`allowed_only_search.py` (only sets that pass were checked for failing
deletion) found 0 failures at t=85..349 with random dense sets, i.e. these
counterexamples are rare.

A supplementary exhaustive probe `nearcomplete_search.py` (`S=(B_t\R)∪X`,
`|R|<=k`) found no monotonicity failure at t=88 for missing-prime counts
`|R|=0,1,2,3` (2+78+1482+18278 passing sets), i.e. one has to be quite
far from complete to see the failure.  (Larger runs were not finished.)

## 3. Exact row relation and the obstruction map `L_x`

Fix `t>D`, `x∈S`, `x<D` (non-max deletion), `S'=S\{x}`, `A'=1_{S'}`
constant vector on `S'`.  Since `S'⊂S`,

```
B(S',t) ⊇ B(S,t).  In fact B(S',t) = B(S,t) ∪ {k0},  k0=t-x,
provided x ≧ t-D;  if x<t-D then k0>D and B(S',t)=B(S,t).
```

For `k∈B(S,t)` and `p∈S'` the rows differ by the pairs involving `x`:

```
r_k^S(p) = r_k^{S'}(p) + [p=x-k] + [p=x+k],
r_k^S(x) = [x-k∈S'] + [x+k∈S'] =: s_k =: L_x(A')_k.
```

Hence for `W'∈F^{S'}`, `c∈F2`, `W=W'+c e_x`:

```
<W, r_k^S> = <W', r_k^{S'}> + L_x(W')_k + c s_k,     k∈B(S,t),
where      L_x(W')_k := W'(x-k)+W'(x+k)  (0 outside S'/range).
```

Let `C_{S'} = {W' supported on S' : <W',r_k^{S'}>=0 for all k∈B(S',t)}`
(the kernel whose dimension is `|S'|-rank B(S',t)`).  Then for
`W'∈C_{S'}` and `k∈B(S,t)⊆B(S',t)` the first term vanishes and

```
W ∈ C_S  ⇔  L_x(W')_k = c·s_k  for all k∈B(S,t).
```

Since `s=L_x(A')`, choosing `c∈{0,1}` gives:

> **(Extension criterion, exact).** For `x<D`,
> `∃ W∈C_S \ constants  ⇔  ∃ W'∈C_{S'}\{0,A'\}` (or `W'=A'` when
> `L_x(A')=0`) such that `L_x(W')∈{0,L_x(A')}`.
> If `dim C_{S'}≥2` (i.e. `Pcond(S')` fails) this is equivalent to
> `ker(L_x|_{C_{S'}}) ≠ {0}`; if `L_x(W')=L_x(A')` one replaces `W'` by
> `W'+A'` (still nonzero and in `C_{S'}`), so in both cases a witness
> exists iff `L_x` is **not injective** on `C_{S'}`.
>
> Therefore monotonicity (for all t-complete `S`, `x∈S\B_t`, `x<D`) is
> equivalent to the purely linear statement
> **`L_x: C_{S'} → F^{B(S,t)}` is never injective on a t-complete `S'`
> with `dim C_{S'}≥2`.**

In the non-max counterexample (t=145, x=122<D) the obstruction is realised
literally: `S'={38,52,119,133}`, `dim C_{S'}=2` (basis `{38,133}`,
`{52,119}`), `|B(S,t)|=128`, and `rank(L_x|C_{S'})=2` (injective), so no
witness can be extended and `Pcond(S)` can hold while `Pcond(S')` fails.
For the t=88 max-deletion example the reduction above does not strictly
apply (D changes); the analogous rank computation on `B(S,t)` (79
distances) still gives `dim C_{S'}=2`, `rank L_x=2`.  (At t=88,
`S'={14,38,62}` has `C_{S'}` basis `{14,62}`, `{38}`.)

For the max-deletion case `x=D` (so `D'=max S'<D`) the row sets are
different in two ways (the `k∈(D',D]` rows of `B(S,t)` disappear and `D`
changes in all `d_k`), so the above `L_x` criterion needs a separate
analysis; we did not find a clean reduction.  The t=88 counterexample is a
max deletion while the t=145 one is a genuine non-max deletion, so neither
variant is rescued by dropping completeness.

## 4. Status, logical relations, recommendation

* TC (all t-complete `S` pass at t) ⇒ monotonicity, trivially.
* Dense endpoint `Pcond(A_t,t)` + monotonicity ⇒ TC (delete `A_t\S`
  one point at a time; the order must include max-deletion steps if
  `max A_t ∉ S`).
* Neither premise is proved.  Monotonicity is not a formal consequence of
  `Pcond` + Allowedness + `2t+3` prime (Section 2.4).  No proof was found.
* The exact proof obligation is Section 3's non-injectivity statement; it
  is non-vacuous only if there exists a t-complete failing `S'` (i.e. only
  if TC fails), because `Pcond(S')` is by definition `dim C_{S'}=1`.
  So the criterion cannot be checked on t-complete sets without already
  knowing TC's conclusion; a proof has to establish the non-injectivity
  structurally (using `B_t⊆S'` and `S'⊆A_t`).  No such structural argument
  was found; the "naive Schur complement" is the matrix for `M_S` bordered
  by the column `x`, and its Schur complement is exactly the map `L_x`
  above, which is invertible in the counterexamples.
* The D=2309 counterexample is not a counterexample to TC-complete
  monotonicity: its failure needs target 2330 while `S` is only complete
  up to 2317; at 2317 it passes; the passing single deletions from it stay
  passing under all further single composite deletions (474 tests).

## 5. Files (all in `F:\GoldBach\markel-lean\ar20_work\tcmono`)

* `monolib.py` — exact F2 row/rank toolkit (`allowed`, `rowdict`,
  `rankB`, `pcond`).
* `certificates.py`, `certificates.out` — the two counterexample
  certificates, C-space and `L_x` rank, completion by `B_t`, audit facts.
* `tcomplete_enum.py` — exhaustive t-complete enumeration to t=150.
* `all_t_enum.py` — same for all integer t to 150 (only 56,57,58 fail).
* `topcomposite_probe.py`, `random_mono.py` — top-window and random tests.
* `audit_mono_probe.py`, `audit_mono_probe.out` — D=2309 probes (474
  deletion tests).
* `gen_search.py` — arbitrary small-set monotonicity failures (context).
* `rankjump_search.py`, `jump_hunt.py`, `jump_hunt2.out`,
  `nonmax_search.py` — random searches for rank jumps and failures.
* `nearcomplete_search.py`, `nearcomplete_search.out` — missing-prime
  threshold probe.
* `axis_scan.py` — quasi-reflection axes `c=2307+1155k` at their immediate
  next true target (all pass; no TC failure).
