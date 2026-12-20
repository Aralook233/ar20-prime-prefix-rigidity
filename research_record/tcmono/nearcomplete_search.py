"""How far from t-complete must S be for deletion monotonicity to fail?
Exhaustive over S=(B_t\\R) u X, |R|<=kmax, X subset of optional."""
import sys, itertools
from monolib import *

P = sieve(2000000)


def run(t, kmax):
    B = [x for x in range(t) if P[2 * x + 3]]
    C = [x for x in range(t) if allowed(x) and not P[2 * x + 3]]
    print('t', t, '|B|', len(B), '|C|', len(C), flush=True)
    for k in range(0, kmax + 1):
        nfail = 0; npass = 0
        ex = None
        for R in itertools.combinations(B, k):
            Rset = set(R)
            base = [x for x in B if x not in Rset]
            for m in range(1 << len(C)):
                X = [C[i] for i in range(len(C)) if (m >> i) & 1]
                S = sorted(base + X)
                if len(S) < 2:
                    continue
                D = S[-1]
                rows = rowdict(S)
                if not pcond(S, t, D, rows):
                    continue
                npass += 1
                for x in X:
                    S2 = [v for v in S if v != x]
                    if not pcond(S2, t):
                        nfail += 1
                        if ex is None:
                            ex = (R, X, x)
                        break
        print('  |R|', k, 'passing sets', npass, 'monotonicity failures', nfail, 'example', ex, flush=True)


if __name__ == '__main__':
    run(88, 4)
    run(110, 3)
    run(145, 2)
