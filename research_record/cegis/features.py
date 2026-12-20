"""cegis/features.py -- positional features computable from S (or (S,t)).

All features are exact integers / floats derived from the set S alone unless
the name starts with 'pair_'.  Nothing here looks at Pm/Pcond truth.

Feature groups:
  basic        size / max / density / prime-baseline ratios
  gap          consecutive-difference statistics
  autocorr     c_k = |S cap (S-k)| statistics, additive energy, 3-APs
  diffset      |(S-S) cap [1,D]|, missing differences, sumset size
  refl         reflection overlaps  r_c = |S cap (c-S)|
  mod          residue-class counts mod q in {3,5,7,11} and composite M
  range        dyadic / window counts
  primex       comparison with {x : 2x+3 prime} (prime-completeness/excess)
  pat          pair features using t: gap g=t-D, |B|, r_t, ...
"""
from __future__ import annotations

import math
from collections import Counter

from ar20core import (allowed, admissible, rows_all, nth_prime, _PRIMES, _extend_primes,
                      shifted_exponents, step_point, top_point)

QS = (3, 5, 7, 11)
RQ = {3: 0, 5: 1, 7: 2, 11: 4}
MS = (15, 21, 33, 35, 55, 77, 105, 165, 231, 385, 1155)


def _prime_pi(x):
    """pi(x) via the private prime list."""
    import bisect
    import ar20core
    if x > ar20core._PRIMES_MAX:
        ar20core._extend_primes(x)
    return bisect.bisect_right(ar20core._PRIMES, x)


