# cegis: counterexample-guided synthesis of a positional invariant for actual-prefix `Pm`

Date: 2026-12-19.  Work dir: `F:\GoldBach\markel-lean\ar20_work\cegis`.
Agent: ar20-cegis.

## 0. Bottom line

**Feasibility: low.**  A broad, systematic scan of ~120 positional features
(size, gaps, autocorrelation, difference-set statistics, reflection
symmetry, residue counts, range counts, prime-baseline comparisons) plus a
CEGIS loop over threshold/interval hypotheses produced **no structural
invariant with any bearing on `Pm`**.

What did separate:

* **Set level (positives `S_m`, m=30..130; 13 documented negative sets).**
  Exactly 3 of 119 features have their *training-positive interval*
  exclude all 13 negatives: `prime_exact`, `prime_jaccard`, and
  `pi_ratio = n / pi(2D+3)`.  The first two are definitional ("S is exactly
  the shifted-prime set up to D").  `pi_ratio` is their mild relaxation:
  its interval is `[29/30, 499/500]` after CEGIS validation to m=500, and
  the lower endpoint is just the value at `S_30` (`(m-1)/m`).  As validation
  is pushed further the upper endpoint rises to 1; the candidate is
  `0.9667 <= n/pi(2D+3) < 1`, i.e. "S has almost the prime count".  It is a
  density proxy, not a positional/structural invariant; it is not
  necessary for Pm (`Pm(25)` is TRUE while its `pi_ratio = 24/25 < 29/30`).
* **All actual prefixes as positives (m=9..130).**  Only the two
  definitional features separate; `pi_ratio` no longer does (the m<30
  prefixes widen its interval past several negatives).  No non-definitional
  feature separates in this reading.
* **Pair level (positives `(S_m, stepPoint m)`, m=30..130; 37 admissible
  Pcond-failure pairs, all at m<=29).**  Six features separate:
  `pair_Bsize`, `pair_B_max_c`, `pair_sum_c_B`, `pair_B_mod{3,5,7}_min`.
  All are scale / B-size statistics (e.g. `pair_Bsize >= 31`); they say the
  pair is "not tiny" and survive held-out validation to m=300 only because
  the upper ends of the intervals keep growing.  The remaining 20 pair
  features (gaps, fractions, reflection overlap, ...) have overlapping
  positive/negative ranges and no single one separates.
* **Conjunction search.**  Among all 209 non-definitional single-feature
  atoms (both one-sided and interval directions) the only size-1 cover is
  `pi_ratio`'s interval.  Without `pi_ratio`/`prime_*`, every size-2 cover
  uses `excess_nonprime = 0` ("S contains no non-prime exponent") together
  with a density/gap bound -- still definitional-plus-density.  A conjunction
  of purely structural features cannot cover the negative set at all,
  because the three `line5_*_plus83` negatives are only outside the
  positive range in 4--5 features: `excess_nonprime`, `pi_ratio`,
  `prime_exact`, `prime_jaccard` (and `autocorr_max_over_n` for one of
  them).

Random/adversarial tests found no counterexample to the surviving density
candidates, but they also show why such a "no counterexample" is weak:
Pcond failures are rare special objects.  Random allowed sets at
`t=stepPoint(m)` passed Pcond in 1800/1800 cases (m=40..100, three density
bands), 1/300 random admissible pairs failed, and random high-`pi_ratio`
allowed sets passed at `t=stepPoint(m)` in 720/720 cases (m<=80) and 72/72
(m up to 345).  So the negative examples are structured constructions, not a
dense failure region; matching them with a scalar threshold is fitting, not
understanding.

**No candidate came with a plausible implication or route to Pm.**  The only
survivors are (i) the definition of the actual-prefix family, (ii) a
cardinality/density proxy fitted to the m>=30 boundary, or (iii) raw-size
artifacts at pair level.  None encodes the labelled difference-set
information that finstate showed is what a transition argument needs.
These are fitted predicates, **not** an invariant and not a proof.

---

## 1. Objects and examples

Definitions re-implemented independently from Lean (`ar20core.py`):
`S_m = {(p_i-3)/2 : i=1..m-1}`, `topPoint m = sup S_m`, `stepPoint m =
(p_m-3)/2 = topPoint(m+1)`, `d_k` = distance-row bitmask,
`Bset(S,t) = {k in [1,sup S] : t-k notin S}`, and
`Pcond(S,t,sup S) <=> rank{d_k : k in Bset(S,t)} = |S|-1`.
`Pm m = Pcond(S_m, stepPoint m, topPoint m)`.

Validation of `ar20core.py` against the archive: `S_30` equals the reported
list; Pm at the actual next exponent fails for m in {9,...,24,26,27,28,29}
and holds for m=25 and for every 30<=m<=130 (matches AUDIT_REPORT §4);
all negative ranks below reproduce the reports exactly.

### Positives

* training: `S_m`, m=30..130 (101 sets; Pm passes for all, recomputed).
* held-out: `S_m`, m=131..500 (370 sets) for CEGIS validation.
* (variant) all actual prefixes m=9..130.

### Negatives (13 sets; all re-verified by recomputed rank)

| name | n | D | t | rankF* | rankB | target | note |
|---|---:|---:|---:|---:|---:|---:|---|
| dir19_case1_S41_minus64 | 39 | 88 | 89 | 37 | 38 | 38 | F* fails; dir19 2.1 |
| dir20_case2_S30_74_94_95 | 32 | 95 | 98 | 30 | 31 | 31 | F* fails; dual {10,47} |
| dir20_case3_S30_68_74_94_95 | 33 | 95 | 98 | 31 | 32 | 32 | F* fails |
| dir20_case4_S30_74_83_94_95 | 33 | 95 | 98 | 31 | 32 | 32 | F* fails; contains rough 83 |
| dir20_case5_S30_68_74_83_94_95 | 34 | 95 | 98 | 32 | 33 | 33 | F* fails |
| dir20_case6_S30_plus10 | 39 | 97 | 98 | 37 | 38 | 38 | F* fails |
| dir19_S29a_S30_minus13_plus64 | 29 | 64 | 67 | 27 | 27 | 28 | B fails |
| dir19_S43_missing25 | 43 | 98 | 104 | 41 | 42 | 42 | B fails |
| dir19_S44 | 44 | 98 | 115 | 42 | 42 | 43 | B fails; weight-4 dual |
| line5_S39_plus83 | 39 | 83 | - | - | - | 38 | R fails (not near t) |
| line5_S40_plus83 | 40 | 85 | - | - | - | 39 | R fails |
| line5_S44_plus83 | 44 | 95 | - | - | - | 43 | R fails |
| dir21_reflection_D2309 | 861 | 2309 | 2330 | 859 | 859 | 860 | C_PC/C_B counterexample |

(The six dir20 rows are exactly the six F*-failure sets of dir20_rough
REPORT table §2.  `rankF*` is the rank of the `Fstar` rows; for the last
three negatives t is absent because only the all-residue condition R was
reported to fail.)

Pair-level negatives for Pcond were generated by exact computation:
for m=9..29 all admissible t in (D,2D] with rankB < n-1 -- 37 pairs,
including the 20 actual-step failures (S_m, stepPoint m), m=9..24,26..29.
Also 4 inadmissible failures: (S_30,56),(S_30,57),(S_30,58),(S_34,75).
*Not* Pcond-failures (checked): the R_inf-bad admissible t values
(S_31,137), (S_33,1219), (S_34,893), (S_38,802), (S_39,487), (S_41,655),
(S_30,167) all PASS Pcond; and S_30 at t=68 (the N-failure) also passes
Pcond (rank 28 = n-1).  Those are negatives only for the stronger
R_inf / N criteria, not for Pm-type Pcond.

---

## 2. Feature library (119 set features, 26 pair features)

All exact integers/floats computed from S (or (S,t)); details in
`features.py`.

* **basic** n, D, density, average gap, `n*log D / D`, `log D / avg gap`,
  `pi_ratio = n/pi(2D+3)`.
* **gap** max/min/mean/var, max/logD, max/mean, distinct-gap count/entropy,
  counts of gaps equal to 1,2,3,4,6, big-gap count, longest consecutive run.
* **autocorr** c_k = |S cap (S-k)| for k=1,2,3,4,6; max c_k and max/n;
  sum c_k; additive energy sum c_k^2 (raw and normalised);
  #k with c_k>=2, c_k>=3, c_k=0; number of 3-term APs.
* **diffset** |(S-S) cap [1,D]|, missing differences, density of differences,
  |S+S| and sumset fraction.
* **refl** max_c |S cap (c-S)| and /n, max reflection-pair count and centre,
  #centres with overlap >= n/2.
* **mod** for q=3,5,7,11: max/min count, #zero residues, chi-square;
  mod 1155: hit/max/zero counts over the 480 admissible classes;
  #classes and max count for M in {15,21,33,35,55,77,105,165,231,385,1155}.
* **range** dyadic counts (<=D/2, <=D/4), top-window counts at width
  5,10,16,32,64, counts <= 10,20,30,56.
* **primex** miss_prime = #{x<=D: 2x+3 prime, x notin S};
  excess_nonprime = #{x in S: 2x+3 not prime}; prime_exact; prime_jaccard;
  miss_allowed; excess_notallowed; allowed_ratio.
* **pair** g=t-D, g/D, g/logD, admissibility flag, #deleted rows
  {t-s in [1,D]}, |B| and normalisations, |S cap [0,g]|, reflection overlap
  r_t at centre t, sum c_k over B / over deleted rows, #zero rows in B,
  #c_k=1 rows in B, max c_k in B, residue histogram min/zeros of B mod
  3,5,7,11.

---

## 3. CEGIS protocol

Hypothesis family (single-feature interval): for a feature f, the predicate
`lo <= f(S) <= hi`.  For a labelled pool (P,N):
* **fit**: for each feature take the tight interval `[min_P f, max_P f]`;
  candidate iff it excludes every negative (value outside the interval).
* **validate**: test the candidate on the held-out actual prefixes
  m=131..500; if a held-out positive violates the interval it is a
  counterexample.
* **add**: add the first counterexample to P and refit.

One-sided thresholds `f <= max_P f` / `f >= min_P f` and conjunctions of
such atoms were screened separately (`screen.py`, and inline combination
search recorded in §4).

---

## 4. Set-level results

### 4.1 Screening on training positives (m=30..130)

* 119 features, 13 negatives.  **One-sided** separators: only
  `prime_exact` and `prime_jaccard` (both "S equals the shifted-prime set").
* **Interval** separators: the same two plus `pi_ratio`.
* Exclusion-count histogram (how many negatives a feature's positive interval
  rejects): 0:22, 1:54, 2:15, 3:4, 4:5, 5:5, 6:4, 7:1, 8:4, 9:2, 13:3.
  Top: `pi_ratio` 13, `prime_exact` 13, `prime_jaccard` 13,
  `excess_nonprime` 9, `miss_prime` 9, `sumset_frac` 8, `n_logD_over_D` 8,
  `logD_over_avg_gap` 8, `cnt_le_quarter_frac` 8, `gap_max_over_mean` 7,
  `gap_max_log` 6, `gap_max` 6, `gap_distinct_frac` 6, `cnt_gt_half` 6...
* Per-negative "how many of the 119 features exclude it": reflection D2309
  77; dir20 cases 28,28,26,24,14; dir19 cases 23,7,14; line5 cases 4,4,5;
  dir19 case1 7.  So the **hardest negatives are the line5 sets
  `S_prefix ∪ {83}`**: they are structurally indistinguishable from actual
  prefixes under 115 of 119 features; only prime-exact/density features
  (`excess_nonprime`, `pi_ratio`, `prime_exact`, `prime_jaccard`) reject
  them (one also has enlarged `autocorr_max_over_n`).

### 4.2 The CEGIS loop (interval family)

`cegis_intervals.py 500` (result `cegis_intervals_result.json`):
371 iterations.  Every iteration the candidate set was exactly
{`pi_ratio`, `prime_exact`, `prime_jaccard`}; `pi_ratio` was killed by the
next held-out prefix at each step (threshold upper end rises 129/130 ->
130/131 -> ... -> 499/500), while the two definitional features survive
trivially (interval [1,1]: value 1 on every positive; no negative attains 1).
Final P = m=30..500 (471 sets), N unchanged (13).  Final survivors:

```
pi_ratio        [0.966667, 0.998]       (= [29/30, 499/500])
prime_exact     [1, 1]
prime_jaccard   [1, 1]
```

Extending validation beyond 500 does not stabilize `pi_ratio`: for actual
prefixes `pi_ratio = (m-1)/m` exactly (since pi(2*topPoint(m)+3) = m), so
the upper endpoint must grow to 1.  In the limit the candidate is
`29/30 <= n/pi(2D+3) < 1`.  Its content: either S is prime-exact, or S has
between 96.7% and 100% of the shifted-prime count below 2D+3.  The lower
endpoint `29/30 = pi_ratio(S_30)` coincides with the smallest m of the
positive pool; this is fitted to the m>=30 start, not derived.

### 4.3 Conjunction search

Atoms used: for every feature, the one-sided atoms `f >= min_P f`,
`f <= max_P f` and the interval atom `min_P f <= f <= max_P f` (all true
on training positives).  Results:
* size-1 covers of all 13 negatives: only `pi_ratio` interval,
  `prime_exact`, `prime_jaccard` (and their one-sided versions for the
  latter two).
* without those three, size-2 covers: 12, every one of the form
  `excess_nonprime <= 0` AND (density-type bound: `logD_over_avg_gap >=
  1.945`, `n_logD_over_D >= 1.980`, or `miss_prime <= 0`).  I.e. again
  "S is a subset of the shifted primes with prime-like density".
* Without `excess_nonprime` and `miss_prime`, **no** conjunction of the
  remaining structural atoms covers the line5 negatives (their values lie
  inside the positive range for every structural feature).

### 4.4 Variant: all actual prefixes (m=9..130) positive

Only `prime_exact` and `prime_jaccard` separate (one-sided and interval).
`pi_ratio`'s interval becomes `[8/9, 129/130]`, which contains several
negatives (S29a 0.906, S43 0.935, case1 0.951, S44 0.957), so it is not a
separator in this reading.  Conclusion is unchanged.

---

## 5. Pair-level results

Training positives: 101 pairs `(S_m, stepPoint m)`, m=30..130.
Negatives: 37 admissible Pcond-failure pairs.

* One-sided separators (positives higher): `pair_Bsize` (>=31),
  `pair_B_max_c` (>=11), `pair_sum_c_B` (>=193), `pair_B_mod3_min` (>=6),
  `pair_B_mod5_min` (>=4), `pair_B_mod7_min` (>=3).
* Interval separators on training: the same six.
* After adding held-out positives m=131..300: still the same six intervals
  (their upper endpoints grow to pair_Bsize 696, pair_sum_c_B 27872,
  pair_B_max_c 94, mod minima 180/122/89).  All six are raw-size or B-size
  statistics; they exclude the negatives because the negatives live at
  small m.
* **Scale-free features do not separate**: e.g. `pair_g` ranges pos [1,9]
  vs neg [1,9]; `pair_g_over_D` pos [0.003,0.127] vs neg [0.019,0.400];
  `pair_deleted_frac` pos [0.828,0.992] vs neg [0.588,0.963];
  `pair_r_t_frac` pos [0.182,0.456] vs neg [0.200,0.556];
  `pair_Bsize_over_D` pos [0.537,0.655] vs neg [0.385,0.655].
  No single normalised feature (one-sided or interval) separates.
* Within a fixed m (m=9..29 where both good and bad t exist) the bad
  admissible t are the small-gap ones: larger deleted fraction, smaller B,
  larger r_t overlap.  This is consistent with a rank<=|B| obstruction --
  and is not the whole story: 16 of the 37 bad pairs satisfy |B| >= n-1
  (e.g. (S_16,32) has deficiency 1 with |B|=15 >= n-1=14; (S_17,32) has
  deficiency 2 with |B|=15=n-1=15).
  Actual steps can also have g=1 (m=43 has prime gap 2), so no gap-only
  rule can separate either.
* Using normalised pair atoms in conjunction: size-2 covers exist on
  training (64 of them), e.g. `pair_Bsize_over_D >= 0.537` AND
  `pair_cnt_le_g_frac <= 0.207` -- i.e. again fitted threshold boxes.  No
  such cover has a Pm mechanism; we did not pursue them beyond noting they
  are arbitrary boxes.

---

## 6. Can any candidate imply / lead toward Pm?

* **Necessity fails for the one non-definitional set-level candidate.**
  `Pm(25)` is TRUE, yet `pi_ratio(S_25) = 24/25 = 0.96 < 29/30`, so the
  `pi_ratio` interval does not even contain all Pm-true actual prefixes.
  (Its lower endpoint 29/30 is precisely the S_30 value.)
* **The candidate does not give Pcond at all admissible t.**  S_30 itself
  lies in the candidate (pi_ratio 29/30) but Pcond(S_30,68) fails (rank 27
  < 28) while t=68 is admissible.  So it can at most be claimed for the
  single actual next step -- which is the numerical Pm fact being assumed.
* **Pair-level intervals are necessary-looking only because of size.**
  They say |B|>=31 etc.; a Pm-true pair can be smaller, and the thresholds
  drift with the held-out range.
* **Adversarial search for a counterexample to sufficiency found none,**
  but the search also shows Pcond failures are rare: random allowed sets
  passed at t=stepPoint(m) in 1800/1800 (m 40,60,80,100; 3 density bands x
  150), 1/300 random (S,t) pairs failed Pcond, and 720/720 + 72/72 random
  high-`pi_ratio` allowed sets passed at t=stepPoint(m).  Of 300 random
  pairs, 68 satisfied all six pair-level training intervals and none of
  them failed Pcond.  This is absence of a counterexample, not evidence of
  an implication; no mechanism is visible.
* **Where the information is not.**  None of the survivors uses the
  difference-set / autocorrelation structure that makes Pm a statement
  about `d_k` rows (and that finstate showed is not captured by residue
  vectors).  The surviving predicates are scalar density/size thresholds.

---

## 7. Honest feasibility assessment

* The positive class is a **one-parameter deterministic sequence** S_m.
  Any scalar statistic that drifts monotonically (density, pi-ratio, size)
  can be thresholded to separate a finite prefix window from a finite list
  of specially constructed negatives; this is fitting, not invariant
  discovery.  Our CEGIS loop literally shows this: `pi_ratio`'s threshold
  moves every time a farther prefix is added and tends to 1.
* With the full actual-prefix family as positives, only the definitional
  features ("S equals the shifted-prime set") survive.  The negative
  examples that are hardest to exclude (`S_prefix ∪ {83}` etc.) are
  indistinguishable from prefixes by every structural feature tested.
* The negative list is a set of rare, purpose-built objects (reflection
  construction at D=2309; hand-selected F*/R failures at small D).  Random
  sets almost never fail Pcond (1/300 pairs; 0/1800 at actual-type t).
  There is therefore no dense adversarial pressure that would force a
  structural predicate: "hold on prefixes, fail on these 13 objects" is
  easy to satisfy with fitted density boxes and says little.
* No candidate has a plausible route to Pm.  A genuine route would need a
  property of (S,t) that controls the rank of the labelled distance rows
  `d_k`, k in Bset -- this is exactly the open difficulty; none of the
  feature-threshold survivors expresses it.
* No proof or new unconditional statement is claimed.  No predicate found
  is an invariant; all are fitted to finite examples.

---

## 8. Files (all in this directory)

| file | content |
|---|---|
| `ar20core.py` | independent definitions: prime sieve, S_m, stepPoint, rows, Bset, F*, Pcond, ranks |
| `examples.py` | rebuilds & re-verifies the 13 negatives above (run: prints rank table; `load_reflection` reads dir21 certificate) |
| `features.py` | 119 set-level + 26 pair-level positional features |
| `cegis_intervals.py` | interval CEGIS loop (`py -3 cegis_intervals.py 500`), writes `cegis_intervals_result.json` |
| `features_all.pkl` | cached features: positives m=30..500, negatives |
| `feat_pair.pkl`, `feat_pair_holdout.pkl` | pair-level features (train positives/negatives; held-out positives 131..300) |
| `feat_smallpos.pkl` | set features for actual prefixes m=9..29 |
| `screen.py`, `screening.json` | the tables quoted in §4-§5 |
| `REPORT.md` | this report |

Quick reproduce: `py -3 examples.py` (rank table), `py -3 screen.py`
(screening), `py -3 cegis_intervals.py 500` (the loop).

## 9. Caveats

* The hypothesis language is a chosen finite family (single-feature
  intervals, simple conjunctions).  "No invariant found" is not a theorem
  that none exists.
* `pi_ratio`, `prime_exact` etc. require computing pi(2D+3); they are
  features of S but not purely local.
* Negative ranks in §1 were recomputed with this directory's independent
  GF(2) code and agree with the reports; the original report claims are the
  source of the negative list.
