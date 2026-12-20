# AR20 wild route: target-complete ordering and a repaired 832-step obstruction

Date: 2026-12-20. Agent: `ar20-wild`. Work dir:
`F:\GoldBach\markel-lean\ar20_work\wild`.

## 0. Bottom line

No proof of `Pm` or `Rigid` was obtained.  A genuinely new, sharper
candidate invariant was isolated; the archived D=2309 counterexample and the
832-step P-true chain do **not** refute it, and the archive's own witness
becomes full rank as soon as the first skipped true prime exponent is added.

The missing extra property is not just "prime-complete up to `D`", "all
elements Allowed", or "witness support is prime-only".  It is the
**target-order / target-completeness** property:

> for target `t`, every genuine prime exponent `x < t`, not merely every one
> at most `max S`, belongs to `S`.

The actual prefix `S_m` has this property for `t = stepPoint m`.  The
counterexample set with `D=2309, t=2330` does not: it omits the true prime
exponents `2317,2318,2320,2323,2324,2327` between `D` and `t`.

I formulate the resulting target-complete invariant (TC below).  It is
unproved.  Its finite evidence is strong, and it gives two precise proof
obligations rather than the dead generic-superset statements.

All rank computations below are exact Gaussian elimination over `F2` on
Python integers.  Scripts and logs are in this directory.

## 1. Definitions and the new invariant

Let `x` be a *true prime exponent* if `2x+3` is prime.  Let

```
B_t = { x : 0 <= x < t and 2x+3 is prime },
A_t = { x : 0 <= x < t and x is Allowed }
```

(the archive's 4-prime Allowed predicate: `x > r_q and x == r_q mod q` is
forbidden for `q in {3,5,7,11}`, where `r_q=(q-3)/2`).

We have `B_t subset A_t` for true prime-exponent targets `t`.  Say `S` is
**t-complete** if `B_t subset S subset A_t`; write `D=max S < t`.  Define
`Pcond(S,t,D)` exactly as in `Ar20Endpoint.lean`.

### Target-Completeness invariant (TC)

For every true prime exponent `t > 55` and every finite `t`-complete `S`,

```
Pcond(S, t, D)  holds,       D=max S.
```

This is a finite, concrete `F2` rank assertion for each `t`.

**TC implies `Pm` for all `m >= 30`.**  Take `t=stepPoint m` and
`S=shiftedExponents m`.  Then `S` is exactly `B_t` (all odd primes below
`p_m`, shifted by `(p-3)/2`) and `t` is the next true prime exponent, so
`S` is `t`-complete.  Thus `Pcond(S_m,t,D_m)=Pm m`.  The base `t>55` covers
`m>=30`; finite base supplies the smaller cases.

TC is stronger than `Pm`: it permits arbitrary extra Allowed composite
exponents below `t`, provided all true prime exponents below `t` are
present.

## 2. Why the old countermodels do not refute TC

The audit set is

```
D=2309, c=2307,
S = {r<=D:2r+3 prime} union {c-r: r in B, 0<=c-r<=D, Allowed(c-r)} union {D},
|S|=861.
```

The true prime exponents in `(2309,2330]` are exactly

```
2317, 2318, 2320, 2323, 2324, 2327, 2330.
```

Thus `S` is **not** `2330`-complete: it omits the first six.  It *is*
`2317`-complete (it contains every true prime exponent below `2317`).
Exact ranks (`tcomplete_checks.py`, log `tcomplete_checks.out`):

```
audit S, target 2330:                 rank 859 < 860 = |S|-1   (the old failure)
audit S, immediate-next target 2317:  rank 860 = 860           (P true)
audit S + {2317}, target 2330:         rank 861 = 861           (failure repaired)
audit S + {2317,2318,2320,2323,2324,2327}, target 2330:
                                       rank 866 = 866           (P true)
all Allowed exponents <2330 (A_2330): n=972, D=2329,
                                       rank 971 = 971           (P true at t=2330)
```

So adding just the **first** skipped true prime exponent repairs the old
failure at `t=2330`.  The 832-step chain only refutes statements containing
no target-order requirement.  This is a genuine extra property of the actual
prefix not shared by that chain and not mentioned in the archive's
`PrimeComplete` definition.

The earlier prime-only-support idea is also sharpened: the audit witness
`W0` contains the composite exponent `2254` (`2*2254+3=4511=13*347`), and
deleting either `2254` or the composite `83` (`2*83+3=169=13^2`) from the
audit set restores full rank at target `2330`.  But the more decisive
distinction is target-completeness, since completing the missing true primes
also restores full rank.

## 3. Finite evidence for TC and for the stronger all-target window

### 3.1 Actual prefixes, every target in `(D,2D]`

`all_t_scan.py` (log `all_t_scan.out`) exhausted every integer target
`D < t <= 2D` for `m=30,...,120`, not just the actual next prime target.
The only failures were

```
m=30, D=55: t in {56,57,58}
m=34, D=68: t=75
```

