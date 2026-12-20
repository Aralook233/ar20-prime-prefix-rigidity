# AR20 partial formalization (2026-12-19)

GoldBach task: `L-triangle-log-saving-ar20` (desk `triangle-log-saving`).
Lease 103560, heartbeat loop running (renew_loop.py).

Status: **m = 9 literal case is machine-checked. Full frozen statement (∀ m ≥ 9) is NOT yet proved. Nothing submitted.**

Frozen target (from `prepare`):

```
open scoped Classical in
∀ m : ℕ, 9 ≤ m →
 let S := (Finset.Ico 1 m).image (Nat.nth Nat.Prime)
 ∀ V ∈ S.powerset, (∀ k : ℕ, 0 < k →
  Even ((S.filter fun p => p+k ∈ S ∧ ¬ (p ∈ V ↔ p+k ∈ V)).card)) →
 V = ∅ ∨ V = S
```

## Verified files (Lean 4.36.0 + Mathlib, exit 0, no sorry/admit/axiom)

Compile from `F:\GoldBach\markel-lean` (with elan bin on PATH):
`lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false <file>`

| file | exit | content |
|---|---|---|
| Ar20Reduction.lean | 0 | definitions F2, primeSet, shiftedExponents, polyOf, primePoly, subsetPoly, IsPalindromic; `core_palindromic_decomposition`; `exists_palindromic_reduction` |
| Ar20M9.lean | 0 | `shiftedExponents_nine`, `primePoly_nine_eq`, degree 0/1 classifications, `eq_of_reciprocal_gcd_eq_X_add_one` (conditional on gcd = X+1) |
| Ar20Gcd.lean | 0 | `gcd_A9_reverse : gcd A9 A9.reverse = X + 1` and auxiliary identities |
| Ar20Bridge.lean | 0 | `bridge_of_crossing_even` : original Even cut-count condition ⇒ reversed polynomial symmetry equation |
| Ar20Final.lean | 0 | `crossing_even_nine` : literal m=9 statement, V ⊆ primeSet 9, Even condition ⇒ V = ∅ ∨ V = primeSet 9 |
| Ar20Kernel.lean | 0 | `gcd_reverse_palindromic`; `reciprocal_kernel_parameterization` and `_iff`: all kernel E are E=(A/gcd(A,A.reverse))*G with G symmetric of degree ≤ h. Residual: support exclusion for G. |
| Ar20Mod3.lean | 0 | defines Mod3Hits, proves `crossing_even_of_mod3Hits` (conditional: Mod3Hits (primePoly m) implies literal AR20 rigidity for that m); primePoly coefficients at positive multiples of 3 vanish. Mod3Hits itself remains open. |
| Ar20M11.lean | 0 | bonus case m=11: primePoly 11=A11, gcd(A11,reverse)=H11=1+X+X^2+X^3, A0=1+X^3+X^6+X^9+X^11, Mod3Hits (primePoly 11), hence crossing_even_eleven. |

Compile logs of the independent lead verification are included (`*_compile*.out`).

## What is proved

Reduction chain for m=9 is complete:
Even cut counts → bridge polynomial symmetry (`Ar20Bridge`) → palindromic reduction
(`Ar20Reduction`) → A9 = primePoly 9 → gcd(A9, reverse A9) = X+1 (`Ar20Gcd`)
→ only V=∅ or V=S (`Ar20Final`).

## What is missing

STATUS SUPERSEDED: see the AUDIT VERDICT appended at the end of this file. (At this early point only m=9 was done; later audit proved the frozen AR20 unconditionally for every 9≤m<30; m≥30 remains open modulo Pm/C_PC which were shown false as general conjectures.)

Negative result: the proposed six-point coordinate injectivity lemma was FALSE at m=800
(P = 6133, D = 3065): algebraic kernel dim = 7, evaluation at H={0,3,6,9,11,16} has rank
6; a nonzero kernel vector vanishing on H has weight 1561, deg 3064 and first support
violation at exponent 15 (2*15+3 = 33 = 3*11); 1144 violating exponents.

