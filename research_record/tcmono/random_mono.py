"""Random t-complete sets (including optional points above max B_t) and their
single composite deletions; checks Pcond(S,t,max S) and Pcond after deletion."""
import sys, random, time
from monolib import *

P = sieve(200000)
rng = random.Random(20261220)


def random_probe(t, trials=20):
    B = [x for x in range(t) if P[2 * x + 3]]
    C = [x for x in range(t) if allowed(x) and not P[2 * x + 3]]
    fails_tc = 0
    fails_mono = 0
    ntest = 0
    for trial in range(trials):
        prob = rng.choice([0.02, 0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 0.95, 1.0])
        X = [x for x in C if rng.random() < prob]
        # sometimes force a top point above max B
        if rng.random() < 0.5:
            top = [x for x in C if x > B[-1]]
            if top:
                X = sorted(set(X) | {rng.choice(top)})
        S = sorted(set(B) | set(X))
        D = S[-1]
        rows = rowdict(S)
        r = rankB(S, t, D, rows)
        ok = (r == len(S) - 1)
        ntest += 1
        if not ok:
            fails_tc += 1
            print('TC FAIL t', t, 'trial', trial, 'n', len(S), 'D', D, 'rank', r, 'n-1', len(S) - 1, flush=True)
            # dump
            print('S=', S, flush=True)
        for x in X:
            if ok:
                S2 = [v for v in S if v != x]
                if not pcond(S2, t):
                    fails_mono += 1
                    print('MONO FAIL t', t, 'trial', trial, 'x', x, 'n', len(S), 'D', D,
                          'rank2', rankB(S2, t), 'n2-1', len(S2) - 1, flush=True)
                    print('S=', S, flush=True)
    print('t', t, 'trials', trials, '|B|', len(B), '|C|', len(C), 'tc fails', fails_tc, 'mono fails', fails_mono, flush=True)


if __name__ == '__main__':
    ts = [85, 110, 145, 203, 269, 349, 400, 500, 700, 1000, 1500, 2000, 2330, 3000]
    tc = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for t in ts:
        if P[2 * t + 3]:
            random_probe(t, tc)
