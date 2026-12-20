# dir23_matroid — evaluating the binary-matroid single-element-extension angle for P_m

Date: 2026-12-19. Author: ar20-matroid. Platform read-only: this directory only.
Inputs: `ar20_archive/README.md`, `ar20_archive/AUDIT_REPORT.md`,
`ar20_work/dir15/{REPORT,PERSISTENCE_REPORT,PERSISTENCE2_REPORT,PERSISTENCE3_REPORT,
AUDIT_RETRACTION,FIXED_CORE_REPORT,ABSORB_REPORT,CROSSPARAM_REPORT,DIRECT_M_REPORT,
MINIMAL_N_REPORT,CPC_REPORT}.md`, `ar20_work/dir16/REPORT.md`,
`ar20_archive/Ar20Endpoint.lean` (definitions of Pm/Pcond/Bset).

All new computations: `matroid_facts.py` (output `matroid_facts.out`),
`fundgraph.py`, and the exploratory `diag*.py` in this directory. Exact integer
arithmetic over F2 (bitmask elimination, dir15/gf2.py).

## 0. Verdict (short)

**No proof of P_m and no usable new criterion comes out of matroid
extension theory.**  The reason is structural, not just a failed search:

1. The actual transition S_m -> S_{m+1}=S_m ∪ {t} (t=D_{m+1}) is **not** a
   single-element extension of the old column matroid in the Crapo/Tutte
   sense.  For every actual prefix m=9..60 (and in the rigid regime in
   general) `M(S_{m+1})\ t = U_{n,n} != U_{n-1,n} = M(S_m)`: the matroid
   restricted to the old ground set changes rank (n-1 -> n).  Extension
   theory (modular cuts, fundamental circuits, rank function on E ∪ {e})
   applies only when N\e = M.  Here the primal transition is instead a
   rank-+1 *lift* (the free lift) of the uniform circuit U_{n-1,n} to the
   free matroid U_{n,n}, followed by adding t.
2. In the dual the transition *is* a genuine single-element extension
   `U(1,n) -> U(1,n+1)` of the trivial rank-1 matroid M(S_m)^*.  But U(1,n)
   has only three single-element extensions (Crapo's modular cuts
   ∅, {E}, {∅,E}); checking which one occurs is exactly the original rank
   statement.  Nothing arithmetic is supplied by the classification.
3. The most obvious "rank-up criterion for adjoining a column", rank[A_m | v_t]
   with v_t(k)=[t-k ∈ S_m], is **always n** for m=9..60, including the 19
   values m<30 where P_m is false.  It is vacuous and does not imply P_m.
4. P_m is not a function of the matroid-extension isomorphism type: the pair
   (M(S_9),M(S_10)) and the pair (M(S_30),M(S_31)) are both
   U(r,r+1) -> U(r+1,r+2) (uniform circuits), hence isomorphic extension
   patterns, yet P_9 is false and P_30 is true.  Any theorem stated purely
   in terms of the matroid(s) and their extension type would give the same
   answer at both m; it cannot decide P_m.  A proof must use the specific
   representation (i.e. the actual rows), which is the original linear
   algebra.
5. The fundamental graph of the only natural non-trivial matroid here (the
   row matroid on ground set [1,D]) is dense/generic relative to the greedy
   basis (fundamental-circuit sizes 8..21 of rank 28 at m=30), so there is
   no sparse/path-like structure to which a structural theorem could apply.
6. Trying to close the extension statement uniformly over parameters reduces
   to the already-dead objects: cross-parameter Q (refuted as a hereditary
   invariant in round 2/5, explicit S_32,x=67,t=1219 counterexample),
   C_PC (false at D=2309), and core-column/fixed minor certificates
   (DIRECT_M: at S_42 the target rows projected to the S30 core columns
   have rank 29 < 41; dir16: no uniform fixed minor).

So the matroid language gives a clean dictionary but no proof; all the
arithmetic content of P_m survives untouched.  I recommend treating the
matroid angle as archived/negative for proving P_m.

---

## 1. The dictionary (all over F2)

For S=S_m, |S|=n, D=D_m=max S:
* A(S) = (r x n) matrix, rows d_k, k=1..D, columns indexed S:
  d_k(p) = [p-k∈S] + [p+k∈S].
