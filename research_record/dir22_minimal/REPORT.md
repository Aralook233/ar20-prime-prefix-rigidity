# dir22-minimal: minimal-support dual attack on C_PC / N (STOPPED)

Status: **closed by the lead's counterexample.**  Mid-run the lead reported that
dir21 found, and the lead independently verified, a genuine counterexample to
`C_PC` (and `C_PC_Fstar`):

```
D = 2309, c = 2307, S = B ∪ allowed-reflect(B) ∪ {2309},
n = 861, PrimeComplete, Allowed, S30 ⊆ S,
t = 2330 admissible, rank B-rows = 859 < 860 = n - 1.
```

Per instruction work on C_PC was stopped.  No proof of C_PC is claimed or
possible.  This directory records what was learned about the dual/support
route before the stop.  The running exhaustive job (D ≤ 250) was killed at
D = 200 after the stop notice.

## 0. Immediate consequence for N / the covering statement

The lead's counterexample also **refutes N(S) and R(S) on prime-complete
S ⊇ S30**.  Reason: at the counterexample (D = 2309, t = 2330),
`g = t - D = 21 > 4`, so the dir20 identity gives

```
F*(S,t) = [1,g-1] ∪ (Res(t) ∩ [g,D])  ⊇ Res(t),
```

and `F* ⊆ B`.  If the rows `{d_k : k ∈ Res(t)}` spanned the even-weight space
(the conclusion of N at this t), then the F* rows would span it, hence the B
rows would span it, contradicting rank B = 859 < 860.  Thus at this t the Res
rows fail to span: there is a nonconstant `w` supported on S orthogonal to
every `k ∈ Res(2330)`.  Its `T_w` therefore misses a nonzero residue class
mod each q in {3,5,7,11}.  Equivalently R(S) is false as well.

So after this stop:

* no theorem of the form "for every prime-complete S ⊇ S30 some q is fully
  covered by T_w" can exist;
* the numerical fact that N survived every small test (S30 excepted) is only
  a small-scale phenomenon; the first counterexample is at D = 2309;
* the minimal-support toolkit below should be redirected to the actual
  (narrower) surviving targets rather than to `C_PC`.

## 1. Definitions and the exact criterion used

`S30 = [0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]`,
n = 29, D = 55.  `Q = {3,5,7,11}`, `r_q = (q-3)/2`, `Res(a) = {1 ≤ k ≤ D :
∃q, k ≡ a - r_q (mod q)}`.  For `w ∈ F2^S` and `1 ≤ k ≤ D`,

```
<w,d_k> = Σ_{p∈S} w_p ([p-k∈S] + [p+k∈S]) = Σ_{p∈S} w_p ([p-k∈S] + [p+k∈S]),
T_w = { k ∈ [1,D] : <w,d_k> = 1 }.
```

Two inequivalent residue statements were used by prior rooms; keep them apart:

* **N(S)** (dir20, the target actually relevant to F*): only t in the window
  `D < t ≤ 2D`, with `a = t` (a representative t, and `Res(t)`).
* **R(S)**: all admissible a mod 1155.  For D > 1155 the window condition is
  automatic and N ⇔ R; for D ≤ 1155 R is strictly stronger than N.

`N(S)` fails at t iff a nonconstant `w` has `T_w ∩ Res(t) = ∅`.  This is the
coverage reformulation (finstate): `U_q(w) = {k mod q : k∈T_w}` must fail to
contain at least one nonzero residue, for every q.

## 2. S30: the exceptional small dual and its exact minimality data

At S30 the only window class failing N is **t = 68** (a = 68 mod 1155);
`g = 13`.  `rows Res(68)` has rank 27 < 28 = n-1 on S30, nullity 2:

```
basis of ker:  1_S   and
w = [0,8,10,14,19,20,25,29,38,43,47,49,50,53]   (weight 14).
```

Thus `ker = span{1_S, w}`: modulo the constant vector there is a **unique**
nonconstant solution, of weight 14; its complement has weight 15.  This is the
minimum weight in the coset, so no "smaller-support" operation can exist for
this pair.  `T_w` and its missing residues:

```
T_w = [1,4,15,16,18,19,21,25,28,33,34,36,39,40,46,48,51,55]   (|T|=18)
U_3 = {0,1}          missing {2}
U_5 = {0,1,3,4}      missing {2}
U_7 = {0,1,2,4,5,6}  missing {3}
U_11= {0,1,2,3,4,5,6,7,8,10} missing {9}
```

