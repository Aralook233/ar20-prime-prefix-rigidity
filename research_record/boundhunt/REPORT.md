# boundhunt: failure-localization bound for actual-prefix `Pm` — DEAD record

Date: 2026-12-20.  Agent: `ar20-boundhunt`.
Work dir: `F:\GoldBach\markel-lean\ar20_work\boundhunt`.

Inputs read: `ar20_archive/README.md`, `ar20_work/minactual/REPORT.md`,
`ar20_work/longrun/REPORT.md`, `ar20_work/tc/REPORT.md`,
`ar20_work/tcdense/REPORT.md`, `ar20_largecheck/REPORT.md`, and the actual
failure/witness data in `minactual/summary_small.out`, `candidates.out`,
`actual_data.py` (recomputed here), plus the D=2309 long-run chain and the
cegis examples.

## 0. Bottom line

**Feasibility: low; no valid failure-localization obstruction was found.**

* The actual `Pm` failures are `m = 9..24, 26..29` (`m=25` passes), and
  `Pm` is true for `m=30..100000` (the range is taken from the lead; I
  independently recomputed exact GF(2) ranks for `m=30..1000`, all true).
* For `m=9..22` the failure is **forced by row counting alone**:
  `|B_m| < n_m-1`.  For the last six actual failures `m=23,24,26,27,28,29`
  one has `|B_m| >= n_m-1` and the failure is a genuine rank dependency.
  Thus the only data-visible "localization" is the tiny-`m` count regime; it
  disappears after `m=23`.
* I tested concrete candidate formulas (row-count/density thresholds,
  trailing prime-gap window sums, reflection-overlap thresholds, the
  defect-code minimum weight, distance-graph connectivity, short-distance
  row windows).  The natural general implications are refuted, and the two
  numeric survivors are fitted size/gap/reflection thresholds with no proof
  mechanism.
* A useful new negative certificate: a **PrimeComplete, Allowed** set
  containing `S30` (built by the quasi-reflection construction at
  `c=10392, D=10387`) has `Pcond` failures with `|B|/n = 2.018..2.048`.
  This kills the natural linear row-count obstruction `|B|<2n` already
  inside the longrun chain's hypothesis class.  A second, non-PrimeComplete
  Allowed set at `c=3462, D=3457` reaches `|B|/n = 2.8085`.
* The longrun 832-step P-true chain still refutes every purely chain-level
  localization: P-truths, full-row rigidity, admissible/Allowed/generic
  PrimeComplete predicates for 832 consecutive steps do not force the next
  P-truth.  A valid proof must use *actual prime-exactness* (the absence of
  non-prime-exponent points) in a much stronger quantitative way.

Everything below is exact integer/F2 computation in the new scripts under
`boundhunt/`; no archive or Lean file was modified.

---

## 1. Actual failure data (recomputed here)

Notation: `n_m=m-1`, `D_m=(p_m-3)/2`, `g_m=D_{m+1}-D_m=(p_{m+1}-p_m)/2`,
`B_m={1<=k<=D_m : D_{m+1}-k not in S_m}`,
`E_m={1<=k<=D_m : D_{m+1}-k in S_m}` and
`|B_m|=D_m-n_m+s_m`, `s_m=|S_m cap [0,g_m-1]|`.
`rankB=rank{r_k:k in B_m}`; deficiency `delta=(n-1)-rankB`; `nullB` is
`dim ker B` (= `delta+1`).  `min|T|` is the minimum defect weight
`|T_w|={1<=k<=D:<w,d_k>=1}` over normalized nonconstant witnesses `w`.

```
 m  n   D   t  g  |B| rankB n-1 delta nullB numW min|T|
 9  8  10  13  3    5    5   7    2     3    3      3
10  9  13  14  1    5    5   8    3     4    7      4
11 10  14  17  3    7    7   9    2     3    3      2
12 11  17  19  2    8    8  10    2     3    3      4
13 12  19  20  1    8    8  11    3     4    7      4
14 13  20  22  2    9    9  12    3     4    7      4
15 14  22  25  3   11   11  13    2     3    3      4
16 15  25  28  3   13   13  14    1     2    1      6
17 16  28  29  1   13   13  15    2     3    3      4
18 17  29  32  3   15   14  16    2     3    3      4
19 18  32  34  2   16   15  17    2     3    3      7
20 19  34  35  1   16   15  18    3     4    7      6
21 20  35  38  3   18   18  19    1     2    1      8
22 21  38  40  2   19   19  20    1     2    1      8
23 22  40  43  3   21   19  21    2     3    3      9
24 23  43  47  4   23   21  22    1     2    1      6
25 24  47  49  2   25   23  23    0     1    0      -
26 25  49  50  1   25   23  24    1     2    1     10
27 26  50  52  2   26   24  25    1     2    1     11
28 27  52  53  1   26   24  26    2     3    3     12
29 28  53  55  2   27   26  27    1     2    1     12
```

