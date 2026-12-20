"""Search for monotonicity counterexamples inside S subset A_t (Allowed only,
t-complete not assumed), t a true prime exponent."""
import sys, random
from monolib import *

P = sieve(2000000)
rng = random.Random(12345)


def search(t, trials=2000):
    A = [x for x in range(t) if allowed(x)]
    B = [x for x in range(t) if P[2 * x + 3]]
    C = [x for x in A if not P[2 * x + 3]]
    print('t', t, '|A|', len(A), '|B|', len(B), '|C|', len(C), 'optional', C, flush=True)
    found = 0
    for trial in range(trials):
        prob = rng.choice([0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98])
        S = [x for x in A if rng.random() < prob]
        if not S or S[-1] == 0:
            continue
        # only interested in S that contain a composite x and S passes
        X = [x for x in S if x in C]
        if not X:
            continue
        D = S[-1]
        rows = rowdict(S)
        if not pcond(S, t, D, rows):
            continue
        for x in X:
            S2 = [v for v in S if v != x]
            if not pcond(S2, t):
                found += 1
                print('MONO FAIL (Allowed only) t', t, 'x', x, 'n', len(S), 'D', D,
                      'rank', rankB(S, t, D, rows), 'rank2', rankB(S2, t), 'n2-1', len(S2) - 1, flush=True)
                print('S=', S, flush=True)
                if found > 10:
                    return found
    print('   found', found, flush=True)
    return found


if __name__ == '__main__':
    for t in [85, 88, 110, 145, 203, 349]:
        search(t, 300)
