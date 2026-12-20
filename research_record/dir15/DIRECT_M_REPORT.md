# dir15 round 9: direct attack on the (M1)-(M2) system, fixed-core heredity

Date: 2026-12-19 (beam C_B continuation). Rank-only computations with
the corrected `dir18/gf2.py`. No persistence claim.

## 0. Outcome

No proof and no counterexample to fixed-core heredity was found.  We record:

1. the exact target system and the concrete projected-rank facts;
2. a targeted hill-climb search for a fixed-core counterexample around the
   dir19 S44 obstruction (none found);
3. structural reasons why the remaining (M1)-(M2) system is not reachable
   by the previously tried routes: round7 (modified units not in the
   unmodified same-parameter span) and round8 (the residual candidates
   after dropping the modified equations satisfy all Q(S,u), so Q adds no
   exclusion).

## 1. The target system again

S finite, max D, x>D 11-admissible, t>x 11-admissible, c=t-x in [1,D].
For w:S→F2, with s_k=<w,d_k>, the condition `P(S',t)` (S'=S∪{x}) is
equivalent to: the only w satisfying

(M1) s_k + [x-k∈S] w_{x-k} = 0   for all k in K:=B_S(t)\{c},
(M2) w_q=0 for q in S∩[0,x-D-1] with c+q notin S and c+q≠x,

is w=0.  (Derivation round6; v in ker target ↔ w=v|_S+v(x)1_S; v
constant ↔ w=0.)

For cases c>x and D<c<=x the target is respectively rigidity of S' and
row-deletion robustness of the full new matrix (round6 §1.2).

## 2. Concrete instances / projected ranks

* S=S30, x=64, t=67: full target rank 29 = n.  Projecting the target rows
  onto the old columns S (dimension n=29) already has rank 29; projecting
  onto the 29 "core" columns is the same thing here since S=S30.
* S=S42, x=94, t=95: full target rank 41.  Projection to old columns S
  already has rank 41.  Projection to the 29 core columns S30 has rank
  only 29 < 41.  So no minor supported on the fixed core columns alone
  certifies the S42 target; the tail columns are genuinely involved.
* Round7: the unmodified target rows at the same parameter span only 27
  (S30) / 26 (S42) dimensions and the modified unit vectors are not in
  that span (S42: none of the 27).
* Round8: dropping the modified (b_k=1) equations leaves residual spaces
  of dim 2 (S30 instance) and 15 (S42 instance); all three nonzero
  residuals of the S30 instance satisfy Q(S,u) for every admissible u.

## 3. Search for a fixed-core counterexample

Hill-climb over sets S with S30⊆S⊆allowed, D=98, t=115 (an admissible
t; D=98 corresponds to the dir19 S44 obstruction without the core),
mutating one allowed tail element at a time and minimizing
nullity = n-1-rank(B_S(t)).  Start from S30 plus the S44 tail
(= S30∪{62,64,67,68,73,74,77,80,82,83,85,88,89,94,95,97,98}), 20000
mutations with random acceptance.  Best nullity found: 0 (no failure).
This is only a search; the dir19 obstruction S44 itself fails at t=115
but does not contain S30 (missing 10,43).

## 4. Conclusion

The direct (M1)-(M2) system remains open.  The core S30 does not give a
core-only minor at S42 (only rank 29 on the core columns), and the
same-parameter absorption of modified rows fails badly there.  A proof
must use combinations of old/tail columns and the specific structure of
S⊇S30 in the modified equations.  No new Lean formalization.