Sources: `actual_data.py` / `actual_data.out` / `actual_data.json`
(witnesses, weights, support and defect data included there).
`m=9..22` have `|B_m|<n_m-1`: failure is automatic.  At `m=23,24,26..29`
`|B_m|>=n_m-1` but `rankB<n_m-1`; explicit nullspace witnesses are listed
in `actual_data.out` (weights 6..15, defect weights 6..16).

No two-valued witness statistic is universal: normalized witnesses include
support at `1` (e.g. m=26), support away from `1`, localized and
non-localized supports (`minactual` table), minimal weights 2..15, minimal
`|T|` 2..12, and non-tight witnesses only for `m=9..29`.

## 2. Actual truth side: exact ranks and a sufficient short-window rank

`truth_scan.py M` recomputes `rankB` for every actual prefix `m=30..M`.
`truth_scan_1000.out` / `truth_scan.tsv`: **0 failures in 30..1000**.
`|B|/n` grows from 1.06897 (m=30) to 2.9667 (m=1000).

There is a natural *sufficient* window inequality (not an implication from
failure): let `R_m(L)=rank{r_k : k<=L, t_m-k not in S_m}` and let
`L*(m)` be the first `L` with `R_m(L)=n_m-1`.  For every `m=30..1000`,
`L*(m)` exists and

```
max_m L*(m)/n_m = 1.9375  (at m=33),   L*(1000)=1292 (2n=1998).
```