None is a true prime-exponent target (`2t+3` is composite for all four).
For `m=31,...,120`, **every** target in `(D,2D]` passed.  This is stronger
than `Pm` on this range and shows that finite failure of a window statement
is confined to non-prime-exponent targets.

A random probe `window_random_scan.py` tested, for each of
`m=150,200,300,500,750,1000,1500,2000`, 43 targets in `(D,2D]` (including
the actual next target), with no failure.  This is only sampling.

### 3.2 Randomized `t`-complete supersets

`tcomplete_random.py` (log `tcomplete_random.out`) formed sets containing
**all** true prime exponents below `t`, then added random Allowed
non-prime-exponent positions.  The inclusion probability varied over
`0.2,0.4,0.6,0.8,0.9,0.95,0.99`.  Results:

```
t=1000: 117 available composite-Allowed positions, 40 trials, 0 failures
t=2000: 284 available composite-Allowed positions, 15 trials, 0 failures
t=2330: 342 available composite-Allowed positions, 15 trials, 0 failures
```

The exhaustive dense endpoint `A_2330` also passes, as recorded above.

A more adversarial test is `complete_audit_scan.py`: start from the audit set
(the one that caused the old counterexample), then add every true prime
exponent in order.  The set is then `t`-complete at every true target `t`,
while retaining all the old composite-Allowed points.  It passed all 277
true prime-exponent targets through `t=3500` (`complete_audit_scan.out`),
ending with `n=1138,D=3499`.  The extended run to `t=8000`
(`complete_audit_scan_8000.out`) tested 1239 true targets, ending with
`n=2100,D=7999`, again with **0 failures**.  This is a direct continuation
of the repair at `2317`, not just a random sample.

For smaller `t`, `dense_supersets.py` checked the maximal allowed set
(all Allowed points below each actual prefix maximum `D<=200`) at every
prime-exponent target; none failed.  `random_supersets.py` additionally
sampled random subsets of the available composite-Allowed positions.
The existing exhaustive `m<=50000` checks cover the minimal t-complete set
`B_t` (the actual prefix) at its next target.

These computations are evidence, not proof.  In particular the audit shows
that a statement with the same local membership predicates but without
`t`-completeness is false.

## 4. A precise route / the remaining proof obligations

TC suggests two concrete statements.  Neither is in the known-dead list.

1. **Dense endpoint.**  For each true prime exponent `t`, with
   `A_t = {x<t: Allowed(x)}`, `D=max A_t`, prove
   `rank B(A_t,t) = |A_t|-1`.  This is the maximal `t`-complete set and is
   the easiest place for local residue/counting structure to help.
2. **Composite-deletion monotonicity inside the interval.**  For
   `B_t subset S subset A_t`, removing an element of `S\B_t` (an Allowed
   composite exponent) from a true set cannot destroy `Pcond` at the fixed
   target `t`; equivalently, adding such points can only lower rank.  If
   true, (1) implies TC by deleting `A_t\S`.  The random tests above are
   consistent with it.  In the non-`t`-complete audit regime the analogous
   statement is false, so any proof must use `B_t subset S` (specifically
   the already-present true prime exponents), not just Allowedness.

Equivalently one may try direct induction over consecutive true prime
exponents: the audit repair table is the smallest concrete instance of the
desired step.  The step must use the fact that the next target `t` is the
least true prime exponent above the current one, i.e. it cannot skip
`2317,2318,2320,2323,2324,2327`.

Why this is a conceptual obstruction as well as a route: the 832-step
example proves that any argument based only on chain-level/prime-complete/
Allowed/admissible hypotheses cannot work.  The exact set of prime exponents
contributes the global *order-completeness* statement `B_t subset S`, which
the old chain violates.  Conversely, proving TC now requires a genuine
global rank/monotonicity theorem inside the interval `[B_t,A_t]`; no such
proof is known, and the computations above only establish small `t` and
sampled cases.  No Lean formalization was made and no archive file was
modified.

## 5. Files

All in `F:\GoldBach\markel-lean\ar20_work\wild\`:

* `ar20lib.py` — exact `F2` row/rank/nullspace toolkit, prime sieve.
* `tcomplete_checks.py`, `tcomplete_checks.out` — audit failure, skipped
  true exponents, repair after adding `2317`, dense `A_2330` check.
* `all_t_scan.py`, `all_t_scan.out` — exhaustive all targets in `(D,2D]`,
  `m=30..120`.
* `window_random_scan.py` — random larger-target sampling.
* `tcomplete_random.py`, `tcomplete_random.out` — randomized
  `t`-complete supersets.
* `complete_audit_scan.py`, `complete_audit_scan.out`,
  `complete_audit_scan_8000.out` — the audit superset completed by all true
  prime exponents, tested at 1239 successive targets through `t=8000` with
  no failure (277 through `t=3500`).
* `dense_supersets.py`, `random_supersets.py`, `random_prime_sets.py`,
  `sparse_prime_sets.py`, `deletion_chain.py` — supporting probes
  (prime-only vs composite support, dense/sparse allowed supersets,
  deletion fragility of the audit set).
