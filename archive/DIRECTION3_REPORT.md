# Direction 12 (= user's direction ③): relativized proof of `W(H) ≤ 2h`

Date: 2026-12-19.  Work dir: `F:\GoldBach\markel-lean\ar20_work\dir12\`.
Inputs read: `ar20_archive/README.md`, `Ar20LowWindowConditional.lean`,
`ar20_work/dir11/DIR11_FOLDED_REPORT.md`, `ar20_work/dir5/ROUND5_PRIMITIVE_BOUNDARY_NOTES.md`,
`dir1` round-2/3 notes, `AR20_GENERAL_NOTES.md`, `DIR3_DENSITY_NOTES.md`.

## Verdict (short)

The proposed decomposition

> `W(H) ≤ 2h` for even `h ≥ 19`  =  (pure algebra lemma for the given zero pattern)
> + (explicit arithmetic inputs about `4h±1, 4h+3, ...`)

**collapses to a restatement** in the range that can be checked.

1. The exact "pure algebra lemma for the given zero pattern" is a rank
   condition (Lemma A below) which is *equivalent by rank-nullity* to the
   original bound.  It is not a simplification: it is the conjecture written
   as `rank φ_{h,H,a} = h/2` for every palindromic `H`.  No `h`-only
   invariant or closed form for the rank was found.
2. The arithmetic inputs are **not confined to the window end**.  Exhaustive
   single-bit flip tests for `h = 20,22,...,30` show that changing *one*
   bit `a_n` of the prime-indicator pattern destroys the bound for some `H`
   at 11–29 of the `2h+1` positions, scattered from `n = 0` to `n = 2h`.
   In particular the fixed integers `9 = 2·3+3` and `87 = 2·42+3` are
   critical for **every** `h ∈ {22,24,26,28,30}` (9 also for h=20).
   Hence no lemma that uses only the top `C` bits (fixed `C`) can work, and
   no `h`-only statement can see these fixed arithmetic facts.
3. The natural endpoint arithmetic that *is* provable for every `h` — one of
   `4h-1, 4h+1, 4h+3` is divisible by 3, hence composite for `h ≥ 2` — is
   **insufficient**.  Explicit counterexample patterns are given in §4.
4. A Lean file with the provable arithmetic lemma compiles
   (`Ar20RelativeTest.lean`, exit 0).  No non-vacuous conditional Lean
   theorem was obtained: the only "algebra lemma" available is either the
   open rank statement itself or `KernelWindowRigid` under another name.

No counterexample to the actual bound `W(H) ≤ 2h` was found.  All
counterexamples below are counterexamples to candidate *relative*
(pattern-only) algebraic lemmas, i.e. they show which arithmetic inputs are
indispensable.

---

## 1. The exact algebraic reformulation (Lemma A)

Fix an even `h`, put `m = h/2`, `N = 2h`.
Let `a = (a_0,...,a_N) ∈ F2^{N+1}` be any `0/1` pattern with `a_0 = 1`.
For the prime pattern, `a_n = 1 ⇔ 2n+3 is prime`.
Let `H ∈ F2[X]` be monic, palindromic, `deg H = h`, `H(0) = 1`.
Define

```
A(X)  = Σ_{n=0}^{N} a_n X^n,
A0    = A / H   in  F2[[X]] / (X^{N+1})        (H(0)=1 makes this well defined),
V_h   = { G = Σ_{i=0}^{h} g_i X^i : g_i = g_{h−i} }   (dim_F2 = m+1),
Z_a   = { n ≤ N : a_n = 0 },
φ     : V_h → F2^{Z_a},        φ(G)_n = [X^n](A0·G).
```

**Lemma A (rank criterion).**  `W_a(H) ≤ 2h` holds for `H` with respect to
the pattern `a` iff

```
rank_F2(φ_{h,H,a}) = h/2 = m,      equivalently   ker φ = ⟨H⟩ .
```

**Proof.**  By definition `W_a(H) ≤ 2h` says that the only `h`-symmetric
`G` with `deg G ≤ h` and `(A0 G)_n = 0` for all `n ≤ 2h` with `a_n = 0` are
`G = 0` and `G = H`.  These are exactly `ker φ = {0,H} = ⟨H⟩`.  A linear map
`V_h → F2^{Z_a}` with `V_h` of dimension `m+1` has kernel `⟨H⟩` iff its rank
is `m`.  Finally `φ(H) = 0`:  `A0·H = A` and `A_n = a_n = 0` for `n ∈ Z_a`.
Note `rank φ ≤ m` always because `H ≠ 0` lies in the kernel. ∎

In matrix form, with columns `j = 0,...,m` corresponding to the basis
`X^j + X^{h−j}` (`j < m`) and `X^m` (`j = m`), the entry of the row `n ∈ Z_a`
and column `j` is

```
M_{n,j} = Σ_{ 0 ≤ i ≤ min(n,h),  min(i,h−i) = j }  [X^{n−i}] A0    (mod 2).
```

So Lemma A is a completely explicit finite F2-linear-algebra statement.
The problem is that it has **no known evaluation**: the entries depend on
the recursively defined `A0 = A/H`, i.e. on the whole pattern `a_0..a_N` and
on `H`.

**The "pure algebra lemma for the given zero pattern" would be**

```
RelAlg(h) :  ∀ H (monic, palindromic, deg h, H(0)=1),  rank φ_{h,H,a} = h/2
```

for the actual prime indicator `a`.  This is exactly the open statement
`∀ H, W(H) ≤ 2h`; it cannot be simplified without an evaluation of the
determinant/minors of `M`.  There is no `h`-only quantity here: `M` depends
on `a` and `H`.

---

## 2. What arithmetic inputs are available, and what is not

### 2.1 Provable uniform input (mod 3 covering)

For even or odd `h`:

* `h ≡ 0 (mod 3)  ⇒  3 | 4h+3`,
* `h ≡ 1 (mod 3)  ⇒  3 | 4h−1`,
* `h ≡ 2 (mod 3)  ⇒  3 | 4h+1`.

For `h ≥ 2` the divisible number is `> 3`, hence composite.  Therefore

```
EndpointArith(h) :  ¬Prime(4h−1) ∨ ¬Prime(4h+1) ∨ ¬Prime(4h+3)
```

holds for *every* `h ≥ 2`.  This is the only uniform "endpoint" arithmetic
input and it is formally proved (`Ar20RelativeTest.lean`, see §5).

### 2.2 The endpoint pattern is not `h`-uniform

The three bits `(a_{2h−2}, a_{2h−1}, a_{2h})` are
`(prime(4h−1), prime(4h+1), prime(4h+3))`:
(1 = prime, 0 = composite)

```
h     4h−1,4h+1,4h+3        bits             #critical bits out of 2h+1
12    49, 53, 51            0 1 0            -
16    63, 65, 67            0 0 1            -
18    71, 73, 75            1 1 0            -
20    79, 81, 83            1 0 1            29/41
22    87, 89, 91            0 1 0            26/45
24    95, 97, 99            0 1 0            12/49
26    103,105,107           1 0 1            21/53
28    111,113,115           0 1 0            27/57
30    119,121,123           0 0 0            11/61
```

In particular `4h+3` is prime for `h = 16, 20, 26, 32, ...`; one cannot
assume "`4h+3` is composite" uniformly, and the endpoint bits do not follow
an `h`-only rule.  Also `4h+1` is composite at `h = 16` (`65=5·13`) and
`h = 24` (`97` is prime there) — exactly the "h=16 has 4h−1 etc composite"
phenomenon quoted in the task.

### 2.3 Finite fixed small-prime sieves fail

`dir5`: the mod-3/5/7 zero set fails at `h = 34,35` (missing the composite
`121 = 11²`); the mod-3/5/7/11 zero set passes only through `h ≤ 52`.  No
fixed `Q` is known to suffice for all `h`; the needed primes grow.

---

## 3. Critical-bit computation (`flipscan.cs`)

**Definition.**  For even `h`, `n ≤ 2h`, let `a^{(n)}` be the true prime
pattern with the single bit `a_n` flipped.  Call `n` **h-critical** if
`∃ H` palindromic monic of degree `h` and `∃ G ∈ V_h \ {0,H}` with
`φ_{h,H,a^{(n)}}(G) = 0`; equivalently `W_{a^{(n)}}(H) > 2h` (the bound
fails *for that modified pattern*).

If the true pattern has `W(H) ≤ 2h` for all `H`, then every `h`-critical
bit must be fixed by the arithmetic input in any pattern-only algebraic
lemma: leaving that bit free lets one take `a^{(n)}` and the witness `H`.

**Computation.** `flipscan.cs` enumerates *all* `2^{h/2}` palindromic
monic `H` of degree `h` (exact integer bitmask arithmetic, no sampling),
builds the rows of `M` incrementally, and for each `n` recomputes the rank
after flipping `a_n` (both `a_n=0→1` and `a_n=1→0` are tested).
Outputs: `flipall_30.out` (all `n`), `critical_summary.txt`, and the tail
window scan `fliptail_28.out`.

For `h = 20,...,30` the true pattern satisfies `W(H) ≤ 2h` for all `H`
(`basebad = 0`; consistent with the exhaustive `dir5` data).  Critical
positions (full lists in `flipall_30.out`):

```
h   #critical   min n   critical n near the two ends (examples)
20  29 / 41     0       0,3,4,5,6,7,...,35,36,37
22  26 / 45     0       0,3,6,8,9,...,42,43,44
24  12 / 49     0       0,3,7,15,23,24,30,32,33,36,42,43
26  21 / 53     0       0,3,4,10,12,14,...,42,43,44,46,48
28  27 / 57     0       0,2,3,4,6,7,...,42,43,45,46,56
30  11 / 61     3       3,7,22,24,26,36,41,42,44,54,56
```

Critical integers `2n+3` (both prime and composite ones) for `h=22,30`:

```
h=22: primes  {3,19,23,61,67,89}
      composite {9,15,21,25,27,33,35,39,45,49,51,55,63,69,75,77,81,85,87,91}
