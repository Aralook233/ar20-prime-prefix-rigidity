"""Hunt for rank jumps >=2 when adding a composite Allowed point, split by max."""
import sys, random
from collections import Counter
from monolib import *

P = sieve(2000000)
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 31337)


def hunt(t, trials=2000):
    A = [x for x in range(t) if allowed(x)]
    C = [x for x in A if not P[2 * x + 3]]
    stats = Counter()
    found = []
    for trial in range(trials):
        prob = rng.choice([0.02, 0.05, 0.08, 0.12, 0.2, 0.3, 0.5])
        S = [x for x in A if rng.random() < prob]
        if len(S) < 2:
            continue
        D = S[-1]
        rows = rowdict(S)
        rS = rankB(S, t, D, rows)
        for x in S:
            if x not in C:
                continue
            S2 = [v for v in S if v != x]
            if len(S2) < 2:
                continue
            r2 = rankB(S2, t)
            d = rS - r2
            stats[(x == D, d)] += 1
            if d >= 2:
                found.append((x == D, x, tuple(S), rS, r2))
                print('JUMP', 'MAX' if x == D else 'NONMAX', 't', t, 'x', x, 'd', d, 'n', len(S), 'D', D,
                      'passS', rS == len(S) - 1, 'passS2', r2 == len(S2) - 1, flush=True)
                if not (x == D):
                    print('S=', S, flush=True)
                    print('STATS', dict(stats), flush=True)
                    return
    print('t', t, 'stats', dict(stats), 'found', len(found), flush=True)


if __name__ == '__main__':
    for t in [88, 110, 145, 203, 269, 349]:
        hunt(t, int(sys.argv[1]) if len(sys.argv) > 1 else 1000)
