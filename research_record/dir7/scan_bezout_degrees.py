"""Scan canonical Bezout witness degrees and endpoint coefficients."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir7")
from explore_bezout import actual, xgcd, weight, deg, prime_list


def main():
    lo = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    hi = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    ps_all = prime_list(hi + 10)
    mismatches = []
    rows = []
    for m in range(lo, hi + 1):
        ps, A, L, H, h, A0, D, B = actual(m, ps_all)
        g, U, V = xgcd(A0, B)
        assert g == 1
        du, dv = deg(U), deg(V)
        if du != dv:
            mismatches.append((m, du, dv))
        rows.append((m, h, D, du, dv, U & 1, V & 1))
    print("mismatches degU != degV:", mismatches[:20], "count", len(mismatches))
    from collections import Counter
    print("endpoint (U0,V0) counts:", Counter((r[5], r[6]) for r in rows))
    print("delta relative to D:")
    print(Counter(r[2] - r[3] for r in rows).most_common(20))
    print("minimum delta examples:", sorted(rows, key=lambda r: r[3])[:15])
    print("delta / D range:", min(r[3] / r[2] for r in rows),
          max(r[3] / r[2] for r in rows))
    # Check if the reverse_? dual Bezout identity has claimed endpoints.
    bad = 0
    for r in rows[:100]:
        m, h, D, du, dv, u0, v0 = r
        ps, A, L, H, hh, A0, DD, B = actual(m, ps_all)
        g, U, V = xgcd(A0, B)
        delta = max(du, dv)
        Ustar = sum(((U >> i) & 1) << (delta - i) for i in range(delta + 1))
        Vstar = sum(((V >> i) & 1) << (delta - i) for i in range(delta + 1))
        lhs = (Ustar << 0)
        from gf2_util import mul
        lhs = mul(Ustar, B) ^ mul(Vstar, A0)
        if lhs != (1 << (D + delta)):
            bad += 1
    print("failed reverse_D+delta identities among first 100:", bad)


if __name__ == "__main__":
    main()
