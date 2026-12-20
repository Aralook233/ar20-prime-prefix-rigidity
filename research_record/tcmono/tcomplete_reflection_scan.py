"""Scan t-complete quasi-reflection sets S = B_t u {c-p : p in B_t, 0<=c-p<=maxB_t, Allowed}
for axes c = 2307+1155k and true targets t, to look for a TC failure."""
import sys, time
from monolib import *

P = sieve(2000000)


def test(t, c):
    Bt = [x for x in range(t) if P[2 * x + 3]]
    D0 = Bt[-1]
    S = set(Bt)
    for r in Bt:
        z = c - r
        if 0 <= z <= D0 and allowed(z):
            S.add(z)
    S = sorted(S)
    if S[-1] >= t:
        return None
    r = rankB(S, t, S[-1], None)
    return r == len(S) - 1, len(S), S[-1], r


if __name__ == '__main__':
    tmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2600
    ts = [t for t in range(2330, tmax + 1) if P[2 * t + 3]]
    print('targets', len(ts), flush=True)
    t0 = time.time(); fails = 0; tested = 0
    for c in [2307, 3462, 1152]:
        for t in ts:
            if c + 10 < t - 200:
                pass
            res = test(t, c)
            if res is None:
                continue
            ok, n, D, r = res
            tested += 1
            if not ok:
                fails += 1
                print('TC FAIL c', c, 't', t, 'n', n, 'D', D, 'rank', r, 'target', n - 1, flush=True)
        print('done c', c, 'tested', tested, 'fails', fails, 'time', round(time.time() - t0, 1), flush=True)
    print('ALL DONE tested', tested, 'fails', fails)
