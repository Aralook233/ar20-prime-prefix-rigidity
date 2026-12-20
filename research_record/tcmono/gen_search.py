"""Brute-force monotonicity counterexample search on arbitrary small sets.

For D in [Dmin,Dmax], all S subset of {0,...,D} with 0,D in S, all t in
[tlo,thi]: record (S,t,x) with Pcond(S,t,maxS) true and Pcond(S\{x},t,max(S\{x}))
false.  Also record the reverse direction (fail -> pass) for contrast.
"""
import sys
from monolib import *


def run(Dmax, tlo_off=1, thi_mult=2):
    total = 0
    ce = []
    rev = []
    for D in range(3, Dmax + 1):
        inner = list(range(1, D))
        for m in range(1 << len(inner)):
            S = [0] + [inner[i] for i in range(len(inner)) if (m >> i) & 1] + [D]
            n = len(S)
            rows = rowdict(S)
            for t in range(D + tlo_off, thi_mult * D + 1):
                total += 1
                r0, rb = rankB(S, t, D, rows, ret_rows=True)
                ok0 = (r0 == n - 1)
                for x in S:
                    if x == 0:
                        continue
                    S2 = [v for v in S if v != x]
                    D2 = S2[-1]
                    if ok0 and not pcond(S2, t, D2):
                        ce.append((tuple(S), t, x, r0, n - 1, rankB(S2, t, D2), len(S2) - 1))
                    if (not ok0) and pcond(S2, t, D2):
                        rev.append((tuple(S), t, x, r0, n - 1, rankB(S2, t, D2), len(S2) - 1))
        print('D', D, 'done; ce', len(ce), 'rev', len(rev), flush=True)
    print('TOTAL cases', total, 'monotonicity counterexamples', len(ce), 'reverse', len(rev))
    print('--- first counterexamples (pass S, delete x -> fail) ---')
    for c in ce[:40]:
        print(c)
    print('--- first reverse (fail S, delete x -> pass) ---')
    for c in rev[:40]:
        print(c)


if __name__ == '__main__':
    Dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    run(Dmax)
