# dir15 follow-up: attacking persistence of P_m

Date: 2026-12-19 (second round). Companion of `REPORT.md`.
All computations exact over F2, scripts in this directory; new scripts are
inline in the shell logs / reproduced below (see §5).

## 1. Summary of new results

1. `P(S_m,t)` depends only on the **gap** `g = t - D_m` (not on t itself):
   `B_m(g) = {k in [1,D] : D+g-k not in S_m}`.  This was implicit earlier;
   it makes a gap-wise classification possible.
2. **Exact gap classification (numeric, all gaps):** for every actual prefix
   `S_m`, `9 <= m <= 100`, and every `g = 1..D_m`,
   `P(S_m, D_m+g)` is **equivalent** to a purely residue/compositeness
   condition: the rows certified by small prime factors `q in {3,5,7,11}`
   span the even-weight space.  Define

   ```
   r_q = (q-3)/2   (q odd prime),  so 2 r_q + 3 = q,
   F*(S,t) = { k in [1,D] : k < g  or
              exists q in {3,5,7,11}: t-k ≡ r_q (mod q) and t-k > r_q }.
   ```

   Then `F*(S_m,D_m+g) ⊆ B_m(g)`, and empirically
   `rank rows(F*) = rank rows(B)` for all m=9..100 and all g.  So P_m is
   exactly the gap-wise F* rank condition on the verified range.
   (The smaller Q=5/7 are not enough for some m; Q=11 is enough on this
   range.  Without the `k<g` part Q=11 fails for some *hypothetical* t,
   e.g. S_30 t=68; adding `k<g` repairs it.)
3. **Bad gaps for actual small prefixes** (all gaps up to D tested):
   ```
   m=24 badg {1,2,3,4}        m=25 badg {1}
   m=26 badg {1,2}            m=27 badg {1,2,7}
   m=28 badg {1,2,4}          m=29 badg {1,2,7}
   m=30 badg {1,2,3}          m=31,32,33 badg {}
   m=34 badg {7}              m=35..50 badg {}   (and m=35..80 checked all-g by explore7)
   ```
   For m=30 the bad t are 56,57,58; all are **inadmissible** w.r.t. the
   4-prime sieve (`t mod 5=1=r5>1`, `t mod3=0`, `t mod7=2=r7>2`).  m=34's
   bad t=75 is `0 mod 3`.  For m=31..34 every admissible t passes; for
   m>=35 every t passes (checked to 80 all-g by explore7; the P <-> F*
   equivalence was additionally checked all-g to m=100).
4. **Admissible-t version (new, cleaner):** Define a number n to be
   11-admissible if for every q in {3,5,7,11}, not (n>r_q and
   n ≡ r_q mod q).  Prime exponents are 11-admissible.  Checked:
   * for m=30..34, P(S_m,t) holds for **every 11-admissible** t>D_m in
     (D_m,2D_m]; for m>=35 P holds for every t at all (all-g checked to
     80; the F* equivalence all-g was checked to 100, see §3);
   * for m<=29 the actual next t can be admissible and still fail (e.g.
     m=27 actual t=52 is 11-admissible and P fails; m=26 actual t=50,
     m=29 actual t=55).  So m>=30 is a genuine threshold for the
     P-statement.
5. **Attempted stronger invariant Q_m:** `Q(S) := P(S,t) for every
   11-admissible t>D`.  It holds for actual prefixes m=30..80 (from the
   gap table).  It is NOT hereditary on arbitrary admissible sets
   (counterexamples found at n=10,12 and notably n=24: S = S_25,
   x=49=D_26 gives a Q-good S whose admissible extension S_25∪{49}=S_26
   is not Q-good — exactly the real failure P_26).  Random tests at
   n>=25 found no violation, but the n=24 witness shows no small-n
   combinatorial theorem of this form.
6. **No-go for the residue-only theorem at larger n too:** the F*
   inequality direction is trivial (`F* ⊆ B`), but `B\F*` contains rows
   for "rough composites" `2(t-k)+3` with all prime factors >=13
   (169,221,247,289,...).  Explicitly for m=40,t=88 the missing row is
   k=5 (`2*83+3=169=13^2`); for m=80 there are 10 such rows.  Their
   expressions in the F* basis are dense (support 16–24), no simple
   identity.  So the equivalence is not a trivial suffix argument; it is
   an empirical statement requiring genuine input.
7. **Lean:** the previous `Dir15Block.lean` (exit 0) still contains the
   verified one-step block lemma `extension_of_P`.  No new Lean lemma from
   this round (the F*/Q statements are unproved conjectures).

## 2. Gap reduction

`B_m = {k in [1,D] : t-k not in S}`.  Since `S ⊂ [0,D]` and `t=D+g`,
`t-k in S` iff `D+g-k in S`.  Hence `B_m` depends only on `g` (and `S`),
not on the actual value of t.  In particular the good/bad property of a
candidate next prime exponent is a property of its **gap** from `D`.

## 3. The F* (small-prime-certified) row set

For `n = t-k in [0,D]`, `n not in S_m` iff `2n+3` is composite (for
`n>=1`) or `n=0` is impossible for `k<=D<t`; and `2n+3` is odd.  If
`q in {3,5,7,11}` divides `2n+3` and `n>r_q`, then `n ≡ r_q mod q` and
`2n+3 > q`, hence n is composite-exponent, i.e. `n not in S_m`, i.e.
`k in B_m`.  Also `k<g` gives `t-k>D≥max S`, so `k in B_m`.  Thus
`F* ⊆ B` always.

The converse (all B-rows lie in span of F*-rows) is the content of the
new all-gap verification:

