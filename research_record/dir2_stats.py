"""Aggregate statistics for the Direction-2 affine system, m in [lo,hi]."""
import sys
from collections import Counter
import sympy as sp
from dir2_system import get_A, deg, star, gcdp, divp, build_rows, solve
from dir2_inspect import first_inconsistent

def run(lo, hi):
    ps = list(sp.primerange(3, max(3000, hi * 30)))
    stats = Counter()
    ehist = Counter()
    nvar_vs_rank = Counter()
    bad = []
    maxh = 0
    for m in range(lo, hi + 1):
        A = get_A(m, ps); D = deg(A); H = gcdp(A, star(A, D)); h = deg(H); A0 = divp(A, H)
        maxh = max(maxh, h)
        for t in range(1, h // 2 + 1):
            if not ((A >> t) & 1 and (A >> (D - t)) & 1):
                continue
            rows, nvars = build_rows(A, A0, D, h, t)
            inc, rank = solve(nvars, rows)
            stats["cases"] += 1
            if inc:
                stats["inconsistent"] += 1
            else:
                stats["consistent"] += 1
                bad.append((m, t, h, nvars))
            nvar_vs_rank[(nvars, rank, inc)] += 1
            if inc:
                res = first_inconsistent(A, A0, D, h, t)
                e = res[0]
                ehist[e] += 1
                if e > 11:
                    print("BIG e*", m, t, h, "e", e)
    print("m range", lo, hi, "max h", maxh)
    print("stats", dict(stats))
    print("e* histogram", dict(sorted(ehist.items())))
    print("(nvars, rank, inconsistent): count")
    for k, v in sorted(nvar_vs_rank.items()):
        print("   ", k, v)
    print("CONSISTENT cases:", bad[:50])

if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]))
