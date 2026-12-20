# dir15 round 8: cross-parameter use of Q(S,u) for the (M1)-(M2) system

Date: 2026-12-19. Rank-only computations with the corrected
`dir18/gf2.py`. No persistence claim.

## 0. Outcome

Concrete linear-algebra test on valid transitions S30 -> S30∪{64}, t=67
and S42 -> S42∪{94}, t=95:

* The full (M1)-(M2) target system has only the zero solution (as it must,
  since target P(S',t) holds in these instances).
* If the modified-row equations (M1 with `x-k in S`) are dropped and only
  the unmodified (`x-k not in S`) equations plus the tail equations (M2)
  are kept, a nonzero residual space remains (dim 2 at S30/x64/t67,
  dim 15 at S42/x94/t95).
* At S30/x64/t67 all 3 nonzero vectors of the residual 2-space satisfy
  **every** Q(S,u) condition for every admissible u>D: for each u there
  is a row k in B_S(u) with `<w,d_k>=1`.  Hence "using Q(S) at all
  admissible u" as a black-box family of kernel conditions does NOT
  eliminate these candidates.  The modified-row equations are essential.

So this particular cross-parameter route does not close heredity.  No
proof or counterexample found.

## 1. What Q(S,u) gives

For an admissible u>D, P(S,u) is equivalent to

```
ker( rows d_k, k in B_S(u) ) = span{1_S}        (dual form).
```

In particular for `u=x`, `B_S(x)={k<=D : x-k notin S}` is exactly the set
of indices with `b_k=[x-k in S]=0` (the "complement of modified
directions").  Q(S) is the conjunction over all admissible u>D; for
u>2D, B_S(u)=[1,D] and this is old rigidity.

Notice first a structural point: for every admissible u, the row span of
`{d_k : k in B_S(u)}` is E_S (dimension n-1), the same space.  So the
"extra rowspaces from other u" do not enlarge the old-coordinate span;
Q(S,u) can only act through the *dual kernel exclusions*
`ker(B_S(u))=span{1}` (or equivalently through which row subsets are
certified to span).

## 2. Concrete test at S30, x=64, t=67

S=S30 (n=29,D=55).  t=67,c=3.  From round7:
K=b0 ∪ b1 with b0 = K∩{x-k∉S} (25 rows), b1 = K∩{x-k∈S} (8 rows).  The
exact target system is, over w∈F2^S:

```
b0: <w,d_k> = 0 ;
b1: <w,d_k> + w_{x-k} = 0 ;
tail: w_q=0 for q∈S∩[0,x-D-1], c+q∉S, c+q≠x.
```

(Dual derivation from round6: v∈ker target gives w=v|S+v(x)1_S; v
constant iff w=0.)

Full system: rank n=29, nullspace dimension 0 (`nullspace` with the
corrected dir18 routine).

### Relaxation: keep only b0 and tail equations

Then `nullspace` has dimension 2.  Its 3 nonzero vectors have Hamming
weights 15, 18, 13.  For each of them we checked all admissible
`u∈(D,2D]` (the rest are trivial by rigidity): for every such u there is
at least one `k∈B_S(u)` with `<w,d_k>=1`.  Equivalently:
`w ∉ ker(B_S(u))` for every admissible u.  So all three candidates are
consistent with the whole Q(S) (they do not produce any bad admissible
parameter).

Therefore adjoining the full Q(S) kernel-exclusion facts leaves the
residual 2-space intact; it does not force w=0.  The 8 b1 equations
(modified rows) are what removes these candidates in this instance.

## 3. Test at S42, x=94, t=95

S=S42 (n=41,D=89), x=D43=94, t=D44=95, c=1.  Full target system has
nullspace 0 (round7 rank 41).  Dropping the b1 equations (here 27
modified rows) and keeping b0 (25 rows) + tail leaves nullspace dimension
15.  Again these are candidates satisfying Q(S) (Q(S42) is true on all
checked admissible u); Q cannot distinguish them from the zero solution.
(The full Q data for S42 is the verified range of dir18/19; no new
counterexample to Q was found.)

## 4. Conclusion

The concrete "use Q(S) at all admissible u to eliminate the round7
obstruction" test is negative in the direct sense: Q(S,u) is a family of
kernel exclusions, and the residual candidates (after removing the
modified-row equations) satisfy all of them.  The modified-row
equations (M1) cannot be derived from Q(S) alone by linear elimination in
these instances.  A proof of fixed-core heredity still needs to use the
specific S⊇S30 structure inside the modified equations, not only Q's
dual kernel conditions.

No new Lean formalization.  All computations were exact GF(2) rank /
nullspace (dir18/gf2.py), scripts are inline in the round-8 transcript.