h=30: primes  {17,47}
      composite {9,51,55,75,85,87,91,111,115}
```

(Full per-`h` lists are in `critical_summary.txt`.)

### Consequences

1. **No bounded tail window.**  `n = 0` is critical for
   `h = 20,22,24,26,28`; `n = 3` is critical for `h = 30` (indeed
   `n=3` is critical for all `h = 20,22,...,30`).  Hence, for each fixed
   `C`, the implication "the top `C` bits of the pattern determine
   `W(H) ≤ 2h` for all `H`" is false for every `h` in the checked range
   with `2h − C > 0` (resp. `> 3`).  Equivalently, a lemma using only
   `4h±1, 4h+3, …` (a fixed number of terms) cannot be true.
2. **Fixed small integers matter for many `h`.**  `9 = 2·3+3` is critical
   for all `h = 20,22,...,30`; `87 = 2·42+3` is critical for all
   `h = 22,24,26,28,30`.  These are *constants*, not linear forms in `h`;
   an `h`-only invariant cannot encode their primality.
3. Both *prime* and *composite* critical values occur (e.g. `17,47` prime
   and `9,87` composite at `h=30`), so the required input is not just
   "more composite zeros": some `a_n = 1` facts are also essential.
4. The critical set sizes (`29,26,12,21,27,11`) show no monotone or smooth
   `h`-only pattern; this is the quantitative form of the `dir5` no-descent
   finding.

---

## 4. Explicit counterexamples to candidate relative lemmas

All data: `verify_flips.py`, `verify_flips.out`.  Each line below gives the
modified pattern (all bits true except one), a palindromic `H`, and a
non-trivial `G` with `φ(G)=0` through `n=2h` (i.e. `W(H) > 2h` for that
modified pattern).  The actual prime pattern is *not* modified in the
conjecture; these only rule out pattern-only algebraic lemmas.

### 4.1 Endpoint arithmetic is insufficient (h = 22)

True pattern: `a_{42},a_{43},a_{44} = (0,1,0)` (87 composite, 89 prime,
91 composite).

Flip `a_42: 0→1` (pretend `87` is prime).  Then the last three bits are
`(1,1,0)`: `89` prime, `91 = 7·13` composite, so the endpoint facts
"`4h+1` prime and `4h+3` composite" (and "at least one of the last three is
composite") still hold.  With

```
h = 22,  H = 0x527f25,  G = 0x3988ce  (deg G = 21, symmetric about 22)
```

`G` is not `0` or `H`, `G` is symmetric, and `(A0·G)_n = 0` for all
`n ≤ 44` with modified `b_n = 0`; nullity is 2.  Hence

```
¬ (  [4h+1 prime ∧ 4h+3 composite]  ⇒  W_a(H) ≤ 2h  for every pattern a and H )
¬ (  [∃ n∈{2h−2,2h−1,2h} : a_n = 0] ⇒  W_a(H) ≤ 2h  for every pattern a and H )
```

for `h = 22`.  (The same `H` with the unflipped pattern is the `dir5`
boundary orbit `h=22, G=0x3988ce, F=44`.)

Flip `a_43: 1→0` (pretend `89` is composite): last bits `(0,0,0)`;
`H = 0x405d01`, `G = 0x2a9caa`, nullity 2.
Flip `a_44: 0→1` (pretend `91` is prime): last bits `(0,1,1)`;
`H = 0x405d01`, `G = 0x2a9caa`, nullity 2.
So all three endpoint bits are essential at `h = 22`.

### 4.2 The last equation `n=2h` (from `4h+3` composite) is essential (h = 28)

True pattern has `a_56 = 0` because `115 = 5·23`.  Flip `a_56: 0→1`
(pretend `115` prime).  Then the known boundary orbit survives through
`n = 56`:

```
h = 28,  H = 0x1169b2d1,  G = 0xaf9f3ea,  nullity 2 at N = 56.
```

So at `h = 28` the arithmetic fact "`4h+3 = 115` is composite" is
indispensable, matching `dir11`.

### 4.3 `h = 16`, `4h−1 = 63`, `4h+1 = 65`, `4h+3 = 67`

Flipping any of `a_30, a_31, a_32` gives a bad pair:

```
flip a_30 (63 → "prime"):   H = 0x1cee7,  G ∈ {0x15935, 0x97d2},  nullity 2
flip a_31 (65 → "prime"):   H = 0x15835,  G = 0x9112,             nullity 2
flip a_32 (67 → "composite"): H = 0x15835, G = 0x9112,            nullity 2
```

(For `h=16` the true pattern already violates `W(H) ≤ 2h`; these show the
tail bits still matter to any algebraic lemma.)

### 4.4 Other critical values

`h = 24`: flips at `n = 42` (`87`) and `n = 43` (`89`) give witnesses
`H = 0x1ae6ceb` / `H = 0x1c19307`; `h = 26`: flip at `n = 43` gives
`H = 0x7c6ab1f`; `h = 28`: flips at `n = 45,46` (`93,95`) give
`H = 0x1d51b157` / `H = 0x19ea0af3`.  Full list: `flipall_30.out`.

---

## 5. Lean

`ar20_work/dir12/Ar20RelativeTest.lean` compiles with Lean 4.36.0 /
Mathlib from `F:\GoldBach\markel-lean` via

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false \
      ar20_work/dir12/Ar20RelativeTest.lean
```