* Every row has even weight, so the row space R(S) ⊆ E_S := {even-weight
  vectors in F2^S}, dim E_S = n-1, and the all-ones vector 1_S is always
  in the kernel.  `Rigid m` means R(S_m)=E_S, i.e. rank A(S_m)=n-1, i.e.
  the column matroid is the uniform circuit U_{n-1,n}.
* `P_m` is `Pcond S_m t D_m` with t=D_{m+1}.  With
  B_m = {k∈[1,D] : t-k∉S}, C_m := [1,D]\B_m = (t-S)∩[1,D],
  P_m ⇔ rank of the rows {d_k:k∈B_m} is n-1 ⇔ B_m spans the row matroid
  M_R(S_m) ⇔ C_m is independent in M_R(S_m)^* (dual row matroid).
  Equivalent dual form: ∃ nonconstant w with <w,d_k>=0 ∀k∈B_m.
* `P_m` is a property of the chosen row subset B_m, not of the isomorphism
  type of any matroid attached to S_m (see §3.4).

## 2. Exact computations (new, reproducible)

`matroid_facts.py` prints for m=9..60: n,D,t; rank full M(S_m); rank of B
rows; truth of P_m; rank M(S_{m+1}); rank of M(S_{m+1}) restricted to the
old columns S_m (= rank of N\t); rank of the naive single-column extension
[A(S_m) | v_t]; |C_m|; rank M_R(S_m)^* = D-n+1.  Excerpt:

```
m  n  D  t   rM  rB   P?  rN  rN|S(old cols)  r([A_m|v_t])  |C|  rank(M_R*)
 9  8 10 13   7   5  n    8   8          8          5     3
...
24 23 43 47  22  21  n   23  23         23         20    21
25 24 47 49  23  23  Y   24  24         24         22    24
...
30 29 55 62  28  28  Y   29  29         29         24    27
31 30 62 64  29  29  Y   30  30         30         28    33
...
60 59 139 140 58 58  Y   59  59         59 ...
```

Verified in the whole range m=9..60:
* rM = n-1 and rN = n for every m: every actual prefix pair is
  rigid -> rigid, i.e. U_{n-1,n} -> U_{n,n+1}.
* rN|S(old cols) = n for every m.  So N\t = U_{n,n} has rank n, while
  M(S_m)=U_{n-1,n} has rank n-1.  **N is not an extension of M(S_m)**
  (deletion of t does not recover the old matroid).
* [A_m | v_t] has rank n for every m, including m=9..24,26..29 where P_m
  is false (rB<n-1).  So the "the new column raises the rank" extension
  criterion is satisfied even when P_m fails: it is not the right object.
* P_m fails for m=9..24,26..29 (rB 5,5,7,...,21,23,24,26), holds at m=25
  and all m=30..60, matching dir15 `verifyP.out`.
* Size bound: P_m requires |C_m| ≤ rank M_R^* = D-n+1.  This is necessary
  but NOT sufficient: m=24 has |C|=20 ≤ 21 yet P_24 false (rB=21<22).
  So no pure counting/Hall-size argument shows independence.
* `N/t = U_{n-1,n} = M(S_m)` in the rigid regime (contraction, not
  deletion).  Dualizing: N^* = U_{1,n+1} is a genuine single-element
  extension of M(S_m)^* = U_{1,n}.

`diag*.py` reproduce these facts (diag.py naive extension; diag2.py ranks
of X=M_{m+1}|_S, rows k≤D, tail rows; diag3.py prefix rank sequences —
increments mostly at k=1,2,... (usually 1..n-2) with a couple of gaps
near the end (e.g. m=30: 1..25,27,28,30), so M_R is not the "obvious"
Schubert/nested matroid; diag4.py: for m=9,10,12,15 the basis
family is not a Schubert/freedom family (e.g. m=9: lex-min basis
{1..6,8}, but {1..7} is not a basis while many non-Schubert bases exist)).
`diag3` also shows the prefix spans do not give P: P's row set B_m is not
an initial segment and its rank is not controlled by the prefix ranks.

## 3. What single-element-extension theory says, and why it does not apply

