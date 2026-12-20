"""Exhaustive monotonicity check inside the t-complete interval for small t."""
import sys, itertools, time
from monolib import *

P = sieve(200000)


def optional(t):
    return [x for x in range(t) if allowed(x) and not P[2 * x + 3]]


def run(tmax, tmin=56, verbose=True):
    ts = [t for t in range(tmin, tmax + 1) if P[2 * t + 3]]
    nfail_tc = 0
    nfail_mono = 0
    nsets = 0
    ntested = 0
    for t in ts:
        B = [x for x in range(t) if P[2 * x + 3]]
        C = optional(t)
        if len(C) > 22:
            print('skip t', t, 'nc', len(C)); continue
        for mask in range(1 << len(C)):
            X = [C[i] for i in range(len(C)) if (mask >> i) & 1]
            S = sorted(B + X)
            n = len(S); D = S[-1]
            rows = rowdict(S)
            ok = pcond(S, t, D, rows)
            nsets += 1
            if not ok:
                nfail_tc += 1
                print('TC FAIL t', t, 'mask', mask, 'n', n, 'D', D, 'rank', rankB(S, t, D, rows), 'n-1', n - 1, flush=True)
            # monotonicity: only meaningful when ok
            if ok:
                for x in X:
                    ntested += 1
                    S2 = [v for v in S if v != x]
                    if not pcond(S2, t):
                        nfail_mono += 1
                        print('MONO FAIL t', t, 'S', S, 'x', x, 'S2 rank', rankB(S2, t), 'vs', len(S2) - 1, flush=True)
        if verbose:
            print('t', t, 'nc', len(C), 'sets', 1 << len(C), 'cum sets', nsets, 'cum monodel', ntested,
                  'tc fails', nfail_tc, 'mono fails', nfail_mono, flush=True)
    print('DONE t<=', tmax, 'sets', nsets, 'deletion tests', ntested, 'tc fails', nfail_tc, 'mono fails', nfail_mono)


if __name__ == '__main__':
    tmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    run(tmax)