def set_features(S):
    """Return dict feature_name -> numeric value for a sorted set S."""
    S = list(S)
    n = len(S)
    D = S[-1] if S else 0
    out = {}
    f = out.__setitem__

    # ---------------------------------------------------------- basic
    f("n", n)
    f("D", D)
    f("avg_gap", D / max(n - 1, 1))
    f("density", n / (D + 1))
    f("n_logD_over_D", n * math.log(D + 2.0) / (D + 1))     # ~2 for prime sets
    f("logD_over_avg_gap", math.log(D + 2.0) * (n - 1) / max(D, 1))
    f("pi_ratio", n / max(_prime_pi(2 * D + 3), 1))            # n / pi(2D+3)

    # ---------------------------------------------------------- gaps
    gaps = [S[i + 1] - S[i] for i in range(n - 1)] if n > 1 else []
    if gaps:
        cg = Counter(gaps)
        f("gap_max", max(gaps))
        f("gap_min", min(gaps))
        f("gap_mean", sum(gaps) / len(gaps))
        f("gap_var", sum((g - sum(gaps) / len(gaps)) ** 2 for g in gaps) / len(gaps))
        f("gap_max_log", max(gaps) / math.log(D + 2.0))
        f("gap_max_over_mean", max(gaps) / (sum(gaps) / len(gaps)))
        f("gap_distinct", len(cg))
        f("gap_distinct_frac", len(cg) / len(gaps))
        tot = len(gaps)
        H = -sum((v / tot) * math.log(v / tot) for v in cg.values())
        f("gap_entropy", H)
        f("gap_ge_2", sum(1 for g in gaps if g >= 2))
        f("gap_ge_3", sum(1 for g in gaps if g >= 3))
        f("gap_ge_5", sum(1 for g in gaps if g >= 5))
        f("gap_eq_1", cg.get(1, 0))
        f("gap_eq_2", cg.get(2, 0))
        f("gap_eq_3", cg.get(3, 0))
        f("gap_eq_4", cg.get(4, 0))
        f("gap_eq_6", cg.get(6, 0))
        f("gap_eq_1_frac", cg.get(1, 0) / max(tot, 1))
        f("gap_big_count", sum(1 for g in gaps if g >= 4 * (sum(gaps) / len(gaps))))
    else:
        for nm in ("gap_max", "gap_min", "gap_mean", "gap_var", "gap_max_log",
                   "gap_max_over_mean", "gap_distinct", "gap_distinct_frac",
                   "gap_entropy", "gap_ge_2", "gap_ge_3", "gap_ge_5", "gap_eq_1",
                   "gap_eq_2", "gap_eq_3", "gap_eq_4", "gap_eq_6", "gap_eq_1_frac",
                   "gap_big_count"):
            f(nm, 0.0)

    # longest run of consecutive integers / longest "dense" run
    best = cur = 1 if n else 0
    for i in range(1, n):
        if S[i] == S[i - 1] + 1:
            cur += 1
            best = max(best, cur)
        else:
            cur = 1
    f("max_consec_run", best)

    # ---------------------------------------------------------- autocorr
    rows = rows_all(S, D)
    cs = [rows[k].bit_count() // 2 for k in range(D + 1)]   # cs[k], k=1..D
    cpos = cs[1:]
    f("c1", cs[1] if D >= 1 else 0)
    f("c2", cs[2] if D >= 2 else 0)
    f("c3", cs[3] if D >= 3 else 0)
    f("c4", cs[4] if D >= 4 else 0)
    f("c6", cs[6] if D >= 6 else 0)
    f("autocorr_max", max(cpos) if cpos else 0)
    f("autocorr_max_over_n", (max(cpos) / n) if cpos and n else 0.0)
    f("autocorr_sum", sum(cpos))
    f("autocorr_energy", sum(c * c for c in cpos))
    f("autocorr_energy_norm", (sum(c * c for c in cpos) / (n ** 2)) if n else 0.0)
    f("autocorr_energy_D_norm", (sum(c * c for c in cpos) * D / (n ** 4)) if n else 0.0)
    f("autocorr_ge2", sum(1 for c in cpos if c >= 2))
    f("autocorr_ge3", sum(1 for c in cpos if c >= 3))
    f("autocorr_zero", sum(1 for c in cpos if c == 0))
    # 3-term APs: pairs with even difference and midpoint in S
    Ss = set(S)
    ap3 = 0
    for i in range(n):
        a = S[i]
        for j in range(i + 1, n):
            b = S[j]
            if (b - a) % 2 == 0 and ((a + b) // 2) in Ss:
                ap3 += 1
    f("ap3", ap3)

    # ---------------------------------------------------------- diffset
    f("diff_count", sum(1 for c in cpos if c > 0))
    f("diff_missing", sum(1 for c in cpos if c == 0))
    f("diff_density", sum(1 for c in cpos if c > 0) / max(D, 1))
    # unordered sums (incl. diagonal) via convolution
    u = Counter()
    for i in range(n):
        a = S[i]
        for j in range(i, n):
            u[a + S[j]] += 1
    f("sumset_size", len(u))
    f("sumset_frac", len(u) / (2 * D + 1) if D else 0.0)

    # ---------------------------------------------------------- reflection
    # r_c = |S cap (c-S)| ; r'_c = # unordered pairs {x,c-x} subset S, x<c-x
    best_r = best_c = best_u = 0
    big = 0
    for c, uc in u.items():
        diag = 1 if (c % 2 == 0 and (c // 2) in Ss) else 0
        rc = 2 * uc - diag
        if rc > best_r:
            best_r = rc
            best_c = c
        rp = uc - diag
        if rp > best_u:
            best_u = rp
        # count of centers with >= n/2 overlap
    for c, uc in u.items():
        diag = 1 if (c % 2 == 0 and (c // 2) in Ss) else 0
        rc = 2 * uc - diag
        if rc * 2 >= n and n >= 4:
            big += 1
    f("refl_max", best_r)
    f("refl_max_frac", best_r / n if n else 0.0)
    f("refl_max_pairs", best_u)
    f("refl_max_center", best_c)
    f("refl_centers_ge_half", big)
    f("refl_centers_ge_half_frac", big / max(2 * D + 1, 1))

    # ---------------------------------------------------------- mod counts
    for q in QS:
        cnt = Counter(x % q for x in S)
        vals = [cnt.get(r, 0) for r in range(q)]
        mean = n / q
        f(f"mod{q}_max", max(vals))
        f(f"mod{q}_min", min(vals))
        f(f"mod{q}_zeros", sum(1 for v in vals if v == 0))
        f(f"mod{q}_chi2", sum((v - mean) ** 2 for v in vals) / max(mean, 1e-9))
    # allowed residue classes only, mod 1155
    adm = [a for a in range(1155) if all(a % q != RQ[q] for q in QS)]
    cnt1155 = Counter(x % 1155 for x in S)
    allvals = [cnt1155.get(a, 0) for a in adm]
    f("mod1155_hit", sum(1 for v in allvals if v > 0))
    f("mod1155_hit_frac", sum(1 for v in allvals if v > 0) / len(adm))
    f("mod1155_max", max(allvals) if allvals else 0)
    f("mod1155_zeros", sum(1 for v in allvals if v == 0))
    for M in MS:
        cnt = Counter(x % M for x in S)
        f(f"mod{M}_classes", len(cnt))
        f(f"mod{M}_max", max(cnt.values()) if cnt else 0)

    # ---------------------------------------------------------- ranges
    half = D // 2
    f("cnt_le_half", sum(1 for x in S if x <= half))
    f("cnt_gt_half", n - sum(1 for x in S if x <= half))
    f("cnt_le_half_frac", (sum(1 for x in S if x <= half) / n) if n else 0.0)
    f("cnt_le_quarter_frac", (sum(1 for x in S if x <= D // 4) / n) if n else 0.0)
    for W in (5, 10, 16, 32, 64):
        f(f"top_window_{W}", sum(1 for x in S if x > D - W))
        f(f"top_window_{W}_frac", (sum(1 for x in S if x > D - W) / n) if n else 0.0)
    for lim in (10, 20, 30, 56):
        f(f"cnt_le_{lim}", sum(1 for x in S if x <= lim))

    # ---------------------------------------------------------- primex
    # compare S with P_D = {x in [0,D] : 2x+3 prime}
    pd = [x for x in range(D + 1) if _isprime(2 * x + 3)]
    pds = set(pd)
    miss = sum(1 for x in pd if x not in Ss)
    exc = sum(1 for x in S if x not in pds)
    f("miss_prime", miss)
    f("excess_nonprime", exc)
    f("prime_exact", 1 if (miss == 0 and exc == 0) else 0)
    f("prime_jaccard", len(Ss & pds) / max(len(Ss | pds), 1))
    # allowed-but-missing (allowed = avoids r_q classes above r_q)
    al = [x for x in range(D + 1) if allowed(x)]
    f("miss_allowed", sum(1 for x in al if x not in Ss))
    f("excess_notallowed", sum(1 for x in S if not allowed(x)))
    f("allowed_ratio", n / max(len(al), 1))
    return out


def _isprime(x):
    from ar20core import is_prime
    return is_prime(x)


# ---------------------------------------------------------------- pair features

def pair_features(S, t):
    """Features of the pair (S,t): gap g=t-D, deleted-row window, r_t, etc."""
    S = list(S)
    n = len(S)
    D = S[-1]
    Ss = set(S)
    g = t - D
    out = {}
    f = out.__setitem__
    f("pair_g", g)
    f("pair_g_over_D", g / max(D, 1))
    f("pair_g_log", g / math.log(D + 2.0))
    f("pair_admissible", 1 if admissible(t) else 0)
    # deleted rows = {t-s in [1,D]} = s in S cap [g, t]
    dele = sum(1 for s in S if g <= s <= t and 1 <= t - s <= D)
    f("pair_deleted", dele)
    f("pair_deleted_frac", dele / max(n, 1))
    f("pair_Bsize", D - dele)
    f("pair_Bsize_over_D", (D - dele) / max(D, 1))
    f("pair_Bsize_over_n", (D - dele) / max(n, 1))
    f("pair_cnt_le_g", sum(1 for s in S if s <= g))
    f("pair_cnt_le_g_frac", sum(1 for s in S if s <= g) / max(n, 1))
    # reflection overlap at center t: r_t = #{s in S: t-s in S}
    rt = sum(1 for s in S if (t - s) in Ss)
    f("pair_r_t", rt)
    f("pair_r_t_frac", rt / max(n, 1))
    # autocorrelation sums over B row set / deleted set
    rows = rows_all(S, D)
    c = [0] * (D + 1)
    for k in range(1, D + 1):
        c[k] = rows[k].bit_count() // 2
    f("pair_sum_c_B", sum(c[k] for k in range(1, D + 1) if t - k not in Ss))
    f("pair_sum_c_del", sum(c[k] for k in range(1, D + 1) if t - k in Ss))
    f("pair_B_zero_rows", sum(1 for k in range(1, D + 1) if t - k not in Ss and c[k] == 0))
    f("pair_B_c1_rows", sum(1 for k in range(1, D + 1) if t - k not in Ss and c[k] == 1))
    f("pair_B_max_c", max((c[k] for k in range(1, D + 1) if t - k not in Ss), default=0))
    # residue histogram of B indices
    K = [k for k in range(1, D + 1) if t - k not in Ss]
    for q in QS:
        cnt = Counter(k % q for k in K)
        f(f"pair_B_mod{q}_zeros", sum(1 for r in range(q) if cnt.get(r, 0) == 0))
        f(f"pair_B_mod{q}_min", min(cnt.get(r, 0) for r in range(q)))
    return out