Standard facts (Crapo 1965; Oxley, *Matroid Theory*, §7.2; Sage
`Matroid.extension`, `Matroid.linear_extension`; M2 `extension`;
Bernstein–Walsh for lifts):

* A single-element extension of M by e is N with E(N)=E(M)∪e and
  N\e=M.  Its rank function is
  r_N(X)=r_M(X) for X⊆E(M), r_N(X∪e)=r_M(X)+1 iff cl_M(X)∈C, where C is
  the modular cut of flats F with e∈cl_N(F).  Vertices: rank-preserving
  extensions are parametrized by nonempty modular cuts; principal
  extension at a flat F has C={flats⊇F}.  Linear/binary extensions are
  represented by adjoining one new column to a binary representation.
* **Condition N\e=M fails for our N=M(S_{m+1})**: by §2, N\t=U_{n,n}≠U_{n-1,n}
  = M(S_m).  So modular-cut / principal-extension theorems do not take
  M(S_m) as input.  In the primal the operation is a rank-+1 lift
  (U_{n-1,n}→U_{n,n}), whose theory is about adding rows to a
  representation; our X is not even obtained from A(S_m) by only adding
  rows (the old rows d_k are modified to d_k+[t-k∈S]e_{t-k}).
  (Indeed the free lift of U_{n-1,n} is U_{n,n}, the unique rank-+1 lift
  on the same ground set; so the matroid-theoretic content of "the lift
  is free" is just its definition.)
* **The dual extension is trivial**: M(S_m)^* = U_{1,n}.  Its modular cuts
  are only ∅, {E}, {∅,E}, giving three extensions:
  - C=∅: coloop extension U_{1,n}⊕coloop; dual N=U_{n-1,n}⊕loop (not even;
    rank N = n-1) — not our N;
  - C={E}: U_{1,n+1} (all parallel); dual N=U_{n,n+1} — this is Rigid_{m+1};
  - C={∅,E}: loop extension U_{1,n}⊕loop; dual N=U_{n-1,n}⊕coloop
    (rank n, but not even-row representable, so impossible for our
    all-even N).
  Given that N is even-row, the only remaining question is whether
  r(N)=n or n-1, i.e. the original problem.  Crapo's classification plus
  evenness rules out one case, but cannot decide between the other two.
* **Even the "obvious" linear-extension rank criterion is vacuous**:
  adjoining the natural vector v_t(k)=[t-k∈S_m] to the columns of A(S_m)
  raises the rank to n for every actual m=9..60, also where P_m is false.
  So rank increase of this single-column extension is not equivalent to P_m.
* **No isomorphism-invariant discriminator**: M(S_9)≅U_{7,8},
  M(S_10)≅U_{8,9}; M(S_30)≅U_{28,29}, M(S_31)≅U_{29,30}.  In both pairs
  the extension/dual-extension type is "parallel extension of U_{1,n}",
  but P_9 is false (rB=5<7) and P_30 is true (rB=28).  Hence no theorem
  depending only on the matroid(s) and the extension type can prove P_m;
  a proof would have to use the concrete row vectors again.

### Fundamental graph

Greedy basis B0 for the row matroid M_R(S_m) (ground set [1,D], rows d_k),
and fundamental circuits C(e,B0) for nonbasis e were computed
(`fundgraph.py`).  At m=30: rank 28, B0={1..25,27,28,30}, 27 nonbasis
elements, fundamental-circuit sizes 8..21 (histogram {8:1,9:2,12:3,13:3,
14:5,15:2,16:3,17:3,18:3,19:1,21:1}); total incidences 394.  At m=40:
sizes 12..25, sum 932.  At m=31 there are two zero fundamental circuits
(loops/zero rows d_k).  The fundamental graph is dense, not a path/forest/
sparse graph; no structure theorem (gammoids, lattice-path matroids,
regular/transversal presentations) applies visibly.  Also the basis family
is not a Schubert/nested matroid family (`diag4.py`), so the cheap
freedom-matroid spanning criterion is unavailable.

## 4. Reduction to previously dead things

* **Cross-parameter Q** = "P(S,u) for every admissible u>D".  In matroid
  language this is exactly: for every admissible u, the set
  C_u=(u-S)∩[1,D] is independent in the dual row matroid M_R(S)^*.  A
  matroid proof that tries to avoid the single transition by showing that
  *all* the corresponding extensions are parallel (for all u) would need
  this Q.  Q is dead as a hereditary invariant: round 2/5 retracted
  Q(S)⇒Q(S∪{x}) and R_inf; explicit S=S_32, x=D_33=67 admissible, Q(S_32)
  true, Q(S_33) fails at t=1219 (rank 30<31), cf.
  `PERSISTENCE3_REPORT.md`/`AUDIT_RETRACTION.md`.  (Q itself holds for the
  actual prefixes in the checked range; its failure is as a propagation
  statement, which is what any induction needs.)
* **C_PC / prime-complete all-S version**: the D=2309 set (c=2307,
  |S|=861, t=2330) is prime-complete, allowed, S30⊆S, and
  rank B rows=859<860.  So any criterion of the form "for every
  prime-complete S⊇S30 and every admissible t the [extension] is ..."
  is false (`AUDIT_REPORT.md` §2).  Only the actual-prefix S=S_m, t=D_{m+1}
  remains meaningful.
* **Core-column minors**: any certificate of "B_m spans" read off from
  minors supported on the fixed core S30 columns is blocked: at S_42 the
  target rows projected to the S30 columns have rank only 29<41
  (`DIRECT_M_REPORT.md`).  dir16 found no fixed row basis / fixed minor
  for the related kernel-window rank lemma; the determining minors look
  generically Boolean.  A variable-minor matroid certificate is just the
  original rank computation.
* **The naive single-column extension** (the only literal "rank-up
  criterion" attached to the data) was tested in §2: always n, hence
  vacuous and unrelated to P_m.

## 5. Recommendation

Do not spend more effort trying to derive P_m from Tutte/Crapo extension
theory.  The matroid dictionary is:
  P_m  ⇔  C_m=(D_{m+1}-S_m)∩[1,D_m] independent in M_R(S_m)^*,
and nothing more.  The actual transition is a lift, not an extension; the
dual extension is of the trivial rank-1 matroid; the extension type is
isomorphic for P-true and P-false m; the fundamental graph is dense.
Every uniform strengthening (Q, C_PC, fixed/core minors) is already dead.
Any remaining proof of P_m must still be an arithmetic argument about the
specific rows d_k (or an equivalent analytic statement), not a matroid
extension criterion.

## References consulted

* H. H. Crapo, "Single-Element Extensions of Matroids", J. Res. NBS B
  69B (1965) 55–65, https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p55_A1b.pdf
* J. Oxley, *Matroid Theory* (2nd ed.), §7.2 (modular cuts; Prop. 7.2.6
  principal extensions), author's draft:
  https://www.math.ens.psl.eu/~benoist/refs/Oxley.pdf (pp. 67–70)
* E. Katz, "Matroid Theory for Algebraic Geometers", arXiv:1409.3503,
  §5.5 (Extensions): https://ar5iv.labs.arxiv.org/html/1409.3503
* SageMath matroid docs, `extension`, `linear_extension`, `modular_cut`:
  https://doc.sagemath.org/html/en/reference/matroids/sage/matroids/matroid.html ,
  https://doc.sagemath.org/html/en/reference/matroids/sage/matroids/linear_matroid.html
* Macaulay2 Matroids package, `extension` (modular cut / linear subclass):
  https://www.macaulay2.com/doc/Macaulay2/share/Macaulay2/Matroids/doc-Matroids.m2
* D. I. Bernstein, Z. Walsh, "Matroid lifts and representability",
  arXiv:2306.12543: https://ar5iv.labs.arxiv.org/html/2306.12543
* (searched; no theorem matching uniformly-changing-row transitions was
  found on arXiv math.CO / MathOverflow / nLab: single-element extension
  theory is formulated for N\e=M.)

## Files

* `matroid_facts.py`, `matroid_facts.out` — main numeric table m=9..60.
* `fundgraph.py` — greedy-basis fundamental circuits m=30,31,40.
* `diag.py`, `diag2.py`, `diag3.py`, `diag4.py` — exploratory checks.
