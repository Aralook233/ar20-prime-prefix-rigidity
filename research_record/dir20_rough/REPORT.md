# dir20-rough: the quotient E_S/span(F*) and the rough-composite rows

Date: 2026-12-19. Work dir: `F:\GoldBach\markel-lean\ar20_work\dir20_rough`.

Read: `ar20_archive/README.md`, dir19 `REPORT_C.md` / `REPORT.md`, dir18
`REPORT.md` / `BEAM_B_REPORT.md`, dir15 `CROSSPARAM_REPORT.md` /
`ABSORB_REPORT.md`.

## 0. Verdict

**The proposed rough-only statement is FALSE.**  The six dir19 F*-fail /
Q-good cases are not merely "consistent" with it: five of the six refute it
(one has a rough row that evaluates to 0 on the missing dual; four have no
rough-composite row at all), and the sixth is the only one where a rough row
fills the missing dimension.  No positive proof of a rough-only theorem can
exist.

The exact reason is that for a general residue-allowed S containing S30,
`B\F*` is indexed by **all** allowed-but-missing exponents
`r in A cap [0,D] \ S`, not only by rough composites.  It splits as

```
B\F* = { d_{t-r} : r in A cap [0,D] \ S }
     = (rows for skipped shifted primes: 2r+3 prime)
       union (rough-composite rows: 2r+3 composite, no factor <= 11).
```

The six failures all omit shifted-prime exponents.  For five of them the
missing quotient dimension is detected only by skipped-prime rows (or by a
rough row that is orthogonal to the missing dual).  The parenthetical
description "2(t-k)+3 is composite" is valid only under an additional
prime-completeness hypothesis on S: actual prefixes S_m contain every
shifted-prime exponent, and then B\F* consists only of rough composites.

The quotient-dual framework below is exact and does give the complete
characterisation of which rows fill the missing dimension.  A machine-checked
Lean counterexample is `Dir20RoughObstruction.lean` (exit 0).

---

## 1. Exact quotient/dual statement (general S)

Let `S subset [0,D]`, `0,D in S`, `n=|S|`, and let

```
d_k(p) = [p-k in S] + [p+k in S]  (mod 2),   p in S,  1 <= k <= D.
```

All `d_k` have even weight, so `span{d_k} subset E_S := {x in F2^S : sum x = 0}`.

For any row set `K subset [1,D]` put

```
K_K := { w in F2^S : <w,d_k> = 0 for all k in K }  = (span{d_k:k in K})^perp,
```

with the standard dot product on F2^S.  Since `E_S^perp = span{1_S}` and
`1_S in K_K` for every K (all rows have even weight), standard duality gives

```
(E_S / span{d_k:k in K})^*  ~=  K_K / span{1_S},
dim( E_S / span{d_k:k in K} )  =  n-1-rank{d_k:k in K}
                               =  dim K_K - 1.
```

Write `F=F*(S,t)` and `K_F = (span F)^perp`.  For a set R of further rows
(such as all rough rows, or all of B\F*)

```
span(F union R) = E_S
  <=>  K_F cap  (intersection_{k in R} ker <.,d_k>) = span{1_S}
  <=>  for every w in K_F \ span{1_S}, exists k in R with <w,d_k> = 1.
```

In syndrome form: choose a basis `w_1,...,w_d` of `K_F/span{1_S}` (e.g. the
subspace `w(0)=0` when `0 in S`); the syndrome vectors
`sigma_k = (<w_i,d_k>)_i in F2^d` of the rows in R span `F2^d` iff those rows
supply all missing quotient dimensions.  In particular:

* a single row `d_k` **fills a missing dimension** iff its class in
  `E_S/span F` is nonzero, iff there is `w in K_F \ span{1_S}` with
  `<w,d_k>=1`;
* if `codim := n-1-rank F = 1`, there is one nonzero dual class; choose any
  `w in K_F \ span{1_S}` and then `d_k` fills iff `<w,d_k> = 1` (independent
  of the choice, because `<1_S,d_k>=0`);
* `d_k` with `k in F` is of course zero in the quotient; only `k in B\F*` can
  contribute.