So for all checked actual prefixes the `B`-rows with distances only in
`[1,2n]` already span.  This is a candidate lemma ("short-distance window
suffices") but I have no proof and no prime-gap link.  A hypothetical
failure would have `R_m(L)<=n-2` for every `L`, i.e. an abnormal short
window; the data give no mechanism to force or exclude that.

Whole-range sieve check `gap_ratio_100k.py` (no rank computations):
`D_100000=649853`, and over `m=30..100000`

```
min_m |B_m|/n_m = 39/30 at m=30;  |B|/n > 2 for all m >= 187
(last m with |B|/n <= 2 is m=186);
min_{(sum_{j=m-15}^m g_j)} over m=30..100000 = 39 at m=31.
```

(The last statistic is the 16-half-gap window ending at the next prime;
see Candidate C3 below.)

## 3. Known non-actual counterexample tests

`LONG` = longrun's D=2309 C_PC set (861 elements) and its 832-step
P-true chain.  `PC-LARGE` = full quasi-reflection construction at
`c=10392,D=10387` (`primecomplete_large_ratio.py`).  `ALLOW-LARGE` =
truncated allowed-base quasi-reflection set at `c=3462,D=3457`
(`counterexample_c3462.py`).

| object | n | D | t | g | |B| | rankB | target | |B|/n | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| LONG chain final | 861 | 2309 | 2330 | 21 | 1461 | 859 | 860 | 1.6969 | Pcond false; Rigid; 832 prior P-true |
| LONG at t=2693 | 861 | 2309 | 2693 | 384 | 1600 | 859 | 860 | 1.8583 | Pcond false |
| PC-LARGE t=10409 | 3446 | 10387 | 10409 | 22 | 6954 | 3444 | 3445 | 2.018 | **PrimeComplete, Allowed, S30 subset, admissible** |
| PC-LARGE t=10694 | 3446 | 10387 | 10694 | 307 | 7059 | 3438 | 3445 | 2.048 | same class |
| ALLOW-LARGE t=3479 | 940 | 3457 | 3479 | 22 | 2530 | 935 | 939 | 2.6915 | Allowed; NOT PrimeComplete |
| ALLOW-LARGE t=3749 | 940 | 3457 | 3749 | 292 | 2640 | 935 | 939 | 2.8085 | same set |
| dir19_S44 | 44 | 98 | 115 | 17 | 63 | 42 | 43 | 1.4318 | small known Pcond failure |
| dir19_S29a | 29 | 64 | 67 | 3 | 38 | 27 | 28 | 1.3103 | small known Pcond failure |

The 832 P-true chain steps are in `longrun/chain_cpc.out` and were not
recomputed here.  The D=2309 fixed witness `W0` has `|W0|=12`, `T` has 8
elements, `T subset E`, non-tight.  Its reflection-overlap fraction is
`856/861 = 0.9942`; its trailing-16 element-gap sum (analogue of C3, no
"next" term) is 37.

`PC-LARGE` details: `base={r<=D:2r+3 prime}` (2340 elements),
`S=base union {c-r: r in base, 0<=c-r<=D, Allowed(c-r)} union {D}` with
`c=10392,D=10387`.  It contains S30, all its elements are Allowed, and it
is PrimeComplete by construction.  `t=10409` is admissible.  The scan of
`t in (D,D+400]` was stopped after 12 failing admissible targets up to
`t=10694`; all were Pcond faults.  Full log: `primecomplete_large_ratio.out`.

`ALLOW-LARGE` details: `base={r<=1129: Allowed(r)}`,
`S=base union {c-r: r in base, 0<=c-r<=D, Allowed(c-r)} union {D}` with
`c=3462,D=3457`.  It is Allowed (`all(Allowed(x))` asserted) but is not
PrimeComplete.  In the 122 admissible targets `t in (3457,3757]` there were
14 Pcond failures; `t=3479..3749`, all with `|B|/n` 2.691..2.8085.
This set arose from a probe with a too-small prime test; it is certified
independently in `counterexample_c3462.py`.

## 4. Candidate formulas and verdicts

I write `fail(m)` for `not (Pcond(S_m,D_{m+1},D_m))`.

### C1 (pure row count).  `fail(m) => |B_m| <= n_m-2`.
Refuted by the actual failures `m=23,24,26,27,28,29` (and by all large
counterexamples).  DEAD.  This is the only "automatic" mechanism and it is
exactly the `m<=22` regime.

### C2 (linear density threshold).  `fail => |B_m| < C n_m` for a constant C.
Refuted for every `C <= 2.8085` by `ALLOW-LARGE`; refuted already for
`C=2` (and any `C<=2.048`) by the **PrimeComplete** `PC-LARGE` failures.
Any remaining constant `C>2.8085` is a pure size/density threshold; it has
no proof, and actual `Pm`-true prefixes with `|B|/n < C` exist for all
small `m` (e.g. C=3 would cover m=30..1010), so it would not be a
discriminating obstruction without an actual derivation.  DEAD as a
chain-level/Allowed-class obstruction.

### C3 (prime-gap window).  Define `G16(m)=sum_{j=m-15}^m g_j`.
`fail(m) => G16(m) <= 38` was the **only concrete window inequality that
separated all actual failures from all actual truths**:

* actual failures `m=17..24,26..29`: max `G16 = 37` (at m=24);
  actual truths `m=30..100000`: min `G16 = 39` (at m=31).
* it passes LONG (element-gap analogue 37), dir19_S44 (36),
  ALLOW-LARGE (33), PC-LARGE (33), and all 37 admissible small failing
  pairs (`last16 <= 36`).
* but it is **refuted as a general Pcond statement by dir19_S29a**
  (`S30\{13} union {64}`, n=29, t=67), whose last-16 gap sum is 42 > 38.
  Restricting to `|S|>=30` avoids this one counterexample, but no proof or
  mechanism is known; it is a size/density artefact (failures are early).
* It would be "reachable by explicit prime-gap bounds" in principle:
  `G16<=38` means `p_{m+1}-p_{m-15}=2 G16 <= 76`, i.e. 16 primes in an
  interval of length 76.  Standard explicit upper bounds for
  `pi(x+h)-pi(x)` (equivalently explicit prime-count bounds) rule this
  out for all large `x`, leaving a finite check.  But the implication
  `fail => G16<=38` itself is unproved and backwards (denser primes are
  not expected to make spanning easier nowhere...).  No derivation found.

Other window lengths `W=14..28` similarly "separate" the actual failure
set from actual truths (because gaps grow), but all are refuted by
S29a/S44 or are arbitrary fitted thresholds.  The trailing-gap statistic
is not a genuine invariant: it is an increasing function of `m`.

### C4 (reflection overlap).  `rho(S)=max_c |{p in S:c-p in S}|/|S|`.
`fail => rho(S_m) >= 12/19 = 0.631579` passes every known Pcond failure
tested:

* actual failures m=9..29: min rho = 12/19 at m=20; all >= 0.6316;
* actual truths: m=30 0.8276, m=50 0.7755, m=100 0.6465, m=200 0.6432,
  m=500 0.6172, m=1000 0.5365 (so this would only exclude large m);
* LONG 0.9942; PC-LARGE 0.9988; ALLOW-LARGE 0.996; S29a 0.828; S44 0.909;
  all 37 small failing pairs min 0.6316.
This survives all tests but has no derivation.  Bounding `rho` from above
for actual primes is a Goldbach-representation/sieve count (not a
prime-gap bound), so it does not give the requested "explicit prime-gap"
route.

### C5 (defect-code minimum weight).  `F(m)=min_{w nonconstant} |T_w|`.
`fail(m) => F(m) <= |E_m|=n_m-s_m`, because the failing witness has
`T_w subset E_m`.  This is a tautology; the lower bound `F(m)>|E_m|`
would imply Pm.  Fresh_attack already showed `|T_w|<=|E|` does not imply
containment in E (at m=30 weights 8..10 occur but leave E).  No usable
bound on F found.  DEAD as an obstruction.

### C6 (distance-graph connectivity).  `rankB <= n - c(H_B)` for the graph
on S with edges of length in B.  All actual failures `m=9..29` have
connected `H_B` (also LONG), so this bound gives nothing; only m=3,5,7
failures are disconnected.  DEAD.

### C7 (short-window rank inequality).  `R_m(2n_m)=n_m-1` holds for all
actual `m=30..1000` (Section 2) and is a concrete sufficient condition.
A hypothetical failure would force the abnormal earlier region
`R_m(L)<=n-2` for all `L`, in particular all `L<=2n`.  But nothing
derives this from failure, and no prime-gap proof is known.  Candidate
lemma only, no obstruction.

### C8 (tightness/localization).  Already refuted in `minactual`:
`T_w subset E` does not force `T=t-W`; non-localized witnesses occur
(e.g. m=11,15,16,...); all actual failures m=9..29 are non-tight.
DEAD (restatement).

## 5. Why "none exists from the data" (what is and is not shown)

Strictly, the data cannot enumerate all formulas `F(m)`.  What is shown:

1. **No purely chain-level localization.**  The 832-step P-true chain
   gives a full model of P-truths + generic arithmetic predicates ending
   in a P-failure.  Adding `PC-LARGE` shows even `|B|/n>2` /
   `PrimeComplete` does not rescue a density threshold.  Any successful
   obstruction must use a stronger prime-exact fact than all predicates
   used by longrun/cegis/tc.
2. **Every empirical separator of actual failures (`m<=29`) from actual
   truths (`m>=30`) is a size/gap/reflection proxy.**  Failures live in
   the dense small-`m` regime: `|B|/n<=0.964` for all actual failures,
   `>=1.069` for all actual truths; 16-gap sums grow with `m`; reflection
   overlap decays with `m`.  The tests of C2-C4 show these are not stable
   invariants: non-actual Pcond failures exist with `|B|/n` up to 2.8085,
   and the gap-window threshold is refuted by S29a.
3. **The data-visible localization is only C1.**  Failure is forced by
   row count for m=9..22; from m=23 on there are enough rows and failures
   are genuine accidental rank dependencies.  No invariant of the earlier
   index region (gaps, ranks, overlaps, defect sizes, witness support)
   was found to imply a later failure.

**Honest conclusion:** this line is DEAD for an explicit localization
bound.  The only candidates left are unproved numeric threshold
inequalities (C3 restricted to `|S|>=30`, C4), and neither is derivable
from the existing algebra; both are almost certainly size artefacts.
A real proof would need a new inverse theorem (e.g. "low-density
P-failure implies large reflection overlap", the fresh_attack suggestion)
or a direct lower bound on the defect-code weight, neither of which is
available.

## 6. Files (all new, under `boundhunt/`)

* `pmlib.py` — exact F2 utilities: sieve/prefix builder, `rows_all`,
  `rank_rows`, `rref_null`, `norm_witnesses`, `Bset`, `Eset`.
* `actual_data.py`, `actual_data.out`, `actual_data.json` — actual failure
  witnesses and statistics for m=3..29.
* `truth_scan.py`, `truth_scan_150.out`, `truth_scan_1000.out`,
  `truth_scan.tsv` — exact Pm truth and `L*` short-window thresholds
  m=30..1000.
* `failures_stats.py`, `failures_stats.out`, `failures_stats.json` —
  stats for actual failures, 37 admissible small pairs, cegis B failures,
  D=2309.
* `connectivity.py`, `connectivity.out` — distance-graph connectedness.
* `reflection_overlap.py`, `reflection_overlap.out` — reflection overlap
  for actual m=9..1000 and D=2309.
* `gap_ratio_100k.py`, `gap_ratio_100k.out` — full sieve scan of
  `|B|/n` and trailing-16 half-gap sums over m=30..100000.
* `counterexample_c3462.py`, `.out`, `.json` — Allowed non-PrimeComplete
  large-row-count Pcond failures (max `|B|/n=2.8085`).
* `primecomplete_large_ratio.py`, `.out` — PrimeComplete quasi-reflection
  failures at c=10392 (`|B|/n=2.018..2.048`); scan was stopped after 12
  recorded failing targets.
* `REPORT.md` — this report.

No archive/Lean source was changed.
