"""Does short gap (max S >= max B_t, i.e. t-max S <= gap to previous true
prime exponent) by itself imply deletion monotonicity for Allowed S?"""
import random, sys
from monolib import *

P = sieve(2000000)
rng = random.Random(20261220)


def search(t, trials=1000):
    A = [x for x in range(t) if allowed(x)]
    C = [x for x in A if not P[2 * x + 3]]
    B = [x for x in range(t) if P[2 * x + 3]]
    gB = t - B[-1]
    hi = [x for x in A if x >= B[-1]]
    print('t', t, 'g_t', gB, 'A tail >=maxB', hi[:20], flush=True)
    fails = 0; npass = 0; ntest = 0
    for trial in range(trials):
        # random subset of A, then force some element >= maxB to make D short-gap
        prob = rng.choice([0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9])
        S = set(x for x in A if rng.random() < prob)
        S.add(rng.choice(hi))
        S = sorted(S)
        if len(S) < 2:
            continue
        D = S[-1]
        rows = rowdict(S)
        if not pcond(S, t, D, rows):
            continue
        npass += 1
        for x in S:
            if x not in C:
                continue
            ntest += 1
            S2 = [v for v in S if v != x]
            if not pcond(S2, t):
                fails += 1
                print('SHORTGAP MONO FAIL t', t, 'x', x, 'D', D, 'n', len(S),
                      'rank2', rankB(S2, t), 'n2-1', len(S2) - 1, flush=True)
                print('S=', S, flush=True)
                if fails > 5:
                    return
    print('t', t, 'passing sets', npass, 'deletion tests', ntest, 'fails', fails, flush=True)


if __name__ == '__main__':
    for t in [88, 110, 145, 203, 269, 349]:
        search(t, 400)