This is the requested exact characterisation; it is a tautological linear
algebra identity and does not by itself prove Q.  What it does give is a
complete test for any proposed "which rows fill" theorem.

For `S` residue-allowed (`S subset A`) and `t>D`, `g=t-D`, one has
`F = {k<g} union {k>=g : t-k notin A}`, and hence

```
B\F* = { k in [1,D] : k>=g, t-k in A\S }
     = { t-r : r in A cap [0,D]\S }.
```

Indeed for `r in A cap [0,D]\S` we have `k=t-r in [g,D]`, `t-k=r notin S`, so
`k in B`, and `t-k=r in A` so `k notin F`.  Conversely if `k in B\F*` then
`k>=g`, `t-k in A` and `t-k notin S`.  Thus the rough rows are exactly
`{d_{t-r}: r in A cap [0,D]\S, 2r+3 composite}`; the remaining `B\F*` rows
are the skipped shifted-prime exponents (`2r+3` prime).

---

## 2. The six dir19 F*-failures: exact quotient data

I re-enumerated all `S` with `S30 subseteq S`, `D<=98` (131072 sets) and found
exactly the same six F*-fail/Q-good cases (`enum_fails98.py`; agrees with the
dir19 131072/262144 runs).  In all six `codim = n-1-rankF* = 1`, so `dim K_F=2`
and `dim(K_F/span 1)=1`; the table lists one nonconstant dual witness `w`
(support `W subset S`) and the evaluation of the rough rows on it.

| # | S | (D,t,n) | rankF* | rankB | W = supp(w) (mod 1_S) | rough rows in B\F* | <w,d_rough> | rough fills? |
|---|---|---|---|---|---|---|---|---|
| 1 | S41\{64} | (88,89,39) | 37 | 38 | {0,2,10,13,28,29,34,35,38,40,47,52,53,55,68,74,82,88} (wt18) | k=6 (r=83=13^2) | 1 | yes |
| 2 | S30+{74,94,95} | (95,98,32) | 30 | 31 | {10,47} (wt2) | k=15 (r=83=13^2) | **0** | **NO** |
| 3 | S30+{68,74,94,95} | (95,98,33) | 31 | 32 | {10,47} (wt2) | k=15 (r=83) | **0** | **NO** |
| 4 | S30+{74,83,94,95} | (95,98,33) | 31 | 32 | {10,47} (wt2) | none (83 in S) | - | **NO** |
| 5 | S30+{68,74,83,94,95} | (95,98,34) | 32 | 33 | {10,47} (wt2) | none | - | **NO** |
| 6 | S30+{62,64,67,68,74,80,83,85,95,97} | (97,98,39) | 37 | 38 | {1,2,7,10,13,17,19,25,28,29,32,34,38,40,43,49,50,52,53,55,64,80,83,95} (wt24) | none | - | **NO** |

Here `S30 = [0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]`
and `S41 = S_of_m(41)` (so `S41\{64}` has 39 elements and is the dir19 `S0`).
All six sets contain `S30`, are residue-consistent, have admissible
`t` (2t+3=181 or 199 prime), and have rankB = n-1 (so P/Q holds).
The complete dual witnesses and all individual filler rows are in
`analyze6.py` output.

Additional exact facts:

* **Case 1**: `B\F*={6,25}`.  The rough row `k=6` (t-6=83, 2*83+3=169=13^2)
  fills the missing dimension (`rank F*+d6=38`), as does the skipped-prime
  row `k=25` (t-25=64, 2*64+3=131 prime).  This is the only case of the six
  where a rough row helps.
* **Case 2**: `B\F*={9,10,13,15,16,18,21,25,30,31,34,36}`.  `d15` has support
  `{2,4,5,7,10,13,14,22,29,38,43,47,49,50,53,55}` and meets `W={10,47}` in
  exactly two points, hence `<w,d15>=0 mod 2`.  So
  `rank(F* + all rough rows) = 30 < 31 = n-1`; the filling rows are the
  skipped-prime rows `k=9,13,34`.  **This is a concrete counterexample to the
  proposed rough-only theorem and is the one verified in Lean.**