(so a = 68 is in fact the unique admissible class compatible with this w).
`cut_k = #{ {x,y}⊂S : |x-y|=k, exactly one of x,y in supp(w) }`: `cut_k` is
even exactly on `Res(68)`, odd exactly on `T_w`; this is just the cut-parity
reading of `<w,d_k>`.

For the all-residue statement R, S30 fails at **40** admissible classes.  The
minimum nonconstant kernel weight per failing class (enumerating the full
kernel, nullity at most 3) has distribution

```
weight 10: 2 classes;  12: 1;  13: 11;  14: 26.
```

None has weight ≤ 9.  In the N window (56..110) only t = 68 occurs.  Data:
`probe6.py`.

## 3. The lifting / deletion identities (useful general tools)

Everything in this section is elementary and was checked numerically
(`probe_lift_actual.py`, `probe_delete_check.py`).

### 3.1 Lifting a dual solution to a larger set

Let `S' = S ∪ {x}` with `x > D = max S`, and extend `w` by `w(x)=0`.  For every
`k ≥ 1` (all `k ≤ x` matter for the enlarged row set):

```
<w, d_k^{S'}> = <w, d_k^{S}> + [ x-k ∈ supp(w) ]      (x>D).
```

Hence for an admissible class a (rows `Res(a)` up to the new D):

```
w ∈ ker Res(a) on S'   ⟺   for all k∈Res(a), x ≠ p+k for all p∈supp(w),
                       i.e.   x ∉ supp(w) + Res(a).
```

(The earlier missing `k > D` part is essential: a row `d_k^{S'}` with
`D < k ≤ x` can be nonzero on `x` via `p = x-k∈S`; first test with only
`k ≤ D` gave one mismatch, fixed by using `k ≤ x`.)

Validation: all 62 (prefix transition, failing R-class, nonconstant kernel
vector) pairs for `m = 30..57` satisfy the identity exactly.

Consequence: an N/R counterexample (S,a,w) **propagates to every allowed
prime-complete-preserving x > D that is not in `supp(w)+Res(a)`**.  Equivalently
a counterexample can fail to propagate only when `supp(w)+Res(a)` covers the
whole admissible frontier.  This is the only mechanism by which minimality can
"trap" a witness.

For S30, t = 68, `supp(w)+Res(68)` covers **every integer 2..83** (checked), in
particular the next allowed point 62 (which is the next shifted-prime
exponent).  In fact for **every** one of the 40 R-failing classes of S30 and
every nonzero nonconstant kernel vector of that class, 62 ∈ supp(w)+Res(a)
(checked exhaustively, nullity ≤3).  This is consistent with S31 = S30∪{62}
having no R-failure (it has none; `probe4.py`).  It shows the S30 seed is
saturated against the next prime exponent even though it is not the only
failing class before the window restriction.

### 3.2 Deleting a point (for inclusion-minimal counterexamples)

Let `x ∈ S`, `w(x)=0`, `S' = S\{x}`.  For `k ≥ 1`:

```
<w, d_k^{S'}> = <w, d_k^{S}> + w(x-k) + w(x+k).
```

So `w` restricted to `S'` remains orthogonal to `Res(a)` iff
`(x ± Res(a)) ∩ supp(w) = ∅`.  Consequently, in an inclusion-minimal (or
fixed-D minimum-size) counterexample, every "optional" point x outside the
mandatory core S30 (i.e. x a rough composite >55) with `w(x)=0` must lie in
`supp(w) ± Res(a)`.  For S30 there are no optional points (all points ≤82 are
forced prime exponents; the first optional rough composite is 83), so this
condition is vacuous there.

## 4. Exhaustive data (stopped at D=200)

`exhaust_N.py` checked **N in the dir20 window** for every prime-complete
allowed S ⊇ S30 with `55 ≤ D ≤ 200`, all admissible `t ∈ (D, 2D]`, exact F2
rank of the Res(t) rows (same row formula as the Lean `drow`).

* sets checked: **3713** (S30 plus every prime-complete allowed set with
  56 ≤ D ≤ 200);
* failures: **only** S30 at t = 68.
* output: `exhaust_N_250.out` (last completed line `D 200 nsets 3713`; the job
  was killed at that point on the stop notice, so D>200 is not claimed).
* the run confirms at small scale that the N-window statement, unlike the
  all-residue R statement, is not hit between 56 and 200.