exit 0, no `sorry`/`axiom`/`native_decide`.  It proves:

```
theorem Ar20Relative.three_dvd_endpoint (h : ℕ) :
    (3 ∣ 4*h - 1) ∨ (3 ∣ 4*h + 1) ∨ (3 ∣ 4*h + 3)

theorem Ar20Relative.endpoint_not_prime (h : ℕ) (hh : 2 ≤ h) :
    ¬ Nat.Prime (4*h - 1) ∨ ¬ Nat.Prime (4*h + 1) ∨ ¬ Nat.Prime (4*h + 3)

def Ar20Relative.EndpointArith (h : ℕ) : Prop := ...
theorem Ar20Relative.endpointArith_true (h : ℕ) (hh : 2 ≤ h) : EndpointArith h
```

(proofs: case split on `h % 3`, `omega`.)

**No non-vacuous conditional Lean theorem connecting an arithmetic
hypothesis to the frozen AR20 was produced.**  The reason is the content of
this report: the only available "pure algebra lemma" is either
`KernelWindowRigid`/`RelAlg(h)` itself (the open statement) or a literal
restatement obtained by unfolding definitions.  A Lean theorem of the form
`EndpointArith h → KernelWindowRigid ...` is false by the pattern
counterexamples above; a theorem `RelAlg h → KernelWindowRigid ...` is a
tautology.  `ar20_of_lowWindowRigid` in `Ar20LowWindowConditional.lean`
remains the only nontrivial conditional architecture.

---

## 6. Files in this directory

| file | content |
|---|---|
| `core.py` | F2 utilities, `W(H)`, rank computation (independent re-implementation; reproduced `dir5` max-W table for `h ≤ 30`) |
| `explore1.py`, output shown in report | max-W validation against the 19 boundary orbits and `wscan2` values |
| `flipscan.cs`, `flipscan.exe` | exhaustive single-bit criticality scan over all palindromic `H` |
| `flipall_30.out` | full output of `flipscan.exe 30 100 all` (`h = 2..30`) |
| `fliptail_28.out` | tail-window scan (`K = 12`) for `h ≤ 28` |
| `critical_summary.txt` | per-`h` critical positions and corresponding integers |
| `verify_flips.py`, `verify_flips.out` | explicit counterexample witnesses (`H`, `G`, nullity, first violation) |
| `Ar20RelativeTest.lean` | Lean arithmetic endpoint lemmas (compiles exit 0) |

(The file `_lead_session.txt` in this directory is a temporary decompressed
session-log scratch file and is not evidence for this report.)
