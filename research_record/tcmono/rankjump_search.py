"""Distribution of rank change when adding/removing a composite Allowed point,
for t true prime exponent, S subset A_t.  Looks for jumps >= 2."""
import sys, random
from collections import Counter
from monolib import *

P = sieve(2000000)
rng = random.Random(4242)


def search(t, trials=500):
    A = [x for x in range(t) if allowed(x)]
    C = [x for x in A if not P[2 * x + 3]]
    Bset = set(x for x in range(t) if P[2 * x + 3])
    print('t', t, '|A|', len(A), '|C|', len(C), flush=True)
    dist = Counter()
    bad = 0
    for trial in range(trials):
        prob = rng.choice([0.1, 0.2, 0.4, 0.6, 0.8, 0.9])
        S = [x for x in A if rng.random() < prob]
        if not S:
            continue
        D = S[-1]
        rows = rowdict(S)
        rS = rankB(S, t, D, rows)
        for x in S:
            if x not in C:
                continue
            S2 = [v for v in S if v != x]
            r2 = rankB(S2, t)
            d = rS - r2
            dist[d] += 1
            if d >= 2:
                bad += 1
                print('JUMP>=2 on adding', x, 't', t, 'rank(S)', rS, 'rank(S\\x)', r2,
                      'n', len(S), 'D', D, 'pass(S)', rS == len(S) - 1, 'pass(S\\x)', r2 == len(S) - 2, flush=True)
                print('S=', S, flush=True)
                if bad >= 5:
                    print('dist', dict(dist)); return bad
    print('   dist', dict(dist), 'bad', bad, flush=True)
    return bad


if __name__ == '__main__':
    for t in [85, 88, 110, 145, 203, 269, 349, 500, 700]:
        search(t, 300)
