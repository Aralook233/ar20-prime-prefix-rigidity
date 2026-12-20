"""Same exhaustive enumeration but for every t (not only true prime exponents):
does the t-complete family pass Pcond, and is deletion monotone there?"""
import sys
from monolib import *

P = sieve(200000)


def run(tmax, tmin=56):
    nfail_tc = 0; nfail_mono = 0; nsets = 0; ndel = 0
    for t in range(tmin, tmax + 1):
        B = [x for x in range(t) if P[2 * x + 3]]
        C = [x for x in range(t) if allowed(x) and not P[2 * x + 3]]
        if len(C) > 18:
            print('skip t', t, 'nc', len(C)); continue
        tfail = 0
        for mask in range(1 << len(C)):
            X = [C[i] for i in range(len(C)) if (mask >> i) & 1]
            S = sorted(B + X)
            n = len(S); D = S[-1]
            rows = rowdict(S)
            ok = pcond(S, t, D, rows)
            nsets += 1
            if not ok:
                nfail_tc += 1; tfail += 1
                print('TC FAIL t', t, 'mask', mask, 'n', n, 'D', D, 'rank', rankB(S, t, D, rows), 'n-1', n - 1, flush=True)
            if ok:
                for x in X:
                    ndel += 1
                    S2 = [v for v in S if v != x]
                    if not pcond(S2, t):
                        nfail_mono += 1
                        print('MONO FAIL t', t, 'S', S, 'x', x, 'rank2', rankB(S2, t), 'n2-1', len(S2) - 1, flush=True)
        if tfail:
            print('t', t, 'tri-complete family failures', tfail, 'of', 1 << len(C), flush=True)
    print('DONE t<=', tmax, 'sets', nsets, 'del', ndel, 'tc fails', nfail_tc, 'mono fails', nfail_mono)


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 140)
