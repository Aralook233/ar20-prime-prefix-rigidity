"""Probe t-complete sets whose max is a composite Allowed point above max B_t
(the regime not covered by random tests that used target_D = max B_t)."""
import sys, random
from monolib import *

P = sieve(200000)


def probe(t, verbose=True):
    B = [x for x in range(t) if P[2 * x + 3]]
    A = [x for x in range(t) if allowed(x)]
    D0 = B[-1]
    top = [x for x in A if x > D0]
    out = []
    if verbose:
        print('t', t, '|B|', len(B), '|A|', len(A), 'D0=maxB', D0, 'optional above D0', top)
    # test B_t plus each subset of allowed points above D0 (small count)
    for mask in range(1 << len(top)):
        X = [top[i] for i in range(len(top)) if (mask >> i) & 1]
        S = sorted(B + X)
        D = S[-1]
        r = rankB(S, t, D)
        ok = (r == len(S) - 1)
        out.append((mask, tuple(X), len(S), D, r, len(S) - 1, ok))
        if not ok:
            print('FAIL dense-top mask', mask, 'X', X, 'n', len(S), 'D', D, 'rank', r, 'n-1', len(S) - 1, flush=True)
        # test monotonicity of this S and deletions of composites
        if ok and X:
            for x in X:
                S2 = [v for v in S if v != x]
                if not pcond(S2, t):
                    print('MONO FAIL t', t, 'S=B+', X, 'delete', x, 'rank', rankB(S2, t), 'n2-1', len(S2) - 1, flush=True)
    if verbose:
        print('   all ok?', all(o[-1] for o in out), 'cases', len(out))
    return out


if __name__ == '__main__':
    for t in [85, 110, 145, 152, 203, 233, 269, 302, 349, 400, 500, 700, 1000, 1500, 2000, 2330]:
        if not P[2 * t + 3]:
            continue
        probe(t)