Other numerical facts: true combinatorial nullity is 1 for m=9..1000 (checked),
m=8 is the exceptional non-rigid value (mod 4 residue partition {5,13,17}, rank 5 n=7).
Naive induction adding arbitrary primes fails for some prime sets (e.g. U = {1,2,5,8,23,
26,29,30} at exponent level, and random non-rigid prime sets exist).

| Ar20LowWindowConditional.lean | 0 | conditional architecture: KernelWindowRigid at N=max 56 (2*deg gcd) for all m>=9 implies frozen AR20 (hcover removed by lead, 52.1s compile); remaining gap is KernelWindowRigid itself. |

| Dir5Primitive.lean | 0 | primitive boundary helper lemmas: GoodWindow definition, goodWindow_add_H, goodWindow_common_factor, isCoprime_add_H, reflect_add_H, valuation_le_half_of_reflect_eq; lead compile 44.1s exit 0. |

## Direction 1 spectral criterion: ARCHIVED DEAD
The literal circulant/gcd(A,X^n-1) idea was false (m=9 gcd=X+1, m=10 gcd=X^2+X+1, m=11 gcd=X^2+1, while nullity=1 in each). ar20-spec wrote the actual Toeplitz+Hankel matrix M_{k,p}=a_{p-k}+a_{p+k}; its full operator kernel is A0*{G symmetric deg<=h} with nullity floor(h/2)+1=deg gcd(A,A*)/2+1, but restricted kernel on S is exactly the original support-exclusion problem. Fourier evaluations for any odd N>2D (including F_{2^t}^* pairs) are only tautological; full root-of-unity zero set does not determine nullity (explicit D=8 counterexamples). Direction (1) archived dead. See DIRECTION1_SPECTRAL_REPORT.md.

## Direction 4 CN / Alon–Füredi on the linear distance-row hyperplanes: ARCHIVED DEAD
For `S` finite, `n=|S|`, `D=max S`, let `d_k(p)` be the mod-2 distance-k
row and `K={v: <v,d_k>=0 for all k>0}`.  The statement as written for all
nonzero `v` is false at `v=1_S`; every row has even weight, so `1_S in K`.
The correct target is `K=span{1_S}`, equivalently `dim K=1` or
`rank{d_k}=n-1`.

For linear forms over `F_2`, the linear CN / Alon–Füredi cover bound is
exactly `m >= codim K`; it is sharp (coordinate forms) and only bounds the
rank from above by the number of forms.  Applied to the `D` distance rows
it gives `dim K >= n-D` (or `n-t` using `t` distinct nonzero rows).
Since `D >= n-1`, this is at most `1`; the case `D=n-1` is only the full
interval, and `dim K>=1` is already the forced all-ones vector.  For the
initial prime-exponent segments `m=6..30`, exact probes give `D>=n` and
`t>=n`, so even that bound is nonpositive.  On intervals the distinct-row
bound is tight (`n-t=dim K`), confirming CN gives no rigidity information.
All 512 small supports `S subset {0,...,9}` containing `0` were checked;
nullity-1 is common but not additive-forced.

`Ar20LinearCoverNoGo.lean` compiles (Lean 4.36.0, exit 0, no sorry) and
machine-checks the corrected constructive-statement equivalence
`(forall v != 0,1_S, exists k>0, <v,d_k>=1) <-> K=span{1_S} <-> dim K=1`.
Full no-go analysis, exact probe table, and script locations:
`DIRECTION4_LINEAR_CN_REPORT.md`.  No prime-specific progress and no
platform state change.  Direction 4 archived dead.

