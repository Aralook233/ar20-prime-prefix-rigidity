# AR20 mod-3 conditional reduction and extended checks

Date: 2026-12-19, continuation by ar20-new.

## Verified Lean

New file `../Ar20Mod3.lean` compiles from `F:\GoldBach\markel-lean` with

```
lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false Ar20Mod3.lean
```

exit 0, no sorry/admit/axiom; log `../Ar20Mod3_compile.out` (warnings are only
deprecated `if_pos`/`if_neg` names).

Main declarations:

* `Mod3Hits A`: every `G` with `reflect h G = G`, `natDegree G <= h`,
  `G != 0`, `G != H := gcd A A.reverse` has a coefficient 1 in
  `(A/H)*G` at some positive exponent divisible by 3.
* `primePoly_coeff_eq_zero_of_three_dvd`: actual prime polynomials have
  coefficient zero at every positive multiple of 3.
* `support_trivial_of_mod3Hits`: if `E` is kernel, coefficient-supported in
  `A`, and `Mod3Hits A`, then `E = 0` or `E = A`.
* `crossing_even_of_mod3Hits`: for `m >= 9`, `Mod3Hits (primePoly m)`
  implies the literal AR20 crossing rigidity for that `m`.

`Mod3Hits (primePoly m)` itself remains open; no unproved declaration is
introduced as an axiom.

## Exhaustive computations extended

* `ar20new_scan_big.py` with defaults was run for every `9 <= m <= 16000`:
  no nontrivial `G` had `support (A0*G) subset support A`.
* Re-ran exhaustive for `16001 <= m <= 17000`: no counterexample. Largest
  first violating exponent in this range was 30; observed `h` maximum in
  this range was 22. Globally max known `h` is still 28 at `m=15398`.
* `ar20new_hscan.py`: h-only check, no `h > 28` for `16001 <= m <= 17000`.
* Mod-3-only filter `(A0*G).coeff e = 0 for every positive e divisible by 3`:
  zero nontrivial survivors for all `m <= 1000` (exhaustive), and now zero
  nontrivial survivors for every `16001 <= m <= 17000` (exhaustive).

## Warning: mod-3 filter is fragile, not a general prime-set lemma

Exhaustively checking all 3003 nine-element subsets of
`{3,5,7,11,13,17,19,23,...,59}` that contain 3 found 35 with a nontrivial
mod-3-only survivor. Example:

```
S = {3,5,7,11,13,17,23,29,31}, h=8, G=0b11101110
```

gives `A0*G` with zero at every positive multiple of 3 and weight 6, though it
is not subset-supported (first violations at exponents 8 and 11). Thus any
proof of `Mod3Hits (primePoly m)` must use special information about the
initial prime prefix, not just primality or the absence of positive multiples
of 3. Earlier arbitrary-prime example lacking the prime 3 is superseded by
this stronger warning.