`probe8.py` computed R-failures for actual prefixes m=30..65: S30: 40 classes;
S31: 9; S32: 0; S33: 1; S34: 1; S35–37: 0; S38: 2; S39: 2; S40: 0; S41: 1;
m=42..65: 0.  The R-failures after S30 are at residue classes **not** represented
in the N window `(D,2D]` (e.g. S31 bad classes 32,137,...; none in 63..124), so
they do not contradict N.  Minimal dual weights for the incidental R-failures:
m=33 (a=64) 13; m=34 (a=893) 13; m=38/39 (shared witness weight 15 at a=67,802
and 487,802); m=41 (a=655) 19.  Note S38→S39 (adding 82) keeps the weight-15
witness for a=802, a literal instance of the lifting rule; a=67 is killed
because 82 ∈ supp(w)+Res(67).  (`probe9.py`, `probe_lift_actual.py`.)

This R data is now only historical: the lead's counterexample gives R- and
N-failures at large D.

## 5. What the minimality attack achieved / why it is obstructed

The three proposed exits for a minimal-support witness all meet hard
obstructions:

1. **Produce a strictly smaller-support solution.**  At S30,t=68 the kernel is
   exactly `span{1_S,w}`; w has weight 14 and its complement 15.  There is no
   smaller nonzero vector, no nontrivial toggle, and `w+1_S` increases support.
   The 40 R-failing classes have minimum weights 10–14 (no weight ≤9).  So no
   purely formal "minimal weight is small / can be reduced" lemma is true on
   the mandatory base S30.  More generally minimum-weight codewords admit no
   local single-coordinate reduction criterion; the only structural handles
   found are the lifting/deletion identities, and they lead to **closure
   conditions** (`supp(w)+Res(a)` must cover the frontier), not to a smaller
   solution.
2. **Force `T_w` to cover every residue class for some q.**  False already for
   S30 (explicit T above); false in the all-residue form R for several actual
   prefixes m≤41 (table above); and, by the lead's counterexample, now false in
   the N-window form as well (there is a w at D=2309,t=2330 whose T misses a
   nonzero residue mod every q).  No coverage theorem remains possible.
3. **Contradict difference-set constraints.**  `T_w ⊆ Δ(S)` always (k∈T_w
   implies a pair of S-elements at distance k), and cut-parity counts realize
   the parity pattern; at S30 both Δ(S) and Δ-residues are completely
   consistent with the missing classes.  For example `supp(w)+Res(68)` covers
   all of 2..83 even though `T_w` misses classes u_q=[2,2,3,9].  No contradiction
   was found.  The identity `Σ_k<w,d_k> x^k = W A* + W* A` (A = Σ_{p∈S}x^p,
   `A*=x^D A(x^{-1})`) shows `F_w` is Laurent-symmetric; reducing mod x^q-1
   only records symmetric parities of `T_w`, not whether a class is empty
   (this is the caution already in finstate).  The integer ("class is empty")
   condition is strictly stronger than the linear-algebra quotient data, and
   no way to exploit the extra non-modular information was found.

## 6. Retarget suggestion (short)

`C_PC`, `C_PC_Fstar`, `N`, `R` are all now refuted on prime-complete S ⊇ S30.
The useful remaining object is the actual-prefix / narrower-family problem
(e.g. `Pm` or `Rigid` for actual `S_m`, or a class of prime-complete sets
excluding the reflection construction of the lead's counterexample).  If one
wants to reuse the dual/support toolkit, the concrete next computation is the
dual space of the lead's B-row counterexample (n=861, nullity 2):
find its unique nonconstant `w` up to complement, its support/T, and check the
lifting/deletion closure conditions above.  This would say whether the new
counterexample is an isolated reflection-symmetric seed or propagates to an
infinite family via the lifting rule—information needed to state a correct
replacement target.  (Not done here; C_PC work was stopped.)

## 7. Files

`probe1.py` (S30 kernel), `probe2.py`/`probe3.py`/`probe6.py` (min-weight table),
`probe4.py` (next-point saturation at S30), `probe5.py` (window classes),
`probe7.py` (cut/T profile), `probe8.py` (R failures of prefixes),
`probe9.py` (incidental R dual weights), `probe_lift_actual.py` (lifting rule
62/62), `probe_delete_check.py` (deletion identity 200 random cases),
`probe_lowweight.py` (no coverage failure for weights 1–3 on actual prefixes
30–34,38), `exhaust_N.py` + `exhaust_N_250.out` (D≤200 N-window scan).