## Direction 3 relative theorem: ARCHIVED (collapses to restatement)
Exact rank-nullity reformulation W_a(H)<=2h ⇔ rank phi=m ⇔ ker phi=<H>. Critical-bit exhaustive flips h=20..30 show the needed pattern input is scattered across all 2h+1 bits, including fixed integers 9 and 87 and non-endpoint bits; endpoint arithmetic (only 3|one of 4h−1,4h+1,4h+3 is uniform) is insufficient with explicit h=22/28 counterexamples. See DIRECTION3_REPORT.md and DIRECTION3_Ar20RelativeTest.lean.


## Direction 2 factor/root orders: closed (necessary condition only)
dir13 proved: for f|A irreducible deg t, root order T, for every prime ell with k=v_ell(T)>=2 and ell<=p_m, ord_T(2)=ord_{T/ell^{k-1}}(2); in particular T is never a proper prime power ell^k (k>=2). Data: orders for h>=12 up to m=30000; no bound on h, prime T untouched. Stopped per gate (T-periodic counting). See DIRECTION2_FACTOR_ORDER_REPORT.md.


## Direction A prefix-increment: exact step, no persistence proof
dir15: M_{m+1} block formula; ker M_{m+1} = 1 + dim W_m with W_m defined by old rows/holes. Strengthened invariant P_m (span of B_m rows = even-weight space) preserves rank; Lean Dir15Block.lean proves P_m=>step and extension_of_P (independently recompiled 18.1s exit0). P_m verified m=30..500 and samples to3000 but not preserved by arbitrary prime extension; no arithmetic persistence proof. See DIR15A_REPORT.md.


## dir17 periodic-count factor spectrum: gate no simple rule
Exact orbit criterion and parity forcing obtained (e.g. if m even then possible i=1 orders 3,5,7,11,13,19,23,29,47; m odd: 15,21,35,39,55,69,87); random-orbit law matches observed counts; no deterministic rule/periodicity for exact realized T, so does not feed low-window proof. See DIR17_SPECTRUM_REPORT.md.


## dir16 uniform certificate mining: no fixed certificate
No fixed m-row basis for every H for h=8..30 (F∩L nonempty etc); no single-coefficient conditioning; Boolean minors generic high degree; uniform spanning sets nearly all rows; random covers exist but no structured small list. All-h rank lemma open. See DIR16B_CERTIFICATE_REPORT.md.


## dir15 round2: gap characterization + deletion robustness
P(S_m,t) depends only on gap g=t-D; F* with q in {3,5,7,11} plus k<g matches rank B (numeric, m<=100); bad gaps m30..34 inadmissible, m>=35 all t up to80. Deletion robustness R_c: Q and R1 => Q(S∪{x}); R1 m30..50, R2/R3 m31..44, but hierarchy not closed. See DIR15A_PERSISTENCE_REPORT.md.


## dir15 round3: R_inf conditional induction, base false
R_inf(S) (delete any special rows for every strictly admissible t>D) plus hereditary covering C(S) gives R_inf(S∪{x}); C holds for S_m m>=9. So R_inf(S_31) would imply all m>=31, but base false: at t=137 (>2D_31) residual rank28<29. Finite windows pass. See DIR15A_PERSISTENCE2_REPORT.md.