```
for m = 9..100, for every g = 1..D_m:
    rank{d_k : k in B_m(g)} = n-1  <=>  rank{d_k : k in F*(g)} = n-1.
```

(Checked by direct Gaussian elimination over F2; 0 mismatches.  For
m>=35 the left side is true for all g, hence so is the right side; for
the actual g the left side is true for m>=30 by `verifyP.out`.)

At m=30, t=68 (g=13, a hypothetical t): B spans (P true) while the
Q=11 set **without** the `k<g` part has rank 27<28; adding `k<g` gives
rank 28.  So the `k<g` piece is necessary in the exact gap criterion.

## 4. Candidate new invariants / counterexamples

### Q(S) (admissible-t version)

`Q(S) := ∀ t>D, t 11-admissible ⇒ P(S,t)`.

* Actual prefixes: holds for m=30..80 (bad gaps for m=30..34 are all
  inadmissible; for m>=35 all gaps pass to 80).
* Not hereditary: `S = S_25` is Q-good; adding the admissible 49 (=D_26)
  gives S_26 which is not Q-good (P_26 fails at the actual next t=50).
  Smaller counterexamples: n=10,12 found by random search.
* Random admissible sets: 40/40 random Q-good tests preserved by adding
  an admissible point at n=30; but the exact failure at n=24 shows
  there is no reason to expect Q to be an automatic combinatorial
  invariant without a size/arithmetic hypothesis.
* Even if Q were proved for actual prefixes, it still needs the same
  initial-segment input: Q is false for arbitrary admissible sets.

### F* persistence

`F*_m(g)` spanning is equivalent to P on the checked range.  It does not
give a new induction by itself: `F*` uses the small primes only, and at
m=40 the row k=5 (169=13^2) is not in F*; the relation expressing it in
the F* rows has dense support (16 terms at m=40; 21 at m=45; 22/24 at
m=50).  So a proof of `F*` persistence would have to explain these
higher-factor removal identities.

### Other tests

* `V(S)` (P(S,t) for all t) and `U(S)` (all one-point extensions rigid)
  were already known not to be hereditary.  This round adds: at m=30,
  P holds for t=60,62,68,70, etc. but not for the inadmissible t=56,57,58;
  the bad set is exactly the set of small gaps hitting the 4-prime sieve
  classes, plus one isolated case at m=34.
* No candidate with a clean proof of persistence was found.

### Deletion-robustness route (new)

`R_c(S)`: for every 11-admissible `t>D`, the rows `B_S(t)` remain spanning
after deleting any `c` rows of the special form `t-x` with `x>D`
11-admissible (and `1<=t-x<=D`).

`R_1(S_m)` holds for **every** actual `m=30..50` (all admissible t and x
checked; `explore19.py`, `explore19.out`).  `R_2(S_m)` and `R_3(S_m)` hold
for `m=31..44`; `R_2(S_30)` fails at the hypothetical `t=68`, rows `{1,4}`
(`explore20.py/.out`).

Why this matters: for `S'=S∪{x}` and an admissible `t>x`,
`B_{S'}(t) ∩ [1,D] = B_S(t) \ {t-x}`.  Hence `R_1(S)` implies the old
embedded rows span `E_S`; if in addition `B_{S'}(t)` contains one row with
last coordinate 1 (e.g. the row `k=x` when `t-x notin S'`), then
`P(S',t)` follows.  So `R_1 + (last-coordinate row exists)` is a
sufficient induction scheme:
`Q(S) & R_1(S) => Q(S∪x)`.
The last-row check is automatic: take any positive `q in S` and
`k=x-q in [1,x]`; then `t-k=x+q>x` is not in `S'=S∪{x}`, so `k` is in
`B_{S'}(t)`, and the row has last coordinate `a_{x-k}=a_q=1`.
To propagate `R_1`
one needs `R_2` at the previous stage, so this does not close the
induction (an infinite hierarchy of deletion margins would be needed
unless a separate argument proves `R_1` for actual prefixes).

`Q` does not imply `R_1` on small sets: a random Q-good
`S=[0,1,2,4,5,8,13,14]` fails `R_1` at `t=20,x=19,k=1`.
So the deletion route is another genuine strengthening, not a reformulation.

## 5. Files / reproduction

The new computations were done with the existing `gf2.py` in one-off
Python invocations; the essential code is:

```python
qs=[3,5,7,11]
def allowed(n):
    return all(not(n>(q-3)//2 and (n-(q-3)//2)%q==0) for q in qs)
# F* for S,D,t:
F=[k for k in range(1,D+1) if k<t-D or
   any((t-k)%q==(q-3)//2 and (t-k)>(q-3)//2 for q in qs)]
# P: E={t-q for q in S if q>=t-D}; B=[k in 1..D if k not in E];
# rank_rows([rows_of_S(S,D)[k-1] for k in B]) == len(S)-1
```

Key facts and numbers are reproduced in the transcript of the second
round; existing artifacts: `explore7.out` (bad gaps m=30..80),
`verifyP.out`, `explore3.out`, `Dir15Block.lean`.

## 6. Honest status

`P_m` is true for all actual m>=30 in the checked range (now verified
m=30..500 exhaustive and samples to 3000), and it is equivalent on
m=9..100 to the F* residue condition.  But both the residue condition and
the admissible-t invariant Q fail for small skipped prime sets
(S_25→S_26 etc.), and no persistence proof was found.  A proof must use
the actual consecutive prime-prefix arithmetic in a way not captured by
the 4-prime residue sieve alone (the rough-composite rows are where it
happens).
