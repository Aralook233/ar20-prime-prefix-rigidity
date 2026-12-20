# dir15 round 10: C_PC (prime-complete fixed-core heredity) — independent angle

Date: 2026-12-19. Rank-only computations with dir18/gf2.py. No proof of
C_PC; no counterexample found.

## 0. Target and reduction

`S30 ⊆ S ⊆ A` (A = residue-allowed numbers), S **prime-complete**
(contains every r≤D with 2r+3 prime), D=max S.  Claim C_PC:
for every 11-admissible t>D, the F* rows span E_S, where
F* = {k≤D : k<t-D or t-k∉A}.

Under prime-completeness the exact complement is

```
B\F* = { k≤D : k>=g, t-k in A\S } = { t-r : r in A∩[0,D]\S }  (g=t-D).
```

Every r∈A∩[0,D] is either a shifted prime exponent (then r∈S by
prime-completeness) or satisfies 2r+3 composite and has no prime factor
<=11 ("rough").  Hence under PrimeComplete

```
B\F* = { d_{t-r} : r rough, r≤D, r∉S }       (rough-composite rows only).
```

So C_PC is: F* spans iff all rough rows are redundant.  This is the
correct prime-complete specialisation of the dir20 exact quotient
description; dir20's six failures all omit shifted-prime exponents and
are excluded by PrimeComplete.

## 1. What we tried

### 1.1 Numerical scan for a counterexample

Random prime-complete S⊇S30 (S = all prime exponents ≤D + arbitrary
subset of the rough allowed values ≤D, with D included):

* D=150,200: 40 sets each, all admissible gaps g=1..D tested;
* D=260,300,400,500: 40 sets each, 30 random admissible gaps each;
* result: 0 deficiencies (rank F* = n-1 always).  (dir20 already:
  exhaustive D≤104, random prime-complete D<260, 10,034 tests, 0.)

Hill climb: D=430 (prime exponent; 34 optional rough values),
t=637 admissible, 20,000 single-rough-flip mutations minimizing nullity
of the F* rows: best nullity 0 (job stopped after the first trial; slow).
Not exhaustive.

### 1.2 Why the obvious induction still does not close

C_PC is the restriction of fixed-core heredity to allowed additions x
with either x a prime exponent (forced) or x a rough value (optional).
The round6-9 obstruction applies verbatim to a rough addition:

* for S' = S∪{x}, the rows are modified: d'_k = (d_k+[x-k∈S]e_{x-k},1);
* the target dual system is (M1)-(M2) with the same modified equations;
* at actual S42 the core-only projected rank is 29 < 41, and no
  unmodified-row absorption exists (round7/8).

Prime-completeness only removes the skipped-prime rows from B\F*; it
does not change the M1-M2 modified-row system of adding a rough x.
So a proof needs a new identity for rough rows, not just prime-completeness.

### 1.3 Concrete rough-row check at the smallest rough r=83

83 is the smallest rough value (2*83+3=169=13^2).  At the actual prefix
D=85 (m=40), t=88, the only B\F* row for the actual prefix is k=5 with
t-5=83.  In the F* basis its expression has support 16 (computed in
dir15 round2 via Gaussian elimination: {1,9,12,16,17,19,23,25,28,32,37,
49,52,57,58,64}); no short/structural identity was found.  Other rough
r give similar dense supports.  So the rough-row redundancy is a
global Gaussian phenomenon, not a one-line arithmetic factorisation
identity.

## 2. Conclusion

No proof and no counterexample for C_PC.  Prime-completeness cleanly
reduces B\F* to rough-composite rows (exact complement formula above),
but all known obstructions to modifying-row absorption remain; rough
rows are redundant empirically but their redundancy has no short
algebraic certificate found.  No new Lean formalization.
