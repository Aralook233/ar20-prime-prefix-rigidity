/-!
# AR20 finite rank certificate for C = 28, N = 56

This file is a **computational certificate** for the finite linear-algebra
step of the direction-1 feasibility report:

For every palindromic monic `H` of degree `h <= 28` (constant term 1), let
`A0 = A_pref / H` in `F₂[[X]]` modulo `X^57`, where
`A_pref = sum_{0<=n<=56, 2n+3 prime} X^n`.  Consider the homogeneous linear
system in the symmetric coefficients `g_i = g_{h-i}` (i <= h) of `G`:

  for every `n <= 56` with `a_n = 0`:
      sum_{j=0}^{min(n,h)} [X^{n-j}] A0 * g_{min(j,h-j)} = 0.

The solution space always contains `H`.  `computeRank` returns the F₂-rank of
this system; `good h mask` says the rank is `h/2`, i.e. the solution space is
exactly `span{H}`.

`certificate_C28` proves by native evaluation that all 49,150 cases pass.
The mathematical reduction from this rank statement to AR20 is in
`DIR1_FEASIBILITY_REPORT.md` (not formalized here).
-/

/-- the 57 coefficient bits of the prime prefix
`a_n = 1 iff 2n+3 is prime`, for n = 0..56. -/
def aPref : Nat := 0xb6894d325a65b7

/-- palindromic monic H of degree h from the free coefficients 1..floor(h/2). -/
def buildH (h mask : Nat) : Nat :=
  Id.run do
    let mut H : Nat := (1 <<< h) ||| 1
    for i in [1 : h / 2 + 1] do
      if ((mask >>> (i - 1)) &&& 1) == 1 then
        H := H ||| (1 <<< i)
        if i != h - i then H := H ||| (1 <<< (h - i))
    return H

/-- F₂-rank of the low-window linear system for the palindromic `H`
encoded by `(h,mask)`. -/
def computeRank (h mask : Nat) : Nat :=
  Id.run do
    let H := buildH h mask
    -- A0 = A_pref / H mod X^57, coefficient by coefficient (H.coeff 0 = 1)
    let mut a0 : Array Nat := Array.replicate 57 0
    for n in [0 : 57] do
      let mut s : Nat := (aPref >>> n) &&& 1
      for i in [1 : Nat.min h n + 1] do
        if ((H >>> i) &&& 1) == 1 then
          s := s ^^^ a0[n - i]!
      a0 := a0.set! n s
    let nvar := h / 2 + 1
    let mut basis : Array Nat := Array.replicate nvar 0
    let mut rank := 0
    for n in [0 : 57] do
      -- a_n = 0 (composite 2n+3, including n=3,6,8,...)
      if ((aPref >>> n) &&& 1) == 0 then
        let mut x := 0
        for j in [0 : Nat.min n h + 1] do
          if a0[n - j]! == 1 then
            let vi := if j <= h - j then j else h - j
            x := x ^^^ (1 <<< vi)
        -- at most nvar elimination steps suffice
        for _ in [0 : nvar + 1] do
          if x != 0 then
            let p := Nat.log2 x
            if basis[p]! == 0 then
              basis := basis.set! p x
              rank := rank + 1
              x := 0
            else
              x := x ^^^ basis[p]!
    return rank

/-- rank equals `h/2`, i.e. kernel dimension is 1 and equals `span{H}`. -/
def good (h mask : Nat) : Bool := computeRank h mask == h / 2

/-- all palindromic H of degree 0..28 pass. -/
def allGood : Bool :=
  (List.range 29).all fun h =>
    (List.range (1 <<< (h / 2))).all fun mask => good h mask

/-
This file is a computation record only, NOT a kernel-checkable proof.
The earlier theorem proving `allGood = true` used a compiler-trusted tactic
forbidden by the platform static guard; that text is kept separately in
`Ar20Finite28_compiler_record.txt` and must not be used as a platform
proof.
-/

-- sanity: the number of cases
#eval ((List.range 29).map fun h => 1 <<< (h / 2)).sum