* **Case 3**: same dual `{10,47}`, same rough `d15`, evaluation 0; filling
  prime rows are `9,13,21,34`.
* **Cases 4,5**: `83 in S`, so there is no rough-composite row in `B\F*` at
  all; filling prime rows (case 4: `9,13,34,36`; case 5: `9,13,21,34,36`).
* **Case 6**: no rough-composite row; filling prime rows `9,10,25`.

The six cases therefore show precisely that the missing dimension of
`E_S/span F*` can be supplied solely by skipped shifted-prime rows; a
"rough rows necessarily fill it" statement is false.  The full `B\F*` does
fill it in all six (as Q demands), but this is a consequence of Q, not of
rough-row arithmetic.

---

## 3. Lean certificate

`Dir20RoughObstruction.lean` (imports only `Init`, no Mathlib, **exit 0**;
compile log `Dir20RoughObstruction_compile_core.out`) machine-checks case 2:

* `S2=S30+{74,94,95}` has `S30 subseteq S2`, card 32, max 95, is
  residue-consistent;
* `t=98` is 11-admissible (`2*98+3=199` prime);
* `w=1_{10,47}` is supported on S2 and is nonconstant (10 in W, 0 not in W);
* `<w,d_k>=0` for all `k in [1,95]` with `k in F*(S2,98)` (all 48 F* rows);
* the only rough-composite row in `B\F*` is `k=15` (98-15=83, 169=13^2), and
  `rowVal 15 = 0` for `w`;
* hence `w` remains a nonconstant dual vector after adjoining all rough rows.

The Boolean check points are `W2_orthogonal_F`, `rough_rows_exact`,
`W2_orthogonal_rough15`, `k15_is_rough`, and `rough_do_not_fill`.
(No `sorry`/axiom; the `native_decide` evaluations are finite.)

An earlier Mathlib-importing attempt failed in this session with a transient
`.olean` read error while another Mathlib job was running; the shipped Lean
file uses only `Init`, so it compiles independently and avoids that issue.

---

## 4. What remains true / a corrected hypothesis

The literal target "for every S superset S30 residue-allowed, F* plus the
rough-composite rows spans E_S" is false.  The correct decomposition is the
one in Section 1:

```
B\F* = skipped-prime rows  union  rough-composite rows.
```

If one adds the hypothesis that **S is prime-complete**, i.e.
`S` contains every `r<=D` with `2r+3` prime (actual prefixes `S_m` satisfy
this), then `B\F*` consists only of rough-composite rows, so the rough-only
statement is exactly Q on that subclass.  In that subclass there is even no
F* deficiency in the checked range:

* exhaustive prime-complete S with D<=104 including the optional rough 83:
  0 F*-deficiencies for all admissible gaps (`primecomplete_small.py`);
* random prime-complete S (all prime exponents <=D; random subsets of the
  rough allowed values; 10,034 (S,t) tests with D<260, all g<=25 plus random
  g): 0 F*-deficiencies (`primecomplete_search.py`);
* dir19 already found F*-spanning for actual prefixes m<=300 (all admissible
  gaps) and random large prefixes.

Thus the observed F*/B mismatch is a phenomenon of incomplete S (missing
shifted-prime exponents), not of rough composites supplying a universal
missing dimension.  Whether prime-completeness alone implies F*-spanning
(equivalently, whether the remaining Q content can be organized this way) is
not proved here; the six examples show any such proof must use the
prime-complete hypothesis, which is genuinely absent in the literal target.

---

## 5. Files

* `enum_fails98.py` — independent enumeration D<=98; printed the same six
  failures with full S.
* `analyze.py` — S0 example (uses dir18's corrected nullspace via explicit
  import; note plain `from gf2 import nullspace` after importing dir19 gets
  dir15's buggy cached module, so this was handled explicitly).
* `analyze6.py` — table of all six: F*/B ranks, B\F*, rough 83 rows,
  dual witnesses, evaluations, individual filler rows.
* `primecomplete_search.py`, `primecomplete_small.py` — prime-complete scans.
* `Dir20RoughObstruction.lean`, `Dir20RoughObstruction_compile_core.out` —
  Lean counterexample and compile log (exit 0).
