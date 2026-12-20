# Test of the "smooth H" direction

Date 2026-12-19, round 4. Work in
`F:\GoldBach\markel-lean\ar20_work\dir1\`.

## Definitions used

Let H be palindromic monic of degree h over F2.  Write its factorization
into monic irreducibles over F2.  A self-reciprocal irreducible contributes
one factor of degree d; a non-self-reciprocal pair {f,f^rev} contributes
two factors of degree d each.

* (S_abs) "12-smooth": every irreducible factor has degree <= 12.
* (S_rel) "relatively smooth": every irreducible factor has degree
  noticeably smaller than h, e.g. <= h/2 (or <= sqrt(h)).
* "factor-degree multiset": sorted list of irreducible degrees with
  multiplicity.
* "block type": list of (degree, multiplicity in H, S/P), S=self-reciprocal
  irreducible, P=one member of a reciprocal pair.

The needed window W(H) = minimal N such that the linear system at all
n<=N with a_n=0 has rank h/2 (kernel exactly span{H}).  N=2h works iff
W(H)<=2h.

## (1) The 58 N=2h failures for h<=28

Parsed from `rankcheck36.log` (N=2h check over all palindromic H) and
factored with sympy (`analyze_smooth58.py`, data `bad58_rows.pkl`,
`smooth58_out.txt`).

The 58 are distributed by h as

  h:   2  3  4  5  6  7  8  12 13 14 15 16 17 18
  # :  2  2  3  3  3  3  1   4  2  4  4  9  9  9

(no failures at h=9,10,11 nor at h=19..28; all 58 lie in h<=18).

* Every one of the 58 is **12-smooth**: the distribution of the maximum
  irreducible factor degree is

    max degree: 1  2  3  4  6  7  12
    count     : 4 13 17  5  2  2  15

  (sum 58).  So under (S_abs) with bound 12, the proposed statement
  "N=2h failure => 12-smooth H" holds in the verified range.  Since there
  are no failures at all for h=19..52, it is vacuous there.
* However, they are not "smooth" in any relative sense:
  - h=12, H=0x1aeb is an IRREDUCIBLE self-reciprocal polynomial of
    degree h=12; W=36 > 2h=24.  It is a single factor of degree h.
  - h=13 H=0x2f3d has factor degrees [1,12]; h=14: [1,1,12] and [2,12];
    etc.  15 of the 58 contain a degree-12 factor, and many of those
    factors are larger than h/2 (e.g. the h=13 [1,12] example).
  - h=2 H=0x7 = x^2+x+1 is irreducible of degree h=2 (trivial, but same
    point).
  Hence if "smooth" means all irreducible factors have degree <= h/2 (or
  any bound tending faster than h), hypothesis (A) is FALSE at h=12.
  The only precise true form found is "12-smooth" (an absolute bound 12),
  which is vacuous as an explanation for h>=19.
* All degree multisets of the 58 are distinct, so they give no collision
  test for (B).

## (2) Needed window is NOT a function of factor degrees/multiplicities

Enumerated every palindromic H for h<=14 and computed W(H), factor
degrees/multiplicities, and block type (`factor_need_small.py`,
`factor_need_small_out.txt`).  Among these:

* 61 distinct factor-degree multisets occur for >=2 H with more than one
  different needed window.
* Even after recording block type (degree, multiplicity, S/P), 40 block
  types have >=2 H with different needed windows.

Explicit counterexamples (all h=10 unless stated):

1. Same factor-degree multiset, even same block type:
   degree multiset (10), block type ((10,1,S),):
     H=0x4a9  W=18
     H=0x623  W=15
     H=0x7ff  W=15
   (all three are palindromic irreducible self-reciprocal degree-10
   polynomials).  So the same (degree, multiplicity, self-reciprocal)
   data gives different W.

2. Same block type ((5,1,P),(5,1,P)) = product of one reciprocal pair of
   degree-5 irreducibles:
     H=0x5ad  W=18
     H=0x471  W=15
     H=0x6fb  W=12
   Again same degree/multiplicity and same S/P pattern, different W.

3. Same degree multiset (4,4) (h=8):
     H=0x155 = Phi5^2              W=11
     H=0x1bb = (deg4 irreducible)*(its reciprocal)  W=16
   (block types differ here, but the plain degree multiset is identical.)

4. Same block type ((1,2,S),(10,1,S)) (h=12):
     H=0x1803 W=16, H=0x160d W=18, H=0x1eaf W=15.
   Same for ((2,1,S),(5,1,P),(5,1,P)): H=0x1843 W=18, 0x1d57 W=15,
   0x10e1 W=16.

Thus (B) is false: the exact needed window depends on the actual
irreducible polynomials (their coefficients), not only on degrees,
multiplicities, or even S/P block type.  A "max needed window by factor
data" is not well-defined.

## (3) Consequence for (C)

* Without (B), the proposed route "smooth factor data determines/bounds the
  window, then prove <=2h for h>=19" has no foundation as stated.
* The numerical target "all smooth H with h>=19 have W<=2h" is
  consistent with the exhaustive data (all H, smooth or not, h<=52 have
  W<=2h; 400 smooth products h=49..120 also pass).  It is therefore
  plausible as a true statement, but it is just a restriction of the
  original uniform lemma, and a proof cannot use only degree/multiplicity
  data.
* The 58 data do show a useful qualitative fact: all actual N=2h failures
  are 12-smooth, and their factor degrees come from {1,2,3,4,6,7,12}.
  This may be a classification lead (bounded absolute degree), but if
  12-smoothness is used one must explain why every degree->=13 factor
  forces W<=2h; the false determinism claim cannot supply that.

## Honest feasibility verdict

The proposed smoothness route does not look viable as stated.
(A) holds only for the absolute "12-smooth" notion and is false for any
relative smallness notion (H=0x1aeb is irreducible degree h=12 with
W=36>2h).  (B) is decisively false: many same-degree/same-block-type H
have different W.  (C) remains numerically plausible but would need a
coefficient-level argument, not a factor-degree/multiplicity one.  No new
proof was obtained.