## IMPORTANT RETRACTION (dir15 round4 audit)
The round2 Q&R1 and round3 R_inf propagation lemmas are FALSE (flaw: d^{S'}_k=(d^S_k+[x-k in S]e_{x-k}, [x-k in S]) is not the embedded old row when x-k in S). Explicit contradiction: R_inf(S32) true, x=67 admissible, but R_inf(S33) fails at t=1219 (rank30<31). Round4 unconditional claim WITHDRAWN. Valid: definitions, c_max numeric table, C(S9) covering, F* numerics, Dir15Block extension_of_P one-step implication only. See DIR15A_AUDIT_RETRACTION.md.


## Conditional endpoint formalized (Ar20Endpoint.lean)
Lead recompiled Ar20Endpoint.lean exit 0, 48.7s (18 warnings). Main theorems: Pm_rigid, kerConst_insert_of_P, rigid_succ_of_Pm, rigid_of_forall_Pm, kernelSupportRigid_of_rigid, conjectureC_implies_Pm, kernelSupportRigid_of_Pm_and_base, ar20_of_Pm_and_base (∀m≥30 Pm + FiniteBase → frozen AR20), ar20_of_conjectureC_and_base. Open hypotheses: FiniteBase (Rigid m for 9≤m<30) and Pm/ConjectureC. No sorry/native_decide.


## Bridge2 repair: ConjectureC_B replaces false Fstar C
Old F* ConjectureC marked deprecated FALSE (dir19 S41\{64}, t=89). New def ConjectureC_B = for all S superset S30, Allowed, admissible t>D: Pcond S t (sup S) (full B rows). Theorems: conjectureC_B_implies_Pm, ar20_of_conjectureC_B_and_base, kernelSupportRigid_of_conjectureC_B_and_base, Pcond_iff_matrix_kernel, Pcond_iff_rank_B, conjectureC_B_iff_rank_B. Subagent strict compile exit0; lead compile hit transient Mathlib olean read errors (likely concurrent finitebase compile) to be rechecked.


## FINITE_BASE kernel-checked (Ar20FiniteBase.lean)
Conjectures.TriangleLogSaving.FINITE_BASE : FiniteBase = ∀m,9≤m<30→Rigid m. Explicit row certificates for every p in S_m\\{0}; all 21 checked by kernel decide. Lead compile exit 0 (89.3s, 0 warnings); axioms only propext/Classical.choice/Quot.sound (subagent audit).


Lead verification update: after ar20-finitebase finished, Ar20Endpoint.lean (bridge2 repaired C_B version) compiled exit 0 in 21s (18 warnings). Ar20FiniteBase.lean compiled exit 0 89.3s, 0 warnings. So FINITE_BASE and ConjectureC_B -> frozen AR20 chain are both verified.


## Prime-complete endpoint: Ar20PrimeComplete.lean verified
Definitions PrimeComplete S and C_PC (B-row Pcond version over S⊇S30, PrimeComplete, Allowed, all admissible t); C_PC_Fstar variant. Main theorems: shiftedExponents_primeComplete, C_PC_implies_Pm, C_PC_Fstar_implies_Pm, C_PC_iff_rank_B, kernelSupportRigid_of_C_PC, ar20_of_C_PC (only hypothesis C_PC; FINITE_BASE supplied internally), ar20_of_C_PC_Fstar. Lead compile exit 0, 17.5s, 0 warnings; axioms audit only propext/Classical.choice/Quot.sound.

## AUDIT VERDICT (authoritative, appended after adversarial audit)
C_PC, C_PC_Fstar, ConjectureC_B, N, R are FALSE. Verified counterexample: D=2309,c=2307,S=B(623) union allowed reflections union {2309}, |S|=861, S30 subset S, all Allowed, PrimeComplete, t=2330>D admissible, rank B-rows=859<860. Weight-12 dual W0={47,49,50,52,53,55,2252,2254,2255,2257,2258,2260}. Hence endpoints for C_PC/C_PC_Fstar/ConjectureC_B are vacuous. Still genuinely verified: FINITE_BASE; fresh rebuild of all 12 files; audit_ar20_lt30 -> frozen AR20 unconditional for every 9<=m<30. For m>=30 the only surviving conditional theorem is ar20_of_Pm_and_base with Pm (actual-prefix invariant) unproved. audit report: AUDIT_REPORT.md.


## Autonomous post-audit state (goal round 1)
Exhaustive actual-prefix kernel check passes for every 9<=m<=50000 (49992 values, largecheck C# and validations; h max 29 at m=45703). Pm/Rigid for all m remains open. Notable no-gos: 832-step P-true chain from S30 to the D=2309 P-failure (longrun; any P-run-only induction invalid); defect equation W A^R + W^R A = x^t C^R + x^{D-t} C (fresh); minimal actual P failure structural facts (minactual). No all-m proof.

